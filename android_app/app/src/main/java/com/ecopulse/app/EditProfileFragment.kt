package com.ecopulse.app

import android.graphics.BitmapFactory
import android.graphics.Color
import android.net.Uri
import android.os.Bundle
import android.text.Editable
import android.text.TextWatcher
import android.util.Patterns
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.EditText
import android.widget.ImageView
import android.widget.TextView
import android.widget.Toast
import androidx.activity.OnBackPressedCallback
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.widget.SwitchCompat
import androidx.core.view.WindowCompat
import androidx.fragment.app.Fragment
import androidx.navigation.fragment.findNavController
import com.google.android.material.dialog.MaterialAlertDialogBuilder
import java.io.File

class EditProfileFragment : Fragment() {

    private lateinit var ivPhoto: ImageView
    private lateinit var etFullName: EditText
    private lateinit var etEmail: EditText
    private lateinit var etLocation: EditText
    private lateinit var etAboutMe: EditText
    private lateinit var tvAboutCharCount: TextView
    private lateinit var switchNotifications: SwitchCompat
    private lateinit var tvBellBadge: TextView

    private lateinit var loadedProfile: UserProfileDbHelper.UserProfile
    private var pendingPhotoUri: Uri? = null
    private var pendingPresetAvatarFile: File? = null

    private val pickImageLauncher =
        registerForActivityResult(ActivityResultContracts.GetContent()) { uri: Uri? ->
            if (uri != null) {
                pendingPhotoUri = uri
                pendingPresetAvatarFile = null
                displaySelectedUri(uri)
            }
        }

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        return inflater.inflate(R.layout.fragment_edit_profile, container, false)
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        applyLightBlueStatusBar()

        ivPhoto = view.findViewById(R.id.iv_edit_profile_photo)
        etFullName = view.findViewById(R.id.et_edit_full_name)
        etEmail = view.findViewById(R.id.et_edit_email)
        etLocation = view.findViewById(R.id.et_edit_location)
        etAboutMe = view.findViewById(R.id.et_edit_about_me)
        tvAboutCharCount = view.findViewById(R.id.tv_about_char_count)
        switchNotifications = view.findViewById(R.id.switch_notification_alerts)
        tvBellBadge = view.findViewById(R.id.tv_notification_badge_edit)

        loadInitialProfile()
        setupListeners(view)
        updateBellBadge()

