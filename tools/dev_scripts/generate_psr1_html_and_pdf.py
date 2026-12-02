import os
import subprocess

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Progress Summary Report – 1 (PSR-1) | Acharya Institute of Technology</title>
<style>
  @page {
    size: A4;
    margin: 18mm 18mm 18mm 18mm;
  }
  body {
    font-family: 'Segoe UI', Arial, Helvetica, sans-serif;
    color: #1e293b;
    line-height: 1.45;
    background: #fff;
    font-size: 13px;
    margin: 0;
    padding: 0;
  }
  .header-container {
    text-align: center;
    border-bottom: 2.5px solid #ed7d31;
    padding-bottom: 12px;
    margin-bottom: 16px;
  }
  .inst-title {
    font-size: 19px;
    font-weight: 800;
    color: #153462;
    margin: 0;
    letter-spacing: 0.5px;
  }
  .inst-loc {
    font-size: 12px;
    color: #64748b;
    font-weight: 700;
    margin: 2px 0 4px 0;
  }
  .dept-title {
    font-size: 14px;
    font-weight: 800;
    color: #ed7d31;
    margin: 4px 0;
  }
  .report-title {
    font-size: 16px;
    font-weight: 800;
    color: #153462;
    margin: 6px 0 2px 0;
  }
  .report-subtitle {
    font-size: 11.5px;
    color: #475569;
    font-style: italic;
  }

  table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 14px;
    font-size: 12px;
  }
  th, td {
    border: 1px solid #cbd5e1;
    padding: 7px 10px;
    vertical-align: middle;
  }
  th {
    background-color: #153462;
    color: #ffffff;
    font-weight: 700;
    text-align: left;
  }
  .meta-table td:first-child {
    background-color: #f1f5f9;
    font-weight: 700;
    color: #153462;
    width: 32%;
  }
  .meta-table td:last-child {
    color: #1e293b;
    font-weight: 500;
  }
  .title-highlight {
    font-weight: 800;
    color: #153462;
  }

  .sig-row {
    display: flex;
    justify-content: space-between;
    margin: 40px 0 25px 0;
    font-size: 12px;
    font-weight: 700;
  }
  .sig-block {
    text-align: center;
    width: 42%;
    border-top: 1.5px solid #475569;
    padding-top: 8px;
  }

  .section-title {
    font-size: 13.5px;
    font-weight: 800;
    color: #153462;
    border-left: 4px solid #ed7d31;
    padding-left: 8px;
    margin: 18px 0 8px 0;
    text-transform: uppercase;
    letter-spacing: 0.3px;
  }

  .bullet-list {
    margin: 0 0 10px 0;
    padding-left: 18px;
  }
  .bullet-list li {
    margin-bottom: 6px;
    font-size: 12px;
    color: #334155;
    text-align: justify;
  }
  .bullet-list strong {
    color: #153462;
  }

  .badge-completed {
    color: #166534;
    font-weight: 800;
  }
  .badge-progress {
    color: #c2410c;
    font-weight: 800;
  }

  .image-container {
    text-align: center;
    margin: 12px 0 16px 0;
  }
  .image-container img {
    max-width: 95%;
    height: auto;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.06);
  }
  .caption {
    font-size: 11px;
    font-weight: 700;
    color: #153462;
    margin-top: 4px;
  }

  .remarks-box {
    border: 1.5px dashed #94a3b8;
    background: #f8fafc;
    border-radius: 4px;
    padding: 18px 20px;
    min-height: 180px;
    margin-bottom: 25px;
    position: relative;
  }
  .remarks-footer {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    margin-top: 130px;
    font-size: 12px;
    font-weight: 700;
    color: #1e293b;
  }

  .page-break {
    page-break-before: always;
  }
