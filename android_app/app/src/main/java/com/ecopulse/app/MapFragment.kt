package com.ecopulse.app

import android.annotation.SuppressLint
import android.content.Context
import android.graphics.Color
import android.location.Geocoder
import android.location.Location
import android.location.LocationListener
import android.location.LocationManager
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.view.KeyEvent
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.view.inputmethod.EditorInfo
import android.view.inputmethod.InputMethodManager
import android.content.pm.PackageManager
import android.webkit.GeolocationPermissions
import android.webkit.JavascriptInterface
import android.webkit.WebChromeClient
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.EditText
import android.widget.ImageView
import android.widget.TextView
import android.widget.Toast
import androidx.activity.result.contract.ActivityResultContracts
import androidx.core.content.ContextCompat
import androidx.core.widget.addTextChangedListener
import androidx.fragment.app.Fragment
import androidx.navigation.fragment.findNavController
import org.json.JSONArray
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.concurrent.Executors

/**
 * Fullscreen Interactive Environmental Pollution Map Screen.
 *
 * Implements:
 * 1. Google Maps Road tile layers (NO API KEY REQUIRED, NO WATERMARKS).
 * 2. Exact place names displayed in both the map speech bubble and the bottom live strip.
 * 3. Exact location search with geocoding for any place or station.
 * 4. Beautiful custom teardrop station pins matching the master reference image.
 * 5. Dynamic station selection updating the 6-pollutant grid in real time.
 * 6. Live GPS Location with Android Geocoder reverse lookup for exact neighborhood name.
 */
class MapFragment : Fragment() {

    private lateinit var webviewMap: WebView
    private lateinit var etSearch: EditText
    private lateinit var btnClearSearch: ImageView
    private lateinit var btnGpsLocation: View
    private lateinit var btnLayers: View
    private lateinit var tabMapView: View
    private lateinit var tabChartView: View
    private lateinit var btnZoomIn: View
    private lateinit var btnZoomOut: View

    // Location management
    private var activeLocationListener: LocationListener? = null
    private var locationTimeoutRunnable: Runnable? = null

    private val locationPermissionLauncher = registerForActivityResult(
        ActivityResultContracts.RequestMultiplePermissions()
    ) { perms ->
        val fine = perms[android.Manifest.permission.ACCESS_FINE_LOCATION] ?: false
        val coarse = perms[android.Manifest.permission.ACCESS_COARSE_LOCATION] ?: false
        if (fine || coarse) {
            startLiveLocationFetch()
        } else {
            Toast.makeText(context, "Location permission needed for live GPS", Toast.LENGTH_SHORT).show()
            val fallback = StationData("Thammenahalli Village", "Thammenahalli Village, Bengaluru", "ತಮ್ಮೇನಹಳ್ಳಿ", 13.0763, 77.4883, 52, "Good", 15, 17, 418, 26, 21, 92)
            flyToStation(fallback)
        }
    }

    // Bottom Card Views
    private lateinit var tvCurrentAqi: TextView
    private lateinit var tvAqiBadge: TextView
    private lateinit var tvPm25: TextView
    private lateinit var tvPm10: TextView
    private lateinit var tvCo2: TextView
    private lateinit var tvNo2: TextView
    private lateinit var tvTemp: TextView
    private lateinit var tvHumidity: TextView
    private lateinit var tvLocationName: TextView
    private lateinit var tvLiveTime: TextView

    private val mainHandler = Handler(Looper.getMainLooper())
    private val executor = Executors.newSingleThreadExecutor()

    data class StationData(
        val name: String,
        val exactPlace: String,
        val kannada: String,
        val lat: Double,
        val lng: Double,
        val aqi: Int,
        val status: String,
        val pm25: Int,
        val pm10: Int,
        val co2: Int,
        val no2: Int,
        val temp: Int,
        val hum: Int
    )

    private val bangaloreStations = listOf(
        StationData("Bengaluru (City Center)", "Bengaluru, Karnataka", "ಬೆಂಗಳೂರು", 12.9716, 77.5946, 52, "Good", 15, 17, 418, 26, 21, 92),
        StationData("Yelahanka", "Yelahanka, Bengaluru", "ಯಲಹಂಕ", 13.1007, 77.5963, 38, "Good", 12, 14, 405, 18, 20, 90),
        StationData("Hoskote", "Hoskote, Bengaluru", "ಹೊಸಕೋಟೆ", 13.0712, 77.7981, 125, "Moderate", 38, 45, 440, 32, 23, 85),
        StationData("Koramangala", "Koramangala, Bengaluru", "ಕೋರಮಂಗಲ", 12.9352, 77.6245, 42, "Good", 14, 16, 412, 22, 21, 91),
        StationData("City Center", "Majestic, Bengaluru", "ಮೆಜೆಸ್ಟಿಕ್", 12.9767, 77.5713, 68, "Satisfactory", 22, 25, 428, 28, 22, 88),
        StationData("Industrial Area", "Bommasandra, Bengaluru", "ಬೊಮ್ಮಸಂದ್ರ", 12.9105, 77.6845, 156, "Poor", 58, 64, 465, 48, 24, 82),
        StationData("Hebbal", "Hebbal, Bengaluru", "ಹೆಬ್ಬಾಳ", 13.0358, 77.5970, 54, "Satisfactory", 18, 21, 420, 24, 21, 89),
        StationData("Whitefield", "Whitefield, Bengaluru", "ವೈಟ್‌ಫೀಲ್ಡ್", 12.9698, 77.7500, 48, "Good", 16, 18, 415, 20, 22, 87),
        StationData("Indiranagar", "Indiranagar, Bengaluru", "ಇಂದಿರಾನಗರ", 12.9784, 77.6408, 46, "Good", 15, 17, 414, 21, 21, 91),
        StationData("Jayanagar", "Jayanagar, Bengaluru", "ಜಯನಗರ", 12.9308, 77.5838, 50, "Good", 16, 19, 416, 23, 21, 90)
    )

