package com.ecopulse.app

import android.annotation.SuppressLint
import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.Button
import android.widget.EditText
import android.widget.ImageView
import android.widget.TextView
import android.widget.Toast
import androidx.fragment.app.Fragment
import androidx.navigation.fragment.findNavController

class LocationPredictionFragment : Fragment() {

    private lateinit var etSearch: EditText
    private lateinit var btnSearch: ImageView
    private lateinit var btnBack: View
    private lateinit var btnViewOnMap: Button
    private lateinit var webviewMiniMap: WebView

    private lateinit var tvCityName: TextView
    private lateinit var tvTooltipCity: TextView
    private lateinit var tvTooltipAqi: TextView

    private lateinit var tvRange7d: TextView
    private lateinit var tvRange30d: TextView
    private lateinit var tvRange3m: TextView
    private lateinit var tvRange6m: TextView
    private lateinit var tvRange1y: TextView

    // Default to Davangere as in Screen 6
    private var currentCity = "Davangere"
    private var currentLat = 14.4644
    private var currentLon = 75.9218

    private val miniMapHtml = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
  body { margin: 0; padding: 0; background: #07121E; }
  #map { height: 100vh; width: 100%; }
</style>
</head>
<body>
<div id="map"></div>
<script>
  var map = L.map('map', { zoomControl: false, attributionControl: false }).setView([14.4644, 75.9218], 11);
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);
  function updateCoords(lat, lon) {
    map.setView([lat, lon], 11);
  }
</script>
</body>
</html>
""".trimIndent()

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        val root = inflater.inflate(R.layout.fragment_location_prediction, container, false)

        etSearch = root.findViewById(R.id.et_search_location)
        btnSearch = root.findViewById(R.id.btn_trigger_search)
        btnBack = root.findViewById(R.id.btn_back_location)
        btnViewOnMap = root.findViewById(R.id.btn_view_on_map)
        webviewMiniMap = root.findViewById(R.id.webview_mini_map)

        tvCityName = root.findViewById(R.id.tv_selected_city_name)
        tvTooltipCity = root.findViewById(R.id.tv_tooltip_city)
        tvTooltipAqi = root.findViewById(R.id.tv_tooltip_aqi)

        tvRange7d = root.findViewById(R.id.tv_loc_range_7d)
        tvRange30d = root.findViewById(R.id.tv_loc_range_30d)
        tvRange3m = root.findViewById(R.id.tv_loc_range_3m)
        tvRange6m = root.findViewById(R.id.tv_loc_range_6m)
        tvRange1y = root.findViewById(R.id.tv_loc_range_1y)

        setupMiniMap()
        setupListeners()
        updateCityData("Davangere")

        return root
    }

    @SuppressLint("SetJavaScriptEnabled")
    private fun setupMiniMap() {
        webviewMiniMap.settings.apply {
            javaScriptEnabled = true
            domStorageEnabled = true
            loadWithOverviewMode = true
            useWideViewPort = true
            mixedContentMode = WebSettings.MIXED_CONTENT_ALWAYS_ALLOW
        }
        webviewMiniMap.webViewClient = WebViewClient()
        webviewMiniMap.loadDataWithBaseURL("https://unpkg.com", miniMapHtml, "text/html", "UTF-8", null)
    }

    private fun setupListeners() {
        btnBack.setOnClickListener {
            findNavController().navigateUp()
        }

        btnViewOnMap.setOnClickListener {
            findNavController().navigate(R.id.mapFragment)
        }

        val doSearch = {
            val q = etSearch.text.toString().trim()
            if (q.isNotEmpty()) {
                val matched = when {
                    q.contains("beng", ignoreCase = true) || q.contains("bang", ignoreCase = true) -> "Bengaluru"
                    q.contains("myso", ignoreCase = true) -> "Mysore"
                    else -> "Davangere"
                }
                updateCityData(matched)
                Toast.makeText(requireContext(), "Location updated: $matched", Toast.LENGTH_SHORT).show()
            }
        }

        btnSearch.setOnClickListener { doSearch() }
        etSearch.setOnEditorActionListener { _, _, _ ->
            doSearch()
            true
        }
    }

    private fun updateCityData(city: String) {
        currentCity = city
        tvCityName.text = city
        tvTooltipCity.text = city

        when (city) {
            "Davangere" -> {
                currentLat = 14.4644
                currentLon = 75.9218
                tvTooltipAqi.text = "AQI: 58 (Moderate)"
                tvRange7d.text = "50 – 70"
                tvRange30d.text = "58 – 85"
                tvRange3m.text = "62 – 96"
                tvRange6m.text = "68 – 104"
                tvRange1y.text = "75 – 120"
            }
            "Bengaluru" -> {
                currentLat = 12.9716
                currentLon = 77.5946
                tvTooltipAqi.text = "AQI: 42 (Good)"
                tvRange7d.text = "40 – 55"
                tvRange30d.text = "45 – 65"
                tvRange3m.text = "55 – 78"
                tvRange6m.text = "65 – 88"
                tvRange1y.text = "70 – 105"
            }
            "Mysore" -> {
                currentLat = 12.2958
                currentLon = 76.6394
                tvTooltipAqi.text = "AQI: 36 (Good)"
                tvRange7d.text = "30 – 48"
                tvRange30d.text = "35 – 55"
                tvRange3m.text = "45 – 68"
                tvRange6m.text = "52 – 75"
                tvRange1y.text = "60 – 90"
            }
        }

        webviewMiniMap.evaluateJavascript("if (window.updateCoords) { updateCoords($currentLat, $currentLon); }", null)
    }

    override fun onDestroyView() {
        webviewMiniMap.destroy()
        super.onDestroyView()
    }
}
