package com.ecopulse.app

import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.LinearLayout
import android.widget.TextView
import androidx.fragment.app.Fragment

class AlertsFragment : Fragment() {

    private lateinit var filterAll: TextView
    private lateinit var filterAirQuality: TextView
    private lateinit var filterSensor: TextView
    private lateinit var filterSystem: TextView
    private lateinit var alertsContainer: LinearLayout

    // Alert data
    data class AlertItem(
        val title: String,
        val timestamp: String,
        val description: String,
        val badge: String,
        val severity: Severity
    )

    enum class Severity { HIGH, MEDIUM, LOW, INFO }

    private val allAlerts = listOf(
        AlertItem(
            "High PM2.5 Level",
            "Today, 09:42 AM",
            "PM2.5 levels have exceeded safe limits in your area. Consider staying indoors.",
            "High",
            Severity.HIGH
        ),
        AlertItem(
            "AQI Exceeded Limit",
            "Today, 08:15 AM",
            "AQI has reached 162, which is classified as Unhealthy. Sensitive groups should avoid outdoor activities.",
            "Medium",
            Severity.MEDIUM
        ),
        AlertItem(
            "Sensor Malfunction",
            "Yesterday, 11:30 PM",
            "Sensor #3 is reporting abnormal readings. Maintenance team has been notified.",
            "Low",
            Severity.LOW
        ),
        AlertItem(
            "Good Air Quality",
            "Today, 06:00 AM",
            "Air quality is currently Good. Great time for outdoor activities!",
            "Info",
            Severity.INFO
        )
    )

    private var currentFilter = "ALL"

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

        setupFilterTabs()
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

        // Filter alerts based on selection
        // In a real app this would filter dynamically from the server
        // For now, just visually update the tabs - the cards remain static
    }
}
