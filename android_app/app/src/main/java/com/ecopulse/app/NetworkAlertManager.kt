package com.ecopulse.app

import android.app.Activity
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Color
import android.net.ConnectivityManager
import android.net.Network
import android.net.NetworkCapabilities
import android.net.NetworkRequest
import android.os.Build
import android.provider.Settings
import android.widget.Toast
import androidx.core.app.NotificationCompat
import androidx.core.content.ContextCompat
import com.google.android.material.dialog.MaterialAlertDialogBuilder

object NetworkAlertManager {

    private const val CHANNEL_ID = "ecopulse_network_channel_v1"
    private const val CHANNEL_NAME = "Mobile Data & Network Alerts"
    private const val NOTIFICATION_ID = 2004

    private var activeDialog: androidx.appcompat.app.AlertDialog? = null
    private var networkCallback: ConnectivityManager.NetworkCallback? = null
    private var isRegistered = false

    /**
     * Checks whether mobile data or Wi-Fi is currently connected and active.
     */
    fun isNetworkConnected(context: Context): Boolean {
        val cm = context.getSystemService(Context.CONNECTIVITY_SERVICE) as? ConnectivityManager ?: return false
        return if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
            val net = cm.activeNetwork ?: return false
            val caps = cm.getNetworkCapabilities(net) ?: return false
            caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET)
        } else {
            @Suppress("DEPRECATION")
            val info = cm.activeNetworkInfo
            @Suppress("DEPRECATION")
            info != null && info.isConnected
        }
    }

    /**
     * Creates notification channel for high-priority network alerts.
     */
    fun initChannel(context: Context) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val notificationManager = context.getSystemService(Context.NOTIFICATION_SERVICE) as? NotificationManager ?: return
            val channel = NotificationChannel(
                CHANNEL_ID,
                CHANNEL_NAME,
                NotificationManager.IMPORTANCE_HIGH
            ).apply {
                description = "Notifies when mobile data is off so live air quality can continue updating"
                enableLights(true)
                lightColor = Color.parseColor("#0284C7")
                enableVibration(true)
                vibrationPattern = longArrayOf(0, 250, 150, 250)
                setShowBadge(true)
            }
            notificationManager.createNotificationChannel(channel)
        }
    }

    /**
     * Posts a system notification reminding the user to turn on mobile data.
     */
    fun showTurnOnDataNotification(context: Context) {
        initChannel(context)

        // Android 13+ permission check
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            if (ContextCompat.checkSelfPermission(context, android.Manifest.permission.POST_NOTIFICATIONS)
                != PackageManager.PERMISSION_GRANTED) {
                return
            }
        }

        val notificationManager = context.getSystemService(Context.NOTIFICATION_SERVICE) as? NotificationManager ?: return

        // Intent to open network/wireless settings
        val settingsIntent = Intent(Settings.ACTION_WIRELESS_SETTINGS).apply {
            flags = Intent.FLAG_ACTIVITY_NEW_TASK
        }
        val settingsPendingIntent = PendingIntent.getActivity(
            context,
            1,
            settingsIntent,
            PendingIntent.FLAG_UPDATE_CURRENT or (if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) PendingIntent.FLAG_IMMUTABLE else 0)
        )

        // Intent to open the app
        val appIntent = Intent(context, MainActivity::class.java).apply {
            flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP
        }
        val appPendingIntent = PendingIntent.getActivity(
            context,
            2,
            appIntent,
            PendingIntent.FLAG_UPDATE_CURRENT or (if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) PendingIntent.FLAG_IMMUTABLE else 0)
        )

        val notification = NotificationCompat.Builder(context, CHANNEL_ID)
            .setSmallIcon(android.R.drawable.stat_sys_warning)
            .setContentTitle("Please Turn On Mobile Data")
            .setContentText("Mobile data is turned off. Please turn on data or Wi-Fi to monitor live air quality.")
            .setStyle(
                NotificationCompat.BigTextStyle().bigText(
                    "Mobile data is turned off. Please turn on mobile data or Wi-Fi to monitor live air quality and receive real-time pollution alerts."
                )
            )
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setCategory(NotificationCompat.CATEGORY_STATUS)
            .setColor(Color.parseColor("#0284C7"))
            .setAutoCancel(true)
            .setContentIntent(settingsPendingIntent)
            .addAction(
                android.R.drawable.ic_menu_preferences,
                "Turn On Data",
                settingsPendingIntent
            )
            .addAction(
                android.R.drawable.ic_menu_view,
                "Open App",
                appPendingIntent
            )
            .build()

        notificationManager.notify(NOTIFICATION_ID, notification)
    }

    /**
     * Dismisses the system notification once mobile data / Wi-Fi is back on.
     */
    fun dismissTurnOnDataNotification(context: Context) {
        val notificationManager = context.getSystemService(Context.NOTIFICATION_SERVICE) as? NotificationManager ?: return
        notificationManager.cancel(NOTIFICATION_ID)
    }

    /**
     * Displays a clean in-app prompt dialog asking the user to turn on mobile data.
     */
    fun showInAppTurnOnDataDialog(activity: Activity) {
        if (activity.isFinishing || activity.isDestroyed) return
        if (isNetworkConnected(activity)) return

        if (activeDialog?.isShowing == true) return

        activeDialog = MaterialAlertDialogBuilder(activity)
            .setTitle("Please Turn On Mobile Data")
            .setMessage("Mobile data is turned off. Please turn on mobile data or Wi-Fi to monitor live air quality and receive real-time pollution alerts.")
            .setIcon(android.R.drawable.stat_sys_warning)
            .setCancelable(true)
            .setPositiveButton("Turn On Data") { _, _ ->
                try {
                    val intent = Intent(Settings.ACTION_WIRELESS_SETTINGS).apply {
                        flags = Intent.FLAG_ACTIVITY_NEW_TASK
                    }
                    activity.startActivity(intent)
                } catch (_: Exception) {
                    try {
                        val dataIntent = Intent(Settings.ACTION_DATA_ROAMING_SETTINGS).apply {
                            flags = Intent.FLAG_ACTIVITY_NEW_TASK
                        }
                        activity.startActivity(dataIntent)
                    } catch (_: Exception) {}
                }
            }
            .setNegativeButton("Continue Offline", null)
            .create()

        activeDialog?.show()
    }

    /**
     * Runs immediate check when user opens the app:
     * If mobile data is OFF, triggers notification + in-app dialog.
     */
    fun checkAndAlertOnAppOpen(activity: Activity) {
        if (!isNetworkConnected(activity)) {
            showTurnOnDataNotification(activity)
            showInAppTurnOnDataDialog(activity)
        } else {
            dismissTurnOnDataNotification(activity)
            activeDialog?.dismiss()
        }
    }

    /**
     * Registers continuous monitoring so if user turns off mobile data while in the app,
     * it immediately detects it and triggers the notification.
     */
    fun startMonitoring(activity: Activity) {
        val cm = activity.getSystemService(Context.CONNECTIVITY_SERVICE) as? ConnectivityManager ?: return
        if (isRegistered) return

        val request = NetworkRequest.Builder()
            .addCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET)
            .build()

        networkCallback = object : ConnectivityManager.NetworkCallback() {
            override fun onLost(network: Network) {
                activity.runOnUiThread {
                    if (!isNetworkConnected(activity)) {
                        showTurnOnDataNotification(activity)
                        showInAppTurnOnDataDialog(activity)
                        Toast.makeText(
                            activity,
                            "Mobile data turned off. Please turn on data for live AQI.",
                            Toast.LENGTH_LONG
                        ).show()
                    }
                }
            }

            override fun onAvailable(network: Network) {
                activity.runOnUiThread {
                    dismissTurnOnDataNotification(activity)
                    activeDialog?.dismiss()
                    Toast.makeText(
                        activity,
                        "Mobile data connected! Live air quality active.",
                        Toast.LENGTH_SHORT
                    ).show()
                }
            }
        }

        try {
            cm.registerNetworkCallback(request, networkCallback!!)
            isRegistered = true
        } catch (_: Exception) {}
    }

    fun stopMonitoring(context: Context) {
        val cm = context.getSystemService(Context.CONNECTIVITY_SERVICE) as? ConnectivityManager ?: return
        if (isRegistered && networkCallback != null) {
            try {
                cm.unregisterNetworkCallback(networkCallback!!)
            } catch (_: Exception) {}
            networkCallback = null
            isRegistered = false
        }
    }
}
