package com.ecopulse.app

import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Color
import android.os.Build
import android.view.View
import android.widget.TextView
import androidx.core.app.NotificationCompat
import androidx.core.content.ContextCompat

/**
 * Shared helper for AQI notification badges, acknowledgment state, and Android system alerts.
 */
object AqiAlertManager {

    private const val PREFS_NAME = "ecopulse_prefs"
    private const val KEY_LAST_COUNT = "last_alert_count"
    private const val KEY_ACK_COUNT = "ack_alert_count"
    private const val KEY_LAST_NOTIFIED_SIGNATURE = "last_notified_sig"

    private const val CHANNEL_ID = "ecopulse_aqi_alerts_v1"
    private const val CHANNEL_NAME = "Air Quality Alerts"
    private const val NOTIFICATION_ID = 3001

    fun computeAlertCount(
        aqi: Int,
        pm25: Double,
        pm10: Double = 0.0,
        no2: Double = 0.0,
        co2: Double = 0.0,
        co: Double = 0.0
    ): Int {
        return (if (aqi > 100) 1 else 0) +
            (if (pm25 > 60.0) 1 else 0) +
            (if (pm10 > 100.0) 1 else 0) +
            (if (no2 > 80.0) 1 else 0) +
            (if (co2 > 1000.0) 1 else 0) +
            (if (co > 9.0) 1 else 0)
    }

    fun getUnreadBadgeCount(context: Context): Int {
        val enabled = try {
            UserProfileDbHelper.getInstance(context).getCurrentProfile().notificationsEnabled
        } catch (_: Exception) {
            true
        }
        if (!enabled) return 0

        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        val lastCount = prefs.getInt(KEY_LAST_COUNT, 0)
        val ackCount = prefs.getInt(KEY_ACK_COUNT, 0)
        return if (lastCount > ackCount) (lastCount - ackCount) else 0
    }

    fun updateBadgeView(context: Context?, badgeView: TextView?, enabledOverride: Boolean? = null) {
        if (context == null || badgeView == null) return
        if (enabledOverride == false) {
            badgeView.visibility = View.GONE
            return
        }
        val unread = if (enabledOverride == true) {
            val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
            val lastCount = prefs.getInt(KEY_LAST_COUNT, 0)
            val ackCount = prefs.getInt(KEY_ACK_COUNT, 0)
            if (lastCount > ackCount) (lastCount - ackCount) else 0
        } else {
            getUnreadBadgeCount(context)
        }

        if (unread > 0) {
            badgeView.text = unread.toString()
            badgeView.visibility = View.VISIBLE
        } else {
            badgeView.visibility = View.GONE
        }
    }

    fun markAllRead(context: Context?) {
        if (context == null) return
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        val lastCount = prefs.getInt(KEY_LAST_COUNT, 0)
        prefs.edit().putInt(KEY_ACK_COUNT, lastCount).apply()
    }

    fun updateLatestAlerts(
        context: Context?,
        aqi: Int,
        pm25: Double,
        pm10: Double,
        no2: Double,
        co2: Double,
        co: Double,
        location: String
    ) {
        if (context == null) return
        val alertCount = computeAlertCount(aqi, pm25, pm10, no2, co2, co)
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        prefs.edit().putInt(KEY_LAST_COUNT, alertCount).apply()

        if (alertCount == 0) {
            prefs.edit().putInt(KEY_ACK_COUNT, 0).apply()
            return
        }

        val ackCount = prefs.getInt(KEY_ACK_COUNT, 0)
        val enabled = try {
            UserProfileDbHelper.getInstance(context).getCurrentProfile().notificationsEnabled
        } catch (_: Exception) {
            true
        }

        if (enabled && alertCount > ackCount) {
            val sig = "$location:$aqi:$alertCount"
            val lastSig = prefs.getString(KEY_LAST_NOTIFIED_SIGNATURE, "")
            if (sig != lastSig) {
                prefs.edit().putString(KEY_LAST_NOTIFIED_SIGNATURE, sig).apply()
                postSystemAqiNotification(context, aqi, pm25, location)
            }
        }
    }

    private fun initChannel(context: Context) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val nm = context.getSystemService(Context.NOTIFICATION_SERVICE) as? NotificationManager ?: return
            val channel = NotificationChannel(
                CHANNEL_ID,
                CHANNEL_NAME,
                NotificationManager.IMPORTANCE_HIGH
            ).apply {
                description = "Alerts when AQI or pollutant levels exceed safe thresholds"
                enableLights(true)
                lightColor = Color.parseColor("#EF4444")
                enableVibration(true)
                setShowBadge(true)
            }
            nm.createNotificationChannel(channel)
        }
    }

    private fun postSystemAqiNotification(context: Context, aqi: Int, pm25: Double, location: String) {
        initChannel(context)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            if (ContextCompat.checkSelfPermission(context, android.Manifest.permission.POST_NOTIFICATIONS)
                != PackageManager.PERMISSION_GRANTED
            ) {
                return
            }
        }

        val nm = context.getSystemService(Context.NOTIFICATION_SERVICE) as? NotificationManager ?: return
        val openIntent = Intent(context, MainActivity::class.java).apply {
            flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP
        }
        val pi = PendingIntent.getActivity(
            context,
            0,
            openIntent,
            PendingIntent.FLAG_UPDATE_CURRENT or (if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) PendingIntent.FLAG_IMMUTABLE else 0)
        )

        val title = "EcoPulse Air Alert • AQI $aqi"
        val body = "$location: AQI is $aqi (PM2.5: ${"%.1f".format(pm25)} µg/m³). Limit outdoor exposure."

        val notif = NotificationCompat.Builder(context, CHANNEL_ID)
            .setSmallIcon(R.mipmap.ic_launcher)
            .setContentTitle(title)
            .setContentText(body)
            .setStyle(NotificationCompat.BigTextStyle().bigText(body))
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setAutoCancel(true)
            .setContentIntent(pi)
            .build()

        nm.notify(NOTIFICATION_ID, notif)
    }
}