        requireActivity().onBackPressedDispatcher.addCallback(
            viewLifecycleOwner,
            object : OnBackPressedCallback(true) {
                override fun handleOnBackPressed() {
                    handleBackNavigation()
                }
            }
        )
    }

    override fun onResume() {
        super.onResume()
        applyLightBlueStatusBar()
        updateBellBadge()
    }

    private fun applyLightBlueStatusBar() {
        activity?.window?.let { win ->
            win.statusBarColor = Color.parseColor("#DDF1FF")
            WindowCompat.getInsetsController(win, win.decorView).isAppearanceLightStatusBars = true
        }
    }

    private fun loadInitialProfile() {
        val ctx = context ?: return
        loadedProfile = UserProfileDbHelper.getInstance(ctx).getCurrentProfile()
        pendingPhotoUri = null
        applyProfileToViews(loadedProfile)
    }

    private fun applyProfileToViews(profile: UserProfileDbHelper.UserProfile) {
        etFullName.setText(profile.fullName)
        etFullName.error = null

        etEmail.setText(profile.email)
        etEmail.error = null

        etLocation.setText(profile.location)
        etLocation.error = null

        etAboutMe.setText(profile.aboutMe)
        etAboutMe.error = null
        tvAboutCharCount.text = "${profile.aboutMe.length}/100"

        switchNotifications.isChecked = profile.notificationsEnabled

        val photoPath = profile.photoPath
        if (!photoPath.isNullOrBlank()) {
            val file = File(photoPath)
            if (file.exists()) {
                val bmp = BitmapFactory.decodeFile(file.absolutePath)
                if (bmp != null) {
                    ivPhoto.setImageBitmap(bmp)
                    return
                }
            }
        }
        ivPhoto.setImageResource(R.drawable.img_profile_avatar)
    }

    private fun displaySelectedUri(uri: Uri) {
        val ctx = context ?: return
        val bmp = UserProfileDbHelper.decodeSampledBitmapFromUri(ctx, uri, 640)
        if (bmp != null) {
            ivPhoto.setImageBitmap(bmp)
        } else {
            ivPhoto.setImageURI(uri)
        }
    }

    private fun setupListeners(root: View) {
        root.findViewById<View>(R.id.btn_back_edit_profile).setOnClickListener {
            handleBackNavigation()
        }

        root.findViewById<View>(R.id.iv_bell_edit_profile).setOnClickListener {
            findNavController().navigate(R.id.alertsFragment)
        }

        val launchPhotoChooser = View.OnClickListener {
            showAvatarChooserDialog()
        }
        root.findViewById<View>(R.id.layout_profile_photo_picker).setOnClickListener(launchPhotoChooser)
        root.findViewById<View>(R.id.btn_camera_badge).setOnClickListener(launchPhotoChooser)
        root.findViewById<View>(R.id.btn_change_photo).setOnClickListener(launchPhotoChooser)

        root.findViewById<View>(R.id.btn_location_dropdown).setOnClickListener {
            showLocationPickerDialog()
        }

        etAboutMe.addTextChangedListener(object : TextWatcher {
            override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) = Unit
            override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) {
                val len = s?.length ?: 0
                tvAboutCharCount.text = "$len/100"
            }
            override fun afterTextChanged(s: Editable?) = Unit
        })

        root.findViewById<View>(R.id.card_preferences_edit).setOnClickListener {
            switchNotifications.isChecked = !switchNotifications.isChecked
        }

        switchNotifications.setOnCheckedChangeListener { _, _ ->
            updateBellBadge(switchNotifications.isChecked)
        }

        root.findViewById<View>(R.id.btn_reset_profile).setOnClickListener {
            onResetClicked()
        }

        root.findViewById<View>(R.id.btn_save_profile).setOnClickListener {
            onSaveClicked()
        }
    }

    private fun showLocationPickerDialog() {
        val ctx = context ?: return
        val presetLocations = arrayOf(
            "Bengaluru, Karnataka",
            "Mysuru, Karnataka",
            "Mangaluru, Karnataka",
            "Hubballi, Karnataka",
            "Davangere, Karnataka",
            "Shivamogga, Karnataka",
            "Enter Custom Location"
        )
        MaterialAlertDialogBuilder(ctx)
            .setTitle("Select Location")
            .setItems(presetLocations) { _, index ->
                if (index == presetLocations.lastIndex) {
                    etLocation.requestFocus()
                    etLocation.setSelection(etLocation.text?.length ?: 0)
                } else {
                    etLocation.setText(presetLocations[index])
                    etLocation.error = null
                }
            }
            .setNegativeButton("Cancel", null)
            .show()
    }

    private fun showAvatarChooserDialog() {
        val ctx = context ?: return
        val dialogView = LayoutInflater.from(ctx).inflate(R.layout.dialog_choose_avatar, null)
        val dialog = MaterialAlertDialogBuilder(ctx)
            .setView(dialogView)
            .create()

        dialogView.findViewById<View>(R.id.card_avatar_male).setOnClickListener {
            selectPresetAvatar("avatar_male.png", R.drawable.avatar_male)
            dialog.dismiss()
        }

        dialogView.findViewById<View>(R.id.card_avatar_female).setOnClickListener {
            selectPresetAvatar("avatar_female.png", R.drawable.avatar_female)
            dialog.dismiss()
        }

        dialogView.findViewById<View>(R.id.btn_choose_from_gallery).setOnClickListener {
            dialog.dismiss()
            try {
                pickImageLauncher.launch("image/*")
            } catch (_: Exception) {
                Toast.makeText(context, "Unable to open gallery on this device", Toast.LENGTH_SHORT).show()
            }
        }

        dialogView.findViewById<View>(R.id.btn_cancel_avatar_dialog).setOnClickListener {
            dialog.dismiss()
        }

        dialog.show()
    }

    private fun selectPresetAvatar(fileName: String, drawableResId: Int) {
        val ctx = context ?: return
        try {
            val destFile = File(ctx.filesDir, fileName)
            val bmp = BitmapFactory.decodeResource(ctx.resources, drawableResId)
            if (bmp != null) {
                java.io.FileOutputStream(destFile).use { out ->
                    bmp.compress(android.graphics.Bitmap.CompressFormat.PNG, 100, out)
                }
                pendingPresetAvatarFile = destFile
                pendingPhotoUri = null
                ivPhoto.setImageBitmap(bmp)
                Toast.makeText(ctx, "Avatar chosen! Tap Save to apply.", Toast.LENGTH_SHORT).show()
            }
        } catch (_: Exception) {
            ivPhoto.setImageResource(drawableResId)
        }
    }

    private fun hasUnsavedChanges(): Boolean {
        val currentName = etFullName.text?.toString()?.trim().orEmpty()
        val currentEmail = etEmail.text?.toString()?.trim().orEmpty()
        val currentLocation = etLocation.text?.toString()?.trim().orEmpty()
        val currentAbout = etAboutMe.text?.toString()?.trim().orEmpty()
        val currentNotify = switchNotifications.isChecked

        return pendingPhotoUri != null ||
            pendingPresetAvatarFile != null ||
            currentName != loadedProfile.fullName ||
            currentEmail != loadedProfile.email ||
            currentLocation != loadedProfile.location ||
            currentAbout != loadedProfile.aboutMe ||
            currentNotify != loadedProfile.notificationsEnabled
    }

    private fun onResetClicked() {
        val ctx = context ?: return
        if (!hasUnsavedChanges()) {
            Toast.makeText(ctx, "No unsaved changes to reset", Toast.LENGTH_SHORT).show()
            return
        }

        MaterialAlertDialogBuilder(ctx)
            .setTitle("Reset Changes?")
            .setMessage("Discard your unsaved edits and restore your previously saved profile information?")
            .setPositiveButton("Reset") { _, _ ->
                pendingPhotoUri = null
                pendingPresetAvatarFile = null
                applyProfileToViews(loadedProfile)
                updateBellBadge(loadedProfile.notificationsEnabled)
                Toast.makeText(ctx, "Profile fields restored", Toast.LENGTH_SHORT).show()
            }
            .setNegativeButton("Keep Editing", null)
            .show()
    }

    private fun onSaveClicked() {
        val ctx = context ?: return
        val fullName = etFullName.text?.toString()?.trim().orEmpty()
        val email = etEmail.text?.toString()?.trim().orEmpty()
        val location = etLocation.text?.toString()?.trim().orEmpty()
        val aboutMe = etAboutMe.text?.toString()?.trim().orEmpty()
        val notificationsEnabled = switchNotifications.isChecked

        if (fullName.length < 2) {
            etFullName.error = "Please enter your full name (at least 2 characters)"
            etFullName.requestFocus()
            return
        }

        if (email.isEmpty() || !Patterns.EMAIL_ADDRESS.matcher(email).matches()) {
            etEmail.error = "Please enter a valid email address"
            etEmail.requestFocus()
            return
        }

        if (location.isEmpty()) {
            etLocation.error = "Please enter or select your location"
            etLocation.requestFocus()
            return
        }

        if (aboutMe.length > 100) {
            etAboutMe.error = "About Me cannot exceed 100 characters"
            etAboutMe.requestFocus()
            return
        }

        val result = UserProfileDbHelper.getInstance(ctx).saveProfile(
            fullName = fullName,
            email = email,
            location = location,
            aboutMe = aboutMe,
            selectedPhotoUri = pendingPhotoUri,
            notificationsEnabled = notificationsEnabled,
            explicitPhotoPath = pendingPresetAvatarFile?.absolutePath
        )

        result.onSuccess { updated ->
            loadedProfile = updated
            pendingPhotoUri = null
            pendingPresetAvatarFile = null
            Toast.makeText(ctx, "Profile changes saved!", Toast.LENGTH_SHORT).show()
            findNavController().navigateUp()
        }.onFailure { err ->
            MaterialAlertDialogBuilder(ctx)
                .setTitle("Could Not Save Profile")
                .setMessage(err.message ?: "An unexpected error occurred while saving your profile.")
                .setPositiveButton("OK", null)
                .show()
        }
    }

    private fun handleBackNavigation() {
        val ctx = context
        if (ctx != null && hasUnsavedChanges()) {
            MaterialAlertDialogBuilder(ctx)
                .setTitle("Discard Unsaved Changes?")
                .setMessage("You have unsaved edits in your profile. Leave without saving?")
                .setPositiveButton("Discard") { _, _ ->
                    findNavController().navigateUp()
                }
                .setNegativeButton("Stay", null)
                .show()
        } else {
            findNavController().navigateUp()
        }
    }

    private fun updateBellBadge(notificationsEnabledOverride: Boolean? = null) {
        val ctx = context ?: return
        val enabled = notificationsEnabledOverride ?: switchNotifications.isChecked
        if (!enabled) {
            tvBellBadge.visibility = View.GONE
            return
        }

        val latest = AqiHistoryDbHelper.getInstance(ctx).getRecentRecords(1).firstOrNull()
        var alertCount = 0
        if (latest != null) {
            if (latest.aqi > 100) alertCount++
            if (latest.pm25 > 35.0) alertCount++
            if (latest.co2 > 1000.0) alertCount++
            if (latest.co > 9.0) alertCount++
        }

        if (alertCount > 0) {
            tvBellBadge.text = alertCount.toString()
            tvBellBadge.visibility = View.VISIBLE
        } else {
            tvBellBadge.visibility = View.GONE
        }
    }
}
