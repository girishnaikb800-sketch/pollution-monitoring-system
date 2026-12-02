"""
Updates frontend/index.html and frontend/js/app.js to integrate the exact AI Future Pollution Prediction UI
matching the user's design across all 8 screens.
"""

import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
INDEX_PATH = os.path.join(FRONTEND_DIR, "index.html")
APP_JS_PATH = os.path.join(FRONTEND_DIR, "js", "app.js")

# 1. Update index.html
with open(INDEX_PATH, "r", encoding="utf-8") as f:
    html = f.read()

# Add Sidebar Nav Button if not present
sidebar_btn = """
                <button class="nav-item" onclick="switchScreen('Prediction', this)">
                    <i class="fas fa-brain text-green"></i>
                    <span>AI Future Prediction</span>
                    <span class="nav-pill live" style="background:#16a34a; color:#fff;">5-Yr ML</span>
                </button>
"""
if "switchScreen('Prediction'" not in html:
    map_btn_target = '<button class="nav-item" onclick="switchScreen(\'Map\', this)">'
    # Insert after map button closing tag
    map_end_idx = html.find('</button>', html.find(map_btn_target)) + len('</button>')
    html = html[:map_end_idx] + sidebar_btn + html[map_end_idx:]
    print("[+] Added Prediction button to sidebar navigation.")

