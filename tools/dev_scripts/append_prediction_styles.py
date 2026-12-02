import os

css_path = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\frontend\css\styles.css"

new_css = """
/* ==========================================================================
   AI FUTURE POLLUTION PREDICTION MODULE & EXACT APK UI STYLES
   ========================================================================== */

.prediction-screen-shell {
    max-width: 900px;
    margin: 0 auto;
    padding-bottom: 70px;
}

.prediction-header-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: #ffffff;
    border-radius: var(--radius-lg);
    padding: 16px 20px;
    margin-bottom: 16px;
    border: 1px solid var(--card-border);
    box-shadow: var(--shadow-sm);
}

.prediction-title-group {
    display: flex;
    align-items: center;
    gap: 12px;
}

.ai-brain-badge-icon {
    width: 44px;
    height: 44px;
    border-radius: 12px;
    background: linear-gradient(135deg, #1b5e20 0%, #2e7d32 100%);
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    box-shadow: 0 4px 12px rgba(46, 125, 50, 0.28);
}

.prediction-title-group h2 {
    font-size: 19px;
    font-weight: 800;
    color: #0f2419;
    margin: 0;
    letter-spacing: -0.3px;
}

.prediction-header-bar .header-action-icons {
    display: flex;
    align-items: center;
    gap: 10px;
}

.btn-icon-subtle {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    border: 1px solid #e2e8f0;
    background: #f8fafc;
    color: #475569;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    position: relative;
    transition: all 0.2s ease;
}

.btn-icon-subtle:hover {
    background: #e2e8f0;
    color: #1e293b;
}

.pulse-alert-dot {
    position: absolute;
    top: 7px;
    right: 7px;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #ef4444;
    border: 1.5px solid #ffffff;
}

/* Nav Tabs */
.prediction-nav-tabs {
    display: flex;
    gap: 8px;
    background: #ffffff;
    padding: 6px;
    border-radius: 14px;
    border: 1px solid var(--card-border);
    margin-bottom: 18px;
    overflow-x: auto;
}

.pred-tab {
    flex: 1;
    padding: 9px 14px;
    border-radius: 10px;
    border: none;
    background: transparent;
    color: #64748b;
    font-size: 13.5px;
    font-weight: 700;
    cursor: pointer;
    white-space: nowrap;
    transition: all 0.2s ease;
    text-align: center;
}

.pred-tab:hover {
    color: #1b5e20;
    background: #f1f8f3;
}

.pred-tab.active {
    background: #2e7d32;
    color: #ffffff;
    box-shadow: 0 3px 8px rgba(46, 125, 50, 0.25);
}

.pred-tab-content {
    display: none;
}

.pred-tab-content.active {
    display: block;
    animation: fadeIn 0.25s ease;
}

/* AQI Comparison 2-Cards Grid */
.aqi-comparison-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
    margin-bottom: 20px;
}

.aqi-summary-card {
    background: #ffffff;
    border-radius: 16px;
    padding: 20px;
    border: 1px solid #e2e8f0;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.04);
    display: flex;
    flex-direction: column;
    align-items: center;
    text-align: center;
}

.aqi-summary-card.current-aqi-card {
    border-top: 4px solid #22c55e;
}

.aqi-summary-card.predicted-aqi-card {
    border-top: 4px solid #eab308;
    background: #fffdf5;
}

.card-kicker {
    font-size: 13px;
    font-weight: 700;
    color: #64748b;
    margin-bottom: 6px;
}

.aqi-big-number {
    font-size: 46px;
    font-weight: 900;
    color: #166534;
    line-height: 1.1;
    margin-bottom: 8px;
    font-family: var(--font-main);
}

.aqi-big-number.text-amber {
    color: #854d0e;
}

.aqi-category-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 13px;
    font-weight: 800;
    padding: 5px 14px;
    border-radius: 20px;
}

.aqi-category-badge.cat-good {
    background: #dcfce7;
    color: #15803d;
}

.aqi-category-badge.cat-satisfactory {
    background: #fef9c3;
    color: #854d0e;
}

/* Prediction Periods List */
.pred-section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin: 22px 0 12px 0;
}

.pred-section-header h3 {
    font-size: 16px;
    font-weight: 800;
    color: #1e293b;
    margin: 0;
}

.pred-subtitle {
    font-size: 12px;
    font-weight: 600;
    color: #64748b;
}

.prediction-period-list {
    background: #ffffff;
    border-radius: 16px;
    border: 1px solid #e2e8f0;
    padding: 6px 14px;
    margin-bottom: 18px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.03);
}

.prediction-period-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 13px 4px;
    border-bottom: 1px solid #f1f5f9;
}

.prediction-period-item:last-child {
    border-bottom: none;
}

.period-icon-title {
    display: flex;
    align-items: center;
    gap: 12px;
}

.period-icon-title i {
    font-size: 16px;
    color: #2e7d32;
    width: 20px;
    text-align: center;
}

.period-name {
    font-size: 14px;
    font-weight: 700;
    color: #1e293b;
}

.period-value-group {
    display: flex;
    align-items: center;
    gap: 12px;
}

.period-range-val {
    font-size: 15px;
    font-weight: 800;
    color: #1e293b;
    font-family: var(--font-mono);
}

.aqi-dot {
    width: 12px;
    height: 12px;
    border-radius: 50%;
    display: inline-block;
}

.dot-green { background: #22c55e; }
.dot-yellow { background: #eab308; }
.dot-orange { background: #f97316; }
.dot-red { background: #ef4444; }
.dot-darkred { background: #991b1b; }

/* Pollution Warning Box */
.pollution-warning-box {
    background: #fef3c7;
    border: 1px solid #fde68a;
    border-radius: 14px;
    padding: 14px 16px;
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 20px;
}

.warning-icon-wrap {
    width: 36px;
    height: 36px;
    border-radius: 10px;
    background: #f59e0b;
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    flex-shrink: 0;
}

.warning-content {
    display: flex;
    flex-direction: column;
    font-size: 13px;
    color: #78350f;
    line-height: 1.4;
}

.warning-content strong {
    font-weight: 800;
    color: #92400e;
}

.warning-content span {
    font-size: 12px;
    color: #b45309;
}

/* Green Action Button */
.btn-green-pill-action {
    width: 100%;
    background: linear-gradient(135deg, #1b5e20 0%, #2e7d32 100%);
    color: #ffffff;
    border: none;
    border-radius: 14px;
    padding: 14px 20px;
    font-size: 15px;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    cursor: pointer;
    box-shadow: 0 4px 14px rgba(46, 125, 50, 0.3);
    transition: all 0.2s ease;
}

.btn-green-pill-action:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 18px rgba(46, 125, 50, 0.4);
}

/* Prediction Charts Screen Styles */
.chart-metric-chips {
    display: flex;
    gap: 8px;
    margin-bottom: 16px;
}

.chart-metric-chips .chip {
    padding: 8px 18px;
    border-radius: 20px;
    border: 1px solid #e2e8f0;
    background: #ffffff;
    color: #475569;
    font-size: 13px;
    font-weight: 700;
    cursor: pointer;
    transition: all 0.2s ease;
}

.chart-metric-chips .chip.active {
    background: #2e7d32;
    color: #ffffff;
    border-color: #2e7d32;
    box-shadow: 0 3px 8px rgba(46, 125, 50, 0.25);
}

.pred-chart-card {
    background: #ffffff;
    border-radius: 16px;
    border: 1px solid #e2e8f0;
    padding: 18px 20px;
    margin-bottom: 18px;
    box-shadow: 0 3px 10px rgba(0, 0, 0, 0.03);
}

.pred-chart-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 14px;
}

.pred-chart-header h4 {
    font-size: 15px;
    font-weight: 800;
    color: #1e293b;
    margin: 0;
}

.custom-chart-legend {
    display: flex;
    align-items: center;
    gap: 14px;
    font-size: 12px;
    font-weight: 700;
    color: #64748b;
}

.legend-item {
    display: flex;
    align-items: center;
    gap: 5px;
}

.legend-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
}

.legend-diamond {
    width: 8px;
    height: 8px;
    transform: rotate(45deg);
}

.legend-box {
    width: 10px;
    height: 10px;
    border-radius: 2px;
}

.bg-blue { background: #3b82f6; }
.bg-orange { background: #f97316; }
.bg-teal { background: #14b8a6; }
.bg-striped-orange {
    background: repeating-linear-gradient(45deg, #f97316, #f97316 2px, #fed7aa 2px, #fed7aa 5px);
}

/* Prediction Details: Good Air Ahead Banner */
.good-air-banner {
    background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
    border: 1px solid #a7f3d0;
    border-radius: 16px;
    padding: 18px 20px;
    display: flex;
    align-items: center;
    gap: 16px;
    margin-bottom: 18px;
}

.banner-leaf-icon {
    width: 52px;
    height: 52px;
    border-radius: 50%;
    background: #10b981;
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 26px;
    box-shadow: 0 4px 12px rgba(16, 185, 129, 0.35);
    flex-shrink: 0;
}

.banner-leaf-text h3 {
    font-size: 17px;
    font-weight: 800;
    color: #065f46;
    margin: 0 0 4px 0;
}

.banner-leaf-text p {
    font-size: 13px;
    color: #047857;
    margin: 0;
}

/* Forecast Table */
.forecast-table-card {
    background: #ffffff;
    border-radius: 16px;
    border: 1px solid #e2e8f0;
    padding: 18px;
    margin-bottom: 18px;
}

.forecast-table-card h4 {
    font-size: 15px;
    font-weight: 800;
    color: #1e293b;
    margin: 0 0 14px 0;
}

.styled-forecast-table {
    width: 100%;
    border-collapse: collapse;
}

.styled-forecast-table th {
    background: #f8fafc;
    color: #475569;
    font-weight: 800;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    padding: 10px 14px;
    border-bottom: 1.5px solid #e2e8f0;
    text-align: left;
}

.styled-forecast-table td {
    padding: 12px 14px;
    border-bottom: 1px solid #f1f5f9;
    font-size: 13.5px;
    color: #1e293b;
}

.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 12px;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 12px;
}

.pill-good { background: #dcfce7; color: #15803d; }
.pill-sat { background: #fef9c3; color: #854d0e; }
.pill-mod { background: #ffedd5; color: #c2410c; }
.pill-poor { background: #fee2e2; color: #b91c1c; }
.pill-vpoor { background: #fef2f2; color: #991b1b; }

/* Model Information Card */
.model-info-card {
    background: #ffffff;
    border-radius: 16px;
    border: 1px solid #e2e8f0;
    padding: 18px;
    margin-bottom: 18px;
}

.model-info-card h4 {
    font-size: 15px;
    font-weight: 800;
    color: #1e293b;
    margin: 0 0 14px 0;
}

.model-info-grid {
    display: flex;
    align-items: center;
    gap: 18px;
}

.model-brain-chip-icon {
    width: 50px;
    height: 50px;
    border-radius: 14px;
    background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%);
    color: #ffffff;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
    flex-shrink: 0;
    box-shadow: 0 4px 12px rgba(2, 132, 199, 0.3);
}

.model-info-meta {
    display: flex;
    flex-direction: column;
    gap: 6px;
    font-size: 13px;
}

.info-row {
    display: flex;
    gap: 6px;
}

.info-label {
    font-weight: 700;
    color: #475569;
    min-width: 95px;
}

.info-value {
    color: #1e293b;
    font-weight: 600;
}

/* Location Prediction Screen */
.location-search-wrap {
    display: flex;
    align-items: center;
    background: #ffffff;
    border: 1.5px solid #cbd5e1;
    border-radius: 14px;
    padding: 6px 14px;
    margin-bottom: 16px;
    box-shadow: var(--shadow-sm);
}

.search-leading-icon {
    color: #64748b;
    font-size: 16px;
    margin-right: 10px;
}

.location-search-wrap input {
    border: none;
    outline: none;
    flex: 1;
    font-size: 14px;
    font-weight: 600;
    color: #1e293b;
    background: transparent;
}

.btn-search-trigger {
    background: #2e7d32;
    color: #ffffff;
    border: none;
    width: 32px;
    height: 32px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
}

.location-map-preview-container {
    position: relative;
    border-radius: 14px;
    overflow: hidden;
    margin-bottom: 16px;
    border: 1px solid #cbd5e1;
}

.map-floating-callout {
    position: absolute;
    top: 20px;
    left: 50%;
    transform: translateX(-50%);
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 10px;
    padding: 6px 14px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
    display: flex;
    flex-direction: column;
    align-items: center;
    z-index: 1000;
}

.map-floating-callout strong {
    font-size: 13px;
    color: #0f172a;
}

.map-floating-callout span {
    font-size: 11px;
    color: #eab308;
    font-weight: 700;
}

.location-detail-card {
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 14px;
    background: #ffffff;
    border-radius: 14px;
    margin-bottom: 16px;
    border: 1px solid #e2e8f0;
}

.loc-thumb-wrap {
    width: 56px;
    height: 56px;
    border-radius: 10px;
    overflow: hidden;
    background: #f1f5f9;
}

.loc-thumb-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.loc-meta-text h3 {
    margin: 0;
    font-size: 16px;
    font-weight: 800;
    color: #1e293b;
}

.loc-meta-text span {
    font-size: 12.5px;
    color: #64748b;
    font-weight: 600;
}

.location-badge-results-list {
    display: flex;
    flex-direction: column;
    gap: 10px;
    margin-bottom: 20px;
}

.loc-badge-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 16px;
    border-radius: 12px;
    font-size: 13.5px;
    font-weight: 700;
    color: #1e293b;
}

.loc-badge-item i {
    margin-right: 8px;
    color: #2e7d32;
}

.badge-range-tag {
    font-size: 14.5px;
    font-family: var(--font-mono);
}

.badge-bg-lightgreen { background: #dcfce7; }
.badge-bg-yellow { background: #fef9c3; }
.badge-bg-peach { background: #ffedd5; }
.badge-bg-orange { background: #fed7aa; }
.badge-bg-lightred { background: #fee2e2; }

/* Historical Statistics 3-Cards Grid */
.statistics-3cards-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin-bottom: 20px;
}

.stat-bubble-card {
    border-radius: 16px;
    padding: 16px;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
}

.stat-bubble-card.bg-light-blue { background: #e0f2fe; }
.stat-bubble-card.bg-light-pink { background: #ffe4e6; }
.stat-bubble-card.bg-light-green { background: #dcfce7; }

.stat-bubble-card .stat-title {
    font-size: 12px;
    font-weight: 700;
    color: #475569;
    margin-bottom: 4px;
}

.stat-bubble-card .stat-number {
    font-size: 32px;
    font-weight: 900;
    font-family: var(--font-main);
    line-height: 1.1;
}

.stat-number.text-blue { color: #0284c7; }
.stat-number.text-red { color: #e11d48; }
.stat-number.text-green { color: #16a34a; }

/* Landscape Illustration */
.eco-landscape-illustration {
    border-radius: 16px;
    height: 120px;
    background: linear-gradient(180deg, #bae6fd 0%, #86efac 60%, #22c55e 100%);
    position: relative;
    overflow: hidden;
    display: flex;
    align-items: flex-end;
    justify-content: center;
    padding-bottom: 12px;
    box-shadow: 0 4px 14px rgba(34, 197, 94, 0.2);
}

.landscape-caption {
    background: rgba(255, 255, 255, 0.85);
    padding: 4px 14px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 800;
    color: #166534;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08);
}

/* Screen 8: High Pollution Alert Banner */
.high-pollution-alert-banner {
    background: #fef2f2;
    border: 1.5px solid #fecaca;
    border-radius: 18px;
    padding: 20px;
    margin-bottom: 20px;
    text-align: center;
}

.alert-triangle-big {
    width: 52px;
    height: 52px;
    border-radius: 50%;
    background: #ef4444;
    color: #ffffff;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 26px;
    margin-bottom: 12px;
    box-shadow: 0 4px 12px rgba(239, 68, 68, 0.35);
}

.high-pollution-alert-banner h3 {
    font-size: 19px;
    font-weight: 800;
    color: #991b1b;
    margin: 0 0 6px 0;
}

.high-pollution-alert-banner p {
    font-size: 14px;
    font-weight: 600;
    color: #b91c1c;
    margin: 0 0 16px 0;
}

.alert-precautions-title {
    font-size: 13px;
    font-weight: 800;
    color: #475569;
    text-align: left;
    margin-bottom: 10px;
}

.precautions-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
    text-align: left;
}

.precaution-item {
    display: flex;
    align-items: center;
    gap: 12px;
    background: #ffffff;
    padding: 10px 14px;
    border-radius: 10px;
    font-size: 13px;
    font-weight: 700;
    color: #1e293b;
    border: 1px solid #fee2e2;
}

.precaution-item i {
    width: 24px;
    color: #ef4444;
    text-align: center;
    font-size: 16px;
}

/* Fixed Mobile Bottom Navigation Bar */
.mobile-bottom-nav {
    display: none;
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    height: 64px;
    background: #ffffff;
    border-top: 1px solid #e2e8f0;
    box-shadow: 0 -4px 16px rgba(0, 0, 0, 0.06);
    z-index: 9999;
    justify-content: space-around;
    align-items: center;
}

.mobile-nav-btn {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    border: none;
    background: transparent;
    color: #64748b;
    font-size: 11px;
    font-weight: 700;
    gap: 4px;
    cursor: pointer;
    padding: 6px 12px;
    transition: all 0.2s ease;
}

.mobile-nav-btn i {
    font-size: 18px;
}

.mobile-nav-btn.active {
    color: #16a34a;
}

.mobile-nav-btn.active i {
    color: #16a34a;
    transform: scale(1.1);
}

@media (max-width: 992px) {
    .mobile-bottom-nav {
        display: flex;
    }
    .web-layout {
        padding-bottom: 70px;
    }
}
"""

with open(css_path, "a", encoding="utf-8") as f:
    f.write(new_css)
print("[+] Appended prediction styles successfully!")
