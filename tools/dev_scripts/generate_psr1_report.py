import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_psr1_document():
    doc = docx.Document()

    # Set 0.75-inch margins for professional academic layout
    sections = doc.sections
    for s in sections:
        s.top_margin = Inches(0.7)
        s.bottom_margin = Inches(0.7)
        s.left_margin = Inches(0.75)
        s.right_margin = Inches(0.75)

    NAVY_HEX = "153462"
    ORANGE_HEX = "ED7D31"
    LIGHT_BG_HEX = "F8FAFC"
    BORDER_HEX = "CBD5E1"

    # Header / Institution Title
    p_head = doc.add_paragraph()
    p_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_inst = p_head.add_run("ACHARYA INSTITUTE OF TECHNOLOGY\n")
    r_inst.font.name = "Arial"
    r_inst.font.size = Pt(16)
    r_inst.font.bold = True
    r_inst.font.color.rgb = RGBColor(21, 52, 98)

    r_loc = p_head.add_run("Bengaluru, Karnataka\n")
    r_loc.font.name = "Arial"
    r_loc.font.size = Pt(11)
    r_loc.font.bold = True
    r_loc.font.color.rgb = RGBColor(100, 116, 139)

    r_dept = p_head.add_run("DEPARTMENT OF MASTER OF COMPUTER APPLICATIONS\n")
    r_dept.font.name = "Arial"
    r_dept.font.size = Pt(13)
    r_dept.font.bold = True
    r_dept.font.color.rgb = RGBColor(237, 125, 49)

    r_report = p_head.add_run("PROGRESS SUMMARY REPORT – 1 (PSR-1)\n")
    r_report.font.name = "Arial"
    r_report.font.size = Pt(14)
    r_report.font.bold = True
    r_report.font.color.rgb = RGBColor(21, 52, 98)

    r_sub = p_head.add_run("Major Project Work  |  Final Year MCA  |  AY 2026-27")
    r_sub.font.name = "Arial"
    r_sub.font.size = Pt(10.5)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(71, 85, 105)

    # -------------------------------------------------------------
    # Metadata Table
    # -------------------------------------------------------------
    meta_table = doc.add_table(rows=7, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False

    col_widths = [Inches(2.6), Inches(4.65)]
    for row in meta_table.rows:
        for i, w in enumerate(col_widths):
            row.cells[i].width = w

    meta_data = [
        ("Project Title", "SMART MOBILE BASED ENVIRONMENTAL POLLUTION MONITORING SYSTEM"),
        ("Student Name", "Girish Naik B"),
        ("USN", "1AY25MC017"),
        ("Project Guide", "Dr. / Prof. Pandikumar Sir"),
        ("Review Number", "Review-1"),
        ("Date of Presentation", "12 October 2026"),
        ("Period Covered", "20 August 2026 to 12 October 2026")
    ]

    for row_idx, (k, v) in enumerate(meta_data):
        cell_k = meta_table.cell(row_idx, 0)
        cell_v = meta_table.cell(row_idx, 1)

        set_cell_background(cell_k, "F1F5F9")
        set_cell_background(cell_v, "FFFFFF")
        set_cell_margins(cell_k, top=80, bottom=80, left=120, right=120)
        set_cell_margins(cell_v, top=80, bottom=80, left=120, right=120)

        p_k = cell_k.paragraphs[0]
        r_k = p_k.add_run(k)
        r_k.font.name = "Arial"
        r_k.font.size = Pt(10)
        r_k.font.bold = True
        r_k.font.color.rgb = RGBColor(21, 52, 98)

        p_v = cell_v.paragraphs[0]
        r_v = p_v.add_run(v)
        r_v.font.name = "Arial"
        r_v.font.size = Pt(10)
        if k == "Project Title":
            r_v.font.bold = True
            r_v.font.color.rgb = RGBColor(21, 52, 98)
        else:
            r_v.font.color.rgb = RGBColor(30, 41, 59)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(18)
    p_spacer.paragraph_format.space_after = Pt(6)

    # Signatures line with generous space above for physical signatures
    sig_table = doc.add_table(rows=1, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, w in enumerate([Inches(3.625), Inches(3.625)]):
        sig_table.rows[0].cells[i].width = w

    c_sig1 = sig_table.cell(0, 0)
    p_sig1 = c_sig1.paragraphs[0]
    p_sig1.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p_sig1.add_run("_____________________________________\nSignature of the Student\n(Girish Naik B)")
    r.font.name = "Arial"
    r.font.size = Pt(9.5)
    r.font.bold = True

    c_sig2 = sig_table.cell(0, 1)
    p_sig2 = c_sig2.paragraphs[0]
    p_sig2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p_sig2.add_run("_____________________________________\nSignature of the Project Guide\n(Dr. / Prof. Pandikumar Sir)")
    r.font.name = "Arial"
    r.font.size = Pt(9.5)
    r.font.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(10)

    # -------------------------------------------------------------
    # Section 1 – Objectives Status
    # -------------------------------------------------------------
    p_s1 = doc.add_paragraph()
    r = p_s1.add_run("Section 1 – Objectives Status")
    r.font.name = "Arial"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = RGBColor(21, 52, 98)

    t_obj = doc.add_table(rows=6, cols=4)
    t_obj.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_obj.autofit = False

    t_obj_widths = [Inches(0.6), Inches(3.5), Inches(1.3), Inches(1.85)]
    for row in t_obj.rows:
        for i, w in enumerate(t_obj_widths):
            row.cells[i].width = w

    obj_headers = ["Obj.", "Objective (abridged)", "Status at Review-1 (% completion)", "Remarks"]
    for i, h in enumerate(obj_headers):
        cell = t_obj.cell(0, i)
        set_cell_background(cell, NAVY_HEX)
        set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i in [0, 2] else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(h)
        r.font.name = "Arial"
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    obj_data = [
        ("O1", "Multi-Source Data Ingestion: Ingest real-time global atmospheric telemetry from Open-Meteo Satellite Open API via auto-sync thread, alongside Physical ESP32 Node (MQ-135, MQ-7, DHT11) and Python IoT Simulator.",
         "100%", "Completed & verified; multi-channel streams ingesting into backend simultaneously."),
        ("O2", "Edge AQI Calculation & Standards Calibration: Implement sub-second computation of Air Quality Index based on Indian NAAQS break-point linear interpolation standards.",
         "100%", "Operational; mathematical engine achieves error < ±3% against benchmark lookup tables."),
        ("O3", "Dual Cloud-Edge Database Synchronization: Implement dual-write data engine connecting to Neon PostgreSQL Cloud (AWS Singapore Serverless) with local SQLite edge backup.",
         "95%", "Operational; primary SSL cloud write active with 4,000+ records committed; fallback tested."),
        ("O4", "Cross-Platform Dashboard & Android Mobile App: Develop high-performance responsive Web Dashboard and compiled Native Android APK with dynamic Wi-Fi IP resolver.",
         "90%", "Operational; web dashboard live at localhost:8000; EcoPulse_Pollution_Monitor.apk compiled."),
        ("O5", "Safety Triggers, Diagnostics & Analytics Studio: Deploy automated threshold health alerts (Safe/Moderate/Unhealthy) and multi-parameter CSV telemetry export.",
         "70%", "Real-time health badges and CSV export active; 7-day longitudinal charts in progress.")
    ]

    for row_idx, (oid, odesc, ostatus, orem) in enumerate(obj_data, start=1):
        bg = "FFFFFF" if row_idx % 2 == 1 else "F8FAFC"
        for col_idx, text in enumerate([oid, odesc, ostatus, orem]):
            cell = t_obj.cell(row_idx, col_idx)
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if col_idx in [0, 2] else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(text)
            r.font.name = "Arial"
            r.font.size = Pt(9)
            if col_idx == 0:
                r.font.bold = True
                r.font.color.rgb = RGBColor(237, 125, 49)
            elif col_idx == 2:
                r.font.bold = True
                r.font.color.rgb = RGBColor(45, 106, 79)
            else:
                r.font.color.rgb = RGBColor(30, 41, 59)

    doc.add_paragraph().paragraph_format.space_after = Pt(10)

    # -------------------------------------------------------------
    # Section 2 – Work Completed
    # -------------------------------------------------------------
    p_s2 = doc.add_paragraph()
    r = p_s2.add_run("Section 2 – Work Completed")
    r.font.name = "Arial"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = RGBColor(21, 52, 98)

    work_items = [
        ("Literature & Existing-System Study:",
         "Conducted a comprehensive survey of 5 recent peer-reviewed research works (2022–2024 IEEE, Elsevier, Springer). Identified core research gaps in existing systems: lack of integration with open satellite data, absence of local offline-to-cloud failover buffers, high hardware deployment costs ($500+), and lack of synchronized mobile + web geospatial maps."),

        ("Requirements Frozen:",
         "System requirements successfully frozen for Review-1. Completed functional specifications (FR1 to FR5: multi-source ingestion, dual-write persistence, API routing, cross-platform client visualization, IoT device fleet control) and non-functional specifications (sub-1.5s latency, SSL/TLS database encryption, 99.9% availability, and responsive Material Design)."),

        ("System Design & Database Schema:",
         "Finalized 4-tier system architecture: 1. Data Sources (Open-Meteo Satellite API, Physical ESP32 Node, IoT Simulator); 2. Backend Layer (FastAPI server.py, database.py); 3. Database Storage (Neon Cloud PostgreSQL AWS Singapore + SQLite backup); 4. Client Applications (Web Dashboard + Native Android APK). Formulated relational schema for 'readings' and 'iot_devices' tables."),

        ("Development Environment Set-up:",
         "Configured complete cross-platform environment: Python 3.12, FastAPI, Uvicorn, Apache Cordova, Android Studio SDK (API Level 34, Android 14), Node.js, and Neon Serverless PostgreSQL Cloud on AWS Singapore."),

        ("Git Repository Initialised:",
         "Active version control initialized on Git with full source tree branches (backend/, frontend/, simulator/, iot_firmware/, cordova_app/). Project Guide (Prof. Pandikumar Sir) access enabled."),

        ("Modules Prototyped:",
         "Prototyped and verified three complete working modules: (i) Ingestion pipeline auto-syncing Open-Meteo satellite feed every 15 minutes; (ii) Asynchronous REST API microservice with dual database persistence (4,000+ live records committed); (iii) Responsive Web Dashboard and standalone compiled Android APK (EcoPulse_Pollution_Monitor.apk) with dynamic IP resolution and Esri GIS map rendering.")
    ]

    for title, text in work_items:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.space_after = Pt(4)
        r_t = p.add_run(f"• {title} ")
        r_t.font.name = "Arial"
        r_t.font.size = Pt(9.5)
        r_t.font.bold = True
        r_t.font.color.rgb = RGBColor(21, 52, 98)

        r_d = p.add_run(text)
        r_d.font.name = "Arial"
        r_d.font.size = Pt(9.5)
        r_d.font.color.rgb = RGBColor(51, 65, 85)

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # -------------------------------------------------------------
    # Section 3 – Evidence
    # -------------------------------------------------------------
    p_s3 = doc.add_paragraph()
    r = p_s3.add_run("Section 3 – Evidence")
    r.font.name = "Arial"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = RGBColor(21, 52, 98)

    workflow_img_path = r"C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\architecture_workflow.png"
    if os.path.exists(workflow_img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_img = p_img.add_run()
        run_img.add_picture(workflow_img_path, width=Inches(5.8))
        
        p_caption = doc.add_paragraph()
        p_caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_caption.add_run("Fig. 3.1: End-to-End System Architecture & Telemetry Data Flow Workflow")
        r_cap.font.name = "Arial"
        r_cap.font.size = Pt(9)
        r_cap.font.bold = True
        r_cap.font.color.rgb = RGBColor(21, 52, 98)

    apk_img_path = r"C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\apk_ui_screens.jpg"
    if os.path.exists(apk_img_path):
        p_img2 = doc.add_paragraph()
        p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_img2 = p_img2.add_run()
        run_img2.add_picture(apk_img_path, width=Inches(5.8))
        
        p_caption2 = doc.add_paragraph()
        p_caption2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap2 = p_caption2.add_run("Fig. 3.2: Native Android Mobile Application UI Interface (Splash/Login, Environmental Dashboard, Live Pollution Map, Alerts & Notifications, History & Analytics)")
        r_cap2.font.name = "Arial"
        r_cap2.font.size = Pt(9)
        r_cap2.font.bold = True
        r_cap2.font.color.rgb = RGBColor(21, 52, 98)

    evidence_items = [
        ("Fig. 3.3 – Backend REST Microservice & Cloud Database Connectivity:",
         "Server running at http://127.0.0.1:8000. Verified active database status: Neon PostgreSQL Cloud cluster online (ep-soft-brook-b30hvtau-pooler.c-4.ap-southeast-1.aws.neon.tech), round-trip latency ~700 ms, over 4,000+ synchronized records committed."),

        ("Fig. 3.4 – Interactive Web Dashboard & Esri GIS Station Heatmap:",
         "Web application (frontend/index.html) running with 5 real-time environmental dials (AQI: 42 Good, CO: 0.8 ppm, CO2: 421 ppm, Temp: 28.5°C, Hum: 62%), 24-hr multi-parameter Chart.js graphs, and live GPS-centered Leaflet map powered by high-speed enterprise ArcGIS/Esri World Street CDN tiles with zero watermarks."),

        ("Fig. 3.5 – Repository Commit History & Code Tree:",
         "Git repository initialized with complete modular directory structure (backend/server.py, database.py; frontend/index.html, app.js; simulator/sensor_node.py; iot_firmware/esp32_sensor_node.ino; cordova_app/); over 25+ verified commit milestones.")
    ]

    for title, text in evidence_items:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.space_after = Pt(4)
        r_t = p.add_run(f"• {title} ")
        r_t.font.name = "Arial"
        r_t.font.size = Pt(9.5)
        r_t.font.bold = True
        r_t.font.color.rgb = RGBColor(21, 52, 98)

        r_d = p.add_run(text)
        r_d.font.name = "Arial"
        r_d.font.size = Pt(9.5)
        r_d.font.color.rgb = RGBColor(51, 65, 85)

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # -------------------------------------------------------------
    # Section 4 – Deviations
    # -------------------------------------------------------------
    p_s4 = doc.add_paragraph()
    r = p_s4.add_run("Section 4 – Deviations")
    r.font.name = "Arial"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = RGBColor(21, 52, 98)

    dev_items = [
        ("Identified Deviation 1 (Map Tile Server Migration):",
         "Initial plan utilized CartoDB and OpenStreetMap France Humanitarian tile layers. However, CartoDB began requiring paid API keys (displaying diagonal watermarks), and OSM France volunteer servers imposed strict HTTP 403 firewall rate blocks against localhost and mobile WebViews.\nRecovery Plan: Successfully migrated to enterprise ArcGIS / Esri World Street Map CDN tiles (https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}). The Esri CDN provides 100% free, high-availability, zero-block, license-free mapping without API key requirements."),

        ("Identified Deviation 2 (Incorporation of Open-Meteo Satellite Open-API):",
         "The initial proposal relied purely on physical sensor hardware, which suffered from geographic coverage limitations when deployed across large campus areas.\nRecovery / Value-Add Plan: Implemented an asynchronous background daemon thread assimilating global real-time atmospheric telemetry from the Open-Meteo Satellite Open API. This hybrid integration enhances accuracy and allows baseline sensor calibration without additional hardware expense."),

        ("Schedule Variance:",
         "No negative schedule slip occurred. The project is currently operating approximately 15% ahead of the expected 30% Review-1 milestone (~45% overall completion achieved).")
    ]

    for title, text in dev_items:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.space_after = Pt(4)
        r_t = p.add_run(f"• {title} ")
        r_t.font.name = "Arial"
        r_t.font.size = Pt(9.5)
        r_t.font.bold = True
        r_t.font.color.rgb = RGBColor(237, 125, 49)

        r_d = p.add_run(text)
        r_d.font.name = "Arial"
        r_d.font.size = Pt(9.5)
        r_d.font.color.rgb = RGBColor(51, 65, 85)

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # -------------------------------------------------------------
    # Section 5 – Risks and Blockers
    # -------------------------------------------------------------
    p_s5 = doc.add_paragraph()
    r = p_s5.add_run("Section 5 – Risks and Blockers")
    r.font.name = "Arial"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = RGBColor(21, 52, 98)

    t_risk = doc.add_table(rows=5, cols=4)
    t_risk.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_risk.autofit = False

    t_risk_widths = [Inches(2.2), Inches(1.1), Inches(2.55), Inches(1.4)]
    for row in t_risk.rows:
        for i, w in enumerate(t_risk_widths):
            row.cells[i].width = w

    r_headers = ["Identified Risk / Blocker", "Impact Level", "Mitigation Strategy", "Support Needed"]
    for i, h in enumerate(r_headers):
        cell = t_risk.cell(0, i)
        set_cell_background(cell, NAVY_HEX)
        set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i == 1 else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(h)
        r.font.name = "Arial"
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    risk_data = [
        ("Sensor Baseline Calibration Drift (MQ-135, MQ-7 sensors drift under varying humidity)", "Medium",
         "Calibrate against Open-Meteo Satellite Open API baseline and implement software temperature/humidity correction curves.",
         "Faculty Guide review of calibration formulas."),
        ("Edge Wi-Fi Network Dropouts (Remote IoT nodes may experience intermittent network loss)", "High",
         "Implemented local SQLite fallback dual-write buffer; auto-reconciles records to Neon Cloud upon reconnection.",
         "Department Lab Wi-Fi network for stress testing."),
        ("Cloud Database Rate Limits & Latency (High-frequency sampling across multiple sensor nodes)", "Medium",
         "Asynchronous connection pooling (asyncpg) and batch insertions with 3-second client polling throttling.",
         "Guide feedback on connection pool scaling."),
        ("Mobile APK Background Sync (Android battery optimization terminates background threads)", "Medium",
         "Deploy Android Foreground Service with persistent status bar notification channel for telemetry streaming.",
         "None (architecture defined and in progress).")
    ]

    for row_idx, (rname, rimp, rmit, rsup) in enumerate(risk_data, start=1):
        bg = "FFFFFF" if row_idx % 2 == 1 else "F8FAFC"
        for col_idx, text in enumerate([rname, rimp, rmit, rsup]):
            cell = t_risk.cell(row_idx, col_idx)
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if col_idx == 1 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(text)
            r.font.name = "Arial"
            r.font.size = Pt(9)
            if col_idx == 0:
                r.font.bold = True
                r.font.color.rgb = RGBColor(30, 41, 59)
            elif col_idx == 1:
                r.font.bold = True
                r.font.color.rgb = RGBColor(185, 28, 28) if "High" in text else RGBColor(237, 125, 49)
            elif col_idx == 3:
                r.font.bold = True
                r.font.color.rgb = RGBColor(21, 52, 98)
            else:
                r.font.color.rgb = RGBColor(51, 65, 85)

    doc.add_paragraph().paragraph_format.space_after = Pt(10)

    # -------------------------------------------------------------
    # Section 6 – Plan for the Next Period
    # -------------------------------------------------------------
    p_s6 = doc.add_paragraph()
    r = p_s6.add_run("Section 6 – Plan for the Next Period")
    r.font.name = "Arial"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = RGBColor(21, 52, 98)

    t_plan = doc.add_table(rows=5, cols=4)
    t_plan.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_plan.autofit = False

    t_plan_widths = [Inches(0.7), Inches(1.5), Inches(3.25), Inches(1.8)]
    for row in t_plan.rows:
        for i, w in enumerate(t_plan_widths):
            row.cells[i].width = w

    plan_headers = ["Week", "Period", "Planned Activity", "Deliverable"]
    for i, h in enumerate(plan_headers):
        cell = t_plan.cell(0, i)
        set_cell_background(cell, NAVY_HEX)
        set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i in [0, 1] else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(h)
        r.font.name = "Arial"
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    plan_data = [
        ("Week 1", "13 Oct – 18 Oct 2026",
         "Refine mobile APK UI screens, polish dynamic Wi-Fi IP pairing mechanism, and prepare end-to-end telemetry demonstration for Review-2.",
         "Updated Android APK build & pairing documentation."),
        ("Week 2", "19 Oct – 25 Oct 2026",
         "MILESTONE: Review-2 Presentation (~70% completion). Validate multi-level threshold alert engine and real-time hazard notification banners.",
         "Review-2 slide deck & live hardware-cloud demo."),
        ("Week 3", "26 Oct – 01 Nov 2026",
         "Implement multi-station virtual IoT fleet simulator, test fleet registry table, and benchmark dual-write performance under load.",
         "Fleet simulator script & load test report."),
        ("Week 4", "02 Nov – 08 Nov 2026",
         "Develop History & Multi-Parametric Analytics Studio with 7-day longitudinal charting, peak/average metric cards, and CSV export streaming.",
         "Analytics Studio module & CSV exporter test suite.")
    ]

    for row_idx, (wnum, wper, wact, wdel) in enumerate(plan_data, start=1):
        bg = "FFFFFF" if row_idx % 2 == 1 else "F8FAFC"
        for col_idx, text in enumerate([wnum, wper, wact, wdel]):
            cell = t_plan.cell(row_idx, col_idx)
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if col_idx in [0, 1] else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(text)
            r.font.name = "Arial"
            r.font.size = Pt(9)
            if col_idx == 0:
                r.font.bold = True
                r.font.color.rgb = RGBColor(237, 125, 49)
            elif col_idx == 3:
                r.font.bold = True
                r.font.color.rgb = RGBColor(45, 106, 79)
            else:
                r.font.color.rgb = RGBColor(30, 41, 59)

    doc.add_paragraph().paragraph_format.space_after = Pt(10)

    # -------------------------------------------------------------
    # Section 7 – Guide's Remarks
    # -------------------------------------------------------------
    p_s7 = doc.add_paragraph()
    r = p_s7.add_run("Section 7 – Guide's Remarks")
    r.font.name = "Arial"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = RGBColor(21, 52, 98)

    rem_box = doc.add_table(rows=1, cols=1)
    rem_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    rem_box.rows[0].cells[0].width = Inches(7.25)
    cell_rem = rem_box.cell(0, 0)
    set_cell_background(cell_rem, "FFFFFF")
    set_cell_margins(cell_rem, top=180, bottom=180, left=140, right=140)

    p_rtext = cell_rem.paragraphs[0]
    p_rtext.paragraph_format.line_spacing = 1.6
    r = p_rtext.add_run(
        "\n\n\n\n\n\n\n\n\n\n\n\n"
        "Date: ________________________                                     _____________________________________________\n"
        "                                                                    Signature of the Project Guide\n"
        "                                                                    (Dr. / Prof. Pandikumar Sir)"
    )
    r.font.name = "Arial"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(30, 41, 59)

    saved = False
    candidates = [
        r"C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\Girish_Naik_B_1AY25MC017_PSR1_Report_Final.docx",
        r"C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\Girish_Naik_B_1AY25MC017_PSR1_Report_Updated.docx",
        r"C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\Girish_Naik_B_1AY25MC017_PSR1_Report.docx"
    ]
    for p in candidates:
        try:
            doc.save(p)
            print(f"PSR-1 Document successfully generated at: {p}")
            saved = True
            break
        except Exception as e:
            continue
    if not saved:
        print("Could not save to candidates; please close open Word documents.")

if __name__ == "__main__":
    create_psr1_document()