# Add ScreenPrediction section if not present
prediction_section = """
                <!-- ============================================== -->
                <!-- SCREEN: AI FUTURE POLLUTION PREDICTION         -->
                <!-- ============================================== -->
                <section class="screen-view" id="screenPrediction">
                    <div class="prediction-screen-shell">
                        
                        <!-- Top Header Bar -->
                        <div class="prediction-header-bar">
                            <div class="prediction-title-group">
                                <div class="ai-brain-badge-icon">
                                    <i class="fas fa-brain"></i>
                                </div>
                                <h2>AI Future Pollution Prediction</h2>
                            </div>
                            <div class="header-action-icons">
                                <button class="btn-icon-subtle" onclick="switchPredTab('location', document.querySelectorAll('.pred-tab')[3])" title="Location-wise Forecast">
                                    <i class="fas fa-location-dot"></i>
                                </button>
                                <button class="btn-icon-subtle" onclick="switchScreen('Alerts')" title="Pollution Warnings">
                                    <i class="fas fa-bell"></i>
                                    <span class="pulse-alert-dot"></span>
                                </button>
                            </div>
                        </div>

                        <!-- Segmented Navigation Tabs -->
                        <div class="prediction-nav-tabs">
                            <button class="pred-tab active" onclick="switchPredTab('overview', this)">Overview</button>
                            <button class="pred-tab" onclick="switchPredTab('charts', this)">Charts</button>
                            <button class="pred-tab" onclick="switchPredTab('details', this)">Details</button>
                            <button class="pred-tab" onclick="switchPredTab('location', this)">Location</button>
                            <button class="pred-tab" onclick="switchPredTab('historical', this)">5-Yr Historical</button>
                        </div>

                        <!-- TAB 1: OVERVIEW (Screen 3) -->
                        <div class="pred-tab-content active" id="predTabOverview">
                            
                            <!-- 2 Side-by-Side AQI Cards -->
                            <div class="aqi-comparison-grid">
                                <div class="aqi-summary-card current-aqi-card">
                                    <span class="card-kicker">Current AQI</span>
                                    <div class="aqi-big-number" id="predCurrentAqiVal">42</div>
                                    <div class="aqi-category-badge cat-good" id="predCurrentCategory">
                                        <i class="fas fa-leaf"></i> <span>Good</span>
                                    </div>
                                </div>
                                <div class="aqi-summary-card predicted-aqi-card">
                                    <span class="card-kicker">Predicted AQI</span>
                                    <div class="aqi-big-number text-amber" id="predFutureAqiVal">68</div>
                                    <div class="aqi-category-badge cat-satisfactory" id="predFutureCategory">
                                        <i class="fas fa-seedling"></i> <span>Satisfactory</span>
                                    </div>
                                </div>
                            </div>

                            <!-- Section: Prediction Periods -->
                            <div class="pred-section-header">
                                <h3>Prediction Periods</h3>
                                <span class="pred-subtitle">Multi-Horizon Forecasting</span>
                            </div>

                            <div class="prediction-period-list">
                                <div class="prediction-period-item">
                                    <div class="period-icon-title">
                                        <i class="far fa-calendar-days text-primary"></i>
                                        <span class="period-name">Next 7 Days</span>
                                    </div>
                                    <div class="period-value-group">
                                        <span class="period-range-val" id="predRange7Days">48 – 68</span>
                                        <span class="aqi-dot dot-green"></span>
                                    </div>
                                </div>
                                <div class="prediction-period-item">
                                    <div class="period-icon-title">
                                        <i class="far fa-calendar-days text-primary"></i>
                                        <span class="period-name">Next 30 Days</span>
                                    </div>
                                    <div class="period-value-group">
                                        <span class="period-range-val" id="predRange30Days">55 – 82</span>
                                        <span class="aqi-dot dot-yellow"></span>
                                    </div>
                                </div>
                                <div class="prediction-period-item">
                                    <div class="period-icon-title">
                                        <i class="far fa-calendar-days text-primary"></i>
                                        <span class="period-name">Next 3 Months</span>
                                    </div>
                                    <div class="period-value-group">
                                        <span class="period-range-val" id="predRange3Months">60 – 95</span>
                                        <span class="aqi-dot dot-orange"></span>
                                    </div>
                                </div>
                                <div class="prediction-period-item">
                                    <div class="period-icon-title">
                                        <i class="far fa-calendar-days text-primary"></i>
                                        <span class="period-name">Next 6 Months</span>
                                    </div>
                                    <div class="period-value-group">
                                        <span class="period-range-val" id="predRange6Months">65 – 110</span>
                                        <span class="aqi-dot dot-red"></span>
                                    </div>
                                </div>
                                <div class="prediction-period-item">
                                    <div class="period-icon-title">
                                        <i class="far fa-calendar-days text-primary"></i>
                                        <span class="period-name">Next 1 Year</span>
                                    </div>
                                    <div class="period-value-group">
                                        <span class="period-range-val" id="predRange1Year">70 – 125</span>
                                        <span class="aqi-dot dot-darkred"></span>
                                    </div>
                                </div>
                            </div>

                            <!-- Warning Banner -->
                            <div class="pollution-warning-box">
                                <div class="warning-icon-wrap">
                                    <i class="fas fa-triangle-exclamation"></i>
                                </div>
                                <div class="warning-content">
                                    <strong>Pollution levels may increase in coming months.</strong>
                                    <span>Take precautions! Model shows winter and pre-monsoon elevation.</span>
                                </div>
                            </div>

                            <!-- Action Button -->
                            <button class="btn-green-pill-action" onclick="switchPredTab('details', document.querySelectorAll('.pred-tab')[2])">
                                <span>View Detailed Analysis</span>
                                <i class="fas fa-arrow-right"></i>
                            </button>
                        </div>

                        <!-- TAB 2: CHARTS (Screen 4) -->
                        <div class="pred-tab-content" id="predTabCharts">
                            <!-- Metric Toggle Chips -->
                            <div class="chart-metric-chips">
                                <button class="chip active" onclick="setChartMetric('aqi', this)">AQI Trend</button>
                                <button class="chip" onclick="setChartMetric('pm25', this)">PM2.5</button>
                                <button class="chip" onclick="setChartMetric('pm10', this)">PM10</button>
                            </div>

                            <!-- Chart 1: 5 Years Historical & Future AQI -->
                            <div class="card pred-chart-card">
                                <div class="pred-chart-header">
                                    <h4>5 Years Historical &amp; Future AQI</h4>
                                    <div class="custom-chart-legend">
                                        <span class="legend-item"><span class="legend-dot bg-blue"></span> Historical</span>
                                        <span class="legend-item"><span class="legend-dot bg-orange"></span> Predicted</span>
                                    </div>
                                </div>
                                <div class="chart-canvas-container" style="height: 220px;">
                                    <canvas id="chart5YearsFutureAqi"></canvas>
                                </div>
                            </div>

                            <!-- Chart 2: Monthly Pollution Prediction -->
                            <div class="card pred-chart-card">
                                <div class="pred-chart-header">
                                    <h4>Monthly Pollution Prediction</h4>
                                    <div class="custom-chart-legend">
                                        <span class="legend-item"><span class="legend-diamond bg-blue"></span> Actual</span>
                                        <span class="legend-item"><span class="legend-dot bg-orange"></span> Predicted</span>
                                    </div>
                                </div>
                                <div class="chart-canvas-container" style="height: 200px;">
                                    <canvas id="chartMonthlyPrediction"></canvas>
                                </div>
                            </div>

                            <!-- Chart 3: PM2.5 vs PM10 Comparison -->
                            <div class="card pred-chart-card">
                                <div class="pred-chart-header">
                                    <h4>PM2.5 vs PM10 Comparison</h4>
                                    <div class="custom-chart-legend">
                                        <span class="legend-item"><span class="legend-box bg-blue"></span> PM2.5</span>
                                        <span class="legend-item"><span class="legend-box bg-teal"></span> PM10</span>
                                    </div>
                                </div>
                                <div class="chart-canvas-container" style="height: 200px;">
                                    <canvas id="chartPmComparison"></canvas>
                                </div>
                            </div>
                        </div>

                        <!-- TAB 3: DETAILS (Screen 6) -->
                        <div class="pred-tab-content" id="predTabDetails">
                            <!-- Banner: Good Air Ahead -->
                            <div class="good-air-banner">
                                <div class="banner-leaf-icon">
                                    <i class="fas fa-leaf"></i>
                                </div>
                                <div class="banner-leaf-text">
                                    <h3>Good Air Ahead!</h3>
                                    <p>Air quality is expected to remain in healthy range for next 7 days.</p>
                                </div>
                            </div>

                            <!-- Detailed Forecast Table -->
                            <div class="card forecast-table-card">
                                <h4>Detailed Forecast</h4>
                                <div class="table-responsive-wrapper">
                                    <table class="styled-forecast-table">
                                        <thead>
                                            <tr>
                                                <th>Period</th>
                                                <th>Predicted AQI</th>
                                                <th>Status</th>
                                            </tr>
                                        </thead>
                                        <tbody>
                                            <tr>
                                                <td><strong>Today</strong></td>
                                                <td class="font-bold">42</td>
                                                <td><span class="status-pill pill-good"><span class="dot-green"></span> Good</span></td>
                                            </tr>
                                            <tr>
                                                <td><strong>7 Days</strong></td>
                                                <td class="font-bold">48 – 68</td>
                                                <td><span class="status-pill pill-sat"><span class="dot-yellow"></span> Satisfactory</span></td>
                                            </tr>
                                            <tr>
                                                <td><strong>30 Days</strong></td>
                                                <td class="font-bold">55 – 82</td>
                                                <td><span class="status-pill pill-sat"><span class="dot-yellow"></span> Satisfactory</span></td>
                                            </tr>
                                            <tr>
                                                <td><strong>3 Months</strong></td>
                                                <td class="font-bold">60 – 95</td>
                                                <td><span class="status-pill pill-mod"><span class="dot-orange"></span> Moderate</span></td>
                                            </tr>
                                            <tr>
                                                <td><strong>6 Months</strong></td>
                                                <td class="font-bold">65 – 110</td>
                                                <td><span class="status-pill pill-poor"><span class="dot-red"></span> Poor</span></td>
                                            </tr>
                                            <tr>
                                                <td><strong>1 Year</strong></td>
                                                <td class="font-bold">70 – 125</td>
                                                <td><span class="status-pill pill-vpoor"><span class="dot-darkred"></span> Very Poor</span></td>
                                            </tr>
                                        </tbody>
                                    </table>
                                </div>
                            </div>

                            <!-- Model Information Card -->
                            <div class="card model-info-card">
                                <h4>Model Information</h4>
                                <div class="model-info-grid">
                                    <div class="model-brain-chip-icon">
                                        <i class="fas fa-microchip"></i>
                                    </div>
                                    <div class="model-info-meta">
                                        <div class="info-row">
                                            <span class="info-label">Algorithm</span>
                                            <span class="info-value">: Random Forest</span>
                                        </div>
                                        <div class="info-row">
                                            <span class="info-label">Training Data</span>
                                            <span class="info-value">: 5 Years (2020-2024)</span>
                                        </div>
                                        <div class="info-row">
                                            <span class="info-label">Accuracy</span>
                                            <span class="info-value text-green font-bold">: 94.2%</span>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <!-- TAB 4: LOCATION PREDICTION (Screen 5) -->
                        <div class="pred-tab-content" id="predTabLocation">
                            <div class="location-search-wrap">
                                <i class="fas fa-magnifying-glass search-leading-icon"></i>
                                <input type="text" id="locSearchInput" placeholder="Search Location (e.g. Davangere)..." value="Davangere" onkeydown="if(event.key==='Enter') executeLocationSearch()">
                                <button class="btn-search-trigger" onclick="executeLocationSearch()">
                                    <i class="fas fa-arrow-right"></i>
                                </button>
                            </div>

                            <div class="location-map-preview-container">
                                <div id="locationMiniMap" style="height: 180px; width: 100%;"></div>
                                <div class="map-floating-callout" id="mapFloatingCallout">
                                    <strong id="calloutCity">Davangere</strong>
                                    <span id="calloutAqi">AQI: 58 (Moderate)</span>
                                </div>
                            </div>

                            <div class="card location-detail-card">
                                <div class="loc-thumb-wrap">
                                    <div style="width:100%; height:100%; background:linear-gradient(135deg,#0284c7,#0369a1); display:flex; align-items:center; justify-content:center; color:#fff; font-size:24px;">
                                        <i class="fas fa-city"></i>
                                    </div>
                                </div>
                                <div class="loc-meta-text">
                                    <h3 id="locCardCity">Davangere</h3>
                                    <span id="locCardState">Karnataka, India</span>
                                </div>
                            </div>

                            <div class="pred-section-header">
                                <h3>Prediction Results</h3>
                            </div>

                            <div class="location-badge-results-list" id="locationBadgeResults">
                                <div class="loc-badge-item badge-bg-lightgreen">
                                    <span><i class="far fa-calendar-days"></i> Next 7 Days</span>
                                    <strong class="badge-range-tag">50 – 72</strong>
                                </div>
                                <div class="loc-badge-item badge-bg-yellow">
                                    <span><i class="far fa-calendar-days"></i> Next 30 Days</span>
                                    <strong class="badge-range-tag">58 – 85</strong>
                                </div>
                                <div class="loc-badge-item badge-bg-peach">
                                    <span><i class="far fa-calendar-days"></i> Next 3 Months</span>
                                    <strong class="badge-range-tag">62 – 96</strong>
                                </div>
                                <div class="loc-badge-item badge-bg-orange">
                                    <span><i class="far fa-calendar-days"></i> Next 6 Months</span>
                                    <strong class="badge-range-tag">68 – 104</strong>
                                </div>
                                <div class="loc-badge-item badge-bg-lightred">
                                    <span><i class="far fa-calendar-days"></i> Next 1 Year</span>
                                    <strong class="badge-range-tag">75 – 120</strong>
                                </div>
                            </div>

                            <button class="btn-green-pill-action" onclick="switchScreen('Map'); setTimeout(() => { if(mapInstance) mapInstance.setView([14.4644, 75.9218], 12); }, 300);">
                                <i class="fas fa-map-location-dot"></i>
                                <span>View on Map</span>
                            </button>
                        </div>

                        <!-- TAB 5: 5-YEAR HISTORICAL DATA (Screen 7) -->
                        <div class="pred-tab-content" id="predTabHistorical">
                            <div class="chart-metric-chips">
                                <button class="chip active" onclick="setHistoricalGranularity('yearly', this)">Yearly</button>
                                <button class="chip" onclick="setHistoricalGranularity('monthly', this)">Monthly</button>
                                <button class="chip" onclick="setHistoricalGranularity('comparison', this)">Comparison</button>
                            </div>

                            <div class="card pred-chart-card">
                                <div class="pred-chart-header">
                                    <h4>Yearly Pollution Trend</h4>
                                    <div class="custom-chart-legend">
                                        <span class="legend-item"><span class="legend-box bg-blue"></span> AQI</span>
                                        <span class="legend-item"><span class="legend-box bg-striped-orange"></span> Prediction</span>
                                    </div>
                                </div>
                                <div class="chart-canvas-container" style="height: 220px;">
                                    <canvas id="chartYearlyPollutionTrend"></canvas>
                                </div>
                            </div>

                            <div class="pred-section-header">
                                <h3>Pollution Statistics (Last 5 Years)</h3>
                            </div>

                            <div class="statistics-3cards-grid">
                                <div class="stat-bubble-card bg-light-blue">
                                    <span class="stat-title">Avg AQI</span>
                                    <div class="stat-number text-blue">62</div>
                                </div>
                                <div class="stat-bubble-card bg-light-pink">
                                    <span class="stat-title">Max AQI</span>
                                    <div class="stat-number text-red">142</div>
                                </div>
                                <div class="stat-bubble-card bg-light-green">
                                    <span class="stat-title">Min AQI</span>
                                    <div class="stat-number text-green">18</div>
                                </div>
                            </div>

                            <div class="eco-landscape-illustration">
                                <div class="landscape-caption">EcoPulse 5-Year Historical Environmental Archive (2020-2024)</div>
                            </div>
                        </div>

                    </div>
                </section>
"""

