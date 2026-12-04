package com.ecopulse.app

import android.content.Context
import android.content.res.ColorStateList
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.graphics.Path
import android.graphics.RectF
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.ImageView
import android.widget.LinearLayout
import android.widget.PopupMenu
import android.widget.TextView
import androidx.core.content.ContextCompat
import androidx.core.view.WindowInsetsControllerCompat
import androidx.fragment.app.Fragment
import androidx.navigation.fragment.findNavController
import com.github.mikephil.charting.animation.ChartAnimator
import com.github.mikephil.charting.charts.BarChart
import com.github.mikephil.charting.charts.PieChart
import com.github.mikephil.charting.components.XAxis
import com.github.mikephil.charting.components.YAxis
import com.github.mikephil.charting.data.BarData
import com.github.mikephil.charting.data.BarDataSet
import com.github.mikephil.charting.data.BarEntry
import com.github.mikephil.charting.data.PieData
import com.github.mikephil.charting.data.PieDataSet
import com.github.mikephil.charting.data.PieEntry
import com.github.mikephil.charting.formatter.ValueFormatter
import com.github.mikephil.charting.interfaces.dataprovider.BarDataProvider
import com.github.mikephil.charting.interfaces.datasets.IBarDataSet
import com.github.mikephil.charting.renderer.BarChartRenderer
import com.github.mikephil.charting.renderer.XAxisRenderer
import com.github.mikephil.charting.utils.MPPointF
import com.github.mikephil.charting.utils.Transformer
import com.github.mikephil.charting.utils.Utils
import com.github.mikephil.charting.utils.ViewPortHandler
import com.google.android.material.dialog.MaterialAlertDialogBuilder
import okhttp3.OkHttpClient
import okhttp3.Request
import org.json.JSONArray
import org.json.JSONObject
import java.text.NumberFormat
import java.text.SimpleDateFormat
import java.util.Locale
import java.util.concurrent.TimeUnit
import kotlin.math.ceil
import kotlin.math.max
import kotlin.math.roundToInt

class HistoryFragment : Fragment() {

    private var BASE_URL = "https://pollution-monitoring-system-3svs.onrender.com"

    private val handler = Handler(Looper.getMainLooper())
    private val httpClient = OkHttpClient.Builder()
        .connectTimeout(8, TimeUnit.SECONDS)
        .readTimeout(10, TimeUnit.SECONDS)
        .build()

    // Tabs & Views
    private lateinit var tabAqiHistory: LinearLayout
    private lateinit var tabStatistics: LinearLayout
    private lateinit var ivTabHistory: ImageView
    private lateinit var tvTabHistory: TextView
    private lateinit var ivTabStats: ImageView
    private lateinit var tvTabStats: TextView
    private lateinit var layoutHistoryView: LinearLayout
    private lateinit var layoutStatisticsView: LinearLayout

    // Header
    private var tvNotificationBadge: TextView? = null

    // Summary Cards
    private lateinit var tvSummaryAvgAqi: TextView
    private lateinit var tvSummaryAvgLabel: TextView
    private lateinit var tvSummaryTotalChecks: TextView
    private lateinit var tvSummaryWeeklyChange: TextView

    // Trend Chart
    private lateinit var tvTrendHeaderTitle: TextView
    private lateinit var layoutPeriodSelector: LinearLayout
    private lateinit var tvPeriodLabel: TextView
    private lateinit var barChartTrend: BarChart
    private lateinit var tvTrendEmpty: TextView

    // Recent Records
    private lateinit var tvRecordsCountBadge: TextView
    private lateinit var llRecentRecords: LinearLayout

    // Statistics Tab Views
    private lateinit var tvStatsTotalRecords: TextView
    private lateinit var tvStatsAvgAqi: TextView
    private lateinit var tvStatsRange: TextView
    private lateinit var pieChartStats: PieChart
    private lateinit var llStatsBreakdown: LinearLayout
    private lateinit var tvStatPm25: TextView
    private lateinit var tvStatCo2: TextView
    private lateinit var tvStatTemp: TextView
    private lateinit var tvStatHum: TextView

    private var selectedDays = 7
    private var showingHistoryTab = true

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        return inflater.inflate(R.layout.fragment_history, container, false)
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        applyStatusBarColor()
        bindViews(view)
        setupHeaderInteractions(view)
        setupTabSwitcher()
        setupPeriodSelector()
        configureBarChartStyle()