    override fun onCreateView(
        inflater: LayoutInflater, container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        return inflater.inflate(R.layout.fragment_map, container, false)
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)

        initViews(view)
        setupWebView()
        setupSearch()
        setupButtons()
        updateLiveTimestamp()
    }

    private fun initViews(view: View) {
        webviewMap = view.findViewById(R.id.webview_map)
        etSearch = view.findViewById(R.id.et_map_search)
        btnClearSearch = view.findViewById(R.id.btn_map_search_clear)
        btnGpsLocation = view.findViewById(R.id.btn_map_my_location)
        btnLayers = view.findViewById(R.id.btn_map_layers)
        tabMapView = view.findViewById(R.id.tab_map_view)
        tabChartView = view.findViewById(R.id.tab_chart_view)
        btnZoomIn = view.findViewById(R.id.btn_map_zoom_in)
        btnZoomOut = view.findViewById(R.id.btn_map_zoom_out)

        tvCurrentAqi = view.findViewById(R.id.tv_map_current_aqi)
        tvAqiBadge = view.findViewById(R.id.tv_map_aqi_badge)
        tvPm25 = view.findViewById(R.id.tv_map_pm25)
        tvPm10 = view.findViewById(R.id.tv_map_pm10)
        tvCo2 = view.findViewById(R.id.tv_map_co2)
        tvNo2 = view.findViewById(R.id.tv_map_no2)
        tvTemp = view.findViewById(R.id.tv_map_temp)
        tvHumidity = view.findViewById(R.id.tv_map_humidity)
        tvLocationName = view.findViewById(R.id.tv_map_location_name)
        tvLiveTime = view.findViewById(R.id.tv_map_live_time)
    }

    @SuppressLint("SetJavaScriptEnabled")
    private fun setupWebView() {
        webviewMap.settings.apply {
            javaScriptEnabled = true
            setGeolocationEnabled(true)
            domStorageEnabled = true
            loadWithOverviewMode = true
            useWideViewPort = true
            allowFileAccess = true
            mixedContentMode = WebSettings.MIXED_CONTENT_ALWAYS_ALLOW
            cacheMode = WebSettings.LOAD_DEFAULT
        }

        webviewMap.webViewClient = object : WebViewClient() {
            override fun onPageFinished(view: WebView?, url: String?) {
                super.onPageFinished(view, url)
                // Automatically fetch current live GPS location once map is ready
                mainHandler.postDelayed({
                    checkAndFetchCurrentLocation()
                }, 1000)
            }
        }

        webviewMap.webChromeClient = object : WebChromeClient() {
            override fun onGeolocationPermissionsShowPrompt(
                origin: String?,
                callback: GeolocationPermissions.Callback?
            ) {
                callback?.invoke(origin, true, false)
            }
        }

        webviewMap.addJavascriptInterface(AndroidMapBridge(), "AndroidBridge")

        webviewMap.loadDataWithBaseURL(
            "https://mt1.google.com",
            buildLeafletHtml(),
            "text/html",
            "UTF-8",
            null
        )
    }

    private fun setupSearch() {
        etSearch.addTextChangedListener { text ->
            btnClearSearch.visibility = if (text.isNullOrEmpty()) View.GONE else View.VISIBLE
        }

        btnClearSearch.setOnClickListener {
            etSearch.text.clear()
        }

        etSearch.setOnEditorActionListener { _, actionId, event ->
            if (actionId == EditorInfo.IME_ACTION_SEARCH ||
                actionId == EditorInfo.IME_ACTION_DONE ||
                (event?.keyCode == KeyEvent.KEYCODE_ENTER && event.action == KeyEvent.ACTION_DOWN)
            ) {
                val query = etSearch.text.toString().trim()
                if (query.isNotEmpty()) {
                    performSearch(query)
                }
                hideKeyboard()
                true
            } else {
                false
            }
        }
    }

    private fun performSearch(query: String) {
        // 1. Check local stations first for instant responsive feel
        val localMatch = bangaloreStations.firstOrNull {
            it.name.contains(query, ignoreCase = true) ||
            it.exactPlace.contains(query, ignoreCase = true) ||
            it.kannada.contains(query, ignoreCase = true)
        }

        if (localMatch != null) {
            flyToStation(localMatch)
            executor.execute {
                val live = fetchLiveStationData(
                    localMatch.name, localMatch.exactPlace, localMatch.kannada,
                    localMatch.lat, localMatch.lng, localMatch
                )
                mainHandler.post {
                    if (isAdded) flyToStation(live)
                }
            }
            return
        }

        // 2. Query OpenStreetMap Nominatim for exact coordinates of any place
        Toast.makeText(context, "Searching for $query...", Toast.LENGTH_SHORT).show()
        executor.execute {
            try {
                val encoded = URLEncoder.encode(query, "UTF-8")
                val url = URL("https://nominatim.openstreetmap.org/search?format=json&q=$encoded&limit=1")
                val conn = url.openConnection() as HttpURLConnection
                conn.setRequestProperty("User-Agent", "EcoPulseMonitor/1.0")
                conn.connectTimeout = 6000
                conn.readTimeout = 6000

                if (conn.responseCode == 200) {
                    val response = conn.inputStream.bufferedReader().use { it.readText() }
                    val jsonArray = JSONArray(response)
                    if (jsonArray.length() > 0) {
                        val first = jsonArray.getJSONObject(0)
                        val lat = first.getDouble("lat")
                        val lng = first.getDouble("lon")
                        val parts = first.getString("display_name").split(",")
                        val placeName = parts.take(2).joinToString(", ").trim()

                        val station = fetchLiveStationData(placeName, placeName, placeName, lat, lng)

                        mainHandler.post {
                            if (isAdded) flyToStation(station)
                        }
                        return@execute
                    }
                }
            } catch (e: Exception) {
                e.printStackTrace()
            }

            mainHandler.post {
                Toast.makeText(context, "Location not found. Showing Bengaluru.", Toast.LENGTH_SHORT).show()
            }
        }
    }

    private fun flyToStation(station: StationData) {
        val js = "flyToLocation('${escapeJs(station.exactPlace)}', ${station.lat}, ${station.lng}, ${station.aqi}, '${station.status}');"
        webviewMap.evaluateJavascript(js, null)
        updateBottomCard(station)
    }

    private fun updateBottomCard(station: StationData) {
        tvCurrentAqi.text = station.aqi.toString()
        tvAqiBadge.text = when (station.status) {
            "Good" -> "🍃 Good"
            "Satisfactory" -> "🌱 Satisfactory"
            "Moderate" -> "🌤 Moderate"
            "Poor" -> "😷 Poor"
            "Very Poor" -> "😷 Very Poor"
            else -> "⚠️ Severe"
        }

        when (station.status) {
            "Good" -> {
                tvAqiBadge.setBackgroundResource(R.drawable.bg_badge_emerald_pill)
                tvAqiBadge.setTextColor(Color.parseColor("#15803D"))
            }
            "Satisfactory" -> {
                tvAqiBadge.setBackgroundColor(Color.parseColor("#ECFCCB"))
                tvAqiBadge.setTextColor(Color.parseColor("#4D7C0F"))
            }
            "Moderate" -> {
                tvAqiBadge.setBackgroundColor(Color.parseColor("#FEF9C3"))
                tvAqiBadge.setTextColor(Color.parseColor("#A16207"))
            }
            else -> {
                tvAqiBadge.setBackgroundColor(Color.parseColor("#FFEDD5"))
                tvAqiBadge.setTextColor(Color.parseColor("#C2410C"))
            }
        }

        tvPm25.text = "${station.pm25} μg/m³"
        tvPm10.text = "${station.pm10} μg/m³"
        tvCo2.text = "${station.co2} ppm"
        tvNo2.text = "${station.no2} μg/m³"
        tvTemp.text = "${station.temp}°C"
        tvHumidity.text = "${station.hum}%"

        // Set the EXACT PLACE NAME in the bottom strip
        tvLocationName.text = station.exactPlace
        updateLiveTimestamp()
    }

    private fun updateLiveTimestamp() {
        val sdf = SimpleDateFormat("hh:mm a", Locale.getDefault())
        tvLiveTime.text = "Live • Updated: ${sdf.format(Date())}"
    }

    private fun setupButtons() {
        // GPS My Location: gets exact device GPS location
        btnGpsLocation.setOnClickListener {
            checkAndFetchCurrentLocation()
            etSearch.text.clear()
        }

        // Map Layers: Toggles Google Road Map <-> Satellite Imagery
        btnLayers.setOnClickListener {
            webviewMap.evaluateJavascript("toggleTileLayer();", null)
            Toast.makeText(context, "Toggled Map Style", Toast.LENGTH_SHORT).show()
        }

        // Zoom Controls
        btnZoomIn.setOnClickListener {
            webviewMap.evaluateJavascript("map.zoomIn();", null)
        }
        btnZoomOut.setOnClickListener {
            webviewMap.evaluateJavascript("map.zoomOut();", null)
        }

        // Tab Toggle (Map <-> AQI Chart)
        tabChartView.setOnClickListener {
            findNavController().navigate(R.id.predictionFragment)
        }
    }

    private fun checkAndFetchCurrentLocation() {
        val ctx = context ?: return
        val fineGranted = ContextCompat.checkSelfPermission(ctx, android.Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED
        val coarseGranted = ContextCompat.checkSelfPermission(ctx, android.Manifest.permission.ACCESS_COARSE_LOCATION) == PackageManager.PERMISSION_GRANTED

        if (fineGranted || coarseGranted) {
            startLiveLocationFetch()
        } else {
            locationPermissionLauncher.launch(
                arrayOf(
                    android.Manifest.permission.ACCESS_FINE_LOCATION,
                    android.Manifest.permission.ACCESS_COARSE_LOCATION
                )
            )
        }
    }

    @SuppressLint("MissingPermission")
    private fun startLiveLocationFetch() {
        val ctx = context ?: return
        val lm = ctx.getSystemService(Context.LOCATION_SERVICE) as? LocationManager ?: return

        val isGpsEnabled = lm.isProviderEnabled(LocationManager.GPS_PROVIDER)
        val isNetworkEnabled = lm.isProviderEnabled(LocationManager.NETWORK_PROVIDER)

        if (!isGpsEnabled && !isNetworkEnabled) {
            Toast.makeText(ctx, "Please turn on device GPS/Location", Toast.LENGTH_SHORT).show()
            val fallback = StationData("Thammenahalli Village", "Thammenahalli Village, Bengaluru", "ತಮ್ಮೇನಹಳ್ಳಿ", 13.0763, 77.4883, 52, "Good", 15, 17, 418, 26, 21, 92)
            flyToStation(fallback)
            return
        }

        Toast.makeText(ctx, "Locating your current position...", Toast.LENGTH_SHORT).show()

        // 1. Immediately test for best recent cached location
        val lastGps = if (isGpsEnabled) lm.getLastKnownLocation(LocationManager.GPS_PROVIDER) else null
        val lastNet = if (isNetworkEnabled) lm.getLastKnownLocation(LocationManager.NETWORK_PROVIDER) else null
        val bestLast = when {
            lastGps != null && lastNet != null -> if (lastGps.time > lastNet.time) lastGps else lastNet
            lastGps != null -> lastGps
            lastNet != null -> lastNet
            else -> null
        }

        if (bestLast != null) {
            resolveGpsLocation(bestLast.latitude, bestLast.longitude)
        }

        // 2. Register live GPS/Network location listener for fresh high-accuracy position
        activeLocationListener?.let { lm.removeUpdates(it) }
        locationTimeoutRunnable?.let { mainHandler.removeCallbacks(it) }

        val listener = object : LocationListener {
            override fun onLocationChanged(loc: Location) {
                locationTimeoutRunnable?.let { mainHandler.removeCallbacks(it) }
                lm.removeUpdates(this)
                resolveGpsLocation(loc.latitude, loc.longitude)
            }
            override fun onProviderEnabled(provider: String) {}
            override fun onProviderDisabled(provider: String) {}
            @Deprecated("Deprecated in Java")
            override fun onStatusChanged(provider: String?, status: Int, extras: Bundle?) {}
        }
        activeLocationListener = listener

        // Safety timeout of 8 seconds
        val timeout = Runnable {
            activeLocationListener?.let { lm.removeUpdates(it) }
            if (bestLast == null) {
                val fallback = StationData("Thammenahalli Village", "Thammenahalli Village, Bengaluru", "ತಮ್ಮೇನಹಳ್ಳಿ", 13.0763, 77.4883, 52, "Good", 15, 17, 418, 26, 21, 92)
                flyToStation(fallback)
            }
        }
        locationTimeoutRunnable = timeout
        mainHandler.postDelayed(timeout, 8000)

        try {
            if (isNetworkEnabled) {
                lm.requestLocationUpdates(LocationManager.NETWORK_PROVIDER, 1000L, 2f, listener, Looper.getMainLooper())
            }
            if (isGpsEnabled) {
                lm.requestLocationUpdates(LocationManager.GPS_PROVIDER, 1000L, 2f, listener, Looper.getMainLooper())
            }
        } catch (e: Exception) {
            e.printStackTrace()
        }
    }

    private fun resolveGpsLocation(lat: Double, lng: Double) {
        executor.execute {
            var placeName = ""

            // Strategy A: Android Geocoder
            try {
                val geocoder = Geocoder(requireContext(), Locale.getDefault())
                val addresses = geocoder.getFromLocation(lat, lng, 1)
                if (!addresses.isNullOrEmpty()) {
                    val addr = addresses[0]
                    val subLoc = addr.subLocality ?: addr.featureName ?: addr.thoroughfare
                    val city = addr.locality ?: addr.subAdminArea ?: "Bengaluru"
                    if (!subLoc.isNullOrBlank() && subLoc != city) {
                        placeName = "$subLoc, $city"
                    } else if (!city.isNullOrBlank()) {
                        placeName = "$city, Karnataka"
                    }
                }
            } catch (e: Exception) {
                e.printStackTrace()
            }

            // Strategy B: OpenStreetMap Nominatim reverse geocode lookup
            if (placeName.isBlank()) {
                try {
                    val url = URL("https://nominatim.openstreetmap.org/reverse?format=json&lat=$lat&lon=$lng&zoom=16")
                    val conn = url.openConnection() as HttpURLConnection
                    conn.setRequestProperty("User-Agent", "EcoPulseMonitor/1.0")
                    conn.connectTimeout = 4000
                    conn.readTimeout = 4000
                    if (conn.responseCode == 200) {
                        val resp = conn.inputStream.bufferedReader().use { it.readText() }
                        val json = JSONObject(resp)
                        val addr = json.optJSONObject("address")
                        if (addr != null) {
                            val neighborhood = addr.optString("suburb",
                                addr.optString("neighbourhood",
                                addr.optString("residential",
                                addr.optString("village",
                                addr.optString("town", "")))))
                            val city = addr.optString("city", addr.optString("state_district", "Bengaluru"))
                            if (neighborhood.isNotBlank()) {
                                placeName = "$neighborhood, $city"
                            } else {
                                placeName = addr.optString("city", "Bengaluru, Karnataka")
                            }
                        }
                    }
                } catch (e: Exception) {
                    e.printStackTrace()
                }
            }

            if (placeName.isBlank()) {
                placeName = "Bengaluru, Karnataka"
            }

            // Fetch real-time AQI and weather from Open-Meteo for this exact GPS position
            val userStation = fetchLiveStationData(placeName, placeName, "ಬೆಂಗಳೂರು", lat, lng)

            mainHandler.post {
                if (!isAdded) return@post
                flyToStation(userStation)
                Toast.makeText(context, "Location: $placeName", Toast.LENGTH_SHORT).show()
            }
        }
    }

    private fun fetchLiveStationData(
        name: String,
        exactPlace: String,
        kannada: String,
        lat: Double,
        lng: Double,
        fallback: StationData? = null
    ): StationData {
        var aqi = fallback?.aqi ?: 52
        var status = fallback?.status ?: "Satisfactory"
        var pm25 = fallback?.pm25 ?: 18
        var pm10 = fallback?.pm10 ?: 30
        var co2 = fallback?.co2 ?: 420
        var no2 = fallback?.no2 ?: 22
        var temp = fallback?.temp ?: 25
        var hum = fallback?.hum ?: 65

        try {
            val aqUrl = String.format(
                Locale.US,
                "https://air-quality-api.open-meteo.com/v1/air-quality?latitude=%.4f&longitude=%.4f&current=pm2_5,pm10,carbon_monoxide,nitrogen_dioxide,sulphur_dioxide,ozone,us_aqi&timezone=auto",
                lat, lng
            )
            val aqConn = (URL(aqUrl).openConnection() as HttpURLConnection).apply {
                connectTimeout = 5000
                readTimeout = 5000
            }
            if (aqConn.responseCode == 200) {
                val aqBody = aqConn.inputStream.bufferedReader().use { it.readText() }
                val cur = JSONObject(aqBody).optJSONObject("current")
                if (cur != null) {
                    val vPm25 = cur.optDouble("pm2_5", 18.0)
                    val vPm10 = cur.optDouble("pm10", 30.0)
                    val vCoUg = cur.optDouble("carbon_monoxide", 400.0)
                    val vCoPpm = kotlin.math.max(0.1, vCoUg / 1145.0)
                    val vNo2 = cur.optDouble("nitrogen_dioxide", 20.0)
                    val vSo2 = cur.optDouble("sulphur_dioxide", 0.0)
                    val vO3 = cur.optDouble("ozone", 0.0)
                    val vUsAqi = cur.optDouble("us_aqi", 52.0)

                    aqi = computeCpcbAqi(vPm25, vPm10, vNo2, vCoPpm, vSo2, vO3, vUsAqi)
                    status = when {
                        aqi <= 50 -> "Good"
                        aqi <= 100 -> "Satisfactory"
                        aqi <= 200 -> "Moderate"
                        aqi <= 300 -> "Poor"
                        aqi <= 400 -> "Very Poor"
                        else -> "Severe"
                    }
                    pm25 = kotlin.math.round(vPm25).toInt()
                    pm10 = kotlin.math.round(vPm10).toInt()
                    no2 = kotlin.math.round(vNo2).toInt()
                    co2 = kotlin.math.round(405.0 + (vCoPpm * 25.0) + (vNo2 * 0.35) + (aqi * 0.2)).toInt()
                }
            }
        } catch (_: Exception) {
            // Keep fallback values
        }

        try {
            val wxUrl = String.format(
                Locale.US,
                "https://api.open-meteo.com/v1/forecast?latitude=%.4f&longitude=%.4f&current=temperature_2m,relative_humidity_2m&timezone=auto",
                lat, lng
            )
            val wxConn = (URL(wxUrl).openConnection() as HttpURLConnection).apply {
                connectTimeout = 4000
                readTimeout = 4000
            }
            if (wxConn.responseCode == 200) {
                val wxBody = wxConn.inputStream.bufferedReader().use { it.readText() }
                val cur = JSONObject(wxBody).optJSONObject("current")
                if (cur != null) {
                    val vTemp = cur.optDouble("temperature_2m", temp.toDouble())
                    val vHum = cur.optDouble("relative_humidity_2m", hum.toDouble())
                    if (!vTemp.isNaN()) temp = kotlin.math.round(vTemp).toInt()
                    if (!vHum.isNaN()) hum = kotlin.math.round(vHum).toInt()
                }
            }
        } catch (_: Exception) {
            // Keep fallback weather
        }

        return StationData(name, exactPlace, kannada, lat, lng, aqi, status, pm25, pm10, co2, no2, temp, hum)
    }

    private fun computeCpcbAqi(
        pm25: Double,
        pm10: Double,
        no2: Double,
        coPpm: Double,
        so2: Double,
        o3: Double,
        fallbackAqi: Double
    ): Int {
        fun subIndex(v: Double, bps: List<DoubleArray>): Double {
            if (v <= 0.0) return 0.0
            for (bp in bps) {
                if (v <= bp[1]) {
                    return ((bp[3] - bp[2]) / (bp[1] - bp[0])) * (v - bp[0]) + bp[2]
                }
            }
            return bps.last()[3]
        }

        val iPm25 = subIndex(pm25, listOf(
            doubleArrayOf(0.0, 30.0, 0.0, 50.0),
            doubleArrayOf(30.0, 60.0, 51.0, 100.0),
            doubleArrayOf(60.0, 90.0, 101.0, 200.0),
            doubleArrayOf(90.0, 120.0, 201.0, 300.0),
            doubleArrayOf(120.0, 250.0, 301.0, 400.0),
            doubleArrayOf(250.0, 500.0, 401.0, 500.0)
        ))
        val iPm10 = subIndex(pm10, listOf(
            doubleArrayOf(0.0, 50.0, 0.0, 50.0),
            doubleArrayOf(50.0, 100.0, 51.0, 100.0),
            doubleArrayOf(100.0, 250.0, 101.0, 200.0),
            doubleArrayOf(250.0, 350.0, 201.0, 300.0),
            doubleArrayOf(350.0, 430.0, 301.0, 400.0),
            doubleArrayOf(430.0, 600.0, 401.0, 500.0)
        ))
        val iNo2 = subIndex(no2, listOf(
            doubleArrayOf(0.0, 40.0, 0.0, 50.0),
            doubleArrayOf(40.0, 80.0, 51.0, 100.0),
            doubleArrayOf(80.0, 180.0, 101.0, 200.0),
            doubleArrayOf(180.0, 280.0, 201.0, 300.0),
            doubleArrayOf(280.0, 400.0, 301.0, 400.0),
            doubleArrayOf(400.0, 800.0, 401.0, 500.0)
        ))
        val coMg = coPpm * 1.145
        val iCo = subIndex(coMg, listOf(
            doubleArrayOf(0.0, 1.0, 0.0, 50.0),
            doubleArrayOf(1.0, 2.0, 51.0, 100.0),
            doubleArrayOf(2.0, 10.0, 101.0, 200.0),
            doubleArrayOf(10.0, 17.0, 201.0, 300.0),
            doubleArrayOf(17.0, 34.0, 301.0, 400.0),
            doubleArrayOf(34.0, 50.0, 401.0, 500.0)
        ))
        val iSo2 = subIndex(so2, listOf(
            doubleArrayOf(0.0, 40.0, 0.0, 50.0),
            doubleArrayOf(40.0, 80.0, 51.0, 100.0),
            doubleArrayOf(80.0, 380.0, 101.0, 200.0),
            doubleArrayOf(380.0, 800.0, 201.0, 300.0)
        ))
        val iO3 = subIndex(o3, listOf(
            doubleArrayOf(0.0, 50.0, 0.0, 50.0),
            doubleArrayOf(50.0, 100.0, 51.0, 100.0),
            doubleArrayOf(100.0, 168.0, 101.0, 200.0),
            doubleArrayOf(168.0, 208.0, 201.0, 300.0)
        ))
        val best = maxOf(iPm25, iPm10, iNo2, iCo, iSo2, iO3)
        return kotlin.math.round(if (best > 0.0) best else fallbackAqi).toInt().coerceAtLeast(1)
    }

    private fun hideKeyboard() {
        val imm = requireContext().getSystemService(Context.INPUT_METHOD_SERVICE) as InputMethodManager
        imm.hideSoftInputFromWindow(etSearch.windowToken, 0)
    }

    private fun escapeJs(str: String): String {
        return str.replace("'", "\\'")
    }

    inner class AndroidMapBridge {
        @JavascriptInterface
        fun onStationSelected(name: String, exactPlace: String, aqi: Int, status: String, pm25: Int, pm10: Int, co2: Int, no2: Int, temp: Int, hum: Int) {
            mainHandler.post {
                val station = StationData(name, exactPlace, "", 0.0, 0.0, aqi, status, pm25, pm10, co2, no2, temp, hum)
                updateBottomCard(station)
            }
            val matched = bangaloreStations.firstOrNull { it.name.equals(name, ignoreCase = true) }
            if (matched != null) {
                executor.execute {
                    val live = fetchLiveStationData(matched.name, matched.exactPlace, matched.kannada, matched.lat, matched.lng, matched)
                    mainHandler.post {
                        if (isAdded) {
                            updateBottomCard(live)
                            webviewMap.evaluateJavascript("document.getElementById('calloutAqi').innerText = ${live.aqi}; document.getElementById('calloutStatus').innerText = '${escapeJs(live.status)}';", null)
                        }
                    }
                }
            }
        }
    }

    /**
     * Builds Leaflet map HTML using Google Maps Road Tiles.
     * - NO API KEY REQUIRED
     * - NO "API KEY REQUIRED" WATERMARK
     * - Features fixed-dimension speech bubbles so text and leaf icons never get distorted
     * - Shows the exact name of the place in the bubble
     */
    private fun buildLeafletHtml(): String = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no"/>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
  * { box-sizing: border-box; }
  body, html { margin: 0; padding: 0; width: 100%; height: 100%; overflow: hidden; background: #E0F2FE; }
  #map { width: 100%; height: 100%; }

  .leaflet-control-zoom { display: none !important; }
  .leaflet-control-attribution { font-size: 8px; opacity: 0.7; }

  /* ── 1. USER LOCATION PULSING RADAR ── */
  .user-pulse-container {
    position: relative;
    width: 28px;
    height: 28px;
  }
  .user-pulse-radar {
    position: absolute;
    width: 28px;
    height: 28px;
    border-radius: 50%;
    background: rgba(37, 99, 235, 0.35);
    animation: pulse-ring 2s infinite ease-out;
  }
  .user-pulse-core {
    position: absolute;
    top: 5px;
    left: 5px;
    width: 18px;
    height: 18px;
    border-radius: 50%;
    background: #2563EB;
    border: 3.5px solid #FFFFFF;
    box-shadow: 0 3px 8px rgba(0, 0, 0, 0.35);
  }
  @keyframes pulse-ring {
    0% { transform: scale(0.6); opacity: 1; }
    100% { transform: scale(2.2); opacity: 0; }
  }

  /* ── 2. CALLOUT SPEECH BUBBLE (FIXED 210px x 52px, ZERO DISTORTION) ── */
  .callout-div-icon {
    background: transparent !important;
    border: none !important;
  }
  .user-bubble {
    position: relative;
    width: 210px;
    height: 52px;
    background: #FFFFFF;
    border: 1.8px solid #C8E5F9;
    border-radius: 26px;
    box-shadow: 0 4px 14px rgba(11, 32, 70, 0.15);
    display: flex;
    align-items: center;
    padding: 0 12px 0 8px;
  }
  .user-bubble-leaf {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: #DCFCE7;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    margin-right: 8px;
    flex-shrink: 0;
  }
  .user-bubble-body {
    display: flex;
    flex-direction: column;
    justify-content: center;
    overflow: hidden;
  }
  .user-bubble-title {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    font-size: 13px;
    font-weight: 700;
    color: #0B2046;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    line-height: 1.2;
  }
  .user-bubble-sub {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    font-size: 11.5px;
    font-weight: 600;
    color: #15803D;
    line-height: 1.2;
    margin-top: 2px;
  }
  .user-bubble-arrow {
    position: absolute;
    bottom: -9px;
    left: 50%;
    transform: translateX(-50%);
    width: 0;
    height: 0;
    border-left: 9px solid transparent;
    border-right: 9px solid transparent;
    border-top: 9px solid #FFFFFF;
  }

  /* ── 3. MASTER TEARDROP AQI STATION PIN ── */
  .aqi-pin-wrapper {
    position: relative;
    display: flex;
    flex-direction: column;
    align-items: center;
    cursor: pointer;
  }
  .aqi-teardrop {
    width: 44px;
    height: 48px;
    border-radius: 50% 50% 50% 0;
    transform: rotate(-45deg);
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.28);
    border: 2.5px solid #FFFFFF;
    position: relative;
  }
  .aqi-teardrop-content {
    transform: rotate(45deg);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    color: #FFFFFF;
  }
  .aqi-pin-number {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    font-size: 15px;
    font-weight: 800;
    line-height: 1;
    text-shadow: 0 1px 2px rgba(0,0,0,0.3);
  }
  .aqi-pin-leaf {
    font-size: 9px;
    line-height: 1;
    margin-top: 1px;
    opacity: 0.95;
  }
  .aqi-pin-label {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    font-size: 11px;
    font-weight: 700;
    color: #0B2046;
    background: rgba(255, 255, 255, 0.92);
    padding: 2px 7px;
    border-radius: 6px;
    margin-top: 3px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.12);
    white-space: nowrap;
    text-align: center;
  }