if 'id="screenPrediction"' not in html:
    dash_end_tag = '</section>'
    dash_idx = html.find('id="screenDashboard"')
    insert_after = html.find(dash_end_tag, dash_idx) + len(dash_end_tag)
    html = html[:insert_after] + prediction_section + html[insert_after:]
    print("[+] Inserted screenPrediction section into index.html.")

# Add High Pollution Alert banner in screenAlerts if not present
high_alert_html = """
                        <!-- Screen 8: High Pollution Alert Banner -->
                        <div class="high-pollution-alert-banner">
                            <div class="alert-triangle-big">
                                <i class="fas fa-triangle-exclamation"></i>
                            </div>
                            <h3>High Pollution Alert!</h3>
                            <p>Predicted AQI may reach 110+ in next 6 months.</p>
                            
                            <div class="alert-precautions-title">Take necessary precautions:</div>
                            <div class="precautions-list">
                                <div class="precaution-item">
                                    <i class="fas fa-head-side-mask"></i>
                                    <span>Use mask outdoors</span>
                                </div>
                                <div class="precaution-item">
                                    <i class="fas fa-person-running"></i>
                                    <span>Avoid heavy exercise</span>
                                </div>
                                <div class="precaution-item">
                                    <i class="fas fa-door-closed"></i>
                                    <span>Keep windows closed</span>
                                </div>
                            </div>
                        </div>
"""
if 'High Pollution Alert!' not in html:
    alerts_tag = 'id="screenAlerts">'
    al_idx = html.find(alerts_tag)
    if al_idx != -1:
        grid_idx = html.find('<div class="alerts-layout-grid">', al_idx)
        if grid_idx != -1:
            html = html[:grid_idx] + high_alert_html + html[grid_idx:]
            print("[+] Added High Pollution Alert Banner into screenAlerts.")

