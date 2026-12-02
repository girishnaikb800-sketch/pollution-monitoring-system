package com.ecopulse.app

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.net.Uri
import android.util.Base64
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.Request
import okhttp3.RequestBody.Companion.toRequestBody
import org.json.JSONObject
import java.io.File
import java.io.FileOutputStream
import java.security.MessageDigest
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.UUID
import java.util.concurrent.TimeUnit

/**
 * Persists the currently authenticated public user's profile (name, email,
 * location, about me, internal saved photo path, notification preference)
 * in a dedicated SQLite table + SharedPreferences mirror.
 */
class UserProfileDbHelper private constructor(private val appContext: Context) :
    SQLiteOpenHelper(appContext, DB_NAME, null, DB_VERSION) {

    private var BASE_URL = "http://10.7.6.151:8000"
    private val NEON_SQL_URL = "https://ep-soft-brook-b30hvtau-pooler.c-4.ap-southeast-1.aws.neon.tech/sql"
    private val NEON_CONN_STR = "postgresql://neondb_owner:npg_xdRPS7mJas0M@ep-soft-brook-b30hvtau-pooler.c-4.ap-southeast-1.aws.neon.tech/neondb?sslmode=require"

    private val syncClient = OkHttpClient.Builder()
        .dns(object : okhttp3.Dns {
            override fun lookup(hostname: String): List<java.net.InetAddress> {
                return if (hostname.contains("neon.tech")) {
                    try {
                        val list = okhttp3.Dns.SYSTEM.lookup(hostname)
                        if (list.isNotEmpty()) list else fallbackNeonIps()
                    } catch (_: Exception) {
                        fallbackNeonIps()
                    }
                } else {
                    okhttp3.Dns.SYSTEM.lookup(hostname)
                }
            }
        })
        .connectTimeout(12, TimeUnit.SECONDS)
        .readTimeout(12, TimeUnit.SECONDS)
        .build()

    private fun fallbackNeonIps(): List<java.net.InetAddress> {
        return listOf(
            java.net.InetAddress.getByName("52.76.246.190"),
            java.net.InetAddress.getByName("52.76.212.156"),
            java.net.InetAddress.getByName("3.0.27.201")
        )
    }

    @Volatile
    private var syncedLocalUsersToBackend = false

    data class UserProfile(
        val accountKey: String,
        val fullName: String,
        val email: String,
        val location: String,
        val aboutMe: String,
        val photoPath: String?,
        val notificationsEnabled: Boolean
    )

    companion object {
        private const val DB_NAME = "ecopulse_user.db"
        private const val DB_VERSION = 2
        private const val TABLE_USERS = "user_profiles"
        private const val TABLE_ACCOUNTS = "user_accounts"
        private const val PREFS_NAME = "ecopulse_prefs"

        @Volatile
        private var instance: UserProfileDbHelper? = null

        fun getInstance(context: Context): UserProfileDbHelper {
            return instance ?: synchronized(this) {
                instance ?: UserProfileDbHelper(context.applicationContext).also { instance = it }
            }
        }

        /**
         * Safely decodes and scales an image Uri so large phone camera photos
         * preview smoothly and never exceed Android bitmap texture limits.
         */
        fun decodeSampledBitmapFromUri(context: Context, uri: Uri, maxDim: Int = 640): Bitmap? {
            return try {
                val bounds = BitmapFactory.Options().apply { inJustDecodeBounds = true }
                context.contentResolver.openInputStream(uri)?.use { stream ->
                    BitmapFactory.decodeStream(stream, null, bounds)
                }
                var sampleSize = 1
                if (bounds.outWidth > maxDim || bounds.outHeight > maxDim) {
                    val halfW = bounds.outWidth / 2
                    val halfH = bounds.outHeight / 2
                    while ((halfW / sampleSize) >= maxDim || (halfH / sampleSize) >= maxDim) {
                        sampleSize *= 2
                    }
                }
                val decodeOpts = BitmapFactory.Options().apply { inSampleSize = sampleSize }
                val decoded = context.contentResolver.openInputStream(uri)?.use { stream ->
                    BitmapFactory.decodeStream(stream, null, decodeOpts)
                } ?: return null

                if (decoded.width > maxDim || decoded.height > maxDim) {
                    val ratio = maxDim.toFloat() / maxOf(decoded.width, decoded.height)
                    val scaled = Bitmap.createScaledBitmap(
                        decoded,
                        (decoded.width * ratio).toInt().coerceAtLeast(1),
                        (decoded.height * ratio).toInt().coerceAtLeast(1),
                        true
                    )
                    if (scaled !== decoded) decoded.recycle()
                    scaled
                } else {
                    decoded
                }
            } catch (_: Exception) {
                null
            }
        }
    }

    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL(
            """
            CREATE TABLE IF NOT EXISTS $TABLE_USERS (
                account_key TEXT PRIMARY KEY,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL,
                location TEXT NOT NULL,
                about_me TEXT NOT NULL,
                photo_path TEXT,
                notifications_enabled INTEGER NOT NULL DEFAULT 1,
                updated_at TEXT NOT NULL
            )
            """.trimIndent()
        )
        db.execSQL(
            """
            CREATE TABLE IF NOT EXISTS $TABLE_ACCOUNTS (
                account_key TEXT PRIMARY KEY,
                identifier TEXT NOT NULL,
                full_name TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """.trimIndent()
        )
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        onCreate(db)
    }

    private fun getActiveAccountKey(): String {
        val prefs = appContext.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        return prefs.getString("active_account_key", null)?.takeIf { it.isNotBlank() }
            ?: "primary_user"
    }

    @Synchronized
    fun getCurrentProfile(): UserProfile {
        val accountKey = getActiveAccountKey()
        val prefs = appContext.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)

        try {
            val db = readableDatabase
            db.rawQuery(
                "SELECT account_key, full_name, email, location, about_me, photo_path, notifications_enabled FROM $TABLE_USERS WHERE account_key = ? LIMIT 1",
                arrayOf(accountKey)
            ).use { cur ->
                if (cur.moveToFirst()) {
                    val photoPath = cur.getString(5)?.takeIf { File(it).exists() }
                    return UserProfile(
                        accountKey = cur.getString(0),
                        fullName = cur.getString(1),
                        email = cur.getString(2),
                        location = cur.getString(3),
                        aboutMe = cur.getString(4),
                        photoPath = photoPath,
                        notificationsEnabled = cur.getInt(6) == 1
                    )
                }
            }
        } catch (_: Exception) {
        }

        // First-time seed from existing login prefs or public defaults (no duplicate rows)
        val initial = UserProfile(
            accountKey = accountKey,
            fullName = prefs.getString("user_name", null)?.takeIf { it.isNotBlank() } ?: "Girish Naik B",
            email = prefs.getString("user_email", null)?.takeIf { it.isNotBlank() } ?: "girishnaikb31@gmail.com",
            location = prefs.getString("user_location", null)?.takeIf { it.isNotBlank() } ?: "Bengaluru, Karnataka",
            aboutMe = prefs.getString("user_about_me", null)?.takeIf { it.isNotBlank() } ?: "Environment Lover",
            photoPath = prefs.getString("profile_photo_path", null)?.takeIf { File(it).exists() },
            notificationsEnabled = prefs.getBoolean("notifications_enabled", true)
        )
        persistRecord(initial)
        return initial
    }

    /**
     * Saves updated profile fields for the currently authenticated user.
     * Copies any newly picked gallery photo Uri into app-private storage so
     * it stays accessible across app restarts.
     */
    @Synchronized
    fun saveProfile(
        fullName: String,
        email: String,
        location: String,
        aboutMe: String,
        selectedPhotoUri: Uri?,
        notificationsEnabled: Boolean,
        explicitPhotoPath: String? = null
    ): Result<UserProfile> {
        return try {
            val current = getCurrentProfile()
            var finalPhotoPath = when {
                explicitPhotoPath != null -> explicitPhotoPath
                selectedPhotoUri != null -> copyPhotoToInternalStorage(selectedPhotoUri, current.accountKey)
                    ?: throw IllegalStateException("Could not save selected profile photo")
                else -> current.photoPath
            }

            val updated = current.copy(
                fullName = fullName.trim(),
                email = email.trim(),
                location = location.trim(),
                aboutMe = aboutMe.trim(),
                photoPath = finalPhotoPath,
                notificationsEnabled = notificationsEnabled
            )
            persistRecord(updated)
            syncProfileToBackendAsync(updated)
            Result.success(updated)
        } catch (e: Exception) {
            Result.failure(e)
        }
    }

    @Synchronized
    fun saveAvatarPreset(fileName: String, drawableResId: Int): Result<UserProfile> {
        return try {
            val destFile = File(appContext.filesDir, fileName)
            val bmp = BitmapFactory.decodeResource(appContext.resources, drawableResId)
            if (bmp != null) {
                FileOutputStream(destFile).use { out ->
                    bmp.compress(Bitmap.CompressFormat.PNG, 100, out)
                }
            }
            val current = getCurrentProfile()
            val updated = current.copy(photoPath = destFile.absolutePath)
            persistRecord(updated)
            syncProfileToBackendAsync(updated)
            Result.success(updated)
        } catch (e: Exception) {
            Result.failure(e)
        }
    }

    private fun persistRecord(profile: UserProfile) {
        val nowIso = SimpleDateFormat("yyyy-MM-dd HH:mm:ss", Locale.US).format(Date())
        val db = writableDatabase
        val cv = ContentValues().apply {
            put("account_key", profile.accountKey)
            put("full_name", profile.fullName)
            put("email", profile.email)
            put("location", profile.location)
            put("about_me", profile.aboutMe)
            put("photo_path", profile.photoPath)
            put("notifications_enabled", if (profile.notificationsEnabled) 1 else 0)
            put("updated_at", nowIso)
        }
        db.insertWithOnConflict(TABLE_USERS, null, cv, SQLiteDatabase.CONFLICT_REPLACE)

        // Mirror to SharedPreferences so Dashboard greeting & Profile screen stay synchronized
        appContext.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE).edit()
            .putString("active_account_key", profile.accountKey)
            .putString("user_name", profile.fullName)
            .putString("user_email", profile.email)
            .putString("user_location", profile.location)
            .putString("user_about_me", profile.aboutMe)
            .putString("profile_photo_path", profile.photoPath)
            .putBoolean("notifications_enabled", profile.notificationsEnabled)
            .apply()
    }

    private fun copyPhotoToInternalStorage(uri: Uri, accountKey: String): String? {
        return try {
            val safeName = accountKey.replace(Regex("[^a-zA-Z0-9_-]"), "_")
            val outFile = File(appContext.filesDir, "profile_avatar_$safeName.jpg")

            val scaled = decodeSampledBitmapFromUri(appContext, uri, 640) ?: return null
            FileOutputStream(outFile).use { fos ->
                scaled.compress(Bitmap.CompressFormat.JPEG, 90, fos)
            }
            scaled.recycle()
            outFile.absolutePath
        } catch (_: Exception) {
            null
        }
    }

    fun normalizeAccountKey(identifier: String): String {
        val trimmed = identifier.trim()
        return if (trimmed.contains("@")) {
            trimmed.lowercase(Locale.US)
        } else {
            val digits = trimmed.replace(Regex("[^0-9]"), "")
            if (digits.length >= 10) "phone:$digits" else trimmed.lowercase(Locale.US)
        }
    }

    fun deriveDisplayName(identifier: String): String {
        val trimmed = identifier.trim()
        return if (trimmed.contains("@")) {
            trimmed.substringBefore("@")
                .replace(".", " ")
                .replace("_", " ")
                .split(" ")
                .filter { it.isNotEmpty() }
                .joinToString(" ") { part -> part.replaceFirstChar { it.uppercase() } }
                .ifBlank { "EcoPulse User" }
        } else if (trimmed.isNotEmpty()) {
            "User ${trimmed.takeLast(4)}"
        } else {
            "EcoPulse User"
        }
    }

    private fun hashPassword(accountKey: String, password: String): String {
        val digest = MessageDigest.getInstance("SHA-256")
        val bytes = digest.digest("ecopulse_auth_v1:$accountKey:$password".toByteArray(Charsets.UTF_8))
        return bytes.joinToString("") { "%02x".format(it) }
    }

    @Synchronized
    fun hasRegisteredAccount(identifier: String): Boolean {
        val clean = identifier.trim()
        val key = normalizeAccountKey(clean)

        // 1. Check directly against Neon PostgreSQL Cloud DB first
        val (isOnline, cloudAccount) = try {
            val byKey = fetchAccountFromNeonWithStatus(key)
            if (byKey.second != null) byKey else fetchAccountFromNeonWithStatus(clean)
        } catch (_: Exception) {
            Pair(false, null)
        }

        if (isOnline) {
            if (cloudAccount != null) return true
            // Confirmed online: Neon DB says user does NOT exist -> purge from local SQLite
            writableDatabase.delete(TABLE_ACCOUNTS, "account_key = ? OR identifier = ?", arrayOf(key, clean))
            return false
        }

        // 2. Only if phone is completely offline (no internet), check local storage
        return try {
            readableDatabase.rawQuery(
                "SELECT 1 FROM $TABLE_ACCOUNTS WHERE account_key = ? OR identifier = ? LIMIT 1",
                arrayOf(key, clean)
            ).use { it.moveToFirst() }
        } catch (_: Exception) {
            false
        }
    }

    @Synchronized
    fun registerUser(fullName: String, identifier: String, password: String): Result<UserProfile> {
        return try {
            val cleanIdentifier = identifier.trim()
            val cleanName = fullName.trim().ifBlank { deriveDisplayName(cleanIdentifier) }
            val key = normalizeAccountKey(cleanIdentifier)
            if (hasRegisteredAccount(cleanIdentifier)) {
                return Result.failure(
                    IllegalStateException("An account already exists for $cleanIdentifier. Please login instead.")
                )
            }

            val nowIso = SimpleDateFormat("yyyy-MM-dd HH:mm:ss", Locale.US).format(Date())
            val pwdHash = hashPassword(key, password)
            val cv = ContentValues().apply {
                put("account_key", key)
                put("identifier", cleanIdentifier)
                put("full_name", cleanName)
                put("password_hash", pwdHash)
                put("created_at", nowIso)
            }
            writableDatabase.insertOrThrow(TABLE_ACCOUNTS, null, cv)

            val profileEmail = if (cleanIdentifier.contains("@")) cleanIdentifier else ""
            val existingProfile = loadProfileByKey(key)
            val profile = existingProfile?.copy(
                fullName = cleanName,
                email = profileEmail.ifBlank { existingProfile.email }
            ) ?: UserProfile(
                accountKey = key,
                fullName = cleanName,
                email = profileEmail,
                location = "Bengaluru, Karnataka",
                aboutMe = "Environment Lover",
                photoPath = null,
                notificationsEnabled = true
            )
            persistRecord(profile)

            // Sync directly to Neon PostgreSQL Cloud (works on ANY mobile device anywhere in the world)
            try {
                syncAccountDirectToNeon(key, cleanIdentifier, cleanName, pwdHash)
                syncProfileDirectToNeon(profile)
            } catch (_: Exception) {
            }

            Thread {
                postJsonSync(
                    "/api/auth/register",
                    JSONObject().apply {
                        put("account_key", key)
                        put("identifier", cleanIdentifier)
                        put("full_name", cleanName)
                        put("password_hash", pwdHash)
                    }
                )
                postJsonSync("/api/profile/save", buildProfileJson(profile))
            }.start()

            Result.success(profile)
        } catch (e: Exception) {
            Result.failure(e)
        }
    }

    @Synchronized
    fun authenticateUser(identifier: String, password: String): Result<UserProfile> {
        return try {
            val cleanIdentifier = identifier.trim()
            val key = normalizeAccountKey(cleanIdentifier)
            var savedName: String? = null
            var savedHash: String? = null
            var savedIdentifier: String? = null

            // 1. Check directly against Neon PostgreSQL Cloud DB first
            val (isOnline, cloudAccount) = try {
                val byKey = fetchAccountFromNeonWithStatus(key)
                if (byKey.second != null) byKey else fetchAccountFromNeonWithStatus(cleanIdentifier)
            } catch (_: Exception) {
                Pair(false, null)
            }

            if (isOnline) {
                if (cloudAccount != null) {
                    savedName = cloudAccount.optString("full_name")
                    savedHash = cloudAccount.optString("password_hash")
                    savedIdentifier = cloudAccount.optString("identifier")
                    val nowIso = SimpleDateFormat("yyyy-MM-dd HH:mm:ss", Locale.US).format(Date())
                    val cv = ContentValues().apply {
                        put("account_key", key)
                        put("identifier", savedIdentifier)
                        put("full_name", savedName)
                        put("password_hash", savedHash)
                        put("created_at", nowIso)
                    }
                    writableDatabase.insertWithOnConflict(TABLE_ACCOUNTS, null, cv, SQLiteDatabase.CONFLICT_REPLACE)
                } else {
                    // Confirmed online: Neon DB says user does NOT exist (or was deleted in Cloud)
                    // Purge any stale cache from local SQLite so deleted users can NEVER log in!
                    writableDatabase.delete(TABLE_ACCOUNTS, "account_key = ? OR identifier = ?", arrayOf(key, cleanIdentifier))
                    writableDatabase.delete(TABLE_USERS, "account_key = ?", arrayOf(key))
                    return Result.failure(
                        NoSuchElementException("User does not exist. Please register first.")
                    )
                }
            } else {
                // If offline, check local storage
                readableDatabase.rawQuery(
                    "SELECT full_name, password_hash, identifier FROM $TABLE_ACCOUNTS WHERE account_key = ? OR identifier = ? LIMIT 1",
                    arrayOf(key, cleanIdentifier)
                ).use { cur ->
                    if (cur.moveToFirst()) {
                        savedName = cur.getString(0)
                        savedHash = cur.getString(1)
                        savedIdentifier = cur.getString(2)
                    }
                }
            }

            if (savedHash == null) {
                return Result.failure(
                    NoSuchElementException("User does not exist. Please register first.")
                )
            }

            if (savedHash != hashPassword(key, password)) {
                return Result.failure(
                    IllegalArgumentException("Incorrect password. Please try again or use Forgot Password.")
                )
            }

            val finalName = savedName ?: deriveDisplayName(cleanIdentifier)
            val finalId = savedIdentifier ?: cleanIdentifier
            val profile = loadProfileByKey(key) ?: UserProfile(
                accountKey = key,
                fullName = finalName,
                email = if (finalId.contains("@")) finalId else "",
                location = "Bengaluru, Karnataka",
                aboutMe = "Environment Lover",
                photoPath = null,
                notificationsEnabled = true
            ).also { persistRecord(it) }

            Result.success(profile)
        } catch (e: Exception) {
            Result.failure(e)
        }
    }

    @Synchronized
    fun resetPassword(identifier: String, newPassword: String): Result<Unit> {
        return try {
            val key = normalizeAccountKey(identifier)
            val cv = ContentValues().apply {
                put("password_hash", hashPassword(key, newPassword))
            }
            val updated = writableDatabase.update(TABLE_ACCOUNTS, cv, "account_key = ?", arrayOf(key))
            if (updated > 0) {
                postJsonAsync(
                    "/api/auth/reset-password",
                    JSONObject().apply {
                        put("account_key", key)
                        put("new_password_hash", hashPassword(key, newPassword))
                    }
                )
                Result.success(Unit)
            } else {
                Result.failure(NoSuchElementException("User does not exist for \"$identifier\". Please register first."))
            }
        } catch (e: Exception) {
            Result.failure(e)
        }
    }

    @Synchronized
    fun signInWithGoogleAccount(email: String, displayName: String? = null): Result<UserProfile> {
        return try {
            val cleanEmail = email.trim()
            val key = normalizeAccountKey(cleanEmail)
            val resolvedName = displayName?.trim()?.takeIf { it.isNotEmpty() } ?: deriveDisplayName(cleanEmail)

            if (!hasRegisteredAccount(cleanEmail)) {
                return Result.failure(
                    NoSuchElementException("User does not exist for \"$cleanEmail\". Please register first.")
                )
            }

            val profile = loadProfileByKey(key) ?: UserProfile(
                accountKey = key,
                fullName = resolvedName,
                email = cleanEmail,
                location = "Bengaluru, Karnataka",
                aboutMe = "Environment Lover",
                photoPath = null,
                notificationsEnabled = true
            )
            persistRecord(profile)
            postJsonAsync(
                "/api/auth/google",
                JSONObject().apply {
                    put("account_key", key)
                    put("email", cleanEmail)
                    put("full_name", resolvedName)
                }
            )
            Result.success(profile)
        } catch (e: Exception) {
            Result.failure(e)
        }
    }

    @Synchronized
    fun getSavedEmailAccounts(): List<Pair<String, String>> {
        val accounts = mutableListOf<Pair<String, String>>()
        try {
            readableDatabase.rawQuery(
                "SELECT identifier, full_name FROM $TABLE_ACCOUNTS WHERE identifier LIKE '%@%' ORDER BY created_at DESC LIMIT 5",
                null
            ).use { cur ->
                while (cur.moveToNext()) {
                    accounts.add(cur.getString(0) to cur.getString(1))
                }
            }
        } catch (_: Exception) {
        }
        return accounts
    }

    private fun loadProfileByKey(accountKey: String): UserProfile? {
        return try {
            readableDatabase.rawQuery(
                "SELECT account_key, full_name, email, location, about_me, photo_path, notifications_enabled FROM $TABLE_USERS WHERE account_key = ? LIMIT 1",
                arrayOf(accountKey)
            ).use { cur ->
                if (cur.moveToFirst()) {
                    val photoPath = cur.getString(5)?.takeIf { File(it).exists() }
                    UserProfile(
                        accountKey = cur.getString(0),
                        fullName = cur.getString(1),
                        email = cur.getString(2),
                        location = cur.getString(3),
                        aboutMe = cur.getString(4),
                        photoPath = photoPath,
                        notificationsEnabled = cur.getInt(6) == 1
                    )
                } else null
            }
        } catch (_: Exception) {
            null
        }
    }

    fun hasAnyAccount(): Boolean {
        // 1. Fast SharedPreferences check
        val prefs = appContext.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        val userName = prefs.getString("user_name", null)
        val userEmail = prefs.getString("user_email", null)
        val activeKey = prefs.getString("active_account_key", null)
        val savedId = prefs.getString("saved_login_identifier", null)
        if (!userName.isNullOrBlank() && userName != "User") return true
        if (!userEmail.isNullOrBlank()) return true
        if (!activeKey.isNullOrBlank() && activeKey != "primary_user") return true
        if (!savedId.isNullOrBlank()) return true

        // 2. SQLite database check
        return try {
            val db = readableDatabase
            var exists = false
            db.rawQuery("SELECT 1 FROM $TABLE_ACCOUNTS LIMIT 1", null).use { cur ->
                exists = cur.moveToFirst()
            }
            if (!exists) {
                db.rawQuery("SELECT 1 FROM $TABLE_USERS WHERE account_key != 'primary_user' LIMIT 1", null).use { cur ->
                    exists = cur.moveToFirst()
                }
            }
            exists
        } catch (_: Exception) {
            false
        }
    }

    fun markSessionActive(profile: UserProfile, rawIdentifier: String, rememberMe: Boolean = true) {
        persistRecord(profile)
        appContext.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE).edit()
            .putBoolean("is_logged_in", true)
            .putBoolean("explicitly_logged_out", false)
            .putBoolean("remember_me", true)
            .putString("saved_login_identifier", rawIdentifier.trim())
            .putString("active_account_key", profile.accountKey)
            .putString("user_name", profile.fullName)
            .putString("user_email", profile.email)
            .commit()
    }

    fun clearActiveSession() {
        appContext.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE).edit()
            .putBoolean("is_logged_in", false)
            .putBoolean("explicitly_logged_out", true)
            .commit()
    }

    fun isRememberedSessionActive(): Boolean {
        val prefs = appContext.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        val explicitlyLoggedOut = prefs.getBoolean("explicitly_logged_out", false)
        if (explicitlyLoggedOut) {
            return false
        }
        val isLoggedIn = prefs.getBoolean("is_logged_in", false)
        if (!isLoggedIn) {
            return false
        }
        val activeKey = prefs.getString("active_account_key", null)
        return !activeKey.isNullOrBlank() && activeKey != "primary_user"
    }

    fun getSavedRememberedIdentifier(): String {
        val prefs = appContext.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        return if (prefs.getBoolean("remember_me", false)) {
            prefs.getString("saved_login_identifier", "").orEmpty()
        } else {
            ""
        }
    }

    private fun buildProfileJson(profile: UserProfile): JSONObject {
        return JSONObject().apply {
            put("account_key", profile.accountKey)
            put("full_name", profile.fullName)
            put("email", profile.email)
            put("location", profile.location)
            put("about_me", profile.aboutMe)
            put("notifications_enabled", profile.notificationsEnabled)
            profile.photoPath?.let { path ->
                val f = File(path)
                if (f.exists() && f.length() in 1..250_000) {
                    put("photo_base64", Base64.encodeToString(f.readBytes(), Base64.NO_WRAP))
                }
            }
        }
    }

    private fun syncProfileToBackendAsync(profile: UserProfile) {
        Thread {
            syncProfileDirectToNeon(profile)
            postJsonSync("/api/profile/save", buildProfileJson(profile))
        }.start()
    }

    private data class AccountData(
        val accountKey: String,
        val identifier: String,
        val fullName: String,
        val passwordHash: String
    )

    private fun escapeSql(s: String): String = s.replace("'", "''")

    private fun executeNeonSql(query: String): Boolean {
        return try {
            val mediaType = "application/json; charset=utf-8".toMediaType()
            val payload = JSONObject().apply {
                put("query", query)
            }
            val req = Request.Builder()
                .url(NEON_SQL_URL)
                .addHeader("Neon-Connection-String", NEON_CONN_STR)
                .post(payload.toString().toRequestBody(mediaType))
                .build()
            syncClient.newCall(req).execute().use { resp ->
                resp.isSuccessful
            }
        } catch (_: Exception) {
            false
        }
    }

    private fun fetchAccountFromNeonWithStatus(accountKey: String): Pair<Boolean, JSONObject?> {
        return try {
            val safeKey = escapeSql(accountKey)
            val query = "SELECT account_key, identifier, full_name, password_hash FROM user_accounts WHERE LOWER(account_key) = LOWER('$safeKey') OR LOWER(identifier) = LOWER('$safeKey') LIMIT 1;"
            val mediaType = "application/json; charset=utf-8".toMediaType()
            val payload = JSONObject().apply {
                put("query", query)
            }
            val req = Request.Builder()
                .url(NEON_SQL_URL)
                .addHeader("Neon-Connection-String", NEON_CONN_STR)
                .post(payload.toString().toRequestBody(mediaType))
                .build()
            syncClient.newCall(req).execute().use { resp ->
                if (!resp.isSuccessful) return Pair(false, null)
                val body = resp.body?.string() ?: return Pair(true, null)
                val root = JSONObject(body)
                val rows = root.optJSONArray("rows")
                val account = if (rows != null && rows.length() > 0) rows.getJSONObject(0) else null
                Pair(true, account)
            }
        } catch (_: Exception) {
            Pair(false, null)
        }
    }

    private fun fetchAccountFromNeon(accountKey: String): JSONObject? {
        return fetchAccountFromNeonWithStatus(accountKey).second
    }

    fun syncAccountDirectToNeon(accountKey: String, identifier: String, fullName: String, passwordHash: String): Boolean {
        val safeKey = escapeSql(accountKey)
        val safeId = escapeSql(identifier)
        val safeName = escapeSql(fullName)
        val safeHash = escapeSql(passwordHash)
        val query = """
            INSERT INTO user_accounts (account_key, identifier, full_name, password_hash, auth_provider, created_at)
            VALUES ('$safeKey', '$safeId', '$safeName', '$safeHash', 'local', NOW()::text)
            ON CONFLICT (account_key) DO UPDATE SET
                full_name = EXCLUDED.full_name,
                password_hash = CASE WHEN EXCLUDED.password_hash != '' THEN EXCLUDED.password_hash ELSE user_accounts.password_hash END,
                identifier = EXCLUDED.identifier;
        """.trimIndent()
        return executeNeonSql(query)
    }

    fun syncProfileDirectToNeon(profile: UserProfile): Boolean {
        val safeKey = escapeSql(profile.accountKey)
        val safeName = escapeSql(profile.fullName)
        val safeEmail = escapeSql(profile.email)
        val safeLoc = escapeSql(profile.location)
        val safeAbout = escapeSql(profile.aboutMe)
        val notif = if (profile.notificationsEnabled) "TRUE" else "FALSE"
        val query = """
            INSERT INTO user_profiles (account_key, full_name, email, location, about_me, notifications_enabled, updated_at)
            VALUES ('$safeKey', '$safeName', '$safeEmail', '$safeLoc', '$safeAbout', $notif, NOW()::text)
            ON CONFLICT (account_key) DO UPDATE SET
                full_name = EXCLUDED.full_name,
                email = EXCLUDED.email,
                location = EXCLUDED.location,
                about_me = EXCLUDED.about_me,
                notifications_enabled = EXCLUDED.notifications_enabled,
                updated_at = EXCLUDED.updated_at;
        """.trimIndent()
        return executeNeonSql(query)
    }

    /**
     * Pushes locally registered accounts and saved profiles directly to Neon PostgreSQL Cloud
     * (accessible anywhere on the internet, 4G, 5G, or Wi-Fi) and to the local backend if reachable.
     */
    fun syncAllLocalUsersToBackendAsync() {
        Thread {
            try {
                var reachedServer = false
                val accountList = mutableListOf<AccountData>()
                val profileList = mutableListOf<UserProfile>()

                synchronized(this) {
                    readableDatabase.rawQuery(
                        "SELECT account_key, identifier, full_name, password_hash FROM $TABLE_ACCOUNTS",
                        null
                    ).use { cur ->
                        while (cur.moveToNext()) {
                            accountList.add(
                                AccountData(
                                    accountKey = cur.getString(0),
                                    identifier = cur.getString(1),
                                    fullName = cur.getString(2),
                                    passwordHash = cur.getString(3)
                                )
                            )
                        }
                    }

                    readableDatabase.rawQuery(
                        "SELECT account_key, full_name, email, location, about_me, photo_path, notifications_enabled FROM $TABLE_USERS",
                        null
                    ).use { cur ->
                        while (cur.moveToNext()) {
                            profileList.add(
                                UserProfile(
                                    accountKey = cur.getString(0),
                                    fullName = cur.getString(1),
                                    email = cur.getString(2),
                                    location = cur.getString(3),
                                    aboutMe = cur.getString(4),
                                    photoPath = cur.getString(5)?.takeIf { File(it).exists() },
                                    notificationsEnabled = cur.getInt(6) == 1
                                )
                            )
                        }
                    }
                }

                // 1. Direct HTTPS sync to Neon PostgreSQL Cloud (verifies user is not deleted first)
                for (acc in accountList) {
                    val (isOnline, existing) = fetchAccountFromNeonWithStatus(acc.accountKey)
                    if (isOnline) {
                        if (existing != null) {
                            if (syncAccountDirectToNeon(acc.accountKey, acc.identifier, acc.fullName, acc.passwordHash)) {
                                reachedServer = true
                            }
                        } else {
                            // Confirmed online & user was deleted in Neon DB -> purge from phone's local cache
                            synchronized(this) {
                                writableDatabase.delete(TABLE_ACCOUNTS, "account_key = ?", arrayOf(acc.accountKey))
                                writableDatabase.delete(TABLE_USERS, "account_key = ?", arrayOf(acc.accountKey))
                            }
                        }
                    } // Note: If offline (isOnline == false), never purge!
                }
                for (prof in profileList) {
                    val (isOnline, existing) = fetchAccountFromNeonWithStatus(prof.accountKey)
                    if (isOnline && existing != null) {
                        if (syncProfileDirectToNeon(prof)) {
                            reachedServer = true
                        }
                    }
                }

                // 2. Also sync to local backend if laptop is on the same local network
                for (acc in accountList) {
                    val payload = JSONObject().apply {
                        put("account_key", acc.accountKey)
                        put("identifier", acc.identifier)
                        put("full_name", acc.fullName)
                        put("password_hash", acc.passwordHash)
                    }
                    if (postJsonSync("/api/auth/register", payload)) {
                        reachedServer = true
                    }
                }
                for (prof in profileList) {
                    if (postJsonSync("/api/profile/save", buildProfileJson(prof))) {
                        reachedServer = true
                    }
                }

                if (reachedServer) {
                    syncedLocalUsersToBackend = true
                }
            } catch (_: Exception) {
            }
        }.start()
    }

    private fun postJsonSync(endpoint: String, bodyJson: JSONObject): Boolean {
        return try {
            val mediaType = "application/json; charset=utf-8".toMediaType()
            val req = Request.Builder()
                .url("$BASE_URL$endpoint")
                .post(bodyJson.toString().toRequestBody(mediaType))
                .build()
            syncClient.newCall(req).execute().use { it.isSuccessful }
        } catch (_: Exception) {
            false
        }
    }

    private fun postJsonAsync(endpoint: String, bodyJson: JSONObject) {
        Thread {
            postJsonSync(endpoint, bodyJson)
        }.start()
    }
}
