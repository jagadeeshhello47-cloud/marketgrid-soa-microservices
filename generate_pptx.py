import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Palette
    COLOR_BG_DARK = RGBColor(15, 23, 42)       # Slate 900
    COLOR_CARD_DARK = RGBColor(30, 41, 59)     # Slate 800
    COLOR_BORDER_DARK = RGBColor(51, 65, 85)   # Slate 700
    
    COLOR_PRIMARY = RGBColor(59, 130, 246)     # Blue 500
    COLOR_PRIMARY_LIGHT = RGBColor(147, 197, 253) # Blue 300
    COLOR_ACCENT = RGBColor(16, 185, 129)      # Emerald 500
    COLOR_AMBER = RGBColor(245, 158, 11)       # Amber 500
    COLOR_PURPLE = RGBColor(168, 85, 247)      # Purple 500
    COLOR_CYAN = RGBColor(6, 182, 212)         # Cyan 500
    
    COLOR_WHITE = RGBColor(255, 255, 255)
    COLOR_MUTED = RGBColor(148, 163, 184)      # Slate 400
    COLOR_CARD_WHITE = RGBColor(248, 250, 252)

    def set_slide_background(slide, color):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = color
        bg.line.fill.background()
        return bg

    def add_header(slide, tag_text, title_text, subtitle_text=None):
        # Category Tag Badge
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(5.0), Inches(0.4))
        tf = tag_box.text_frame
        tf.word_wrap = True
        tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0
        p = tf.paragraphs[0]
        p.text = tag_text.upper()
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_PRIMARY_LIGHT

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.85), Inches(11.7), Inches(0.8))
        tf2 = title_box.text_frame
        tf2.word_wrap = True
        tf2.margin_top = tf2.margin_bottom = tf2.margin_left = tf2.margin_right = 0
        p2 = tf2.paragraphs[0]
        p2.text = title_text
        p2.font.size = Pt(26)
        p2.font.bold = True
        p2.font.color.rgb = COLOR_WHITE

        # Subtitle
        if subtitle_text:
            sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.55), Inches(11.7), Inches(0.45))
            tf3 = sub_box.text_frame
            tf3.word_wrap = True
            tf3.margin_top = tf3.margin_bottom = tf3.margin_left = tf3.margin_right = 0
            p3 = tf3.paragraphs[0]
            p3.text = subtitle_text
            p3.font.size = Pt(13)
            p3.font.color.rgb = COLOR_MUTED

    # ==========================================
    # SLIDE 1: COVER SLIDE
    # ==========================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1, COLOR_BG_DARK)

    # Accent decorative bar
    bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.9), Inches(2.2), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = COLOR_PRIMARY
    bar.line.fill.background()

    # Event badge
    tbox = s1.shapes.add_textbox(Inches(0.8), Inches(1.2), Inches(11.5), Inches(0.5))
    p = tbox.text_frame.paragraphs[0]
    p.text = "2026–27 ODD SEMESTER • 24SDCS03A: SOA PROGRAMMING & MICROSERVICES • HACKATHON"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY_LIGHT

    # Main Project Title
    tbox2 = s1.shapes.add_textbox(Inches(0.8), Inches(1.75), Inches(11.5), Inches(1.5))
    p = tbox2.text_frame.paragraphs[0]
    p.text = "MarketGrid Commerce"
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE

    p2 = tbox2.text_frame.add_paragraph()
    p2.text = "Multi-Tenant E-Commerce Marketplace & Vendor Management System"
    p2.font.size = Pt(22)
    p2.font.color.rgb = COLOR_CYAN

    # Team Box Card
    tcard = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(3.6), Inches(11.7), Inches(3.2))
    tcard.fill.solid()
    tcard.fill.fore_color.rgb = COLOR_CARD_DARK
    tcard.line.color.rgb = COLOR_BORDER_DARK
    tcard.line.width = Pt(1.5)

    # Team ID & Project ID header
    t_header = s1.shapes.add_textbox(Inches(1.2), Inches(3.8), Inches(10.9), Inches(0.5))
    p = t_header.text_frame.paragraphs[0]
    p.text = "PROJECT ID: PS010  |  TEAM ID: PS10-S73-20  |  KLEF (KL UNIVERSITY)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = COLOR_AMBER

    # 3 Team Members Columns
    members = [
        {"role": "TEAM LEAD", "name": "Pasumarthi Sitaram Jagadeesh", "id": "2400032556", "focus": "System Architecture, API Gateway, JWT Security & DTI", "color": COLOR_PRIMARY},
        {"role": "TEAM MEMBER", "name": "Borra Chandra Sai Pavan", "id": "2400032054", "focus": "Service Discovery (Eureka), Product Catalog & OpenFeign", "color": COLOR_ACCENT},
        {"role": "TEAM MEMBER", "name": "Biradhavada Rohanraj", "id": "2400033042", "focus": "Order Management, Vendor Tenancy & Multi-Currency Storefront", "color": COLOR_PURPLE}
    ]

    col_w = Inches(3.4)
    col_gap = Inches(0.3)
    left_start = Inches(1.2)

    for i, m in enumerate(members):
        col_left = left_start + i * (col_w + col_gap)
        m_box = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col_left, Inches(4.4), col_w, Inches(2.1))
        m_box.fill.solid()
        m_box.fill.fore_color.rgb = RGBColor(20, 30, 48)
        m_box.line.color.rgb = m["color"]
        m_box.line.width = Pt(1)

        tf = m_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.2)
        
        p0 = tf.paragraphs[0]
        p0.text = m["role"]
        p0.font.size = Pt(11)
        p0.font.bold = True
        p0.font.color.rgb = m["color"]

        p1 = tf.add_paragraph()
        p1.text = m["name"]
        p1.font.size = Pt(13)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_WHITE

        p2 = tf.add_paragraph()
        p2.text = f"ID: {m['id']}"
        p2.font.size = Pt(11)
        p2.font.color.rgb = COLOR_AMBER

        p3 = tf.add_paragraph()
        p3.text = m["focus"]
        p3.font.size = Pt(10)
        p3.font.color.rgb = COLOR_MUTED

    # ==========================================
    # SLIDE 2: PROBLEM STATEMENT (RUBRIC 1)
    # ==========================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2, COLOR_BG_DARK)
    add_header(s2, "Rubric 1 • Problem Analysis & Requirement Specification", 
               "The Architectural Challenge: Monolith vs. Multi-Tenancy",
               "Balancing strict vendor autonomy and data isolation against a frictionless unified consumer storefront.")

    cards_data = [
        {
            "tag": "CHALLENGE 1",
            "title": "Vendor Data Isolation Dilemma",
            "points": [
                "Monolithic e-commerce mixes tenant records into shared tables without strict service boundaries.",
                "Risk of cross-tenant data leaks (inventory counts, pricing strategies, customer orders).",
                "Vendors require independent catalog administration without impacting other marketplace sellers."
            ],
            "accent": COLOR_AMBER
        },
        {
            "tag": "CHALLENGE 2",
            "title": "Unified Customer Shopping Friction",
            "points": [
                "Shoppers demand a single unified digital cart with products from multiple independent vendors.",
                "Atomic checkout must coordinate multi-tenant inventory reservations seamlessly.",
                "Traditional systems force separate checkouts per vendor, crippling user conversion."
            ],
            "accent": COLOR_CYAN
        },
        {
            "tag": "CHALLENGE 3",
            "title": "Scalability & Fault Propagation",
            "points": [
                "A surge in browsing traffic on one vendor's catalog can crash checkout for all other sellers.",
                "Coupled databases cause cascading downtime and prevent independent tenant scaling.",
                "Need for distributed, container-ready microservices with resilient service discovery."
            ],
            "accent": COLOR_PURPLE
        }
    ]

    card_w = Inches(3.7)
    card_gap = Inches(0.3)
    c_left = Inches(0.8)

    for i, c in enumerate(cards_data):
        bx = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, c_left + i*(card_w + card_gap), Inches(2.2), card_w, Inches(4.6))
        bx.fill.solid()
        bx.fill.fore_color.rgb = COLOR_CARD_DARK
        bx.line.color.rgb = c["accent"]
        bx.line.width = Pt(1.5)

        tf = bx.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.3)
        
        p0 = tf.paragraphs[0]
        p0.text = c["tag"]
        p0.font.size = Pt(11)
        p0.font.bold = True
        p0.font.color.rgb = c["accent"]

        p1 = tf.add_paragraph()
        p1.text = c["title"]
        p1.font.size = Pt(15)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_WHITE

        for pt in c["points"]:
            pp = tf.add_paragraph()
            pp.text = "• " + pt
            pp.font.size = Pt(11)
            pp.font.color.rgb = COLOR_MUTED
            pp.space_before = Pt(8)

    # ==========================================
    # SLIDE 3: DESIGN THINKING & INNOVATION (DTI) (RUBRIC 4)
    # ==========================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3, COLOR_BG_DARK)
    add_header(s3, "Rubric 4 • Design Thinking & Innovation (DTI) Journey", 
               "From Empathy to Production: 5 Stages of Innovation",
               "Documented and publicly shared in our LinkedIn Engineering Article for end-to-end peer review.")

    dti_steps = [
        {"num": "01", "stage": "EMPATHIZE", "desc": "Interviews with vendors and shoppers to map conflicting priorities: isolated seller operations vs. 1-click multi-vendor shopping.", "color": COLOR_PRIMARY},
        {"num": "02", "stage": "DEFINE", "desc": "Core HMW Statement: 'How might we architect a distributed microservices platform enabling tenant isolation with unified cart execution?'", "color": COLOR_CYAN},
        {"num": "03", "stage": "IDEATE", "desc": "Evaluated database-per-service vs. schema isolation, centralized API Gateway routing, and OpenFeign declarative RPC.", "color": COLOR_ACCENT},
        {"num": "04", "stage": "PROTOTYPE", "desc": "Engineered 5 Spring Boot 3 microservices with Netflix Eureka discovery, JJWT authentication filter, and PostgreSQL.", "color": COLOR_AMBER},
        {"num": "05", "stage": "TEST", "desc": "Rigorous Postman test collections validating cross-tenant orders, token authorization, and 50+ item catalog rendering.", "color": COLOR_PURPLE}
    ]

    step_w = Inches(2.18)
    step_gap = Inches(0.2)
    s_left = Inches(0.8)

    for i, st in enumerate(dti_steps):
        bx = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, s_left + i*(step_w + step_gap), Inches(2.2), step_w, Inches(4.6))
        bx.fill.solid()
        bx.fill.fore_color.rgb = COLOR_CARD_DARK
        bx.line.color.rgb = st["color"]
        bx.line.width = Pt(1.5)

        tf = bx.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.25)

        p0 = tf.paragraphs[0]
        p0.text = st["num"]
        p0.font.size = Pt(28)
        p0.font.bold = True
        p0.font.color.rgb = st["color"]

        p1 = tf.add_paragraph()
        p1.text = st["stage"]
        p1.font.size = Pt(14)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_WHITE

        p2 = tf.add_paragraph()
        p2.text = st["desc"]
        p2.font.size = Pt(11)
        p2.font.color.rgb = COLOR_MUTED
        p2.space_before = Pt(10)

    # ==========================================
    # SLIDE 4: SYSTEM ARCHITECTURE OVERVIEW (RUBRICS 2 & 3)
    # ==========================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4, COLOR_BG_DARK)
    add_header(s4, "Rubrics 2 & 3 • Microservice Identification & Gateway Routing", 
               "MarketGrid Distributed Microservices Architecture",
               "Decoupled service ecosystem communicating via Spring Cloud Gateway, Eureka Registry, and OpenFeign.")

    # Gateway Box
    gw = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.2), Inches(4.5), Inches(4.6))
    gw.fill.solid()
    gw.fill.fore_color.rgb = COLOR_CARD_DARK
    gw.line.color.rgb = COLOR_PRIMARY
    gw.line.width = Pt(2)
    tf = gw.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.3)
    p = tf.paragraphs[0]
    p.text = "SPRING CLOUD GATEWAY (Port 8080)"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY_LIGHT
    
    gw_points = [
        "Single Edge Ingress for Web & Mobile Clients",
        "Custom JWT AuthenticationFilter validation",
        "Path-based dynamic routing via lb:// URI",
        "Context header injection: X-User-Id, X-User-Role, X-Tenant-Id",
        "CORS policy & unified error handling"
    ]
    for pt in gw_points:
        pp = tf.add_paragraph()
        pp.text = "✔ " + pt
        pp.font.size = Pt(11)
        pp.font.color.rgb = COLOR_MUTED
        pp.space_before = Pt(8)

    # Eureka Box Top Right
    eu = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.6), Inches(2.2), Inches(6.9), Inches(1.5))
    eu.fill.solid()
    eu.fill.fore_color.rgb = RGBColor(20, 30, 48)
    eu.line.color.rgb = COLOR_ACCENT
    eu.line.width = Pt(1.5)
    tf = eu.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.25)
    p = tf.paragraphs[0]
    p.text = "NETFLIX EUREKA SERVICE REGISTRY (Port 8761)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLOR_ACCENT
    p2 = tf.add_paragraph()
    p2.text = "Zero hardcoded addresses. Dynamic instance heartbeat monitoring (30s) and client-side load balancing."
    p2.font.size = Pt(11)
    p2.font.color.rgb = COLOR_MUTED

    # Downstream Services Grid (4 boxes)
    services = [
        {"name": "USER-SERVICE (8081)", "desc": "BCrypt Auth, JJWT generation, Role-based tokens", "color": COLOR_AMBER},
        {"name": "VENDOR-SERVICE (8082)", "desc": "Tenant onboarding, KYC, Vendor profile governance", "color": COLOR_PURPLE},
        {"name": "PRODUCT-SERVICE (8083)", "desc": "50+ Multi-tenant products, stock reservation, search", "color": COLOR_CYAN},
        {"name": "ORDER-SERVICE (8084)", "desc": "OpenFeign inter-service calls, multi-vendor cart checkout", "color": COLOR_PRIMARY}
    ]

    for idx, s in enumerate(services):
        row = idx // 2
        col = idx % 2
        s_left = Inches(5.6) + col * Inches(3.55)
        s_top = Inches(3.9) + row * Inches(1.45)

        bx = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, s_left, s_top, Inches(3.35), Inches(1.3))
        bx.fill.solid()
        bx.fill.fore_color.rgb = COLOR_CARD_DARK
        bx.line.color.rgb = s["color"]
        bx.line.width = Pt(1)

        tf = bx.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.2)
        p = tf.paragraphs[0]
        p.text = s["name"]
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = s["color"]

        p2 = tf.add_paragraph()
        p2.text = s["desc"]
        p2.font.size = Pt(10)
        p2.font.color.rgb = COLOR_MUTED

    # Bottom Database Bar
    db = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.6), Inches(6.5), Inches(6.9), Inches(0.35))
    db.fill.solid()
    db.fill.fore_color.rgb = COLOR_BORDER_DARK
    db.line.fill.background()
    p = db.text_frame.paragraphs[0]
    p.text = "POSTGRESQL DATABASE (marketgrid_db:5432) — Isolated Tenant Schemas & ACID Boundaries"
    p.font.size = Pt(10)
    p.font.bold = True
    p.alignment = PP_ALIGN.CENTER
    p.font.color.rgb = COLOR_WHITE

    # ==========================================
    # SLIDE 5: SERVICE DISCOVERY - NETFLIX EUREKA (RUBRIC 2)
    # ==========================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5, COLOR_BG_DARK)
    add_header(s5, "Rubric 2 • Dynamic Service Discovery Deep Dive", 
               "Netflix Eureka Registry & Resilient Discovery",
               "Eliminating static configuration and enabling seamless horizontal microservice autoscaling.")

    features = [
        {"title": "Zero Hardcoded Addresses", "desc": "Downstream services locate each other purely by Service ID (e.g. 'PRODUCT-SERVICE', 'ORDER-SERVICE') instead of brittle static IPs.", "color": COLOR_ACCENT},
        {"title": "Automated Heartbeat & Health Checks", "desc": "Microservices send renewal heartbeats every 30 seconds. Eureka evicts unresponsive instances automatically, ensuring high availability.", "color": COLOR_PRIMARY},
        {"title": "Client-Side Load Balancing", "desc": "Integrated Spring Cloud LoadBalancer evenly distributes consumer requests across multiple registered instances with round-robin failover.", "color": COLOR_CYAN},
        {"title": "Live Management Dashboard", "desc": "The Eureka Web Console on Port 8761 provides instant real-time visualization of all 5 active instances, host status, and uptime.", "color": COLOR_AMBER}
    ]

    card_w = Inches(5.7)
    card_h = Inches(2.2)
    
    for i, f in enumerate(features):
        r = i // 2
        c = i % 2
        bx = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + c*Inches(6.0), Inches(2.2) + r*Inches(2.4), card_w, card_h)
        bx.fill.solid()
        bx.fill.fore_color.rgb = COLOR_CARD_DARK
        bx.line.color.rgb = f["color"]
        bx.line.width = Pt(1.5)

        tf = bx.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.3)

        p = tf.paragraphs[0]
        p.text = f["title"]
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = f["color"]

        p2 = tf.add_paragraph()
        p2.text = f["desc"]
        p2.font.size = Pt(12)
        p2.font.color.rgb = COLOR_MUTED
        p2.space_before = Pt(8)

    # ==========================================
    # SLIDE 6: API GATEWAY & EDGE SECURITY (RUBRIC 3)
    # ==========================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6, COLOR_BG_DARK)
    add_header(s6, "Rubric 3 • API Gateway Configuration & Edge Security", 
               "Spring Cloud Gateway & JWT Authentication Filter",
               "Zero-Trust edge architecture validating tokens and enforcing role & tenant security boundaries.")

    gw_steps = [
        {"step": "STEP 1: INGRESS", "title": "Client Request", "detail": "Client sends HTTP request to Port 8080 with Bearer JWT token in Authorization header."},
        {"step": "STEP 2: FILTER", "title": "AuthenticationFilter", "detail": "Gateway intercepts request, verifies token signature with HMAC-SHA256, checks expiration."},
        {"step": "STEP 3: ENRICH", "title": "Header Injection", "detail": "Gateway mutates downstream request, injecting X-User-Id, X-User-Role, and X-Tenant-Id."},
        {"step": "STEP 4: ROUTE", "title": "LoadBalanced Dispatch", "detail": "Dispatches request to lb://PRODUCT-SERVICE or lb://ORDER-SERVICE via Eureka registry."}
    ]

    col_w = Inches(2.7)
    for i, gs in enumerate(gw_steps):
        bx = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + i*Inches(2.95), Inches(2.2), col_w, Inches(4.6))
        bx.fill.solid()
        bx.fill.fore_color.rgb = COLOR_CARD_DARK
        bx.line.color.rgb = COLOR_PRIMARY
        bx.line.width = Pt(1.5)

        tf = bx.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.25)

        p = tf.paragraphs[0]
        p.text = gs["step"]
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = COLOR_AMBER

        p1 = tf.add_paragraph()
        p1.text = gs["title"]
        p1.font.size = Pt(15)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_WHITE

        p2 = tf.add_paragraph()
        p2.text = gs["detail"]
        p2.font.size = Pt(11)
        p2.font.color.rgb = COLOR_MUTED
        p2.space_before = Pt(10)

    # ==========================================
    # SLIDE 7: MULTI-TENANT CATALOG & LOCALIZATION
    # ==========================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7, COLOR_BG_DARK)
    add_header(s7, "Feature Highlight • Multi-Tenant Catalog & Indian Localization", 
               "55+ Verified Products with Dynamic Rupee (₹) Pricing",
               "Simulating a real-world enterprise retail experience across independent tenant stores.")

    tenants = [
        {
            "tenant": "TENANT_TECH",
            "name": "TechNova Innovations",
            "count": "18 Products",
            "catalog": "OLED ApexBooks, Stealth Gaming 16, 4K Monitors, NVMe Gen4 SSDs, Wi-Fi 7 Routers, Mechanical RGB Keyboards.",
            "color": COLOR_PRIMARY
        },
        {
            "tenant": "TENANT_APEX",
            "name": "Apex Audio Labs",
            "count": "18 Products",
            "catalog": "SoundBuds Pro ANC, 50mm Studio Monitors, Handcrafted Walnut Turntables, 80W Party Speakers, Broadcast XLR Mics.",
            "color": COLOR_ACCENT
        },
        {
            "tenant": "TENANT_MANI",
            "name": "Mani Smart Gadgets",
            "count": "19 Products",
            "catalog": "ChronoSteel Smartwatches, 100W GaN Fast Chargers, 30,000mAh Power Banks, 4K GPS Drones, 2K 360 Security Cams.",
            "color": COLOR_PURPLE
        }
    ]

    t_w = Inches(3.7)
    for i, t in enumerate(tenants):
        bx = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + i*Inches(4.0), Inches(2.2), t_w, Inches(4.6))
        bx.fill.solid()
        bx.fill.fore_color.rgb = COLOR_CARD_DARK
        bx.line.color.rgb = t["color"]
        bx.line.width = Pt(1.5)

        tf = bx.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.3)

        p = tf.paragraphs[0]
        p.text = t["tenant"]
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = t["color"]

        p1 = tf.add_paragraph()
        p1.text = t["name"]
        p1.font.size = Pt(16)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_WHITE

        p2 = tf.add_paragraph()
        p2.text = t["count"]
        p2.font.size = Pt(12)
        p2.font.bold = True
        p2.font.color.rgb = COLOR_AMBER
        p2.space_before = Pt(4)

        p3 = tf.add_paragraph()
        p3.text = t["catalog"]
        p3.font.size = Pt(11)
        p3.font.color.rgb = COLOR_MUTED
        p3.space_before = Pt(10)

        p4 = tf.add_paragraph()
        p4.text = "Features: Real Indian Rupee prices (₹1,499 - ₹99,999), HD Unsplash imagery, dynamic stock indicators, and instant Add-to-Cart."
        p4.font.size = Pt(10)
        p4.font.color.rgb = COLOR_PRIMARY_LIGHT
        p4.space_before = Pt(12)

    # ==========================================
    # SLIDE 8: INTER-SERVICE COMMUNICATION (OPENFEIGN)
    # ==========================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8, COLOR_BG_DARK)
    add_header(s8, "Architectural Pattern • Declarative Inter-Service Communication", 
               "Spring Cloud OpenFeign RPC & Atomic Checkout",
               "Coordinating order placement, inventory verification, and tenant isolation without tight coupling.")

    cards_feign = [
        {
            "title": "Declarative Feign Client Interface",
            "desc": "@FeignClient(name = 'PRODUCT-SERVICE') binds seamlessly to Eureka. No low-level RestTemplate or HttpClient boilerplate code.",
            "color": COLOR_CYAN
        },
        {
            "title": "Atomic Multi-Vendor Cart Execution",
            "desc": "Shopper places one unified order. Order Service executes parallel Feign RPC calls to verify prices and decrement stock across multiple tenants.",
            "color": COLOR_AMBER
        },
        {
            "title": "Fault Resilience & Circuit Breaking",
            "desc": "Built-in integration with Spring Cloud LoadBalancer and resilience patterns ensures graceful fallbacks if a downstream service degrades.",
            "color": COLOR_ACCENT
        }
    ]

    for i, cf in enumerate(cards_feign):
        bx = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + i*Inches(4.0), Inches(2.2), Inches(3.7), Inches(4.6))
        bx.fill.solid()
        bx.fill.fore_color.rgb = COLOR_CARD_DARK
        bx.line.color.rgb = cf["color"]
        bx.line.width = Pt(1.5)

        tf = bx.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.3)

        p = tf.paragraphs[0]
        p.text = f"FEATURE 0{i+1}"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = cf["color"]

        p1 = tf.add_paragraph()
        p1.text = cf["title"]
        p1.font.size = Pt(16)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_WHITE

        p2 = tf.add_paragraph()
        p2.text = cf["desc"]
        p2.font.size = Pt(11)
        p2.font.color.rgb = COLOR_MUTED
        p2.space_before = Pt(10)

    # ==========================================
    # SLIDE 9: TECHNOLOGY STACK & SPECIFICATIONS
    # ==========================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9, COLOR_BG_DARK)
    add_header(s9, "Technical Implementation • Production Grade Engineering", 
               "Enterprise Technology Stack Specifications",
               "Built on industry standard LTS releases and cloud-native microservices frameworks.")

    tech_categories = [
        {"cat": "CORE BACKEND", "techs": ["Java 21 LTS", "Spring Boot 3.3.4", "Spring Cloud 2023.0.3", "Spring Security 6", "JJWT 0.12.6"], "color": COLOR_PRIMARY},
        {"cat": "MICROSERVICES INFRA", "techs": ["Netflix Eureka Registry (8761)", "Spring Cloud Gateway (8080)", "Spring Cloud OpenFeign", "Spring Data JPA & Hibernate 6"], "color": COLOR_ACCENT},
        {"cat": "PERSISTENCE & SECURITY", "techs": ["PostgreSQL 18 (marketgrid_db)", "BCrypt Password Hashing", "HMAC-SHA256 Token Signing", "Downstream Context Headers"], "color": COLOR_AMBER},
        {"cat": "STOREFRONT & DEVOPS", "techs": ["HTML5 & Vanilla ES6+ JS", "Bootstrap 5.3 & FontAwesome 6", "Git Version Control & GitHub", "Node.js Static Web Server"], "color": COLOR_PURPLE}
    ]

    for i, tc in enumerate(tech_categories):
        bx = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + i*Inches(2.95), Inches(2.2), Inches(2.7), Inches(4.6))
        bx.fill.solid()
        bx.fill.fore_color.rgb = COLOR_CARD_DARK
        bx.line.color.rgb = tc["color"]
        bx.line.width = Pt(1.5)

        tf = bx.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.25)

        p = tf.paragraphs[0]
        p.text = tc["cat"]
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = tc["color"]

        for t in tc["techs"]:
            pp = tf.add_paragraph()
            pp.text = "• " + t
            pp.font.size = Pt(11)
            pp.font.color.rgb = COLOR_WHITE
            pp.space_before = Pt(8)

    # ==========================================
    # SLIDE 10: REVIEW 1 EVALUATION MATRIX
    # ==========================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10, COLOR_BG_DARK)
    add_header(s10, "Hackathon Evaluation • Full Compliance Checklist", 
               "Review 1 Rubrics Compliance Matrix (40 / 40 Marks)",
               "Comprehensive demonstration alignment against all End-Semester Hackathon evaluation criteria.")

    rubrics = [
        {"num": "RUBRIC 1 (10M)", "title": "Problem Analysis & Requirements", "status": "LEVEL 1: Deep analysis and Complete Structure", "evidence": "Documented in LinkedIn DTI article. Addressed vendor tenancy vs. single-cart friction with clean requirement specifications.", "color": COLOR_ACCENT},
        {"num": "RUBRIC 2 (10M)", "title": "Microservice ID & Discovery", "status": "LEVEL 1: Highly modular design implemented", "evidence": "5 distinct services registered on Netflix Eureka (Port 8761) with zero hardcoded IPs and client-side load balancing.", "color": COLOR_PRIMARY},
        {"num": "RUBRIC 3 (10M)", "title": "API Gateway Configuration", "status": "LEVEL 1: Optimized and secure", "evidence": "Spring Cloud Gateway (Port 8080) with custom JWT AuthenticationFilter, route predicates, and context header injection.", "color": COLOR_CYAN},
        {"num": "RUBRIC 4 (10M)", "title": "LinkedIn Article with DTI", "status": "LEVEL 1: Excellent Article with GitHub Project Link", "evidence": "Live published LinkedIn article detailing Empathize → Define → Ideate → Prototype → Test with GitHub repository link.", "color": COLOR_PURPLE}
    ]

    for i, r in enumerate(rubrics):
        bx = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + i*Inches(2.95), Inches(2.2), Inches(2.7), Inches(4.6))
        bx.fill.solid()
        bx.fill.fore_color.rgb = COLOR_CARD_DARK
        bx.line.color.rgb = r["color"]
        bx.line.width = Pt(1.5)

        tf = bx.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.25)

        p = tf.paragraphs[0]
        p.text = r["num"]
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = r["color"]

        p1 = tf.add_paragraph()
        p1.text = r["title"]
        p1.font.size = Pt(14)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_WHITE

        p2 = tf.add_paragraph()
        p2.text = r["status"]
        p2.font.size = Pt(10)
        p2.font.bold = True
        p2.font.color.rgb = COLOR_AMBER
        p2.space_before = Pt(6)

        p3 = tf.add_paragraph()
        p3.text = r["evidence"]
        p3.font.size = Pt(10)
        p3.font.color.rgb = COLOR_MUTED
        p3.space_before = Pt(8)

    # ==========================================
    # SLIDE 11: TEAM CONTRIBUTIONS & REVIEW 2 ROADMAP
    # ==========================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11, COLOR_BG_DARK)
    add_header(s11, "Team Contributions & Hackathon Progress", 
               "Individual Roles & Add-On Feature Readiness",
               "Clear division of responsibilities and preparation for Review 2 (1:00 AM – 4:00 AM) add-on.")

    team_members = [
        {
            "name": "Pasumarthi Sitaram Jagadeesh (Lead)",
            "id": "2400032556",
            "duties": [
                "Architected overall multi-tenant microservices topology.",
                "Engineered Spring Cloud Gateway with JWT AuthenticationFilter.",
                "Authored & published the LinkedIn DTI Engineering Article.",
                "Configured GitHub repository, branch policies, and deployment."
            ],
            "color": COLOR_PRIMARY
        },
        {
            "name": "Borra Chandra Sai Pavan",
            "id": "2400032054",
            "duties": [
                "Implemented Netflix Eureka Service Discovery on Port 8761.",
                "Engineered Product Service with 55+ multi-tenant catalog items.",
                "Configured Spring Cloud OpenFeign declarative inter-service RPC.",
                "Handled database seeding and PostgreSQL persistence queries."
            ],
            "color": COLOR_ACCENT
        },
        {
            "name": "Biradhavada Rohanraj",
            "id": "2400033042",
            "duties": [
                "Developed Order Service multi-vendor atomic checkout logic.",
                "Implemented Vendor tenancy onboarding & catalog governance.",
                "Built responsive Web Storefront with dynamic Indian Rupee (₹) pricing.",
                "Created product detail modal popups and shopping cart state."
            ],
            "color": COLOR_PURPLE
        }
    ]

    for i, tm in enumerate(team_members):
        bx = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + i*Inches(4.0), Inches(2.2), Inches(3.7), Inches(4.6))
        bx.fill.solid()
        bx.fill.fore_color.rgb = COLOR_CARD_DARK
        bx.line.color.rgb = tm["color"]
        bx.line.width = Pt(1.5)

        tf = bx.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.3)

        p = tf.paragraphs[0]
        p.text = tm["name"]
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = COLOR_WHITE

        p1 = tf.add_paragraph()
        p1.text = f"University ID: {tm['id']}"
        p1.font.size = Pt(11)
        p1.font.bold = True
        p1.font.color.rgb = tm["color"]

        for d in tm["duties"]:
            pp = tf.add_paragraph()
            pp.text = "✔ " + d
            pp.font.size = Pt(10)
            pp.font.color.rgb = COLOR_MUTED
            pp.space_before = Pt(6)

    # ==========================================
    # SLIDE 12: CONCLUSION & LIVE DEMO LINKS
    # ==========================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12, COLOR_BG_DARK)
    add_header(s12, "Summary & Live System Demonstration", 
               "MarketGrid Commerce — Live Microservices Demo",
               "All services active, discoverable, authenticated, and serving real-time requests.")

    demo_endpoints = [
        {"title": "Web Storefront Portal", "url": "http://localhost:3000", "desc": "Interactive UI with 55+ products, INR (₹) currency toggle, and instant cart."},
        {"title": "Eureka Service Registry", "url": "http://localhost:8761", "desc": "Live Netflix Eureka registry displaying all 5 healthy registered microservices."},
        {"title": "Spring Cloud API Gateway", "url": "http://localhost:8080", "desc": "Centralized ingress with JWT authentication filter and dynamic route dispatching."},
        {"title": "GitHub Source Repository", "url": "https://github.com/jagadeeshhello47-cloud/marketgrid-soa-microservices", "desc": "Clean Git repository with latest commits, SQL seeding, and full documentation."}
    ]

    for i, de in enumerate(demo_endpoints):
        r = i // 2
        c = i % 2
        bx = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8) + c*Inches(6.0), Inches(2.2) + r*Inches(2.3), Inches(5.7), Inches(2.1))
        bx.fill.solid()
        bx.fill.fore_color.rgb = COLOR_CARD_DARK
        bx.line.color.rgb = COLOR_PRIMARY
        bx.line.width = Pt(1.5)

        tf = bx.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = Inches(0.25)

        p = tf.paragraphs[0]
        p.text = de["title"]
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = COLOR_CYAN

        p1 = tf.add_paragraph()
        p1.text = de["url"]
        p1.font.size = Pt(11)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_AMBER
        p1.space_before = Pt(4)

        p2 = tf.add_paragraph()
        p2.text = de["desc"]
        p2.font.size = Pt(11)
        p2.font.color.rgb = COLOR_MUTED
        p2.space_before = Pt(6)

    # Save presentation
    output_path = os.path.join(os.getcwd(), "MarketGrid_Commerce_SOA_Hackathon_Review1.pptx")
    prs.save(output_path)
    print(f"SUCCESS: Presentation saved at: {output_path}")

if __name__ == "__main__":
    create_deck()
