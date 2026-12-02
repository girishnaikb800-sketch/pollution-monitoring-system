package com.ecopulse.app

import android.graphics.BitmapFactory
import android.graphics.Color
import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.ImageView
import android.widget.TextView
import android.widget.Toast
import androidx.core.view.WindowCompat
import androidx.fragment.app.Fragment
import androidx.navigation.fragment.findNavController
import com.google.android.material.dialog.MaterialAlertDialogBuilder
import java.io.File

class ProfileFragment : Fragment() {

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        val root = inflater.inflate(R.layout.fragment_profile, container, false)
        applySkyStatusBar()
        loadAndBindUserProfile(root)

        // Top Header: Hamburger Menu
        root.findViewById<View>(R.id.btn_back_profile)?.setOnClickListener {
            showHamburgerQuickMenu()
        }

        // Top Header: Notification Bell with Badge
        root.findViewById<View>(R.id.btn_profile_notifications)?.setOnClickListener {
            findNavController().navigate(R.id.alertsFragment)
        }

        // Profile Card: Pencil Edit Icon
        root.findViewById<View>(R.id.btn_edit_profile)?.setOnClickListener {
            findNavController().navigate(R.id.action_profile_to_edit_profile)
        }

        // Profile Card: Avatar Circle & Camera Badge
        val openAvatarChooser = View.OnClickListener {
            showAvatarChooserDialog(root)
        }
        root.findViewById<View>(R.id.layout_profile_avatar_wrap)?.setOnClickListener(openAvatarChooser)
        root.findViewById<View>(R.id.btn_profile_camera)?.setOnClickListener(openAvatarChooser)

        // Option 1: My AQI Statistics
        root.findViewById<View>(R.id.item_my_profile)?.setOnClickListener {
            findNavController().navigate(R.id.historyFragment)
        }

        // Option 2: Notifications
        root.findViewById<View>(R.id.item_notification_settings)?.setOnClickListener {
            showNotificationSettingsDialog()
        }

        // Option 3: Location Settings (App Settings)
        root.findViewById<View>(R.id.item_prediction_settings)?.setOnClickListener {
            showLocationSettingsDialog()
        }

        // Option 4: Privacy & Security
        root.findViewById<View>(R.id.item_data_management)?.setOnClickListener {
            showPrivacySecurityDialog()
        }

        // Option 5: About AQI Monitor
        root.findViewById<View>(R.id.item_about_project)?.setOnClickListener {
            showAboutDialog()
        }

        // Option 6: Help & Support
        root.findViewById<View>(R.id.item_help_support)?.setOnClickListener {
            showHelpSupportDialog()
        }

        // Option 7: Logout
        root.findViewById<View>(R.id.item_logout)?.setOnClickListener {
            showLogoutConfirmationDialog()
        }

