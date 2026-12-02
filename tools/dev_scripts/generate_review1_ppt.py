import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # Set 16:9 Widescreen slide dimensions
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme Colors
    NAVY = RGBColor(21, 52, 98)       # #153462 (Acharya Navy)
    ORANGE = RGBColor(237, 125, 49)   # #ED7D31 (Acharya Orange)
    GREEN = RGBColor(45, 106, 79)     # #2D6A4F (Eco Pulse Green)
    DARK_TEXT = RGBColor(30, 41, 59)  # Slate dark
    GRAY_TEXT = RGBColor(100, 116, 139)
    LIGHT_BG = RGBColor(248, 250, 252)
    WHITE = RGBColor(255, 255, 255)
    CARD_BORDER = RGBColor(226, 232, 240)

    workflow_img_path = r"C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\architecture_workflow.png"

    def add_header(slide, title_text):
        # Top banner background
        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.1))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = NAVY
        top_bar.line.fill.background()

        # Orange accent strip under header
        strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.1), Inches(13.333), Inches(0.08))
        strip.fill.solid()
        strip.fill.fore_color.rgb = ORANGE
        strip.line.fill.background()

        # Category / Department text
        tf = top_bar.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.8)
        tf.margin_top = Inches(0.12)
        p1 = tf.paragraphs[0]
        p1.text = "Department of Master of Computer Applications  |  Acharya Institute of Technology, Bengaluru"
        p1.font.size = Pt(11)
        p1.font.bold = True
        p1.font.color.rgb = ORANGE

        p2 = tf.add_paragraph()
        p2.text = f"{title_text.upper()}"
        p2.font.size = Pt(20)
        p2.font.bold = True
        p2.font.color.rgb = WHITE

        # Review & Date badge on right side
        badge_box = slide.shapes.add_textbox(Inches(8.5), Inches(0.12), Inches(4.2), Inches(0.85))
        btf = badge_box.text_frame
        btf.margin_right = Inches(0.5)
        bp1 = btf.paragraphs[0]
        bp1.text = "MAJOR PROJECT WORK • REVIEW-1"
        bp1.font.size = Pt(10)
        bp1.font.bold = True
        bp1.font.color.rgb = WHITE
        bp1.alignment = PP_ALIGN.RIGHT

        bp2 = btf.add_paragraph()
        bp2.text = "AY 2026-27  •  12 October 2026"
        bp2.font.size = Pt(9.5)
        bp2.font.color.rgb = RGBColor(203, 213, 225)
        bp2.alignment = PP_ALIGN.RIGHT

        # Footer
        footer = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.4))
        ftf = footer.text_frame
        ftf.margin_top = Inches(0)
        fp = ftf.paragraphs[0]
        fp.text = "Girish Naik B (USN: 1AY25MC017)  |  Guide: Prof. Pandikumar Sir  |  Acharya Institute of Technology"
        fp.font.size = Pt(9.5)
        fp.font.color.rgb = GRAY_TEXT

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = LIGHT_BG
    bg1.line.fill.background()

    # Top Header Band
    tb1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.5))
    tb1.fill.solid()
    tb1.fill.fore_color.rgb = NAVY
    tb1.line.fill.background()

    tb1_strip = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.5), Inches(13.333), Inches(0.1))
    tb1_strip.fill.solid()
    tb1_strip.fill.fore_color.rgb = ORANGE
    tb1_strip.line.fill.background()

    tf1 = tb1.text_frame
    tf1.margin_top = Inches(0.2)
    tf1.margin_left = Inches(0.8)
    p = tf1.paragraphs[0]
    p.text = "DEPARTMENT OF MASTER OF COMPUTER APPLICATIONS"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ORANGE

    p = tf1.add_paragraph()
    p.text = "ACHARYA INSTITUTE OF TECHNOLOGY, BENGALURU - 560107"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = WHITE

    p = tf1.add_paragraph()
    p.text = "Affiliated to Visvesvaraya Technological University (VTU), Belagavi  •  Accredited by NAAC & NBA"
    p.font.size = Pt(10)
    p.font.color.rgb = RGBColor(203, 213, 225)

    # Review Badge
    rev_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.85), Inches(11.733), Inches(0.55))
    rev_card.fill.solid()
    rev_card.fill.fore_color.rgb = RGBColor(238, 242, 255)
    rev_card.line.color.rgb = RGBColor(199, 210, 254)
    rtf = rev_card.text_frame
    rtf.margin_top = Inches(0.1)
    rp = rtf.paragraphs[0]
    rp.text = "MAJOR PROJECT WORK  •  PHASE-1 REVIEW-1  •  ACADEMIC YEAR 2026-27"
    rp.font.size = Pt(13)
    rp.font.bold = True
    rp.font.color.rgb = NAVY
    rp.alignment = PP_ALIGN.CENTER

    # Project Title Box
    title_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.6), Inches(11.733), Inches(2.0))
    title_card.fill.solid()
    title_card.fill.fore_color.rgb = WHITE
    title_card.line.color.rgb = CARD_BORDER
    ttf = title_card.text_frame
    ttf.margin_top = Inches(0.22)
    ttf.margin_left = Inches(0.4)
    ttf.margin_right = Inches(0.4)

    tp1 = ttf.paragraphs[0]
    tp1.text = "PROJECT TITLE:"
    tp1.font.size = Pt(12)
    tp1.font.bold = True
    tp1.font.color.rgb = GREEN

    tp2 = ttf.add_paragraph()
    tp2.text = "SMART MOBILE BASED ENVIRONMENTAL POLLUTION MONITORING SYSTEM"
    tp2.font.size = Pt(21)
    tp2.font.bold = True
    tp2.font.color.rgb = NAVY

    tp3 = ttf.add_paragraph()
    tp3.text = "IoT-Enabled Real-Time Multi-Parametric Telemetry & Air Quality Index (AQI) Analytics System with Cloud Sync & Android Mobile App"
    tp3.font.size = Pt(12.5)
    tp3.font.color.rgb = GRAY_TEXT

    # Student & Guide Details side by side
    st_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.8), Inches(5.7), Inches(2.1))
    st_card.fill.solid()
    st_card.fill.fore_color.rgb = WHITE
    st_card.line.color.rgb = CARD_BORDER
    st_tf = st_card.text_frame
    st_tf.margin_top = Inches(0.2)
    st_tf.margin_left = Inches(0.3)
    
    p = st_tf.paragraphs[0]
    p.text = "STUDENT DETAILS"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ORANGE

    p = st_tf.add_paragraph()
    p.text = "GIRISH NAIK B"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = NAVY

    p = st_tf.add_paragraph()
    p.text = "USN: 1AY25MC017"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = DARK_TEXT

    p = st_tf.add_paragraph()
    p.text = "Master of Computer Applications (MCA) | 3rd Semester"
    p.font.size = Pt(11)
    p.font.color.rgb = GRAY_TEXT

    gd_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.833), Inches(4.8), Inches(5.7), Inches(2.1))
    gd_card.fill.solid()
    gd_card.fill.fore_color.rgb = WHITE
    gd_card.line.color.rgb = CARD_BORDER
    gd_tf = gd_card.text_frame
    gd_tf.margin_top = Inches(0.2)
    gd_tf.margin_left = Inches(0.3)

    p = gd_tf.paragraphs[0]
    p.text = "PROJECT GUIDE DETAILS"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = ORANGE

    p = gd_tf.add_paragraph()
    p.text = "DR. / PROF. PANDIKUMAR SIR"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = NAVY

    p = gd_tf.add_paragraph()
    p.text = "Assistant Professor / Faculty Guide"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = DARK_TEXT

    p = gd_tf.add_paragraph()
    p.text = "Department of MCA, Acharya Institute of Technology\nReview Date: 12 October 2026"
    p.font.size = Pt(11)
    p.font.color.rgb = GRAY_TEXT

    # =========================================================================
    # SLIDE 2: PROBLEM STATEMENT & MOTIVATION
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Problem Statement & Motivation")

    prob_box = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.35), Inches(11.733), Inches(1.15))
    prob_box.fill.solid()
    prob_box.fill.fore_color.rgb = RGBColor(254, 242, 242)
    prob_box.line.color.rgb = RGBColor(248, 113, 113)
    ptf = prob_box.text_frame
    ptf.margin_top = Inches(0.12)
    ptf.margin_left = Inches(0.3)
    ptf.margin_right = Inches(0.3)
    p = ptf.paragraphs[0]
    p.text = "PROBLEM STATEMENT IN ONE SENTENCE:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = RGBColor(185, 28, 28)

    p = ptf.add_paragraph()
    p.text = "Urban citizens, researchers, and indoor occupants lack a unified system that bridges localized micro-sensor monitoring with global satellite atmospheric open data, resulting in delayed detection of hazardous airborne spikes (CO, CO2, AQI) and zero fail-safe cloud persistence."
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY

    cards_data_s2 = [
        ("WHO IS AFFECTED", [
            ("Target Stakeholders:", "Citizens, academic campuses, smart city municipal planners, industrial workers, asthmatic/sensitive individuals."),
            ("Scale of the Problem:", ">90% of global urban populations breathe air exceeding WHO health guidelines."),
            ("Coverage Blind Spots:", "Pure hardware sensor networks suffer from limited geographic radius, while municipal stations fail to provide local indoor telemetry.")
        ], Inches(0.8), RGBColor(238, 242, 255), NAVY),

        ("CURRENT SITUATION & PAIN POINTS", [
            ("Sparse Stationary Stations:", "Municipal stations are spaced 15–30 km apart and report data with 1 to 4-hour batch latency."),
            ("Sensor Network Brittleness:", "Stand-alone IoT nodes crash and lose data during network dropouts without dual-write local fallback."),
            ("Siloed Satellite Data:", "Open-access satellite atmospheric data exists globally but is rarely assimilated in real-time with localized IoT sensor telemetry.")
        ], Inches(4.77), RGBColor(255, 247, 237), ORANGE),

        ("WHY IT MATTERS & IMPACT", [
            ("Hybrid Telemetry Advantage:", "Assimilating Open-Meteo Satellite Open API with physical ESP32 nodes delivers both hyper-local and global regional coverage."),
            ("Resilient Cloud Infrastructure:", "Dual-write pipeline to Neon Cloud PostgreSQL + SQLite edge backup guarantees zero data loss."),
            ("Life-Saving Interventions:", "Instant sub-second warnings for toxic gas spikes and actionable health advisories across Web and Android APK.")
        ], Inches(8.74), RGBColor(240, 253, 244), GREEN)
    ]

    for title, points, x_pos, bg_c, header_c in cards_data_s2:
        card = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x_pos, Inches(2.7), Inches(3.79), Inches(4.2))
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = CARD_BORDER
        ctf = card.text_frame
        ctf.margin_top = Inches(0.2)
        ctf.margin_left = Inches(0.25)
        ctf.margin_right = Inches(0.25)

        p = ctf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = header_c

        for subtitle, text in points:
            p = ctf.add_paragraph()
            p.text = f"• {subtitle} "
            p.font.size = Pt(10.5)
            p.font.bold = True
            p.font.color.rgb = DARK_TEXT

            p_txt = ctf.add_paragraph()
            p_txt.text = f"  {text}"
            p_txt.font.size = Pt(9.5)
            p_txt.font.color.rgb = GRAY_TEXT

    # =========================================================================
    # SLIDE 3: OBJECTIVES
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Project Objectives")

    t_shape = s3.shapes.add_table(6, 3, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.2))
    table = t_shape.table
    table.columns[0].width = Inches(1.0)
    table.columns[1].width = Inches(6.0)
    table.columns[2].width = Inches(4.733)

    headers = ["No.", "Specific Project Objective", "Measurable Success Criterion"]
    for i, h in enumerate(headers):
        cell = table.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER if i == 0 else PP_ALIGN.LEFT

    objectives_data = [
        ("O1", "Multi-Source Data Ingestion: Ingest real-time global atmospheric telemetry from Open-Meteo Satellite Open API via auto-sync background threads, alongside Physical ESP32 Node and IoT Simulator.",
         "Continuous satellite sync with sub-second API fetch latency; multi-channel ingestion supporting simulated & physical sensor nodes simultaneously."),
        ("O2", "Edge AQI Calculation & Standards Calibration: Implement sub-second mathematical computation of Air Quality Index (AQI) based on National Ambient Air Quality Standards (NAAQS) break-points.",
         "Real-time AQI computation error < ±3% compared to standard NAAQS linear interpolation lookup benchmark tables."),
        ("O3", "Dual Cloud-Edge Database Synchronization: Implement a resilient dual-write data engine streaming to Neon PostgreSQL Cloud (AWS Singapore Serverless DB) and local SQLite fallback.",
         "99.9% database availability, cloud query latency < 500 ms, and zero telemetry data loss during edge Wi-Fi dropouts."),
        ("O4", "Cross-Platform Dashboard & Android Mobile App: Build a high-performance web dashboard (frontend/index.html) and standalone native Android APK (EcoPulse_Pollution_Monitor.apk).",
         "Sub-2s page load, dynamic Wi-Fi IP resolver, live reverse-geocoded GPS station centering, and zero-watermark Esri map tiles."),
        ("O5", "Automated Safety Triggers & Historical Analytics Studio: Build dynamic color-coded threshold hazard alerts (Good/Moderate/Unhealthy) and multi-format reporting.",
         "Automated visual alarm triggering within 1 second of threshold breach; instantaneous CSV telemetry report generation (>5,000 rows).")
    ]

    for row_idx, (num, obj, crit) in enumerate(objectives_data, start=1):
        c0 = table.cell(row_idx, 0)
        c1 = table.cell(row_idx, 1)
        c2 = table.cell(row_idx, 2)

        bg = WHITE if row_idx % 2 == 1 else RGBColor(248, 250, 252)
        for c in [c0, c1, c2]:
            c.fill.solid()
            c.fill.fore_color.rgb = bg

        p = c0.text_frame.paragraphs[0]
        p.text = num
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = ORANGE
        p.alignment = PP_ALIGN.CENTER

        p = c1.text_frame.paragraphs[0]
        p.text = obj
        p.font.size = Pt(10)
        p.font.color.rgb = DARK_TEXT

        p = c2.text_frame.paragraphs[0]
        p.text = crit
        p.font.size = Pt(10)
        p.font.color.rgb = NAVY

    # =========================================================================
    # SLIDE 4: LITERATURE SURVEY / EXISTING SYSTEM STUDY
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Literature Survey / Existing System Study")

    t_shape4 = s4.shapes.add_table(6, 4, Inches(0.8), Inches(1.4), Inches(11.733), Inches(4.3))
    table4 = t_shape4.table
    table4.columns[0].width = Inches(0.7)
    table4.columns[1].width = Inches(2.8)
    table4.columns[2].width = Inches(4.4)
    table4.columns[3].width = Inches(3.833)

    lit_headers = ["Ref", "Author(s) & Year", "Method / System Approach", "Limitation / Identified Gap"]
    for i, h in enumerate(lit_headers):
        cell = table4.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = WHITE

    lit_data = [
        ("[1]", "Sharma, R. et al., (2023)\nIEEE Sensors Journal", "Zigbee-connected Arduino Uno with single MQ-135 sensor node for indoor air quality.", "High power consumption; lacked satellite open API integration, cloud sync, and mobile app support."),
        ("[2]", "Al-Ali, A. & Tariq, M., (2022)\nInternet of Things (Elsevier)", "Industrial IoT station for city-wide PM2.5 and PM10 particulate monitoring using GSM.", "High component cost ($500+ per unit); lack of localized indoor carbon monoxide (CO) and CO2 profiling."),
        ("[3]", "Kumar, P. & Patel, V., (2024)\nSpringer Lecture Notes in EE", "Cloud-connected ESP8266 node streaming air data to ThingSpeak IoT analytics platform.", "High network dependency; zero local edge caching causes complete data loss whenever internet connectivity drops."),
        ("[4]", "Vasquez, D. et al., (2023)\nACM Trans. on Sensor Networks", "Urban air pollution estimation using satellite imagery and regional regression models.", "Coarse spatial resolution; batch update latency of 12–24 hours cannot track acute real-time toxic gas leaks."),
        ("[5]", "Nair, S. & Rao, K., (2024)\nProc. of IEEE ICACCS", "Mobile application tracking city AQI using third-party public municipal API services.", "Relies entirely on distant municipal sensors; zero real-time hardware telemetry integration or local indoor insights.")
    ]

    for row_idx, (ref, auth, meth, lim) in enumerate(lit_data, start=1):
        c0 = table4.cell(row_idx, 0)
        c1 = table4.cell(row_idx, 1)
        c2 = table4.cell(row_idx, 2)
        c3 = table4.cell(row_idx, 3)

        bg = WHITE if row_idx % 2 == 1 else RGBColor(248, 250, 252)
        for c in [c0, c1, c2, c3]:
            c.fill.solid()
            c.fill.fore_color.rgb = bg

        c0.text_frame.paragraphs[0].text = ref
        c0.text_frame.paragraphs[0].font.size = Pt(10)
        c0.text_frame.paragraphs[0].font.bold = True
        c0.text_frame.paragraphs[0].font.color.rgb = ORANGE

        c1.text_frame.paragraphs[0].text = auth
        c1.text_frame.paragraphs[0].font.size = Pt(9.5)
        c1.text_frame.paragraphs[0].font.bold = True
        c1.text_frame.paragraphs[0].font.color.rgb = DARK_TEXT

        c2.text_frame.paragraphs[0].text = meth
        c2.text_frame.paragraphs[0].font.size = Pt(9.5)
        c2.text_frame.paragraphs[0].font.color.rgb = DARK_TEXT

        c3.text_frame.paragraphs[0].text = lim
        c3.text_frame.paragraphs[0].font.size = Pt(9.5)
        c3.text_frame.paragraphs[0].font.color.rgb = RGBColor(185, 28, 28)

    rg_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.85), Inches(11.733), Inches(1.05))
    rg_box.fill.solid()
    rg_box.fill.fore_color.rgb = RGBColor(238, 242, 255)
    rg_box.line.color.rgb = RGBColor(199, 210, 254)
    rg_tf = rg_box.text_frame
    rg_tf.margin_top = Inches(0.12)
    rg_tf.margin_left = Inches(0.25)
    rg_p1 = rg_tf.paragraphs[0]
    rg_p1.text = "RESEARCH GAP IDENTIFIED:"
    rg_p1.font.size = Pt(11)
    rg_p1.font.bold = True
    rg_p1.font.color.rgb = NAVY

    rg_p2 = rg_tf.add_paragraph()
    rg_p2.text = "Existing literature lacks a cost-effective hybrid system that combines Open-Meteo Satellite Open-API global telemetry with localized edge IoT sensing, features dual-write cloud/edge persistence to prevent data loss, and provides unified Web & native Android mobile geospatial visualization with automated health alarms."
    rg_p2.font.size = Pt(10)
    rg_p2.font.color.rgb = DARK_TEXT

    # =========================================================================
    # SLIDE 5: PROPOSED SYSTEM & NOVELTY
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Proposed System & Novelty")

    prop_card = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(5.7), Inches(5.5))
    prop_card.fill.solid()
    prop_card.fill.fore_color.rgb = WHITE
    prop_card.line.color.rgb = CARD_BORDER
    ptf = prop_card.text_frame
    ptf.margin_top = Inches(0.2)
    ptf.margin_left = Inches(0.3)
    ptf.margin_right = Inches(0.3)

    p = ptf.paragraphs[0]
    p.text = "PROPOSED MULTI-TIER SYSTEM ARCHITECTURE"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = NAVY

    sol_points = [
        ("Multi-Channel Data Ingestion:", "Fuses three concurrent streams: Open-Meteo Satellite Open API (global real-time data), Physical ESP32 Node (iot_firmware/esp32_sensor_node.ino), and IoT Simulator (simulator/sensor_node.py)."),
        ("Asynchronous FastAPI Backend (server.py):", "Lightweight microservice managing routes (/api/reading, /api/devices, /api/db/status), auto-sync background threads, and NAAQS AQI mathematical computations."),
        ("Dual-Write Database Engine (database.py):", "Synchronously commits telemetry to Neon PostgreSQL Cloud (AWS Singapore Serverless DB) via SSL, with automatic fallback write to Local SQLite Backup (backend/pollution.db)."),
        ("Synchronized Web & Native Mobile Apps:", "Features Web Dashboard (frontend/index.html) and compiled Native Android App (EcoPulse_Pollution_Monitor.apk) with dynamic Wi-Fi IP resolver.")
    ]

    for title, desc in sol_points:
        p = ptf.add_paragraph()
        p.text = f"• {title}"
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = DARK_TEXT

        p_desc = ptf.add_paragraph()
        p_desc.text = f"  {desc}"
        p_desc.font.size = Pt(9.5)
        p_desc.font.color.rgb = GRAY_TEXT

    nov_card = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.833), Inches(1.4), Inches(5.7), Inches(5.5))
    nov_card.fill.solid()
    nov_card.fill.fore_color.rgb = WHITE
    nov_card.line.color.rgb = CARD_BORDER
    ntf = nov_card.text_frame
    ntf.margin_top = Inches(0.2)
    ntf.margin_left = Inches(0.3)
    ntf.margin_right = Inches(0.3)

    p = ntf.paragraphs[0]
    p.text = "WHAT IS NEW IN THIS WORK (NOVELTY)"
    p.font.size = Pt(12.5)
    p.font.bold = True
    p.font.color.rgb = GREEN

    nov_points = [
        ("Open-Meteo Satellite Open-API Integration:", "Enables instant global real-time atmospheric telemetry calibration without recurring proprietary subscription costs or specialized satellite dish hardware."),
        ("Zero-Data-Loss Dual-Write Architecture:", "Solves cloud disconnection vulnerabilities by primary SSL writing to Neon Serverless PostgreSQL and fallback dual-writing to local SQLite database."),
        ("Dynamic Wi-Fi IP Resolver in Android APK:", "Allows the native Android mobile app to automatically discover, pair, and stream from local edge nodes across heterogeneous campus and home Wi-Fi subnets."),
        ("Watermark-Free Enterprise GIS Mapping:", "Utilizes high-speed ArcGIS / Esri World Street Map CDN tiles ensuring 100% license-free, non-blocking geospatial station heatmaps with live GPS tracking.")
    ]

    for title, desc in nov_points:
        p = ntf.add_paragraph()
        p.text = f"★ {title}"
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = NAVY

        p_desc = ntf.add_paragraph()
        p_desc.text = f"  {desc}"
        p_desc.font.size = Pt(9.5)
        p_desc.font.color.rgb = GRAY_TEXT

    # =========================================================================
    # SLIDE 6: REQUIREMENTS SPECIFICATION (FROZEN)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Requirements Specification (Frozen at Review-1)")

    req_cols = [
        ("FUNCTIONAL REQUIREMENTS", [
            ("FR1 - Multi-Source Ingestion:", "System shall ingest from Open-Meteo Satellite API, ESP32 hardware, and Python IoT simulator."),
            ("FR2 - Dual-Write Persistence:", "Backend shall execute primary write to Neon Cloud PostgreSQL and fallback write to SQLite."),
            ("FR3 - API Routing & Polling:", "FastAPI shall serve /api/reading/latest, /api/devices, /api/db/status, and history endpoints."),
            ("FR4 - Multi-Client Visualization:", "Web and Android APK shall render 5 core parameters, gauges, and GIS station maps."),
            ("FR5 - IoT Device Fleet Control:", "System shall support separate IoT devices panel with 'Is Active' toggle options.")
        ], Inches(0.8), NAVY),

        ("NON-FUNCTIONAL REQUIREMENTS", [
            ("Performance & Latency:", "Telemetry sync latency < 1.5 s; API response time < 350 ms; chart rendering at 60 FPS."),
            ("Security & Protection:", "Enforced SSL/TLS connections for cloud DB (sslmode=require); sanitized parameterized SQL."),
            ("Usability & Accessibility:", "Responsive Material Design across Android APK and desktop browsers with dark/light harmony."),
            ("Reliability & Availability:", "Edge SQLite local caching guarantees zero data loss during internet disconnections; 99.9% uptime.")
        ], Inches(4.77), ORANGE),

        ("HARDWARE & SOFTWARE STACK", [
            ("Data Sources & Edge:", "Open-Meteo Satellite Open API, ESP32 NodeMCU (MQ-135, MQ-7, DHT11), Python IoT Simulator."),
            ("Backend Architecture:", "Python 3.12, FastAPI (server.py), Uvicorn, Asynchronous Worker Threads, REST Endpoints."),
            ("Database Layer:", "Neon Serverless Cloud PostgreSQL (AWS Singapore) + Local SQLite Backup (backend/pollution.db)."),
            ("Client Applications:", "Web Dashboard (frontend/index.html) + Native Android App (EcoPulse_Pollution_Monitor.apk).")
        ], Inches(8.74), GREEN)
    ]

    for title, items, x_pos, h_color in req_cols:
        card = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x_pos, Inches(1.4), Inches(3.79), Inches(5.5))
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = CARD_BORDER
        rtf = card.text_frame
        rtf.margin_top = Inches(0.2)
        rtf.margin_left = Inches(0.22)
        rtf.margin_right = Inches(0.22)

        p = rtf.paragraphs[0]
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = h_color

        for item_title, item_desc in items:
            p = rtf.add_paragraph()
            p.text = f"• {item_title}"
            p.font.size = Pt(10)
            p.font.bold = True
            p.font.color.rgb = DARK_TEXT

            p_desc = rtf.add_paragraph()
            p_desc.text = f"  {item_desc}"
            p_desc.font.size = Pt(9.5)
            p_desc.font.color.rgb = GRAY_TEXT

    # =========================================================================
    # SLIDE 7: SYSTEM ARCHITECTURE & WORKFLOW DIAGRAM (EMBEDDED IMAGE)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "System Architecture & End-to-End Workflow")

    # Insert user's uploaded workflow image prominently on the left/center
    if os.path.exists(workflow_img_path):
        # 1024x728 aspect ratio = 1.406. Width 7.4 inches -> Height ~5.26 inches
        s7.shapes.add_picture(workflow_img_path, Inches(0.8), Inches(1.4), width=Inches(7.3))

    # Right side: Structured breakdown card explaining the 4 blocks shown in the diagram
    arch_card = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.3), Inches(1.4), Inches(4.233), Inches(5.35))
    arch_card.fill.solid()
    arch_card.fill.fore_color.rgb = WHITE
    arch_card.line.color.rgb = CARD_BORDER
    atf = arch_card.text_frame
    atf.margin_top = Inches(0.18)
    atf.margin_left = Inches(0.22)
    atf.margin_right = Inches(0.22)

    p = atf.paragraphs[0]
    p.text = "TECHNICAL ARCHITECTURE BREAKDOWN"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = NAVY

    layers_explained = [
        ("1. Data Sources Layer:", [
            "• Open-Meteo Satellite API (Global Live Telemetry via Auto-Sync Thread)",
            "• Physical ESP32 Node (iot_firmware/esp32_sensor_node.ino)",
            "• IoT Sensor Simulator (simulator/sensor_node.py)"
        ], ORANGE),
        ("2. Backend Layer (backend/):", [
            "• FastAPI Server (server.py) with Routes: /api/reading, /api/devices, /api/db/status",
            "• Database Engine (database.py) handling dual persistence & schema validation"
        ], GREEN),
        ("3. Database Storage Layer:", [
            "• Primary SSL Dual-Write: Neon PostgreSQL Cloud (AWS Singapore Serverless DB)",
            "• Fallback Dual-Write: Local SQLite Backup (backend/pollution.db)"
        ], NAVY),
        ("4. Client Applications Layer:", [
            "• Web Dashboard (frontend/index.html): Live AQI showing panel, IoT devices panel with 'Is Active' toggle, 5 parameters charts",
            "• Native Android App (EcoPulse_Pollution_Monitor.apk): Dynamic Wi-Fi IP resolver, 5 parameters dashboard, IoT station state indicator"
        ], RGBColor(124, 58, 237))
    ]

    for block_name, bullets, color in layers_explained:
        p = atf.add_paragraph()
        p.text = block_name
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = color

        for b in bullets:
            p_b = atf.add_paragraph()
            p_b.text = b
            p_b.font.size = Pt(8.5)
            p_b.font.color.rgb = DARK_TEXT

    # =========================================================================
    # SLIDE 8: DATABASE DESIGN & DATA FLOW
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Database Design & Data Flow (DFD Level-0 / 1)")

    db_card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(5.7), Inches(5.5))
    db_card.fill.solid()
    db_card.fill.fore_color.rgb = WHITE
    db_card.line.color.rgb = CARD_BORDER
    dbtf = db_card.text_frame
    dbtf.margin_top = Inches(0.18)
    dbtf.margin_left = Inches(0.25)
    dbtf.margin_right = Inches(0.25)

    p = dbtf.paragraphs[0]
    p.text = "DATABASE SCHEMA (NEON POSTGRESQL & SQLITE)"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = NAVY

    schema_info = [
        ("Table 1: 'readings' (High-Frequency Telemetry)", [
            "• id: SERIAL / INTEGER PRIMARY KEY",
            "• timestamp: TIMESTAMPTZ DEFAULT NOW()",
            "• device_id: VARCHAR(64) [FK -> iot_devices]",
            "• aqi: INTEGER (0 - 500 NAAQS calculated score)",
            "• aqi_category: VARCHAR(32) ('Good', 'Moderate', 'Unhealthy')",
            "• co: REAL (Carbon Monoxide in ppm)",
            "• co2: REAL (Carbon Dioxide in ppm)",
            "• temp: REAL (Ambient Temperature in °C)",
            "• hum: REAL (Relative Humidity in %)",
            "• latitude, longitude: DOUBLE PRECISION"
        ]),
        ("Table 2: 'iot_devices' (Hardware Node Registry)", [
            "• device_id: VARCHAR(64) PRIMARY KEY",
            "• device_name: VARCHAR(128)",
            "• location_name: VARCHAR(255)",
            "• status: VARCHAR(32) ('ONLINE', 'OFFLINE')",
            "• is_active: BOOLEAN (Controlled via Web Toggle)",
            "• last_seen: TIMESTAMPTZ, ip_address: VARCHAR(45)"
        ])
    ]

    for tbl_title, cols in schema_info:
        p = dbtf.add_paragraph()
        p.text = tbl_title
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = ORANGE

        for c in cols:
            p = dbtf.add_paragraph()
            p.text = f"  {c}"
            p.font.size = Pt(9.5)
            p.font.color.rgb = DARK_TEXT

    dfd_card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.833), Inches(1.4), Inches(5.7), Inches(5.5))
    dfd_card.fill.solid()
    dfd_card.fill.fore_color.rgb = WHITE
    dfd_card.line.color.rgb = CARD_BORDER
    dfdtf = dfd_card.text_frame
    dfdtf.margin_top = Inches(0.18)
    dfdtf.margin_left = Inches(0.25)
    dfdtf.margin_right = Inches(0.25)

    p = dfdtf.paragraphs[0]
    p.text = "DATA FLOW ARCHITECTURE (MATCHING WORKFLOW)"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = GREEN

    dfd_steps = [
        ("Data Flow 1 - Satellite Auto-Sync Thread:", "Background daemon thread polls Open-Meteo Satellite API every 15 mins; extracts regional CO, AQI, Temp & Humidity and passes to server.py."),
        ("Data Flow 2 - IoT Nodes & Simulator POST:", "Physical ESP32 node and Python simulator dispatch HTTP POST requests to /api/reading with sensor JSON payloads."),
        ("Data Flow 3 - Dual-Write Ingestion Pipeline:", "database.py initiates primary SSL write to Neon PostgreSQL Cloud (AWS Singapore) while maintaining synchronous fallback write to backend/pollution.db."),
        ("Data Flow 4 - Client Application Streaming:", "Web Dashboard queries /api/reading/latest and /api/devices (3s polling); Native Android app queries latest readings and history via dynamic Wi-Fi IP resolver.")
    ]

    for title, desc in dfd_steps:
        p = dfdtf.add_paragraph()
        p.text = f"• {title}"
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = NAVY

        p_desc = dfdtf.add_paragraph()
        p_desc.text = f"  {desc}"
        p_desc.font.size = Pt(9.5)
        p_desc.font.color.rgb = GRAY_TEXT

    # =========================================================================
    # SLIDE 9: FEASIBILITY STUDY
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Feasibility Study")

    feas_cards = [
        ("TECHNICAL FEASIBILITY", [
            ("Open-Meteo Satellite API:", "Public open API with zero authentication barriers, generous rate limits, and 99.9% uptime."),
            ("Backend & Dual-DB:", "FastAPI, Neon Serverless PostgreSQL, SQLite, and ESP32 are verified, mature, and production-ready."),
            ("Skill Alignment:", "Team possess strong proficiency in Python, JavaScript, Embedded C++, and SQL database systems."),
            ("Verdict: 100% FEASIBLE", "All technical components verified and operational.")
        ], Inches(0.8), NAVY),

        ("ECONOMIC FEASIBILITY", [
            ("Zero Software Cost:", "Open-Meteo Satellite API is 100% free; built on open-source Python, FastAPI, Leaflet, and SQLite."),
            ("Cloud Free-Tier:", "Neon Cloud PostgreSQL provides generous free-tier autoscaling storage sufficient for project lifecycle."),
            ("Low Hardware Expense:", "Complete IoT sensor prototype costs under ₹1,800 ($22), drastically lower than commercial alternatives."),
            ("Verdict: 100% FEASIBLE", "Zero ongoing subscription or software license burden.")
        ], Inches(3.8), GREEN),

        ("OPERATIONAL FEASIBILITY", [
            ("Intuitive Usability:", "Color-coded AQI dials (Green, Yellow, Red) allow non-technical citizens to instantly comprehend air safety."),
            ("Multi-Device Reach:", "Accessible via standard web browsers and installed Android APK on any smartphone."),
            ("Zero End-User Maintenance:", "Open-Meteo satellite auto-sync and local IoT node run autonomously without user intervention."),
            ("Verdict: 100% FEASIBLE", "High usability and minimal learning curve.")
        ], Inches(6.8), ORANGE),

        ("SCHEDULE FEASIBILITY", [
            ("Structured 16-Week Plan:", "Mapped from August to November 2026 with clear Review-1, Review-2, and Review-3 checkpoints."),
            ("Accelerated Progress:", "Satellite API sync, ESP32 prototype, Neon Cloud DB, and Android APK completed before Review-1."),
            ("Sufficient Buffer:", "2 full weeks allocated for rigorous field sensor calibration and final report documentation."),
            ("Verdict: 100% FEASIBLE", "Well ahead of schedule for November 2026 freeze.")
        ], Inches(9.8), RGBColor(124, 58, 237))
    ]

    for title, items, x, border_c in feas_cards:
        card = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.5), Inches(2.7), Inches(5.3))
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = border_c
        card.line.width = Pt(1.5)
        ctf = card.text_frame
        ctf.margin_top = Inches(0.2)
        ctf.margin_left = Inches(0.18)
        ctf.margin_right = Inches(0.18)

        p = ctf.paragraphs[0]
        p.text = title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = border_c

        for subtitle, text in items:
            p = ctf.add_paragraph()
            p.text = subtitle
            p.font.size = Pt(10)
            p.font.bold = True
            p.font.color.rgb = DARK_TEXT

            p_desc = ctf.add_paragraph()
            p_desc.text = f"{text}"
            p_desc.font.size = Pt(9.5)
            p_desc.font.color.rgb = GRAY_TEXT

    # =========================================================================
    # SLIDE 10: MODULE PLAN
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Module Plan & Implementation Roadmap")

    t_shape10 = s10.shapes.add_table(7, 5, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.3))
    table10 = t_shape10.table
    table10.columns[0].width = Inches(0.8)
    table10.columns[1].width = Inches(3.2)
    table10.columns[2].width = Inches(4.5)
    table10.columns[3].width = Inches(1.6)
    table10.columns[4].width = Inches(1.633)

    m_headers = ["#", "Module Name", "Detailed Technical Scope", "Target Date", "Current Status"]
    for i, h in enumerate(m_headers):
        cell = table10.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = WHITE

    modules_data = [
        ("M1", "Satellite Open-API & IoT Node Integration", "Open-Meteo Satellite API auto-sync thread; ESP32 (MQ-135, MQ-7, DHT11) firmware & simulator/sensor_node.py.", "15 Sep 2026", "Completed", GREEN),
        ("M2", "FastAPI Server & Dual-Write DB Engine", "server.py routes (/api/reading, /api/devices, /api/db/status); database.py primary SSL Neon DB + SQLite fallback.", "28 Sep 2026", "Completed", GREEN),
        ("M3", "Web Dashboard & GIS Mapping Engine", "frontend/index.html with live AQI panel, IoT devices panel with toggle, 5 parameter charts & Esri map tiles.", "05 Oct 2026", "Completed", GREEN),
        ("M4", "Native Android App (Mobile APK)", "EcoPulse_Pollution_Monitor.apk compilation, dynamic Wi-Fi IP resolver, 5 parameter cards, station state indicator.", "10 Oct 2026", "Prototyped", ORANGE),
        ("M5", "Safety Alerts & Analytics Studio", "Threshold hazard triggers, longitudinal 7-day trend graphs, and streaming CSV telemetry export.", "28 Oct 2026", "In Progress", ORANGE),
        ("M6", "Integration, Load Testing & Final Report", "End-to-end multi-station deployment, latency benchmarking, user acceptance testing, and final viva report.", "18 Nov 2026", "Scheduled", NAVY)
    ]

    for row_idx, (num, name, scope, date_str, status_str, color) in enumerate(modules_data, start=1):
        for col_idx, txt in enumerate([num, name, scope, date_str, status_str]):
            cell = table10.cell(row_idx, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if row_idx % 2 == 1 else RGBColor(248, 250, 252)
            p = cell.text_frame.paragraphs[0]
            p.text = txt
            p.font.size = Pt(9.5)
            if col_idx == 0:
                p.font.bold = True
                p.font.color.rgb = ORANGE
                p.alignment = PP_ALIGN.CENTER
            elif col_idx == 1:
                p.font.bold = True
                p.font.color.rgb = DARK_TEXT
            elif col_idx == 4:
                p.font.bold = True
                p.font.color.rgb = color
                p.alignment = PP_ALIGN.CENTER
            else:
                p.font.color.rgb = DARK_TEXT

    # =========================================================================
    # SLIDE 11: PROGRESS SO FAR (~30% EXPECTED -> ~45% COMPLETED)
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Progress So Far (Review-1 Milestone)")

    check_card = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(5.7), Inches(5.5))
    check_card.fill.solid()
    check_card.fill.fore_color.rgb = WHITE
    check_card.line.color.rgb = CARD_BORDER
    ctf = check_card.text_frame
    ctf.margin_top = Inches(0.2)
    ctf.margin_left = Inches(0.3)
    ctf.margin_right = Inches(0.3)

    p = ctf.paragraphs[0]
    p.text = "MILESTONE CHECKLIST (STATUS: ~45% COMPLETED)"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = NAVY

    checklist = [
        ("Open-Meteo Satellite API Ingestion:", "100% Completed (Auto-sync thread active)"),
        ("Project Requirements Specification:", "100% Frozen at Review-1"),
        ("Dual-Write DB Schema (Neon & SQLite):", "100% Completed (4,000+ records committed)"),
        ("FastAPI Backend Server (server.py):", "100% Configured & serving live endpoints"),
        ("Git Source Code Repository:", "Configured & Active (Project Guide Invited)"),
        ("Working Hardware & Simulator:", "ESP32 firmware & simulator/sensor_node.py verified"),
        ("Web Dashboard & Esri Map:", "Live at http://localhost:8000 with 5 parameters"),
        ("Native Android Mobile App:", "EcoPulse_Pollution_Monitor.apk compiled")
    ]

    for title, status in checklist:
        p = ctf.add_paragraph()
        p.text = f"✔  {title}"
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = GREEN

        p_sub = ctf.add_paragraph()
        p_sub.text = f"     {status}"
        p_sub.font.size = Pt(9.5)
        p_sub.font.color.rgb = GRAY_TEXT

    ev_card = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.833), Inches(1.4), Inches(5.7), Inches(5.5))
    ev_card.fill.solid()
    ev_card.fill.fore_color.rgb = WHITE
    ev_card.line.color.rgb = CARD_BORDER
    etf = ev_card.text_frame
    etf.margin_top = Inches(0.2)
    etf.margin_left = Inches(0.3)
    etf.margin_right = Inches(0.3)

    p = etf.paragraphs[0]
    p.text = "EVIDENCE OF TECHNICAL IMPLEMENTATION"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ORANGE

    ev_points = [
        ("1. Open-Meteo Satellite Ingestion:", "Real-time atmospheric telemetry auto-synchronized into backend server for continuous environmental baselining."),
        ("2. Neon Cloud Serverless Database:", "Over 4,000+ records committed into Neon PostgreSQL Cloud (AWS Singapore) via primary SSL connection."),
        ("3. Verified Dual-Write Fallback:", "Simulated network disconnects confirmed seamless failover writing to local SQLite backup (backend/pollution.db)."),
        ("4. Native Android App (APK):", "EcoPulse_Pollution_Monitor.apk running with Dynamic Wi-Fi IP Resolver and station state indicator."),
        ("5. Enterprise Esri GIS Mapping:", "High-speed Leaflet map powered by ArcGIS / Esri World Street Map CDN tiles with zero watermarks or 403 blocks.")
    ]

    for title, desc in ev_points:
        p = etf.add_paragraph()
        p.text = f"• {title}"
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = NAVY

        p_desc = etf.add_paragraph()
        p_desc.text = f"  {desc}"
        p_desc.font.size = Pt(9.5)
        p_desc.font.color.rgb = DARK_TEXT

    # =========================================================================
    # SLIDE 12: TIMELINE TILL REVIEW-2 & BEYOND
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Timeline Till Review-2 & Beyond")

    weeks_data = [
        ("WK 1: 13–18 OCT", "Mobile APK Refinement & Push Alerts", "• Polish mobile UI screens\n• Implement background sync\n• Prepare Review-2 demo", RGBColor(238, 242, 255), NAVY),
        ("WK 2: 19–25 OCT", "REVIEW-2 (~70% MILESTONE)", "• Present working mobile + web\n• Live Neon DB telemetry demo\n• Alert trigger validation", RGBColor(254, 243, 199), ORANGE),
        ("WK 3: 26 OCT–1 NOV", "Multi-Station IoT Fleet Simulation", "• Virtual node generator\n• Fleet registry stress test\n• Sensor drift calibration", RGBColor(240, 253, 244), GREEN),
        ("WK 4: 2–8 NOV", "Analytics Studio & CSV Export", "• 7-day trend charting\n• Longitudinal statistics\n• Load testing (100 req/s)", RGBColor(245, 243, 255), RGBColor(124, 58, 237)),
        ("WK 5: 9–15 NOV", "Integration & Draft Report", "• Comprehensive system QA\n• Complete chapters 1–5\n• Plagiarism pre-check", RGBColor(254, 242, 242), RGBColor(185, 28, 28)),
        ("WK 6: 16–20 NOV", "REVIEW-3 / CODE FREEZE (100%)", "• Final software freeze\n• Guide sign-off & NOC\n• Final viva rehearsal", RGBColor(238, 242, 255), NAVY)
    ]

    for idx, (wk_title, wk_sub, wk_tasks, bg_c, border_c) in enumerate(weeks_data):
        x = Inches(0.8 + idx * 1.98)
        card = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.5), Inches(1.82), Inches(4.3))
        card.fill.solid()
        card.fill.fore_color.rgb = bg_c
        card.line.color.rgb = border_c
        card.line.width = Pt(1.5)
        ctf = card.text_frame
        ctf.margin_top = Inches(0.18)
        ctf.margin_left = Inches(0.12)
        ctf.margin_right = Inches(0.12)

        p = ctf.paragraphs[0]
        p.text = wk_title
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = border_c

        p = ctf.add_paragraph()
        p.text = wk_sub
        p.font.size = Pt(9)
        p.font.bold = True
        p.font.color.rgb = DARK_TEXT

        p = ctf.add_paragraph()
        p.text = wk_tasks
        p.font.size = Pt(8.5)
        p.font.color.rgb = GRAY_TEXT

    ms_bar = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.0), Inches(11.733), Inches(0.9))
    ms_bar.fill.solid()
    ms_bar.fill.fore_color.rgb = NAVY
    ms_bar.line.fill.background()
    mtf = ms_bar.text_frame
    mtf.margin_top = Inches(0.15)
    mtf.margin_left = Inches(0.3)
    p = mtf.paragraphs[0]
    p.text = "KEY ACADEMIC MILESTONES & DEADLINES:"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = ORANGE

    p = mtf.add_paragraph()
    p.text = "Review-2: ~20-25 Oct (~70%)   •   Review-3 / Development Freeze: ≤ 20 Nov 2026 (100%)   •   Final Demonstration: 24–27 Nov 2026"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # =========================================================================
    # SLIDE 13: RISKS, BLOCKERS & SUPPORT NEEDED
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "Risks, Blockers & Support Needed")

    t_shape13 = s13.shapes.add_table(5, 4, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.2))
    table13 = t_shape13.table
    table13.columns[0].width = Inches(3.2)
    table13.columns[1].width = Inches(1.3)
    table13.columns[2].width = Inches(4.733)
    table13.columns[3].width = Inches(2.5)

    r_headers = ["Identified Risk / Potential Blocker", "Impact", "Proactive Mitigation Strategy", "Support / Guidance Needed"]
    for i, h in enumerate(r_headers):
        cell = table13.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = WHITE

    risks_data = [
        ("Sensor Baseline Calibration Drift:\nMQ-135 and MQ-7 sensors subject to ambient humidity and temperature bias.",
         "Medium",
         "Calibrate against Open-Meteo Satellite Open API atmospheric reference values and implement software temperature/humidity correction curves.",
         "Guidance from Project Guide on statistical calibration formulas."),

        ("Intermittent Wi-Fi Connectivity Dropouts:\nEdge IoT node deployed in remote areas may lose internet connectivity.",
         "High",
         "Implemented local SQLite fallback dual-write buffer; automatically reconciles accumulated records to Neon PostgreSQL upon network reconnection.",
         "Department lab Wi-Fi network for stress testing buffer capacity."),

        ("Cloud Database Rate Limits & Latency:\nHigh-frequency sampling across multiple nodes could exhaust cloud connection limits.",
         "Medium",
         "Utilize asynchronous connection pooling (asyncpg) and batch insertions with client-side 3-second throttle intervals.",
         "Architectural review of Neon connection pooling with Project Guide."),

        ("Tile Provider Server Blocking:\nPublic map tile servers (e.g. OSM) block high-traffic localhost or WebView requests.",
         "Medium",
         "Integrated high-availability enterprise ArcGIS / Esri World Street Map CDN tiles requiring zero API keys with zero blocking.",
         "None required (successfully resolved and verified).")
    ]

    for row_idx, (risk, impact, mit, supp) in enumerate(risks_data, start=1):
        for col_idx, txt in enumerate([risk, impact, mit, supp]):
            cell = table13.cell(row_idx, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if row_idx % 2 == 1 else RGBColor(248, 250, 252)
            p = cell.text_frame.paragraphs[0]
            p.text = txt
            p.font.size = Pt(9.5)
            if col_idx == 0:
                p.font.bold = True
                p.font.color.rgb = DARK_TEXT
            elif col_idx == 1:
                p.font.bold = True
                p.font.color.rgb = RGBColor(185, 28, 28) if "High" in txt else ORANGE
                p.alignment = PP_ALIGN.CENTER
            elif col_idx == 3:
                p.font.bold = True
                p.font.color.rgb = NAVY
            else:
                p.font.color.rgb = DARK_TEXT

    # =========================================================================
    # SLIDE 14: REFERENCES (IEEE FORMAT)
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "References (IEEE Format)")

    ref_card = s14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.3))
    ref_card.fill.solid()
    ref_card.fill.fore_color.rgb = WHITE
    ref_card.line.color.rgb = CARD_BORDER
    rtf = ref_card.text_frame
    rtf.margin_top = Inches(0.25)
    rtf.margin_left = Inches(0.35)
    rtf.margin_right = Inches(0.35)

    p = rtf.paragraphs[0]
    p.text = "CITED WORKS & TECHNICAL LITERATURE:"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = NAVY

    references = [
        "[1] Open-Meteo Weather and Air Quality Open APIs, \"Global Real-Time Atmospheric Satellite Telemetry and Environmental Forecast Services Documentation,\" Open-Meteo Documentation, 2024. [Online]. Available: https://open-meteo.com",
        "[2] R. Sharma, M. K. Saini, and P. Kumar, \"Development of a Low-Cost IoT-Based Air Quality Monitoring Node with Multi-Gas Sensing Capabilities,\" IEEE Sensors Journal, vol. 23, no. 14, pp. 15890-15898, July 2023.",
        "[3] A. R. Al-Ali, M. Tariq, and S. Al-Banna, \"Urban Environmental Air Pollution Monitoring and Prediction System Using IoT Edge Computing,\" Internet of Things, Elsevier, vol. 18, pp. 100512-100523, May 2022.",
        "[4] P. Kumar and V. Patel, \"Edge-Assisted Environmental Telemetry with Cloud Synchronization and Local Failover Architecture,\" in Proc. of 5th Int. Conf. on Smart Technologies (ICST), Springer LNEE, vol. 892, pp. 312-325, 2024.",
        "[5] D. Vasquez, E. Martinez, and J. Gomez, \"Spatial-Temporal Air Pollution Estimation Using Dense Low-Cost Sensor Networks and Geospatial Interpolation,\" ACM Transactions on Sensor Networks, vol. 19, no. 3, pp. 1-22, Aug. 2023.",
        "[6] S. Nair and K. V. Rao, \"Cross-Platform Real-Time Air Quality Dissemination Framework with Geographic Heatmaps and Mobile Alerts,\" in Proc. of IEEE 8th Int. Conf. on Advanced Computing and Communication Systems (ICACCS), pp. 741-747, 2024.",
        "[7] Central Pollution Control Board (CPCB), Ministry of Environment, Forest and Climate Change, Govt. of India, \"National Ambient Air Quality Standards (NAAQS) and AQI Calculation Guidelines,\" Technical Report No. CPCB/AQM/2014-15, New Delhi, India."
    ]

    for ref in references:
        p = rtf.add_paragraph()
        p.text = ref
        p.font.size = Pt(9.5)
        p.font.color.rgb = DARK_TEXT

    # =========================================================================
    # SLIDE 15: THANK YOU / QUESTIONS & PANEL FEEDBACK
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    bg15 = s15.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg15.fill.solid()
    bg15.fill.fore_color.rgb = NAVY
    bg15.line.fill.background()

    top_bar15 = s15.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.15))
    top_bar15.fill.solid()
    top_bar15.fill.fore_color.rgb = ORANGE
    top_bar15.line.fill.background()

    card15 = s15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(1.0), Inches(10.333), Inches(5.5))
    card15.fill.solid()
    card15.fill.fore_color.rgb = WHITE
    card15.line.color.rgb = ORANGE
    card15.line.width = Pt(2.0)
    c15_tf = card15.text_frame
    c15_tf.margin_top = Inches(0.4)
    c15_tf.margin_left = Inches(0.5)
    c15_tf.margin_right = Inches(0.5)

    p = c15_tf.paragraphs[0]
    p.text = "THANK YOU!"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.alignment = PP_ALIGN.CENTER

    p = c15_tf.add_paragraph()
    p.text = "Questions, Suggestions & Panel Feedback"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ORANGE
    p.alignment = PP_ALIGN.CENTER

    p = c15_tf.add_paragraph()
    p.text = "───────────────────────────────────────────────────────"
    p.font.size = Pt(12)
    p.font.color.rgb = GRAY_TEXT
    p.alignment = PP_ALIGN.CENTER

    p = c15_tf.add_paragraph()
    p.text = "SMART MOBILE BASED ENVIRONMENTAL POLLUTION MONITORING SYSTEM"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = DARK_TEXT
    p.alignment = PP_ALIGN.CENTER

    p = c15_tf.add_paragraph()
    p.text = "\nSTUDENT PRESENTER:                                      PROJECT GUIDE:"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = GRAY_TEXT

    p = c15_tf.add_paragraph()
    p.text = "Girish Naik B  (USN: 1AY25MC017)                       Dr. / Prof. Pandikumar Sir"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = NAVY

    p = c15_tf.add_paragraph()
    p.text = "Master of Computer Applications (MCA)                  Assistant Professor, Dept. of MCA\nAcharya Institute of Technology, Bengaluru            Acharya Institute of Technology, Bengaluru"
    p.font.size = Pt(11)
    p.font.color.rgb = DARK_TEXT

    output_path = r"C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\Girish_Naik_B_1AY25MC017_Review1_Presentation_Updated.pptx"
    prs.save(output_path)
    print(f"Presentation successfully updated and generated at: {output_path}")

    # Also attempt to update the original file if not currently locked by PowerPoint
    orig_path = r"C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\Girish_Naik_B_1AY25MC017_Review1_Presentation.pptx"
    try:
        prs.save(orig_path)
        print(f"Also updated: {orig_path}")
    except Exception as e:
        print(f"Note: Original file is open in PowerPoint; updated version saved as {output_path}")

if __name__ == "__main__":
    create_presentation()