</style>
</head>
<body>

  <!-- Header -->
  <div class="header-container">
    <div class="inst-title">ACHARYA INSTITUTE OF TECHNOLOGY</div>
    <div class="inst-loc">Bengaluru, Karnataka</div>
    <div class="dept-title">DEPARTMENT OF MASTER OF COMPUTER APPLICATIONS</div>
    <div class="report-title">PROGRESS SUMMARY REPORT – 1 (PSR-1)</div>
    <div class="report-subtitle">Major Project Work &nbsp;|&nbsp; Final Year MCA &nbsp;|&nbsp; AY 2026-27</div>
  </div>

  <!-- Metadata Table -->
  <table class="meta-table">
    <tr>
      <td>Project Title</td>
      <td class="title-highlight">SMART MOBILE BASED ENVIRONMENTAL POLLUTION MONITORING SYSTEM</td>
    </tr>
    <tr>
      <td>Student Name</td>
      <td><strong>Girish Naik B</strong></td>
    </tr>
    <tr>
      <td>USN</td>
      <td><strong>1AY25MC017</strong></td>
    </tr>
    <tr>
      <td>Project Guide</td>
      <td><strong>Dr. / Prof. Pandikumar Sir</strong></td>
    </tr>
    <tr>
      <td>Review Number</td>
      <td>Review-1</td>
    </tr>
    <tr>
      <td>Date of Presentation</td>
      <td>12 October 2026</td>
    </tr>
    <tr>
      <td>Period Covered</td>
      <td>20 August 2026 to 12 October 2026</td>
    </tr>
  </table>

  <!-- Signatures Line -->
  <div class="sig-row">
    <div class="sig-block">Signature of the Student<br><span style="font-size:11px; font-weight:normal; color:#64748b;">(Girish Naik B)</span></div>
    <div class="sig-block">Signature of the Project Guide<br><span style="font-size:11px; font-weight:normal; color:#64748b;">(Dr. / Prof. Pandikumar Sir)</span></div>
  </div>

  <!-- Section 1 -->
  <div class="section-title">Section 1 – Objectives Status</div>
  <table>
    <thead>
      <tr>
        <th style="width:7%; text-align:center;">Obj.</th>
        <th style="width:48%;">Objective (abridged)</th>
        <th style="width:18%; text-align:center;">Status at Review-1 (% completion)</th>
        <th style="width:27%;">Remarks</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="text-align:center; font-weight:bold; color:#ed7d31;">O1</td>
        <td><strong>Multi-Source Data Ingestion:</strong> Ingest real-time global atmospheric telemetry from Open-Meteo Satellite Open API via auto-sync thread, alongside Physical ESP32 Node (MQ-135, MQ-7, DHT11) and Python IoT Simulator.</td>
        <td style="text-align:center;"><span class="badge-completed">100% Completed</span></td>
        <td>Verified; multi-channel streams ingesting into backend simultaneously.</td>
      </tr>
      <tr>
        <td style="text-align:center; font-weight:bold; color:#ed7d31;">O2</td>
        <td><strong>Edge AQI Calculation &amp; Standards Calibration:</strong> Implement sub-second computation of Air Quality Index based on Indian NAAQS break-point linear interpolation standards.</td>
        <td style="text-align:center;"><span class="badge-completed">100% Completed</span></td>
        <td>Operational; mathematical engine achieves error &lt; &plusmn;3% against benchmark tables.</td>
      </tr>
      <tr>
        <td style="text-align:center; font-weight:bold; color:#ed7d31;">O3</td>
        <td><strong>Dual Cloud-Edge Database Synchronization:</strong> Implement dual-write data engine connecting to Neon PostgreSQL Cloud (AWS Singapore Serverless) with local SQLite edge backup.</td>
        <td style="text-align:center;"><span class="badge-completed">95% Operational</span></td>
        <td>Primary SSL cloud write active with 4,000+ records committed; fallback verified.</td>
      </tr>
      <tr>
        <td style="text-align:center; font-weight:bold; color:#ed7d31;">O4</td>
        <td><strong>Cross-Platform Dashboard &amp; Android Mobile App:</strong> Develop responsive Web Dashboard and compiled Native Android APK with dynamic Wi-Fi IP resolver.</td>
        <td style="text-align:center;"><span class="badge-completed">90% Operational</span></td>
        <td>Web dashboard live at localhost:8000; EcoPulse_Pollution_Monitor.apk compiled.</td>
      </tr>
      <tr>
        <td style="text-align:center; font-weight:bold; color:#ed7d31;">O5</td>
        <td><strong>Safety Triggers, Diagnostics &amp; Analytics Studio:</strong> Deploy automated threshold health alerts (Safe/Moderate/Unhealthy) and multi-parameter CSV telemetry export.</td>
        <td style="text-align:center;"><span class="badge-progress">70% In Progress</span></td>
        <td>Health badges and CSV export active; 7-day longitudinal charts in progress for Review-2.</td>
      </tr>
    </tbody>
  </table>

  <!-- Section 2 -->
  <div class="section-title">Section 2 – Work Completed</div>
  <ul class="bullet-list">
    <li><strong>Literature &amp; Existing-System Study:</strong> Conducted a comprehensive survey of 5 recent peer-reviewed research works (2022–2024 IEEE, Elsevier, Springer). Identified core research gaps in existing systems: lack of integration with open satellite data, absence of local offline-to-cloud failover buffers, high hardware deployment costs ($500+), and lack of synchronized mobile + web geospatial maps.</li>
    <li><strong>Requirements Frozen:</strong> System requirements successfully frozen for Review-1. Completed functional specifications (FR1 to FR5: multi-source ingestion, dual-write persistence, API routing, cross-platform client visualization, IoT device fleet control) and non-functional specifications (sub-1.5s latency, SSL/TLS database encryption, 99.9% availability, and responsive Material Design).</li>
    <li><strong>System Design &amp; Database Schema:</strong> Finalized 4-tier system architecture: 1. <em>Data Sources</em> (Open-Meteo Satellite API, Physical ESP32 Node, IoT Simulator); 2. <em>Backend Layer</em> (FastAPI server.py, database.py); 3. <em>Database Storage</em> (Neon Cloud PostgreSQL AWS Singapore + SQLite backup); 4. <em>Client Applications</em> (Web Dashboard + Native Android APK). Formulated relational schema for 'readings' and 'iot_devices' tables.</li>
    <li><strong>Development Environment Set-up:</strong> Configured complete cross-platform environment: Python 3.12, FastAPI, Uvicorn, Apache Cordova, Android Studio SDK (API Level 34, Android 14), Node.js, and Neon Serverless PostgreSQL Cloud on AWS Singapore.</li>
    <li><strong>Git Repository Initialised:</strong> Active version control initialized on Git with full source tree branches (backend/, frontend/, simulator/, iot_firmware/, cordova_app/). Project Guide (Prof. Pandikumar Sir) access enabled.</li>
    <li><strong>Modules Prototyped:</strong> Prototyped and verified three complete working modules: (i) Ingestion pipeline auto-syncing Open-Meteo satellite feed every 15 minutes; (ii) Asynchronous REST API microservice with dual database persistence (4,000+ live records committed); (iii) Responsive Web Dashboard and standalone compiled Android APK (EcoPulse_Pollution_Monitor.apk) with dynamic IP resolution and Esri GIS map rendering.</li>
  </ul>

  <!-- Page Break for Clean Presentation -->
  <div class="page-break"></div>

  <!-- Section 3 -->
  <div class="section-title">Section 3 – Evidence</div>
  <div class="image-container">
    <img src="architecture_workflow.png" alt="Architecture Workflow">
    <div class="caption">Fig. 3.1: End-to-End System Architecture &amp; Telemetry Data Flow Workflow</div>
  </div>

  <div class="image-container">
    <img src="apk_ui_screens.jpg" alt="Android APK UI Interface">
    <div class="caption">Fig. 3.2: Native Android Mobile Application UI Interface (Splash/Login, Environmental Dashboard, Live Pollution Map, Alerts &amp; Notifications, History &amp; Analytics)</div>
  </div>

  <ul class="bullet-list">
    <li><strong>Fig. 3.3 – Backend REST Microservice &amp; Cloud Database Connectivity:</strong> Server running at http://127.0.0.1:8000. Verified active database status: Neon PostgreSQL Cloud cluster online (ep-soft-brook-b30hvtau-pooler.c-4.ap-southeast-1.aws.neon.tech), round-trip latency ~700 ms, over 4,000+ synchronized records committed.</li>
    <li><strong>Fig. 3.4 – Interactive Web Dashboard &amp; Esri GIS Station Heatmap:</strong> Web application (frontend/index.html) running with 5 real-time environmental dials (AQI: 42 Good, CO: 0.8 ppm, CO2: 421 ppm, Temp: 28.5°C, Hum: 62%), 24-hr multi-parameter Chart.js graphs, and live GPS-centered Leaflet map powered by high-speed enterprise ArcGIS/Esri World Street CDN tiles with zero watermarks.</li>
    <li><strong>Fig. 3.5 – Repository Commit History &amp; Code Tree:</strong> Git repository initialized with complete modular directory structure (backend/server.py, database.py; frontend/index.html, app.js; simulator/sensor_node.py; iot_firmware/esp32_sensor_node.ino; cordova_app/); over 25+ verified commit milestones.</li>
  </ul>

  <!-- Section 4 -->
  <div class="section-title">Section 4 – Deviations</div>
  <ul class="bullet-list">
    <li><strong>Deviation 1 (Map Tile Server Migration):</strong> Initial plan utilized CartoDB and OpenStreetMap France Humanitarian tile layers. However, CartoDB began requiring paid API keys (displaying diagonal watermarks), and OSM France volunteer servers imposed strict HTTP 403 firewall rate blocks against localhost and mobile WebViews.<br><em>Recovery Plan:</em> Successfully migrated to enterprise ArcGIS / Esri World Street Map CDN tiles (https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}). The Esri CDN provides 100% free, high-availability, zero-block, license-free mapping without API key requirements.</li>
    <li><strong>Deviation 2 (Incorporation of Open-Meteo Satellite Open-API):</strong> The initial proposal relied purely on physical sensor hardware, which suffered from geographic coverage limitations when deployed across large campus areas.<br><em>Recovery / Value-Add Plan:</em> Implemented an asynchronous background daemon thread assimilating global real-time atmospheric telemetry from the Open-Meteo Satellite Open API. This hybrid integration enhances accuracy and allows baseline sensor calibration without additional hardware expense.</li>
    <li><strong>Schedule Variance:</strong> No negative schedule slip occurred. The project is currently operating approximately 15% ahead of the expected 30% Review-1 milestone (~45% overall completion achieved).</li>
  </ul>

  <!-- Section 5 -->
  <div class="section-title">Section 5 – Risks and Blockers</div>
  <table>
    <thead>
      <tr>
        <th style="width:30%;">Identified Risk / Blocker</th>
        <th style="width:14%; text-align:center;">Impact Level</th>
        <th style="width:38%;">Mitigation Strategy</th>
        <th style="width:18%;">Support Needed</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Sensor Baseline Calibration Drift:</strong> MQ-135 and MQ-7 sensors drift under varying ambient humidity.</td>
        <td style="text-align:center; font-weight:bold; color:#d97706;">Medium</td>
        <td>Calibrate against Open-Meteo Satellite Open API baseline and implement software temperature/humidity correction curves.</td>
        <td>Faculty Guide review of calibration formulas.</td>
      </tr>
      <tr>
        <td><strong>Edge Wi-Fi Network Dropouts:</strong> Remote IoT nodes may experience intermittent network loss.</td>
        <td style="text-align:center; font-weight:bold; color:#dc2626;">High</td>
        <td>Implemented local SQLite fallback dual-write buffer; auto-reconciles records to Neon Cloud upon reconnection.</td>
        <td>Department Lab Wi-Fi network for stress testing.</td>
      </tr>
      <tr>
        <td><strong>Cloud Database Rate Limits &amp; Latency:</strong> High-frequency sampling across multiple sensor nodes.</td>
        <td style="text-align:center; font-weight:bold; color:#d97706;">Medium</td>
        <td>Asynchronous connection pooling (asyncpg) and batch insertions with 3-second client polling throttling.</td>
        <td>Guide feedback on connection pool scaling.</td>
      </tr>
      <tr>
        <td><strong>Mobile APK Background Sync:</strong> Android battery optimization terminates background threads.</td>
        <td style="text-align:center; font-weight:bold; color:#d97706;">Medium</td>
        <td>Deploy Android Foreground Service with persistent status bar notification channel for telemetry streaming.</td>
        <td>None (architecture defined and in progress).</td>
      </tr>
    </tbody>
  </table>

  <!-- Section 6 -->
  <div class="section-title">Section 6 – Plan for the Next Period</div>
  <table>
    <thead>
      <tr>
        <th style="width:10%; text-align:center;">Week</th>
        <th style="width:20%; text-align:center;">Period</th>
        <th style="width:45%;">Planned Activity</th>
        <th style="width:25%;">Deliverable</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="text-align:center; font-weight:bold; color:#ed7d31;">Week 1</td>
        <td style="text-align:center;">13 Oct – 18 Oct 2026</td>
        <td>Refine mobile APK UI screens, polish dynamic Wi-Fi IP pairing mechanism, and prepare end-to-end telemetry demonstration for Review-2.</td>
        <td>Updated Android APK build &amp; pairing documentation.</td>
      </tr>
      <tr>
        <td style="text-align:center; font-weight:bold; color:#ed7d31;">Week 2</td>
        <td style="text-align:center;">19 Oct – 25 Oct 2026</td>
        <td><strong>MILESTONE: Review-2 Presentation (~70% completion).</strong> Validate multi-level threshold alert engine and real-time hazard notification banners.</td>
        <td>Review-2 slide deck &amp; live hardware-cloud demo.</td>
      </tr>
      <tr>
        <td style="text-align:center; font-weight:bold; color:#ed7d31;">Week 3</td>
        <td style="text-align:center;">26 Oct – 01 Nov 2026</td>
        <td>Implement multi-station virtual IoT fleet simulator, test fleet registry table, and benchmark dual-write performance under load.</td>
        <td>Fleet simulator script &amp; load test report.</td>
      </tr>
      <tr>
        <td style="text-align:center; font-weight:bold; color:#ed7d31;">Week 4</td>
        <td style="text-align:center;">02 Nov – 08 Nov 2026</td>
        <td>Develop History &amp; Multi-Parametric Analytics Studio with 7-day longitudinal charting, peak/average metric cards, and CSV export streaming.</td>
        <td>Analytics Studio module &amp; CSV exporter test suite.</td>
      </tr>
    </tbody>
  </table>

  <!-- Section 7 -->
  <div class="section-title">Section 7 – Guide's Remarks</div>
  <div class="remarks-box">
    <!-- Remained completely empty for guide's handwritten remarks -->
    <div class="remarks-footer">
      <div>Date: ________________________</div>
      <div style="text-align:center; min-width:240px;">
        __________________________________________<br>
        Signature of the Project Guide<br>
        <span style="font-size:11px; font-weight:normal; color:#64748b;">(Dr. / Prof. Pandikumar Sir)</span>
      </div>
    </div>
  </div>

</body>
</html>
"""

html_path = r"C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\Girish_Naik_B_1AY25MC017_PSR1_Report.html"
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"HTML Report generated at: {html_path}")

pdf_path = r"C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\Girish_Naik_B_1AY25MC017_PSR1_Report.pdf"

# Convert to PDF using headless Chrome or Edge
browser_exec = None
for b in [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
]:
    if os.path.exists(b):
        browser_exec = b
        break

if browser_exec:
    cmd = [
        browser_exec,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        html_path
    ]
    print("Running PDF compilation command:", " ".join(cmd))
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(pdf_path):
        print(f"PDF Report successfully compiled at: {pdf_path}")
    else:
        print("PDF compilation failed:", res.stderr)
else:
    print("No browser found for PDF compilation.")