        loadDatabaseAndRender()
        syncRemoteHistory()
    }

    override fun onResume() {
        super.onResume()
        applyStatusBarColor()
        loadDatabaseAndRender()
        syncRemoteHistory()
    }

    override fun onDestroyView() {
        super.onDestroyView()
        handler.removeCallbacksAndMessages(null)
    }

    private fun applyStatusBarColor() {
        activity?.window?.let { window ->
            context?.let { ctx ->
                window.statusBarColor = ContextCompat.getColor(ctx, R.color.bg_home_lightblue)
                WindowInsetsControllerCompat(window, window.decorView).isAppearanceLightStatusBars = true
            }
        }
    }

    private fun bindViews(view: View) {
        tvNotificationBadge = view.findViewById(R.id.tv_notification_badge_history)

        tabAqiHistory = view.findViewById(R.id.tab_aqi_history)
        tabStatistics = view.findViewById(R.id.tab_statistics)
        ivTabHistory = view.findViewById(R.id.iv_tab_history)
        tvTabHistory = view.findViewById(R.id.tv_tab_history)
        ivTabStats = view.findViewById(R.id.iv_tab_stats)
        tvTabStats = view.findViewById(R.id.tv_tab_stats)
        layoutHistoryView = view.findViewById(R.id.layout_history_view)
        layoutStatisticsView = view.findViewById(R.id.layout_statistics_view)

        tvSummaryAvgAqi = view.findViewById(R.id.tv_summary_avg_aqi)
        tvSummaryAvgLabel = view.findViewById(R.id.tv_summary_avg_label)
        tvSummaryTotalChecks = view.findViewById(R.id.tv_summary_total_checks)
        tvSummaryWeeklyChange = view.findViewById(R.id.tv_summary_weekly_change)

        tvTrendHeaderTitle = view.findViewById(R.id.tv_trend_header_title)
        layoutPeriodSelector = view.findViewById(R.id.layout_period_selector)
        tvPeriodLabel = view.findViewById(R.id.tv_period_label)
        barChartTrend = view.findViewById(R.id.bar_chart_history_trend)
        tvTrendEmpty = view.findViewById(R.id.tv_trend_empty)

        tvRecordsCountBadge = view.findViewById(R.id.tv_records_count_badge)
        llRecentRecords = view.findViewById(R.id.ll_recent_records)

        tvStatsTotalRecords = view.findViewById(R.id.tv_stats_total_records)
        tvStatsAvgAqi = view.findViewById(R.id.tv_stats_avg_aqi)
        tvStatsRange = view.findViewById(R.id.tv_stats_range)
        pieChartStats = view.findViewById(R.id.pie_chart_stats)
        llStatsBreakdown = view.findViewById(R.id.ll_stats_breakdown)
        tvStatPm25 = view.findViewById(R.id.tv_stat_pm25)
        tvStatCo2 = view.findViewById(R.id.tv_stat_co2)
        tvStatTemp = view.findViewById(R.id.tv_stat_temp)
        tvStatHum = view.findViewById(R.id.tv_stat_hum)
    }

    private fun setupHeaderInteractions(view: View) {
        view.findViewById<View>(R.id.iv_menu_drawer_history)?.setOnClickListener {
            try {
                findNavController().navigate(R.id.profileFragment)
            } catch (_: Exception) {
            }
        }

        view.findViewById<View>(R.id.iv_bell_history)?.setOnClickListener {
            try {
                AqiAlertManager.markAllRead(context)
                tvNotificationBadge?.visibility = View.GONE
                findNavController().navigate(R.id.alertsFragment)
            } catch (_: Exception) {
            }
        }
    }

    private fun setupTabSwitcher() {
        tabAqiHistory.setOnClickListener {
            if (!showingHistoryTab) {
                showingHistoryTab = true
                applyTabVisuals()
            }
        }
        tabStatistics.setOnClickListener {
            if (showingHistoryTab) {
                showingHistoryTab = false
                applyTabVisuals()
            }
        }
        applyTabVisuals()
    }

    private fun applyTabVisuals() {
        val activeColor = Color.WHITE
        val inactiveColor = Color.parseColor("#0B2046")

        if (showingHistoryTab) {
            tabAqiHistory.setBackgroundResource(R.drawable.bg_history_tab_active)
            ivTabHistory.imageTintList = ColorStateList.valueOf(activeColor)
            tvTabHistory.setTextColor(activeColor)

            tabStatistics.setBackgroundColor(Color.TRANSPARENT)
            ivTabStats.imageTintList = ColorStateList.valueOf(inactiveColor)
            tvTabStats.setTextColor(inactiveColor)

            layoutHistoryView.visibility = View.VISIBLE
            layoutStatisticsView.visibility = View.GONE
        } else {
            tabStatistics.setBackgroundResource(R.drawable.bg_history_tab_active)
            ivTabStats.imageTintList = ColorStateList.valueOf(activeColor)
            tvTabStats.setTextColor(activeColor)

            tabAqiHistory.setBackgroundColor(Color.TRANSPARENT)
            ivTabHistory.imageTintList = ColorStateList.valueOf(inactiveColor)
            tvTabHistory.setTextColor(inactiveColor)

            layoutHistoryView.visibility = View.GONE
            layoutStatisticsView.visibility = View.VISIBLE
        }
    }

    private fun setupPeriodSelector() {
        layoutPeriodSelector.setOnClickListener { anchor ->
            val ctx = context ?: return@setOnClickListener
            val popup = PopupMenu(ctx, anchor)
            popup.menu.add(0, 7, 0, "Last 7 Days")
            popup.menu.add(0, 14, 1, "Last 14 Days")
            popup.menu.add(0, 20, 2, "Last 20 Days")
            popup.setOnMenuItemClickListener { item ->
                if (selectedDays != item.itemId) {
                    selectedDays = item.itemId
                    tvPeriodLabel.text = "${selectedDays} Days \u25BC"
                    tvTrendHeaderTitle.text = "AQI Trend \u2013 Last $selectedDays Days"
                    loadDatabaseAndRender()
                }
                true
            }
            popup.show()
        }
    }

    private fun configureBarChartStyle() {
        barChartTrend.apply {
            description.isEnabled = false
            legend.isEnabled = false
            setTouchEnabled(true)
            isDragEnabled = false
            setScaleEnabled(false)
            setPinchZoom(false)
            setDrawGridBackground(false)
            setDrawBarShadow(false)
            setDrawValueAboveBar(true)
            setFitBars(true)
            extraTopOffset = 14f
            extraBottomOffset = 22f
            extraLeftOffset = 2f
            extraRightOffset = 6f

            // Rounded top corners for bars matching the reference UI
            renderer = RoundedTopBarChartRenderer(this, animator, viewPortHandler, 10f)
            setXAxisRenderer(
                MultilineXAxisRenderer(
                    viewPortHandler,
                    xAxis,
                    getTransformer(YAxis.AxisDependency.LEFT)
                )
            )

            xAxis.apply {
                position = XAxis.XAxisPosition.BOTTOM
                granularity = 1f
                isGranularityEnabled = true
                setDrawGridLines(true)
                gridColor = Color.parseColor("#E2E8F0")
                gridLineWidth = 0.8f
                setDrawAxisLine(true)
                axisLineColor = Color.parseColor("#94A3B8")
                axisLineWidth = 1f
                textColor = Color.parseColor("#0B2046")
                textSize = 10f
                yOffset = 6f
            }

            axisLeft.apply {
                axisMinimum = 0f
                setDrawGridLines(true)
                gridColor = Color.parseColor("#E2E8F0")
                gridLineWidth = 0.8f
                setDrawAxisLine(true)
                axisLineColor = Color.parseColor("#94A3B8")
                axisLineWidth = 1f
                textColor = Color.parseColor("#0B2046")
                textSize = 11f
            }

            axisRight.isEnabled = false
        }
    }

    private fun loadDatabaseAndRender() {
        val ctx = context?.applicationContext ?: return
        val days = selectedDays

        Thread {
            val db = AqiHistoryDbHelper.getInstance(ctx)
            val summary = db.getSummaryMetrics(days)
            val dailyAggs = db.getDailyAggregates(days)
            val recentRecords = db.getDailyRecentRecords(20)
            val overallStats = db.getOverallStatistics()

            handler.post {
                if (!isAdded || view == null) return@post
                bindSummaryCards(summary, days)
                bindTrendChart(dailyAggs, days)
                bindRecentRecords(recentRecords, summary.totalDbRecords)
                bindNotificationBadge(recentRecords.firstOrNull())
                bindStatisticsTab(overallStats)
            }
        }.start()
    }

    private fun syncRemoteHistory() {
        val ctx = context?.applicationContext ?: return
        Thread {
            val db = AqiHistoryDbHelper.getInstance(ctx)
            var updated = false
            try {
                val req = Request.Builder()
                    .url("$BASE_URL/api/reading/history?limit=200")
                    .get()
                    .build()
                httpClient.newCall(req).execute().use { resp ->
                    if (resp.isSuccessful) {
                        val body = resp.body?.string() ?: ""
                        if (body.trimStart().startsWith("[")) {
                            val arr = JSONArray(body)
                            db.mergeRemoteHistory(arr)
                            updated = true
                        }
                    }
                }
            } catch (_: Exception) {
                // Backend unreachable or sleeping: continue to Open-Meteo 20-day backfill
            }

            // Fill any missing dates in the rolling 20-day window from Open-Meteo (matching web dashboard)
            if (db.getDistinctDateCountLast20Days() < 20) {
                try {
                    val prefs = ctx.getSharedPreferences("ecopulse_prefs", Context.MODE_PRIVATE)
                    val savedLat = prefs.getFloat("saved_lat", 0f).toDouble()
                    val savedLon = prefs.getFloat("saved_lon", 0f).toDouble()
                    val lat = if (savedLat != 0.0) savedLat else 12.9716
                    val lon = if (savedLon != 0.0) savedLon else 77.5946

                    val aqUrl = String.format(
                        Locale.US,
                        "https://air-quality-api.open-meteo.com/v1/air-quality?latitude=%.4f&longitude=%.4f&hourly=pm2_5,pm10,carbon_monoxide,nitrogen_dioxide,sulphur_dioxide,ozone,us_aqi&past_days=20&forecast_days=1&timezone=auto",
                        lat, lon
                    )
                    val wxUrl = String.format(
                        Locale.US,
                        "https://api.open-meteo.com/v1/forecast?latitude=%.4f&longitude=%.4f&hourly=temperature_2m,relative_humidity_2m&past_days=20&forecast_days=1&timezone=auto",
                        lat, lon
                    )

                    val aqBody = httpClient.newCall(Request.Builder().url(aqUrl).get().build()).execute().use { r ->
                        if (r.isSuccessful) r.body?.string() else null
                    }
                    val wxBody = try {
                        httpClient.newCall(Request.Builder().url(wxUrl).get().build()).execute().use { r ->
                            if (r.isSuccessful) r.body?.string() else null
                        }
                    } catch (_: Exception) {
                        null
                    }

                    if (!aqBody.isNullOrBlank()) {
                        val aqJson = JSONObject(aqBody).optJSONObject("hourly")
                        val wxJson = if (!wxBody.isNullOrBlank()) JSONObject(wxBody).optJSONObject("hourly") else null
                        val times = aqJson?.optJSONArray("time")
                        if (times != null && times.length() > 0) {
                            val pm25Arr = aqJson.optJSONArray("pm2_5")
                            val pm10Arr = aqJson.optJSONArray("pm10")
                            val coArr = aqJson.optJSONArray("carbon_monoxide")
                            val no2Arr = aqJson.optJSONArray("nitrogen_dioxide")
                            val so2Arr = aqJson.optJSONArray("sulphur_dioxide")
                            val o3Arr = aqJson.optJSONArray("ozone")
                            val usAqiArr = aqJson.optJSONArray("us_aqi")
                            val tempArr = wxJson?.optJSONArray("temperature_2m")
                            val humArr = wxJson?.optJSONArray("relative_humidity_2m")

                            val omArray = JSONArray()
                            val seenDates = HashSet<String>()
                            for (i in (times.length() - 1) downTo 0) {
                                if (omArray.length() >= 20) break
                                val ts = times.optString(i, "")
                                if (ts.length < 10) continue
                                val dateKey = ts.substring(0, 10)
                                if (seenDates.contains(dateKey)) continue

                                val pm25 = pm25Arr?.optDouble(i, 0.0) ?: 0.0
                                val pm10 = pm10Arr?.optDouble(i, 0.0) ?: 0.0
                                val no2 = no2Arr?.optDouble(i, 0.0) ?: 0.0
                                val so2 = so2Arr?.optDouble(i, 0.0) ?: 0.0
                                val o3 = o3Arr?.optDouble(i, 0.0) ?: 0.0
                                val coUg = coArr?.optDouble(i, 400.0) ?: 400.0
                                val coPpm = max(0.1, (coUg / 1145.0))
                                val usAqi = usAqiArr?.optDouble(i, 42.0) ?: 42.0
                                if (pm25 == 0.0 && pm10 == 0.0 && usAqi == 0.0) continue

                                seenDates.add(dateKey)
                                val aqi = computeCpcbAqi(pm25, pm10, no2, coPpm, so2, o3, usAqi)
                                val co2 = 405.0 + (coPpm * 25.0) + (no2 * 0.35) + (aqi * 0.2)
                                val temp = tempArr?.optDouble(i, 26.0) ?: 26.0
                                val hum = humArr?.optDouble(i, 62.0) ?: 62.0

                                val obj = JSONObject().apply {
                                    put("timestamp", ts)
                                    put("co", String.format(Locale.US, "%.2f", coPpm).toDouble())
                                    put("co2", String.format(Locale.US, "%.1f", co2).toDouble())
                                    put("pm25", pm25)
                                    put("temp", if (temp.isNaN()) 26.0 else temp)
                                    put("hum", if (hum.isNaN()) 62.0 else hum)
                                    put("aqi", aqi)
                                    put("aqi_category", AqiHistoryDbHelper.styleForAqi(aqi).label)
                                    put("latitude", lat)
                                    put("longitude", lon)
                                }
                                omArray.put(obj)
                            }
                            if (omArray.length() > 0) {
                                db.mergeRemoteHistory(omArray, skipIfDateExists = true)
                                updated = true
                            }
                        }
                    }
                } catch (_: Exception) {
                    // Offline: local DB continues serving
                }
            }

            if (updated) {
                handler.post {
                    if (isAdded && view != null) {
                        loadDatabaseAndRender()
                    }
                }
            }
        }.start()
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

        val iPm25 = subIndex(
            pm25,
            listOf(
                doubleArrayOf(0.0, 30.0, 0.0, 50.0),
                doubleArrayOf(30.0, 60.0, 51.0, 100.0),
                doubleArrayOf(60.0, 90.0, 101.0, 200.0),
                doubleArrayOf(90.0, 120.0, 201.0, 300.0),
                doubleArrayOf(120.0, 250.0, 301.0, 400.0),
                doubleArrayOf(250.0, 500.0, 401.0, 500.0)
            )
        )
        val iPm10 = subIndex(
            pm10,
            listOf(
                doubleArrayOf(0.0, 50.0, 0.0, 50.0),
                doubleArrayOf(50.0, 100.0, 51.0, 100.0),
                doubleArrayOf(100.0, 250.0, 101.0, 200.0),
                doubleArrayOf(250.0, 350.0, 201.0, 300.0),
                doubleArrayOf(350.0, 430.0, 301.0, 400.0),
                doubleArrayOf(430.0, 600.0, 401.0, 500.0)
            )
        )
        val iNo2 = subIndex(
            no2,
            listOf(
                doubleArrayOf(0.0, 40.0, 0.0, 50.0),
                doubleArrayOf(40.0, 80.0, 51.0, 100.0),
                doubleArrayOf(80.0, 180.0, 101.0, 200.0),
                doubleArrayOf(180.0, 280.0, 201.0, 300.0),
                doubleArrayOf(280.0, 400.0, 301.0, 400.0),
                doubleArrayOf(400.0, 800.0, 401.0, 500.0)
            )
        )
        val coMg = coPpm * 1.145
        val iCo = subIndex(
            coMg,
            listOf(
                doubleArrayOf(0.0, 1.0, 0.0, 50.0),
                doubleArrayOf(1.0, 2.0, 51.0, 100.0),
                doubleArrayOf(2.0, 10.0, 101.0, 200.0),
                doubleArrayOf(10.0, 17.0, 201.0, 300.0),
                doubleArrayOf(17.0, 34.0, 301.0, 400.0),
                doubleArrayOf(34.0, 50.0, 401.0, 500.0)
            )
        )
        val iSo2 = subIndex(
            so2,
            listOf(
                doubleArrayOf(0.0, 40.0, 0.0, 50.0),
                doubleArrayOf(40.0, 80.0, 51.0, 100.0),
                doubleArrayOf(80.0, 380.0, 101.0, 200.0),
                doubleArrayOf(380.0, 800.0, 201.0, 300.0)
            )
        )
        val iO3 = subIndex(
            o3,
            listOf(
                doubleArrayOf(0.0, 50.0, 0.0, 50.0),
                doubleArrayOf(50.0, 100.0, 51.0, 100.0),
                doubleArrayOf(100.0, 168.0, 101.0, 200.0),
                doubleArrayOf(168.0, 208.0, 201.0, 300.0)
            )
        )
        val best = maxOf(iPm25, iPm10, iNo2, iCo, iSo2, iO3)
        return (if (best > 0.0) best else fallbackAqi).roundToInt().coerceAtLeast(1)
    }

    private fun bindSummaryCards(summary: AqiHistoryDbHelper.SummaryMetrics, days: Int) {
        tvSummaryAvgAqi.text = if (summary.avgAqi > 0) summary.avgAqi.toString() else "--"
        tvSummaryAvgLabel.text = "Avg AQI\n(Last $days Days)"
        tvSummaryTotalChecks.text = NumberFormat.getIntegerInstance().format(summary.totalChecks)

        val pct = summary.weeklyChangePct
        tvSummaryWeeklyChange.text = when {
            pct == null -> "N/A"
            pct > 0 -> "+$pct%"
            else -> "$pct%"
        }
    }

    private fun bindTrendChart(dailyAggs: List<AqiHistoryDbHelper.DailyAggregate>, days: Int) {
        if (dailyAggs.isEmpty()) {
            barChartTrend.visibility = View.GONE
            tvTrendEmpty.visibility = View.VISIBLE
            return
        }

        barChartTrend.visibility = View.VISIBLE
        tvTrendEmpty.visibility = View.GONE

        val entries = ArrayList<BarEntry>(dailyAggs.size)
        val barColors = ArrayList<Int>(dailyAggs.size)
        val xLabels = ArrayList<String>(dailyAggs.size)

        val isoFmt = SimpleDateFormat("yyyy-MM-dd", Locale.US)
        val outCompact = SimpleDateFormat("MMM d\n(EEE)", Locale.US)
        val outShort = SimpleDateFormat("M/d", Locale.US)

        var maxBarVal = 0f
        for (i in dailyAggs.indices) {
            val agg = dailyAggs[i]
            val valF = agg.avgAqi.toFloat()
            maxBarVal = max(maxBarVal, valF)
            entries.add(BarEntry(i.toFloat(), valF))
            barColors.add(AqiHistoryDbHelper.styleForAqi(agg.avgAqi).barColor)

            val parsedDate = try {
                isoFmt.parse(agg.dateIso)
            } catch (_: Exception) {
                null
            }
            val label = when {
                parsedDate == null -> agg.dateIso.takeLast(5)
                days <= 7 -> outCompact.format(parsedDate)
                else -> outShort.format(parsedDate)
            }
            xLabels.add(label)
        }

        val yMax = max(150f, ceil((maxBarVal + 20f) / 50f) * 50f)
        barChartTrend.axisLeft.apply {
            axisMaximum = yMax
            setLabelCount(4, true)
        }

        barChartTrend.xAxis.apply {
            labelCount = if (days <= 7) dailyAggs.size else minOf(7, dailyAggs.size)
            textSize = if (days <= 7) 10f else 9f
            valueFormatter = object : ValueFormatter() {
                override fun getFormattedValue(value: Float): String {
                    val idx = value.roundToInt()
                    return if (idx in xLabels.indices) xLabels[idx] else ""
                }
            }
        }

        val dataSet = BarDataSet(entries, "Daily Avg AQI").apply {
            colors = barColors
            setDrawValues(days <= 14)
            valueTextColor = Color.parseColor("#0B2046")
            valueTextSize = 11.5f
            valueFormatter = object : ValueFormatter() {
                override fun getFormattedValue(value: Float): String {
                    return value.roundToInt().toString()
                }
            }
        }

        val barData = BarData(dataSet).apply {
            barWidth = when {
                dailyAggs.size <= 7 -> 0.56f
                dailyAggs.size <= 14 -> 0.65f
                else -> 0.72f
            }
        }

        barChartTrend.data = barData
        barChartTrend.animateY(450)
        barChartTrend.invalidate()
    }

    private fun bindRecentRecords(
        records: List<AqiHistoryDbHelper.AqiRecord>,
        totalDbRecords: Int
    ) {
        val ctx = context ?: return
        val db = AqiHistoryDbHelper.getInstance(ctx)

        tvRecordsCountBadge.text = "${NumberFormat.getIntegerInstance().format(totalDbRecords)} DB"
        llRecentRecords.removeAllViews()

        if (records.isEmpty()) {
            val emptyTv = TextView(ctx).apply {
                text = "No AQI records stored yet."
                setTextColor(Color.parseColor("#475569"))
                textSize = 13.5f
                setPadding(12, 24, 12, 24)
            }
            llRecentRecords.addView(emptyTv)
            return
        }

        val inflater = LayoutInflater.from(ctx)
        val dateFmt = SimpleDateFormat("MMM dd, yyyy", Locale.US)
        val subFmt = SimpleDateFormat("EEEE \u2022 hh:mm a", Locale.US)

        for (rec in records) {
            val itemView = inflater.inflate(R.layout.item_aqi_history_record, llRecentRecords, false)
            val style = AqiHistoryDbHelper.styleForAqi(rec.aqi)

            val tvAqi = itemView.findViewById<TextView>(R.id.tv_record_aqi)
            val tvDate = itemView.findViewById<TextView>(R.id.tv_record_date)
            val tvSub = itemView.findViewById<TextView>(R.id.tv_record_sub)
            val llBadge = itemView.findViewById<LinearLayout>(R.id.ll_record_badge)
            val tvCat = itemView.findViewById<TextView>(R.id.tv_record_category)

            tvAqi.text = rec.aqi.toString()
            tvAqi.backgroundTintList = ColorStateList.valueOf(style.circleColor)
            tvAqi.setTextColor(style.circleTextColor)

            val parsed = db.parseTimestamp(rec.timestamp)
            if (parsed != null) {
                tvDate.text = dateFmt.format(parsed)
                tvSub.text = subFmt.format(parsed)
            } else {
                tvDate.text = rec.timestamp.take(10)
                tvSub.text = rec.timestamp.drop(11).take(8)
            }

            llBadge.setBackgroundResource(style.pillBgRes)
            tvCat.text = style.label
            tvCat.setTextColor(style.pillTextColor)

            itemView.setOnClickListener {
                showRecordDetailDialog(rec, style.label, tvDate.text.toString(), tvSub.text.toString())
            }

            llRecentRecords.addView(itemView)
        }
    }

    private fun showRecordDetailDialog(
        rec: AqiHistoryDbHelper.AqiRecord,
        categoryLabel: String,
        formattedDate: String,
        formattedTime: String
    ) {
        val ctx = context ?: return
        val msg = StringBuilder()
            .append("Recorded: ").append(formattedDate).append(" (").append(formattedTime).append(")\n")
            .append("AQI: ").append(rec.aqi).append(" \u2014 ").append(categoryLabel).append("\n\n")
            .append(String.format(Locale.US, "PM2.5: %.1f \u00b5g/m\u00b3\n", rec.pm25))
            .append(String.format(Locale.US, "CO2: %.0f ppm\n", rec.co2))
            .append(String.format(Locale.US, "CO: %.2f ppm\n", rec.co))
            .append(String.format(Locale.US, "Temperature: %.1f \u00b0C\n", rec.temp))
            .append(String.format(Locale.US, "Humidity: %.0f%%\n", rec.hum))
            .append(String.format(Locale.US, "Coordinates: %.4f, %.4f", rec.latitude, rec.longitude))
            .toString()

        MaterialAlertDialogBuilder(ctx)
            .setTitle("AQI Reading #${rec.id}")
            .setMessage(msg)
            .setPositiveButton("Close", null)
            .show()
    }

    private fun bindNotificationBadge(latest: AqiHistoryDbHelper.AqiRecord?) {
        AqiAlertManager.updateBadgeView(context, tvNotificationBadge)
    }

    private fun bindStatisticsTab(stats: AqiHistoryDbHelper.OverallStats) {
        val ctx = context ?: return
        val numFmt = NumberFormat.getIntegerInstance()

        tvStatsTotalRecords.text = numFmt.format(stats.totalRecords)
        tvStatsAvgAqi.text = stats.avgAqi.toString()
        tvStatsRange.text = "${stats.minAqi} \u2013 ${stats.maxAqi}"

        tvStatPm25.text = String.format(Locale.US, "%.1f", stats.avgPm25)
        tvStatCo2.text = String.format(Locale.US, "%.0f ppm", stats.avgCo2)
        tvStatTemp.text = String.format(Locale.US, "%.1f\u00b0C", stats.avgTemp)
        tvStatHum.text = String.format(Locale.US, "%.0f%%", stats.avgHum)

        // PieChart breakdown of all DB readings
        val slices = listOf(
            Triple("Good (0-50)", stats.goodCount, Color.parseColor("#22C55E")),
            Triple("Satisfactory (51-100)", stats.satisfactoryCount, Color.parseColor("#EAB308")),
            Triple("Moderate (101-200)", stats.moderateCount, Color.parseColor("#F59E0B")),
            Triple("Poor (201-300)", stats.poorCount, Color.parseColor("#EF4444")),
            Triple("Severe (>300)", stats.severeCount, Color.parseColor("#991B1B"))
        ).filter { it.second > 0 }

        val entries = ArrayList<PieEntry>()
        val colors = ArrayList<Int>()
        for (slice in slices) {
            entries.add(PieEntry(slice.second.toFloat(), slice.first.substringBefore(" (")))
            colors.add(slice.third)
        }

        val pieSet = PieDataSet(entries, "Categories").apply {
            setColors(colors)
            valueTextColor = Color.WHITE
            valueTextSize = 11f
            sliceSpace = 2f
        }

        pieChartStats.apply {
            description.isEnabled = false
            legend.isEnabled = false
            setUsePercentValues(true)
            setDrawEntryLabels(false)
            isDrawHoleEnabled = true
            holeRadius = 50f
            transparentCircleRadius = 55f
            centerText = "All DB\n${numFmt.format(stats.totalRecords)}"
            setCenterTextSize(13f)
            setCenterTextColor(Color.parseColor("#0B2046"))
            data = PieData(pieSet).apply {
                setValueFormatter(object : ValueFormatter() {
                    override fun getFormattedValue(value: Float): String {
                        return if (value >= 5f) "${value.roundToInt()}%" else ""
                    }
                })
            }
            invalidate()
        }

        // Breakdown rows below pie chart
        llStatsBreakdown.removeAllViews()
        val total = max(1, stats.totalRecords).toDouble()
        for (slice in slices) {
            val row = LinearLayout(ctx).apply {
                orientation = LinearLayout.HORIZONTAL
                setPadding(6, 7, 6, 7)
            }
            val dot = View(ctx).apply {
                layoutParams = LinearLayout.LayoutParams(24, 24).apply {
                    rightMargin = 18
                    gravity = android.view.Gravity.CENTER_VERTICAL
                }
                setBackgroundResource(R.drawable.bg_circle_solid)
                backgroundTintList = ColorStateList.valueOf(slice.third)
            }
            val labelTv = TextView(ctx).apply {
                layoutParams = LinearLayout.LayoutParams(0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f)
                text = slice.first
                setTextColor(Color.parseColor("#0B2046"))
                textSize = 13f
            }
            val pct = (slice.second * 100.0 / total)
            val countTv = TextView(ctx).apply {
                text = String.format(Locale.US, "%s (%.1f%%)", numFmt.format(slice.second), pct)
                setTextColor(Color.parseColor("#334155"))
                textSize = 13f
                setTypeface(typeface, android.graphics.Typeface.BOLD)
            }
            row.addView(dot)
            row.addView(labelTv)
            row.addView(countTv)
            llStatsBreakdown.addView(row)
        }
    }

    /**
     * Custom BarChartRenderer drawing bars with rounded top corners and crisp flat bottoms.
     */
    private class RoundedTopBarChartRenderer(
        chart: BarDataProvider,
        animator: ChartAnimator,
        viewPortHandler: ViewPortHandler,
        private val cornerRadiusDp: Float
    ) : BarChartRenderer(chart, animator, viewPortHandler) {

        private val barRect = RectF()

        override fun drawDataSet(c: Canvas, dataSet: IBarDataSet, index: Int) {
            val trans = mChart.getTransformer(dataSet.axisDependency)
            mBarBorderPaint.color = dataSet.barBorderColor
            mBarBorderPaint.strokeWidth = Utils.convertDpToPixel(dataSet.barBorderWidth)

            val phaseX = mAnimator.phaseX
            val phaseY = mAnimator.phaseY

            val buffer = mBarBuffers[index]
            buffer.setPhases(phaseX, phaseY)
            buffer.setDataSet(index)
            buffer.setInverted(mChart.isInverted(dataSet.axisDependency))
            buffer.setBarWidth(mChart.barData.barWidth)
            buffer.feed(dataSet)

            trans.pointValuesToPixel(buffer.buffer)

            val isSingleColor = dataSet.colors.size == 1
            if (isSingleColor) {
                mRenderPaint.color = dataSet.color
            }

            val rPx = Utils.convertDpToPixel(cornerRadiusDp)
            val radii = floatArrayOf(rPx, rPx, rPx, rPx, 0f, 0f, 0f, 0f)

            var j = 0
            while (j < buffer.size()) {
                if (!mViewPortHandler.isInBoundsLeft(buffer.buffer[j + 2])) {
                    j += 4
                    continue
                }
                if (!mViewPortHandler.isInBoundsRight(buffer.buffer[j])) {
                    break
                }
                if (!isSingleColor) {
                    mRenderPaint.color = dataSet.getColor(j / 4)
                }

                barRect.set(
                    buffer.buffer[j],
                    buffer.buffer[j + 1],
                    buffer.buffer[j + 2],
                    buffer.buffer[j + 3]
                )
                val path = Path()
                path.addRoundRect(barRect, radii, Path.Direction.CW)
                c.drawPath(path, mRenderPaint)
                j += 4
            }
        }
    }

    /**
     * Custom XAxisRenderer supporting multi-line labels like "Oct 8\n(Thu)".
     */
    private class MultilineXAxisRenderer(
        viewPortHandler: ViewPortHandler,
        xAxis: XAxis,
        trans: Transformer
    ) : XAxisRenderer(viewPortHandler, xAxis, trans) {

        override fun drawLabel(
            c: Canvas,
            formattedLabel: String,
            x: Float,
            y: Float,
            anchor: MPPointF,
            angleDegrees: Float
        ) {
            val lines = formattedLabel.split("\n")
            val lineHeight = Utils.convertDpToPixel(13f)
            for (i in lines.indices) {
                val yOffset = y + i * lineHeight
                Utils.drawXAxisValue(c, lines[i], x, yOffset, mAxisLabelPaint, anchor, angleDegrees)
            }
        }
    }
}