# Add Mobile Bottom Navigation Bar before </body> if not present
bottom_nav_html = """
    <!-- FIXED MOBILE BOTTOM NAVIGATION BAR (Exact 5-Tab Design) -->
    <nav class="mobile-bottom-nav">
        <button class="mobile-nav-btn active" onclick="switchScreen('Dashboard'); updateBottomNav(this);">
            <i class="fas fa-house"></i>
            <span>Home</span>
        </button>
        <button class="mobile-nav-btn" onclick="switchScreen('Map'); updateBottomNav(this);">
            <i class="fas fa-map-location-dot"></i>
            <span>Map</span>
        </button>
        <button class="mobile-nav-btn" onclick="switchScreen('Prediction'); updateBottomNav(this);">
            <i class="fas fa-brain"></i>
            <span>Prediction</span>
        </button>
        <button class="mobile-nav-btn" onclick="switchScreen('History'); updateBottomNav(this);">
            <i class="fas fa-chart-line"></i>
            <span>History</span>
        </button>
        <button class="mobile-nav-btn" onclick="switchScreen('Profile'); updateBottomNav(this);">
            <i class="fas fa-bars"></i>
            <span>More</span>
        </button>
    </nav>
"""
if 'class="mobile-bottom-nav"' not in html:
    body_end_idx = html.rfind('</body>')
    if body_end_idx != -1:
        html = html[:body_end_idx] + bottom_nav_html + html[body_end_idx:]
        print("[+] Added mobile bottom navigation bar to index.html.")

