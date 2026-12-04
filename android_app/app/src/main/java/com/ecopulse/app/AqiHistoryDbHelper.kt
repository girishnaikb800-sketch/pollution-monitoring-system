package com.ecopulse.app

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import android.graphics.Color
import org.json.JSONArray
import java.io.FileOutputStream
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import kotlin.math.roundToInt

/**
 * Local SQLite database helper seeded from the project's actual pollution.db.
 * Persists live AQI checks, merges remote Neon/FastAPI history records, and serves
 * real database aggregates for History & Statistics tabs.
 */
class AqiHistoryDbHelper private constructor(private val appContext: Context) :
    SQLiteOpenHelper(appContext, DB_NAME, null, DB_VERSION) {

    data class AqiRecord(
        val id: Long,
        val timestamp: String,
        val co: Double,
        val co2: Double,
        val pm25: Double,
        val temp: Double,
        val hum: Double,
        val aqi: Int,
        val aqiCategory: String,
        val latitude: Double,
        val longitude: Double
    )

    data class DailyAggregate(
        val dateIso: String, // yyyy-MM-dd
        val count: Int,
        val avgAqi: Int
    )

    data class SummaryMetrics(
        val avgAqi: Int,
        val totalChecks: Int,
        val weeklyChangePct: Int?,
        val totalDbRecords: Int
    )

    data class OverallStats(
        val totalRecords: Int,
        val avgAqi: Int,
        val minAqi: Int,
        val maxAqi: Int,
        val avgPm25: Double,
        val avgCo2: Double,
        val avgTemp: Double,
        val avgHum: Double,
        val goodCount: Int,
        val satisfactoryCount: Int,
        val moderateCount: Int,
        val poorCount: Int,
        val severeCount: Int
    )

    data class CategoryStyle(
        val label: String,
        val barColor: Int,
        val circleColor: Int,
        val circleTextColor: Int,
        val pillBgRes: Int,
        val pillTextColor: Int
    )

    companion object {
        private const val DB_NAME = "ecopulse_history.db"
        private const val DB_VERSION = 1

        @Volatile
        private var instance: AqiHistoryDbHelper? = null

        fun getInstance(context: Context): AqiHistoryDbHelper {
            return instance ?: synchronized(this) {
                instance ?: AqiHistoryDbHelper(context.applicationContext).also {
                    it.ensureSeededFromAssets()
                    instance = it
                }
            }
        }

        fun styleForAqi(aqi: Int): CategoryStyle {
            return when {
                aqi <= 50 -> CategoryStyle(
                    label = "Good",
                    barColor = Color.parseColor("#22C55E"),
                    circleColor = Color.parseColor("#22C55E"),
                    circleTextColor = Color.parseColor("#FFFFFF"),
                    pillBgRes = R.drawable.bg_badge_good,
                    pillTextColor = Color.parseColor("#166534")
                )
                aqi <= 100 -> CategoryStyle(
                    label = "Satisfactory",
                    barColor = Color.parseColor("#84CC16"),
                    circleColor = Color.parseColor("#84CC16"),
                    circleTextColor = Color.parseColor("#0B2046"),
                    pillBgRes = R.drawable.bg_badge_satisfactory,
                    pillTextColor = Color.parseColor("#854D0E")
                )
                aqi <= 200 -> CategoryStyle(
                    label = "Moderate",
                    barColor = Color.parseColor("#F59E0B"),
                    circleColor = Color.parseColor("#F59E0B"),
                    circleTextColor = Color.parseColor("#FFFFFF"),
                    pillBgRes = R.drawable.bg_badge_moderate,
                    pillTextColor = Color.parseColor("#9A3412")
                )
                aqi <= 300 -> CategoryStyle(
                    label = "Poor",
                    barColor = Color.parseColor("#EF4444"),
                    circleColor = Color.parseColor("#EF4444"),
                    circleTextColor = Color.parseColor("#FFFFFF"),
                    pillBgRes = R.drawable.bg_badge_poor,
                    pillTextColor = Color.parseColor("#991B1B")
                )
                else -> CategoryStyle(
                    label = "Severe",
                    barColor = Color.parseColor("#9333EA"),
                    circleColor = Color.parseColor("#9333EA"),
                    circleTextColor = Color.parseColor("#FFFFFF"),
                    pillBgRes = R.drawable.bg_badge_poor,
                    pillTextColor = Color.parseColor("#7E22CE")
                )
            }
        }
    }

    private fun ensureSeededFromAssets() {
        val dbFile = appContext.getDatabasePath(DB_NAME)
        if (!dbFile.exists() || dbFile.length() < 4096L) {
            dbFile.parentFile?.mkdirs()
            try {
                appContext.assets.open("pollution.db").use { input ->
                    FileOutputStream(dbFile).use { output ->
                        input.copyTo(output)
                    }
                }
            } catch (_: Exception) {
                // Fall back to empty schema created in onCreate()
            }
        }
    }

    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL(
            """
            CREATE TABLE IF NOT EXISTS readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                co REAL NOT NULL,
                co2 REAL NOT NULL,
                pm25 REAL NOT NULL,
                temp REAL NOT NULL,
                hum REAL NOT NULL,
                aqi INTEGER NOT NULL,
                aqi_category TEXT NOT NULL,
                latitude REAL NOT NULL,
                longitude REAL NOT NULL
            )
            """.trimIndent()
        )
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        // Keep user history intact across upgrades
        onCreate(db)
    }

    override fun onOpen(db: SQLiteDatabase) {
        super.onOpen(db)
        onCreate(db)
    }

    @Synchronized
    fun insertLiveReading(
        co: Double,
        co2: Double,
        pm25: Double,
        temp: Double,
        hum: Double,
        aqi: Int,
        latitude: Double,
        longitude: Double,
        forceInsert: Boolean
    ) {
        try {
            val db = writableDatabase
            val now = Date()
            val isoFormat = SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss", Locale.US)

            if (!forceInsert) {
                db.rawQuery("SELECT timestamp FROM readings ORDER BY timestamp DESC, id DESC LIMIT 1", null).use { cur ->
                    if (cur.moveToFirst()) {
                        val lastTs = cur.getString(0) ?: ""
                        val parsed = parseTimestamp(lastTs)
                        if (parsed != null && (now.time - parsed.time) < 5 * 60 * 1000L) {
                            return
                        }
                    }
                }
            }

            val cv = ContentValues().apply {
                put("timestamp", isoFormat.format(now))
                put("co", co)
                put("co2", co2)
                put("pm25", pm25)
                put("temp", temp)
                put("hum", hum)
                put("aqi", aqi)
                put("aqi_category", styleForAqi(aqi).label)
                put("latitude", latitude)
                put("longitude", longitude)
            }
            db.insert("readings", null, cv)
            pruneOldReadings(db)
        } catch (_: Exception) {
            // Ignore transient storage errors
        }
    }

    private fun pruneOldReadings(db: android.database.sqlite.SQLiteDatabase, days: Int = 20) {
        try {
            val cutoffCal = java.util.Calendar.getInstance().apply {
                add(java.util.Calendar.DAY_OF_YEAR, -days)
            }
            val cutoffDate = SimpleDateFormat("yyyy-MM-dd", Locale.US).format(cutoffCal.time)
            db.delete("readings", "length(timestamp) >= 10 AND substr(timestamp, 1, 10) < ?", arrayOf(cutoffDate))
        } catch (_: Exception) {
            // Ignore prune failure
        }
    }

    @Synchronized
    fun mergeRemoteHistory(jsonArray: JSONArray, skipIfDateExists: Boolean = false) {
        if (jsonArray.length() == 0) return
        try {
            val db = writableDatabase
            val existingTimestamps = HashSet<String>()
            val existingDates = HashSet<String>()
            db.rawQuery("SELECT timestamp FROM readings ORDER BY id DESC LIMIT 400", null).use { cur ->
                while (cur.moveToNext()) {
                    cur.getString(0)?.let { ts ->
                        existingTimestamps.add(ts)
                        if (ts.length >= 10) existingDates.add(ts.substring(0, 10))
                    }
                }
            }

            db.beginTransaction()
            try {
                for (i in 0 until jsonArray.length()) {
                    val obj = jsonArray.optJSONObject(i) ?: continue
                    val ts = obj.optString("timestamp", "")
                    if (ts.isBlank() || existingTimestamps.contains(ts)) continue
                    val dateKey = if (ts.length >= 10) ts.substring(0, 10) else ""
                    if (skipIfDateExists && dateKey.isNotEmpty() && existingDates.contains(dateKey)) continue

                    val aqi = obj.optInt("aqi", 0)
                    if (aqi <= 0) continue

                    val cv = ContentValues().apply {
                        put("timestamp", ts)
                        put("co", obj.optDouble("co", 0.8))
                        put("co2", obj.optDouble("co2", 420.0))
                        put("pm25", obj.optDouble("pm25", 18.0))
                        put("temp", obj.optDouble("temp", obj.optDouble("temperature", 26.0)))
                        put("hum", obj.optDouble("hum", obj.optDouble("humidity", 60.0)))
                        put("aqi", aqi)
                        put("aqi_category", obj.optString("aqi_category", styleForAqi(aqi).label))
                        put("latitude", obj.optDouble("latitude", 12.9716))
                        put("longitude", obj.optDouble("longitude", 77.5946))
                    }
                    db.insert("readings", null, cv)
                    existingTimestamps.add(ts)
                    if (dateKey.isNotEmpty()) existingDates.add(dateKey)
                }
                db.setTransactionSuccessful()
            } finally {
                db.endTransaction()
            }
            pruneOldReadings(db)
        } catch (_: Exception) {
            // Ignore merge failure
        }
    }

    fun getDistinctDateCountLast20Days(): Int {
        return try {
            val db = readableDatabase
            val cutoffCal = java.util.Calendar.getInstance().apply {
                add(java.util.Calendar.DAY_OF_YEAR, -20)
            }
            val cutoffDate = SimpleDateFormat("yyyy-MM-dd", Locale.US).format(cutoffCal.time)
            db.rawQuery(
                "SELECT COUNT(DISTINCT substr(timestamp, 1, 10)) FROM readings WHERE length(timestamp) >= 10 AND substr(timestamp, 1, 10) >= ?",
                arrayOf(cutoffDate)
            ).use { cur ->
                if (cur.moveToFirst()) cur.getInt(0) else 0
            }
        } catch (_: Exception) {
            0
        }
    }

    fun getDailyAggregates(daysLimit: Int): List<DailyAggregate> {
        val list = mutableListOf<DailyAggregate>()
        val effectiveLimit = minOf(daysLimit, 20)
        try {
            val db = readableDatabase
            val cutoffCal = java.util.Calendar.getInstance().apply {
                add(java.util.Calendar.DAY_OF_YEAR, -20)
            }
            val cutoffDate = SimpleDateFormat("yyyy-MM-dd", Locale.US).format(cutoffCal.time)
            val sql = """
                SELECT substr(timestamp, 1, 10) AS dt, COUNT(*) AS cnt, ROUND(AVG(aqi)) AS avg_aqi
                FROM readings
                WHERE length(timestamp) >= 10 AND substr(timestamp, 1, 10) >= ?
                GROUP BY dt
                ORDER BY dt DESC
                LIMIT ?
            """.trimIndent()
            db.rawQuery(sql, arrayOf(cutoffDate, effectiveLimit.toString())).use { cur ->
                while (cur.moveToNext()) {
                    val dt = cur.getString(0) ?: continue
                    val cnt = cur.getInt(1)
                    val avg = cur.getInt(2)
                    list.add(DailyAggregate(dt, cnt, avg))
                }
            }
        } catch (_: Exception) {
            // Return empty
        }
        return list.reversed() // Chronological order left-to-right
    }

    fun getSummaryMetrics(days: Int): SummaryMetrics {
        var avgAqi = 0
        var totalChecks = 0
        var weeklyChangePct: Int? = null
        var totalDbRecords = 0

        try {
            val db = readableDatabase
            db.rawQuery("SELECT COUNT(*) FROM readings", null).use { cur ->
                if (cur.moveToFirst()) totalDbRecords = cur.getInt(0)
            }

            // Latest 'days' distinct recorded dates vs previous 'days' distinct recorded dates
            val dateList = mutableListOf<String>()
            db.rawQuery(
                "SELECT DISTINCT substr(timestamp, 1, 10) AS dt FROM readings WHERE length(timestamp) >= 10 ORDER BY dt DESC LIMIT ?",
                arrayOf((days * 2).toString())
            ).use { cur ->
                while (cur.moveToNext()) {
                    cur.getString(0)?.let { dateList.add(it) }
                }
            }

            val currentDates = dateList.take(days)
            val prevDates = dateList.drop(days).take(days)

            if (currentDates.isNotEmpty()) {
                val placeholders = currentDates.joinToString(",") { "?" }
                db.rawQuery(
                    "SELECT COUNT(*), AVG(aqi) FROM readings WHERE substr(timestamp, 1, 10) IN ($placeholders)",
                    currentDates.toTypedArray()
                ).use { cur ->
                    if (cur.moveToFirst()) {
                        totalChecks = cur.getInt(0)
                        avgAqi = cur.getDouble(1).roundToInt()
                    }
                }
            }

            if (prevDates.isNotEmpty() && avgAqi > 0) {
                val placeholders = prevDates.joinToString(",") { "?" }
                db.rawQuery(
                    "SELECT AVG(aqi) FROM readings WHERE substr(timestamp, 1, 10) IN ($placeholders)",
                    prevDates.toTypedArray()
                ).use { cur ->
                    if (cur.moveToFirst()) {
                        val prevAvg = cur.getDouble(0)
                        if (prevAvg > 0.0) {
                            weeklyChangePct = (((avgAqi - prevAvg) / prevAvg) * 100.0).roundToInt()
                        }
                    }
                }
            }
        } catch (_: Exception) {
            // Keep defaults
        }

        return SummaryMetrics(avgAqi, totalChecks, weeklyChangePct, totalDbRecords)
    }

    fun getDailyRecentRecords(limit: Int = 20): List<AqiRecord> {
        val list = mutableListOf<AqiRecord>()
        val seenDates = HashSet<String>()
        try {
            val db = readableDatabase
            val cutoffCal = java.util.Calendar.getInstance().apply {
                add(java.util.Calendar.DAY_OF_YEAR, -20)
            }
            val cutoffDate = SimpleDateFormat("yyyy-MM-dd", Locale.US).format(cutoffCal.time)
            val sql = """
                SELECT id, timestamp, co, co2, pm25, temp, hum, aqi, aqi_category, latitude, longitude
                FROM readings
                WHERE length(timestamp) >= 10 AND substr(timestamp, 1, 10) >= ?
                ORDER BY timestamp DESC, id DESC
                LIMIT 250
            """.trimIndent()
            db.rawQuery(sql, arrayOf(cutoffDate)).use { cur ->
                while (cur.moveToNext() && list.size < limit) {
                    val ts = cur.getString(1) ?: ""
                    val dt = if (ts.length >= 10) ts.substring(0, 10) else ts
                    if (seenDates.contains(dt)) continue
                    seenDates.add(dt)
                    list.add(
                        AqiRecord(
                            id = cur.getLong(0),
                            timestamp = ts,
                            co = cur.getDouble(2),
                            co2 = cur.getDouble(3),
                            pm25 = cur.getDouble(4),
                            temp = cur.getDouble(5),
                            hum = cur.getDouble(6),
                            aqi = cur.getInt(7),
                            aqiCategory = cur.getString(8) ?: "",
                            latitude = cur.getDouble(9),
                            longitude = cur.getDouble(10)
                        )
                    )
                }
            }
        } catch (_: Exception) {
            // Return empty
        }
        return list
    }

    fun getRecentRecords(limit: Int = 25): List<AqiRecord> {
        val list = mutableListOf<AqiRecord>()
        try {
            val db = readableDatabase
            val sql = """
                SELECT id, timestamp, co, co2, pm25, temp, hum, aqi, aqi_category, latitude, longitude
                FROM readings
                ORDER BY timestamp DESC, id DESC
                LIMIT ?
            """.trimIndent()
            db.rawQuery(sql, arrayOf(limit.toString())).use { cur ->
                while (cur.moveToNext()) {
                    list.add(
                        AqiRecord(
                            id = cur.getLong(0),
                            timestamp = cur.getString(1) ?: "",
                            co = cur.getDouble(2),
                            co2 = cur.getDouble(3),
                            pm25 = cur.getDouble(4),
                            temp = cur.getDouble(5),
                            hum = cur.getDouble(6),
                            aqi = cur.getInt(7),
                            aqiCategory = cur.getString(8) ?: "",
                            latitude = cur.getDouble(9),
                            longitude = cur.getDouble(10)
                        )
                    )
                }
            }
        } catch (_: Exception) {
            // Return empty
        }
        return list
    }

    fun getOverallStatistics(): OverallStats {
        var total = 0
        var avgAqi = 0
        var minAqi = 0
        var maxAqi = 0
        var avgPm25 = 0.0
        var avgCo2 = 0.0
        var avgTemp = 0.0
        var avgHum = 0.0
        var good = 0
        var satisfactory = 0
        var moderate = 0
        var poor = 0
        var severe = 0

        try {
            val db = readableDatabase
            db.rawQuery(
                """
                SELECT COUNT(*), AVG(aqi), MIN(aqi), MAX(aqi),
                       AVG(CASE WHEN pm25 > 0 THEN pm25 END),
                       AVG(co2), AVG(temp), AVG(hum),
                       SUM(CASE WHEN aqi <= 50 THEN 1 ELSE 0 END),
                       SUM(CASE WHEN aqi BETWEEN 51 AND 100 THEN 1 ELSE 0 END),
                       SUM(CASE WHEN aqi BETWEEN 101 AND 200 THEN 1 ELSE 0 END),
                       SUM(CASE WHEN aqi BETWEEN 201 AND 300 THEN 1 ELSE 0 END),
                       SUM(CASE WHEN aqi > 300 THEN 1 ELSE 0 END)
                FROM readings
                """.trimIndent(),
                null
            ).use { cur ->
                if (cur.moveToFirst()) {
                    total = cur.getInt(0)
                    avgAqi = cur.getDouble(1).roundToInt()
                    minAqi = cur.getInt(2)
                    maxAqi = cur.getInt(3)
                    avgPm25 = cur.getDouble(4)
                    avgCo2 = cur.getDouble(5)
                    avgTemp = cur.getDouble(6)
                    avgHum = cur.getDouble(7)
                    good = cur.getInt(8)
                    satisfactory = cur.getInt(9)
                    moderate = cur.getInt(10)
                    poor = cur.getInt(11)
                    severe = cur.getInt(12)
                }
            }
        } catch (_: Exception) {
            // Keep defaults
        }

        return OverallStats(
            totalRecords = total,
            avgAqi = avgAqi,
            minAqi = minAqi,
            maxAqi = maxAqi,
            avgPm25 = avgPm25,
            avgCo2 = avgCo2,
            avgTemp = avgTemp,
            avgHum = avgHum,
            goodCount = good,
            satisfactoryCount = satisfactory,
            moderateCount = moderate,
            poorCount = poor,
            severeCount = severe
        )
    }

    fun parseTimestamp(ts: String): Date? {
        val cleaned = ts.substringBefore(".").replace("Z", "")
        val patterns = listOf(
            "yyyy-MM-dd'T'HH:mm:ss",
            "yyyy-MM-dd HH:mm:ss",
            "yyyy-MM-dd"
        )
        for (p in patterns) {
            try {
                return SimpleDateFormat(p, Locale.US).parse(cleaned)
            } catch (_: Exception) {
            }
        }
        return null
    }
}
