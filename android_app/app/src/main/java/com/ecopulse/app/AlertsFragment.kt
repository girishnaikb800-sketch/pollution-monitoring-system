package com.ecopulse.app

import android.graphics.Color
import android.graphics.Typeface
import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.LinearLayout
import android.widget.TextView
import androidx.fragment.app.Fragment
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class AlertsFragment : Fragment() {

    private lateinit var filterAll: TextView
    private lateinit var filterAirQuality: TextView
    private lateinit var filterSensor: TextView
    private lateinit var filterSystem: TextView
    private lateinit var alertsContainer: LinearLayout

    data class AlertItem(
        val title: String,
        val timestamp: String,
        val description: String,
        val badge: String,
        val category: String, // AIR, SENSOR, SYSTEM
        val severity: Severity
    )

    enum class Severity { HIGH, MEDIUM, LOW, INFO }

    private var currentFilter = "ALL"
    private var liveAlerts: List<AlertItem> = emptyList()

    override fun onCreateView(
        inflater: LayoutInflater, container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        return inflater.inflate(R.layout.fragment_alerts, container, false)
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)

        filterAll = view.findViewById(R.id.filter_all)
        filterAirQuality = view.findViewById(R.id.filter_air_quality)
        filterSensor = view.findViewById(R.id.filter_sensor)
        filterSystem = view.findViewById(R.id.filter_system)
        alertsContainer = view.findViewById(R.id.alerts_container)

        AqiAlertManager.markAllRead(context)
        liveAlerts = buildLiveAlerts()
        setupFilterTabs()
        renderAlerts()

        view.findViewById<View>(R.id.btn_view_all_alerts)?.setOnClickListener {
            currentFilter = "ALL"
            selectFilterTab(listOf(filterAll, filterAirQuality, filterSensor, filterSystem), filterAll)
        }
    }

    override fun onResume() {
        super.onResume()
        AqiAlertManager.markAllRead(context)
    }

    private fun buildLiveAlerts(): List<AlertItem> {
        val ctx = context ?: return emptyList()
        val records = AqiHistoryDbHelper.getInstance(ctx).getRecentRecords(5)
        val items = mutableListOf<AlertItem>()
        val timeFmt = SimpleDateFormat("dd MMM, hh:mm a", Locale.getDefault())

        val latest = records.firstOrNull()
        if (latest != null) {
            val ts = latest.timestamp.take(16).replace("T", " ").ifBlank { "Just now" }
            val locLabel = "${"%.2f".format(latest.latitude)}, ${"%.2f".format(latest.longitude)}"
            if (latest.aqi > 100) {
                items.add(
                    AlertItem(
                        title = "Elevated AQI (${latest.aqi})",
                        timestamp = ts,
                        description = "AQI reached ${latest.aqi} (${latest.aqiCategory}) at $locLabel. Limit prolonged outdoor exertion.",
                        badge = if (latest.aqi > 200) "High" else "Medium",
                        category = "AIR",
                        severity = if (latest.aqi > 200) Severity.HIGH else Severity.MEDIUM
                    )
                )
            } else {
                items.add(
                    AlertItem(
                        title = "Air Quality Normal (AQI ${latest.aqi})",
                        timestamp = ts,
                        description = "Current air quality is ${latest.aqiCategory} at $locLabel. Safe for outdoor activities.",
                        badge = "Info",
                        category = "AIR",
                        severity = Severity.INFO
                    )
                )
            }

            if (latest.pm25 > 60.0) {
                items.add(
                    AlertItem(
                        title = "High PM2.5 Concentration",
                        timestamp = ts,
                        description = "PM2.5 is ${"%.1f".format(latest.pm25)} µg/m³ (above 60 µg/m³ safe threshold).",
                        badge = "High",
                        category = "AIR",
                        severity = Severity.HIGH
                    )
                )
            }

            if (latest.co2 > 1000.0 || latest.co > 9.0) {
                items.add(
                    AlertItem(
                        title = "Gas Sensor Threshold Alert",
                        timestamp = ts,
                        description = "CO2: ${"%.0f".format(latest.co2)} ppm • CO: ${"%.2f".format(latest.co)} ppm recorded at $locLabel.",
                        badge = "Medium",
                        category = "SENSOR",
                        severity = Severity.MEDIUM
                    )
                )
            }
        }

        items.add(
            AlertItem(
                title = "Neon Cloud & Open-Meteo Sync",
                timestamp = timeFmt.format(Date()),
                description = "Live telemetry sync is active. All alerts have been marked as read.",
                badge = "System",
                category = "SYSTEM",
                severity = Severity.INFO
            )
        )
        return items
    }

    private fun setupFilterTabs() {
        val filterTabs = listOf(filterAll, filterAirQuality, filterSensor, filterSystem)

        filterAll.setOnClickListener {
            currentFilter = "ALL"
            selectFilterTab(filterTabs, filterAll)
        }
        filterAirQuality.setOnClickListener {
            currentFilter = "AIR"
            selectFilterTab(filterTabs, filterAirQuality)
        }
        filterSensor.setOnClickListener {
            currentFilter = "SENSOR"
            selectFilterTab(filterTabs, filterSensor)
        }
        filterSystem.setOnClickListener {
            currentFilter = "SYSTEM"
            selectFilterTab(filterTabs, filterSystem)
        }
    }

    private fun selectFilterTab(tabs: List<TextView>, selected: TextView) {
        tabs.forEach { tab ->
            if (tab == selected) {
                tab.setBackgroundResource(R.drawable.bg_tab_selected)
                tab.setTextColor(resources.getColor(R.color.white, null))
            } else {
                tab.setBackgroundResource(R.drawable.bg_input_field)
                tab.setTextColor(resources.getColor(R.color.text_secondary, null))
            }
        }
        renderAlerts()
    }

    private fun renderAlerts() {
        val ctx = context ?: return
        alertsContainer.removeAllViews()
        val filtered = if (currentFilter == "ALL") liveAlerts else liveAlerts.filter { it.category == currentFilter }

        if (filtered.isEmpty()) {
            val emptyTv = TextView(ctx).apply {
                text = "No alerts in this category right now."
                textSize = 14f
                setTextColor(Color.parseColor("#64748B"))
                setPadding(24, 32, 24, 32)
            }
            alertsContainer.addView(emptyTv)
            return
        }

        val dp = resources.displayMetrics.density
        filtered.forEach { item ->
            val card = LinearLayout(ctx).apply {
                orientation = LinearLayout.VERTICAL
                setBackgroundResource(R.drawable.bg_input_field)
                setPadding((16 * dp).toInt(), (14 * dp).toInt(), (16 * dp).toInt(), (14 * dp).toInt())
                layoutParams = LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT,
                    LinearLayout.LayoutParams.WRAP_CONTENT
                ).apply { bottomMargin = (12 * dp).toInt() }
            }

            val topRow = LinearLayout(ctx).apply {
                orientation = LinearLayout.HORIZONTAL
                layoutParams = LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT,
                    LinearLayout.LayoutParams.WRAP_CONTENT
                )
            }
            val titleTv = TextView(ctx).apply {
                text = item.title
                textSize = 15f
                setTypeface(null, Typeface.BOLD)
                setTextColor(Color.parseColor("#0F172A"))
                layoutParams = LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f)
            }
            val badgeTv = TextView(ctx).apply {
                text = item.badge
                textSize = 11.5f
                setTypeface(null, Typeface.BOLD)
                setTextColor(
                    when (item.severity) {
                        Severity.HIGH -> Color.parseColor("#B91C1C")
                        Severity.MEDIUM -> Color.parseColor("#A16207")
                        Severity.LOW -> Color.parseColor("#0369A1")
                        Severity.INFO -> Color.parseColor("#15803D")
                    }
                )
            }
            topRow.addView(titleTv)
            topRow.addView(badgeTv)

            val timeTv = TextView(ctx).apply {
                text = item.timestamp
                textSize = 11.5f
                setTextColor(Color.parseColor("#64748B"))
                setPadding(0, (3 * dp).toInt(), 0, (6 * dp).toInt())
            }
            val descTv = TextView(ctx).apply {
                text = item.description
                textSize = 13.5f
                setTextColor(Color.parseColor("#334155"))
            }

            card.addView(topRow)
            card.addView(timeTv)
            card.addView(descTv)
            alertsContainer.addView(card)
        }
    }
}