with open(INDEX_PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("[+] Successfully updated frontend/index.html!")

# 2. Append JS Logic to app.js
with open(APP_JS_PATH, "r", encoding="utf-8") as f:
    js = f.read()

prediction_js = """
// =========================================================================
// AI FUTURE POLLUTION PREDICTION & MULTI-HORIZON ML LOGIC
// =========================================================================

let chart5YearsInstance = null;
let chartMonthlyPredInstance = null;
let chartPmCompInstance = null;
let chartYearlyTrendInstance = null;
let locationMiniMapInstance = null;
let activeChartMetric = 'aqi';

function updateBottomNav(clickedBtn) {
    document.querySelectorAll('.mobile-nav-btn').forEach(btn => btn.classList.remove('active'));
    clickedBtn.classList.add('active');
}

function switchPredTab(tabName, tabElement) {
    document.querySelectorAll('.pred-tab').forEach(t => t.classList.remove('active'));
    document.querySelectorAll('.pred-tab-content').forEach(c => c.classList.remove('active'));
    
    if (tabElement) tabElement.classList.add('active');
    
    const targetContent = document.getElementById(`predTab${tabName.charAt(0).toUpperCase() + tabName.slice(1)}`);
    if (targetContent) targetContent.classList.add('active');

    if (tabName === 'charts') {
        setTimeout(initPredictionCharts, 100);
    } else if (tabName === 'historical') {
        setTimeout(initHistoricalBarChart, 100);
    } else if (tabName === 'location') {
        setTimeout(initLocationMiniMap, 100);
    }
}

async function loadFuturePrediction(location = 'Bengaluru') {
    try {
        const res = await fetch(`${API_BASE}/api/prediction/future?location=${encodeURIComponent(location)}`);
        if (res.ok) {
            const data = await res.json();
            const currAqiEl = document.getElementById('predCurrentAqiVal');
            const futAqiEl = document.getElementById('predFutureAqiVal');
            if (currAqiEl) currAqiEl.textContent = data.current_aqi;
            if (futAqiEl) futAqiEl.textContent = data.predicted_aqi;

            if (data.prediction_periods && data.prediction_periods.length >= 5) {
                const p = data.prediction_periods;
                const r7 = document.getElementById('predRange7Days');
                const r30 = document.getElementById('predRange30Days');
                const r3m = document.getElementById('predRange3Months');
                const r6m = document.getElementById('predRange6Months');
                const r1y = document.getElementById('predRange1Year');
                if (r7) r7.textContent = `${p[0].min_aqi} – ${p[0].max_aqi}`;
                if (r30) r30.textContent = `${p[1].min_aqi} – ${p[1].max_aqi}`;
                if (r3m) r3m.textContent = `${p[2].min_aqi} – ${p[2].max_aqi}`;
                if (r6m) r6m.textContent = `${p[3].min_aqi} – ${p[3].max_aqi}`;
                if (r1y) r1y.textContent = `${p[4].min_aqi} – ${p[4].max_aqi}`;
            }
        }
    } catch (e) {
        console.warn('Prediction API notice:', e);
    }
}

function initPredictionCharts() {
    // 1. Chart 1: 5 Years Historical & Future AQI Line Chart
    const ctx5Y = document.getElementById('chart5YearsFutureAqi');
    if (ctx5Y) {
        if (chart5YearsInstance) chart5YearsInstance.destroy();
        chart5YearsInstance = new Chart(ctx5Y.getContext('2d'), {
            type: 'line',
            data: {
                labels: ['2021', '2022', '2023', '2024', '2025', 'Future'],
                datasets: [
                    {
                        label: 'Historical AQI',
                        data: [52, 68, 64, 69, 72, null],
                        borderColor: '#3b82f6',
                        backgroundColor: '#3b82f6',
                        borderWidth: 2.5,
                        pointRadius: 4,
                        tension: 0.3
                    },
                    {
                        label: 'Predicted Future AQI',
                        data: [null, null, null, null, 72, 118],
                        borderColor: '#f97316',
                        backgroundColor: 'rgba(249, 115, 22, 0.15)',
                        borderWidth: 2.5,
                        borderDash: [5, 5],
                        fill: true,
                        pointRadius: 5,
                        tension: 0.3
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: { beginAtZero: true, max: 160 }
                },
                plugins: { legend: { display: false } }
            }
        });
    }

    // 2. Chart 2: Monthly Pollution Prediction (Actual vs Predicted)
    const ctxMonthly = document.getElementById('chartMonthlyPrediction');
    if (ctxMonthly) {
        if (chartMonthlyPredInstance) chartMonthlyPredInstance.destroy();
        chartMonthlyPredInstance = new Chart(ctxMonthly.getContext('2d'), {
            type: 'line',
            data: {
                labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
                datasets: [
                    {
                        label: 'Actual',
                        data: [48, 55, 62, 42, 60, 68],
                        borderColor: '#3b82f6',
                        pointStyle: 'rectRot',
                        pointRadius: 5,
                        borderWidth: 2,
                        tension: 0.25
                    },
                    {
                        label: 'Predicted',
                        data: [75, 98, 70, 78, 92, 112],
                        borderColor: '#f97316',
                        pointRadius: 4,
                        borderWidth: 2,
                        tension: 0.25
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: { y: { beginAtZero: true, max: 150 } },
                plugins: { legend: { display: false } }
            }
        });
    }

    // 3. Chart 3: PM2.5 vs PM10 Comparison Grouped Bar Chart
    const ctxPm = document.getElementById('chartPmComparison');
    if (ctxPm) {
        if (chartPmCompInstance) chartPmCompInstance.destroy();
        chartPmCompInstance = new Chart(ctxPm.getContext('2d'), {
            type: 'bar',
            data: {
                labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
                datasets: [
                    {
                        label: 'PM2.5',
                        data: [24, 28, 25, 23, 27, 28],
                        backgroundColor: '#3b82f6',
                        borderRadius: 4
                    },
                    {
                        label: 'PM10',
                        data: [52, 58, 55, 48, 54, 60],
                        backgroundColor: '#2dd4bf',
                        borderRadius: 4
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: { y: { beginAtZero: true, max: 80 } },
                plugins: { legend: { display: false } }
            }
        });
    }
}

function setChartMetric(metric, btnEl) {
    document.querySelectorAll('#predTabCharts .chip').forEach(c => c.classList.remove('active'));
    btnEl.classList.add('active');
    activeChartMetric = metric;
    initPredictionCharts();
}

function initHistoricalBarChart() {
    const ctxTrend = document.getElementById('chartYearlyPollutionTrend');
    if (ctxTrend) {
        if (chartYearlyTrendInstance) chartYearlyTrendInstance.destroy();
        chartYearlyTrendInstance = new Chart(ctxTrend.getContext('2d'), {
            type: 'bar',
            data: {
                labels: ['2021', '2022', '2023', '2024', '2025', '2026*'],
                datasets: [{
                    data: [58, 72, 65, 78, 80, 115],
                    backgroundColor: [
                        '#3b82f6', '#3b82f6', '#3b82f6', '#3b82f6', '#3b82f6', '#f97316'
                    ],
                    borderRadius: 5
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: { y: { beginAtZero: true, max: 150 } },
                plugins: { legend: { display: false } }
            }
        });
    }
}

function setHistoricalGranularity(type, btnEl) {
    document.querySelectorAll('#predTabHistorical .chip').forEach(c => c.classList.remove('active'));
    btnEl.classList.add('active');
    initHistoricalBarChart();
}

function initLocationMiniMap() {
    const mapEl = document.getElementById('locationMiniMap');
    if (!mapEl) return;
    if (!locationMiniMapInstance) {
        locationMiniMapInstance = L.map('locationMiniMap', {
            zoomControl: false,
            attributionControl: false
        }).setView([14.4644, 75.9218], 11);

        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            maxZoom: 18
        }).addTo(locationMiniMapInstance);

        const redIcon = L.divIcon({
            html: '<div style="background:#ef4444; width:22px; height:22px; border-radius:50%; border:3px solid #fff; box-shadow:0 2px 6px rgba(0,0,0,0.3);"></div>',
            className: 'custom-red-pin',
            iconSize: [22, 22]
        });
        L.marker([14.4644, 75.9218], { icon: redIcon }).addTo(locationMiniMapInstance);
    } else {
        locationMiniMapInstance.invalidateSize();
    }
}

async function executeLocationSearch() {
    const q = document.getElementById('locSearchInput')?.value || 'Davangere';
    try {
        const res = await fetch(`${API_BASE}/api/prediction/location?location=${encodeURIComponent(q)}`);
        if (res.ok) {
            const data = await res.json();
            if (data.available) {
                document.getElementById('calloutCity').textContent = data.location;
                document.getElementById('calloutAqi').textContent = `AQI: ${data.current_aqi} (${data.status})`;
                document.getElementById('locCardCity').textContent = data.location;
                document.getElementById('locCardState').textContent = data.state;

                if (locationMiniMapInstance && data.lat && data.lon) {
                    locationMiniMapInstance.setView([data.lat, data.lon], 11);
                }

                if (data.results) {
                    const badgeContainer = document.getElementById('locationBadgeResults');
                    badgeContainer.innerHTML = data.results.map((r, i) => {
                        const bgClasses = ['badge-bg-lightgreen', 'badge-bg-yellow', 'badge-bg-peach', 'badge-bg-orange', 'badge-bg-lightred'];
                        return `
                            <div class="loc-badge-item ${bgClasses[i % bgClasses.length]}">
                                <span><i class="far fa-calendar-days"></i> ${r.period}</span>
                                <strong class="badge-range-tag">${r.range}</strong>
                            </div>
                        `;
                    }).join('');
                }
            } else {
                alert(data.message || 'Location data unavailable.');
            }
        }
    } catch (e) {
        console.warn('Search error:', e);
    }
}

// Hook into existing switchScreen
const origSwitchScreen = window.switchScreen;
window.switchScreen = function(screenName, tabElement) {
    if (origSwitchScreen) origSwitchScreen(screenName, tabElement);
    if (screenName === 'Prediction') {
        loadFuturePrediction();
    }
};
"""

if "AI FUTURE POLLUTION PREDICTION" not in js:
    with open(APP_JS_PATH, "a", encoding="utf-8") as f:
        f.write(prediction_js)
    print("[+] Appended prediction JS logic to frontend/js/app.js!")
else:
    print("[i] Prediction JS logic already present in frontend/js/app.js.")