</style>
</head>
<body>
<div id="map"></div>

<script>
  // Initialise Leaflet map centered on Bengaluru
  var map = L.map('map', {
    center: [12.9716, 77.5946],
    zoom: 12,
    zoomControl: false
  });

  // Layer 1: Google Maps Road Tiles (NO API KEY REQUIRED, ZERO WATERMARK)
  var googleRoads = L.tileLayer('https://mt{s}.google.com/vt/lyrs=m&x={x}&y={y}&z={z}', {
    subdomains: '0123',
    maxZoom: 20,
    attribution: '© Google Maps'
  }).addTo(map);

  // Layer 2: Satellite Imagery Tile Layer
  var satelliteLayer = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', {
    attribution: '© Esri',
    maxZoom: 18
  });

  var currentLayer = 'street';
  function toggleTileLayer() {
    if (currentLayer === 'street') {
      map.removeLayer(googleRoads);
      satelliteLayer.addTo(map);
      currentLayer = 'satellite';
    } else {
      map.removeLayer(satelliteLayer);
      googleRoads.addTo(map);
      currentLayer = 'street';
    }
  }

  // ── USER LOCATION PULSE PIN ──
  var userLocationIcon = L.divIcon({
    className: '',
    html: '<div class="user-pulse-container"><div class="user-pulse-radar"></div><div class="user-pulse-core"></div></div>',
    iconSize: [28, 28],
    iconAnchor: [14, 14]
  });

  var userMarker = L.marker([12.9716, 77.5946], { icon: userLocationIcon }).addTo(map);

  // User Location Callout Speech Bubble (Fixed 210px x 52px, Anchor: 105px, 64px)
  var calloutIcon = L.divIcon({
    className: 'callout-div-icon',
    html: '<div class="user-bubble">' +
            '<div class="user-bubble-leaf">🍃</div>' +
            '<div class="user-bubble-body">' +
              '<div class="user-bubble-title" id="calloutTitle">Bengaluru, Karnataka</div>' +
              '<div class="user-bubble-sub">AQI: <strong id="calloutAqi">52</strong> • <span id="calloutStatus">Good</span></div>' +
            '</div>' +
            '<div class="user-bubble-arrow"></div>' +
          '</div>',
    iconSize: [210, 52],
    iconAnchor: [105, 64]
  });

  var calloutMarker = L.marker([12.9716, 77.5946], { icon: calloutIcon }).addTo(map);

  // ── ENVIRONMENTAL STATIONS (PINS MATCHING MASTER SCREENSHOT) ──
  function getPinColor(aqi) {
    if (aqi <= 50) return '#16A34A';   // Green (Good)
    if (aqi <= 100) return '#EAB308';  // Yellow (Satisfactory)
    if (aqi <= 200) return '#EA580C';  // Orange (Moderate)
    return '#DC2626';                  // Red (Poor/Severe)
  }

  function createStationPin(name, exactPlace, kannada, lat, lng, aqi, status, pm25, pm10, co2, no2, temp, hum) {
    var color = getPinColor(aqi);
    var html = '<div class="aqi-pin-wrapper">' +
                 '<div class="aqi-teardrop" style="background:' + color + ';">' +
                   '<div class="aqi-teardrop-content">' +
                     '<div class="aqi-pin-number">' + aqi + '</div>' +
                     '<div class="aqi-pin-leaf">🍃</div>' +
                   '</div>' +
                 '</div>' +
                 '<div class="aqi-pin-label">' + name + '<br><small style="color:#64748B">' + kannada + '</small></div>' +
               '</div>';

    var icon = L.divIcon({
      className: '',
      html: html,
      iconSize: [50, 68],
      iconAnchor: [25, 48]
    });

    var marker = L.marker([lat, lng], { icon: icon }).addTo(map);
    marker.on('click', function() {
      // Update Callout with EXACT PLACE NAME
      document.getElementById('calloutTitle').innerText = exactPlace;
      document.getElementById('calloutAqi').innerText = aqi;
      document.getElementById('calloutStatus').innerText = status;
      calloutMarker.setLatLng([lat, lng]);

      // Notify Android Native UI
      if (window.AndroidBridge && window.AndroidBridge.onStationSelected) {
        window.AndroidBridge.onStationSelected(name, exactPlace, aqi, status, pm25, pm10, co2, no2, temp, hum);
      }
    });
    return marker;
  }

  // Pre-configured stations matching master design
  createStationPin('Yelahanka', 'Yelahanka, Bengaluru', 'ಯಲಹಂಕ', 13.1007, 77.5963, 38, 'Good', 12, 14, 405, 18, 20, 90);
  createStationPin('Hoskote', 'Hoskote, Bengaluru', 'ಹೊಸಕೋಟೆ', 13.0712, 77.7981, 125, 'Moderate', 38, 45, 440, 32, 23, 85);
  createStationPin('Koramangala', 'Koramangala, Bengaluru', 'ಕೋರಮಂಗಲ', 12.9352, 77.6245, 42, 'Good', 14, 16, 412, 22, 21, 91);
  createStationPin('City Center', 'Majestic, Bengaluru', 'ಮೆಜೆಸ್ಟಿಕ್', 12.9767, 77.5713, 68, 'Satisfactory', 22, 25, 428, 28, 22, 88);
  createStationPin('Industrial Area', 'Bommasandra, Bengaluru', 'ಬೊಮ್ಮಸಂದ್ರ', 12.9105, 77.6845, 156, 'Poor', 58, 64, 465, 48, 24, 82);
  createStationPin('Hebbal', 'Hebbal, Bengaluru', 'ಹೆಬ್ಬಾಳ', 13.0358, 77.5970, 54, 'Satisfactory', 18, 21, 420, 24, 21, 89);
  createStationPin('Whitefield', 'Whitefield, Bengaluru', 'ವೈಟ್‌ಫೀಲ್ಡ್', 12.9698, 77.7500, 48, 'Good', 16, 18, 415, 20, 22, 87);

  // ── SEARCH & FLYTO FUNCTIONALITY ──
  function flyToLocation(exactPlace, lat, lng, aqi, status) {
    map.flyTo([lat, lng], 13.5, {
      animate: true,
      duration: 1.5
    });

    userMarker.setLatLng([lat, lng]);
    calloutMarker.setLatLng([lat, lng]);

    document.getElementById('calloutTitle').innerText = exactPlace;
    document.getElementById('calloutAqi').innerText = aqi;
    document.getElementById('calloutStatus').innerText = status;
  }
</script>
</body>
</html>
""".trimIndent()

    override fun onDestroyView() {
        activeLocationListener?.let {
            val lm = context?.getSystemService(Context.LOCATION_SERVICE) as? LocationManager
            lm?.removeUpdates(it)
        }
        locationTimeoutRunnable?.let { mainHandler.removeCallbacks(it) }
        webviewMap.destroy()
        super.onDestroyView()
    }
}