        return root
    }

    override fun onResume() {
        super.onResume()
        applySkyStatusBar()
        view?.let { loadAndBindUserProfile(it) }
    }

    private fun applySkyStatusBar() {
        activity?.window?.let { win ->
            win.statusBarColor = Color.parseColor("#DDF1FF")
            WindowCompat.getInsetsController(win, win.decorView).isAppearanceLightStatusBars = true
        }
    }

    private fun loadAndBindUserProfile(root: View) {
        val ctx = context ?: return
        val profile = UserProfileDbHelper.getInstance(ctx).getCurrentProfile()

        // 1. Full Name
        root.findViewById<TextView>(R.id.tv_profile_name)?.text = profile.fullName

        // 2. Subtitle / About Me (Default: "Environment Lover")
        root.findViewById<TextView>(R.id.tv_profile_usn)?.text =
            profile.aboutMe.ifBlank { "Environment Lover" }

        // 3. Email Address
        val displayEmail = if (profile.email.isNotBlank()) {
            profile.email
        } else if (profile.accountKey.contains("@")) {
            profile.accountKey
        } else {
            "public.user@ecopulse.app"
        }
        root.findViewById<TextView>(R.id.tv_profile_email)?.text = displayEmail

        // 4. Location
        root.findViewById<TextView>(R.id.tv_profile_location)?.text =
            profile.location.ifBlank { "Bengaluru, Karnataka" }

        // 5. Avatar Photo
        val ivAvatar = root.findViewById<ImageView>(R.id.iv_profile_avatar)
        if (ivAvatar != null) {
            val photoPath = profile.photoPath
            if (!photoPath.isNullOrBlank()) {
                val file = File(photoPath)
                if (file.exists()) {
                    val bmp = BitmapFactory.decodeFile(file.absolutePath)
                    if (bmp != null) {
                        ivAvatar.setImageBitmap(bmp)
                        return
                    }
                }
            }
            ivAvatar.setImageResource(R.drawable.img_profile_avatar)
        }
    }

    private fun showAvatarChooserDialog(root: View) {
        val ctx = context ?: return
        val dialogView = LayoutInflater.from(ctx).inflate(R.layout.dialog_choose_avatar, null)
        val dialog = MaterialAlertDialogBuilder(ctx)
            .setView(dialogView)
            .create()

        dialogView.findViewById<View>(R.id.card_avatar_male).setOnClickListener {
            val res = UserProfileDbHelper.getInstance(ctx).saveAvatarPreset("avatar_male.png", R.drawable.avatar_male)
            res.onSuccess {
                loadAndBindUserProfile(root)
                Toast.makeText(ctx, "Male avatar selected!", Toast.LENGTH_SHORT).show()
            }
            dialog.dismiss()
        }

        dialogView.findViewById<View>(R.id.card_avatar_female).setOnClickListener {
            val res = UserProfileDbHelper.getInstance(ctx).saveAvatarPreset("avatar_female.png", R.drawable.avatar_female)
            res.onSuccess {
                loadAndBindUserProfile(root)
                Toast.makeText(ctx, "Female avatar selected!", Toast.LENGTH_SHORT).show()
            }
            dialog.dismiss()
        }

        dialogView.findViewById<View>(R.id.btn_choose_from_gallery).setOnClickListener {
            dialog.dismiss()
            findNavController().navigate(R.id.action_profile_to_edit_profile)
        }

        dialogView.findViewById<View>(R.id.btn_cancel_avatar_dialog).setOnClickListener {
            dialog.dismiss()
        }

        dialog.show()
    }

    private fun showHamburgerQuickMenu() {
        val ctx = context ?: return
        val options = arrayOf(
            "🏠 Dashboard (Home)",
            "🗺️ Live Air Quality Map",
            "📈 AI Pollution Forecast",
            "📊 AQI History & Records",
            "✏️ Edit Profile",
            "🔔 AQI Alert History"
        )
        MaterialAlertDialogBuilder(ctx)
            .setTitle("AQI Monitor Navigation")
            .setItems(options) { _, which ->
                when (which) {
                    0 -> findNavController().navigate(R.id.dashboardFragment)
                    1 -> findNavController().navigate(R.id.mapFragment)
                    2 -> findNavController().navigate(R.id.predictionFragment)
                    3 -> findNavController().navigate(R.id.historyFragment)
                    4 -> findNavController().navigate(R.id.action_profile_to_edit_profile)
                    5 -> findNavController().navigate(R.id.alertsFragment)
                }
            }
            .setNegativeButton("Close", null)
            .show()
    }

    private fun showNotificationSettingsDialog() {
        val ctx = context ?: return
        val db = UserProfileDbHelper.getInstance(ctx)
        val profile = db.getCurrentProfile()
        val currentEnabled = profile.notificationsEnabled
        val statusText = if (currentEnabled) "Enabled (Active)" else "Disabled (Muted)"

        val options = arrayOf(
            "Toggle AQI Alerts (${if (currentEnabled) "Turn OFF" else "Turn ON"})",
            "Unhealthy AQI Alert Threshold (AQI > 100)",
            "Severe AQI Hazard Warning (AQI > 200)",
            "View Received Alerts & History"
        )

        MaterialAlertDialogBuilder(ctx)
            .setTitle("Notification Settings")
            .setMessage("Current Alert Status: $statusText\nReceive instant warnings when local air pollution exceeds safe health limits.")
            .setItems(options) { _, which ->
                when (which) {
                    0 -> {
                        val newStatus = !currentEnabled
                        db.saveProfile(
                            fullName = profile.fullName,
                            email = profile.email,
                            location = profile.location,
                            aboutMe = profile.aboutMe,
                            selectedPhotoUri = null,
                            notificationsEnabled = newStatus
                        )
                        Toast.makeText(
                            ctx,
                            if (newStatus) "AQI Alerts Enabled" else "AQI Alerts Disabled",
                            Toast.LENGTH_SHORT
                        ).show()
                    }
                    1 -> {
                        Toast.makeText(ctx, "Alert threshold set: AQI > 100", Toast.LENGTH_SHORT).show()
                    }
                    2 -> {
                        Toast.makeText(ctx, "Hazard warning active for AQI > 200", Toast.LENGTH_SHORT).show()
                    }
                    3 -> {
                        findNavController().navigate(R.id.alertsFragment)
                    }
                }
            }
            .setPositiveButton("Done", null)
            .show()
    }

    private fun showLocationSettingsDialog() {
        val ctx = context ?: return
        val db = UserProfileDbHelper.getInstance(ctx)
        val profile = db.getCurrentProfile()

        val presetCities = arrayOf(
            "Use Current GPS Location (Auto-detect)",
            "Bengaluru, Karnataka",
            "Mysuru, Karnataka",
            "Mangaluru, Karnataka",
            "Hubballi, Karnataka",
            "Davangere, Karnataka",
            "Shivamogga, Karnataka",
            "Custom Location..."
        )

        MaterialAlertDialogBuilder(ctx)
            .setTitle("Location Settings")
            .setMessage("Current Monitoring City: ${profile.location}\nChoose your default city or enable GPS auto-detection:")
            .setItems(presetCities) { _, which ->
                if (which == 0) {
                    db.saveProfile(
                        fullName = profile.fullName,
                        email = profile.email,
                        location = "Bengaluru, Karnataka (GPS)",
                        aboutMe = profile.aboutMe,
                        selectedPhotoUri = null,
                        notificationsEnabled = profile.notificationsEnabled
                    )
                    Toast.makeText(ctx, "GPS Location set as default", Toast.LENGTH_SHORT).show()
                    view?.let { loadAndBindUserProfile(it) }
                } else if (which == presetCities.lastIndex) {
                    findNavController().navigate(R.id.action_profile_to_edit_profile)
                } else {
                    val chosenCity = presetCities[which]
                    db.saveProfile(
                        fullName = profile.fullName,
                        email = profile.email,
                        location = chosenCity,
                        aboutMe = profile.aboutMe,
                        selectedPhotoUri = null,
                        notificationsEnabled = profile.notificationsEnabled
                    )
                    Toast.makeText(ctx, "Location updated to $chosenCity", Toast.LENGTH_SHORT).show()
                    view?.let { loadAndBindUserProfile(it) }
                }
            }
            .setNegativeButton("Cancel", null)
            .show()
    }

    private fun showPrivacySecurityDialog() {
        val ctx = context ?: return
        val db = UserProfileDbHelper.getInstance(ctx)
        val profile = db.getCurrentProfile()

        val options = arrayOf(
            "🔑 Change / Reset Password",
            "☁️ Cloud Sync Status (Neon PostgreSQL)",
            "🛡️ App Permissions (Location & Notifications)",
            "📜 Privacy Information & Policy"
        )

        MaterialAlertDialogBuilder(ctx)
            .setTitle("Privacy & Security")
            .setMessage("Account: ${profile.fullName}\nIdentifier: ${profile.email.ifBlank { profile.accountKey }}\nSecurity: SHA-256 Cloud Authentication")
            .setItems(options) { _, which ->
                when (which) {
                    0 -> {
                        findNavController().navigate(R.id.action_profile_to_edit_profile)
                    }
                    1 -> {
                        MaterialAlertDialogBuilder(ctx)
                            .setTitle("Neon PostgreSQL Cloud Sync")
                            .setMessage("Provider: Neon Serverless Cloud (AWS Singapore)\nProtocol: Direct HTTPS 443\nStatus: Encrypted & Active across all networks (4G/5G/Wi-Fi).")
                            .setPositiveButton("OK", null)
                            .show()
                    }
                    2 -> {
                        MaterialAlertDialogBuilder(ctx)
                            .setTitle("Permissions")
                            .setMessage("Location: Used only for local AQI readings.\nNotifications: Used for air quality alerts.\nNo personal data is shared with third parties.")
                            .setPositiveButton("OK", null)
                            .show()
                    }
                    3 -> {
                        MaterialAlertDialogBuilder(ctx)
                            .setTitle("Privacy Policy")
                            .setMessage("AQI Monitor respects public privacy. Atmospheric data is collected anonymously for environmental awareness and research.")
                            .setPositiveButton("Close", null)
                            .show()
                    }
                }
            }
            .setNegativeButton("Close", null)
            .show()
    }

    private fun showAboutDialog() {
        val ctx = context ?: return
        MaterialAlertDialogBuilder(ctx)
            .setTitle("About AQI Monitor")
            .setMessage(
                "AQI Monitor v11.0\n" +
                "Smart Mobile Environmental Pollution Monitoring System\n\n" +
                "• Real-Time Open-Meteo & IoT Sensor Readings\n" +
                "• US-EPA & NAAQS Standard AQI Calculations\n" +
                "• AI / ML Pollution Forecasting\n" +
                "• Neon PostgreSQL Serverless Cloud Integration\n" +
                "• Designed for Public Health & Environmental Awareness\n\n" +
                "Clean Air, Healthy Life — Together for a Greener Tomorrow."
            )
            .setPositiveButton("OK", null)
            .show()
    }

    private fun showHelpSupportDialog() {
        val ctx = context ?: return
        val faqs = arrayOf(
            "❓ How is the AQI calculated?",
            "❓ What pollutants are tracked?",
            "❓ How does AI Prediction work?",
            "✉️ Contact Support: support@ecopulse.app"
        )
        MaterialAlertDialogBuilder(ctx)
            .setTitle("Help & Support")
            .setItems(faqs) { _, which ->
                when (which) {
                    0 -> {
                        MaterialAlertDialogBuilder(ctx)
                            .setTitle("AQI Calculation")
                            .setMessage("The Air Quality Index (AQI) converts concentrations of PM2.5, PM10, CO, CO2, and NO2 into a single unified health score from 0 to 500.")
                            .setPositiveButton("Got It", null)
                            .show()
                    }
                    1 -> {
                        MaterialAlertDialogBuilder(ctx)
                            .setTitle("Tracked Pollutants")
                            .setMessage("• PM2.5 & PM10: Fine particulate matter\n• CO: Carbon Monoxide\n• CO2: Carbon Dioxide\n• Temperature & Humidity.")
                            .setPositiveButton("Got It", null)
                            .show()
                    }
                    2 -> {
                        MaterialAlertDialogBuilder(ctx)
                            .setTitle("AI Prediction")
                            .setMessage("Machine learning regression models analyze 5+ years of historical Bangalore and urban weather patterns to forecast future 7-day AQI trends.")
                            .setPositiveButton("Got It", null)
                            .show()
                    }
                    3 -> {
                        Toast.makeText(ctx, "Support email: support@ecopulse.app", Toast.LENGTH_LONG).show()
                    }
                }
            }
            .setNegativeButton("Close", null)
            .show()
    }

    private fun showLogoutConfirmationDialog() {
        val ctx = context ?: return
        MaterialAlertDialogBuilder(ctx)
            .setTitle("Logout")
            .setMessage("Are you sure you want to sign out from your AQI Monitor account?")
            .setPositiveButton("Logout") { _, _ ->
                UserProfileDbHelper.getInstance(ctx).clearActiveSession()
                Toast.makeText(ctx, "Signed out successfully", Toast.LENGTH_SHORT).show()
                findNavController().navigate(R.id.action_profile_to_login)
            }
            .setNegativeButton("Cancel", null)
            .show()
    }
}
