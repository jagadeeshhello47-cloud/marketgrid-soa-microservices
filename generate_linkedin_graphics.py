import os
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = os.path.join(os.getcwd(), "linkedin_images")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def get_font(size, bold=False):
    # Try finding Windows TrueType fonts like Segoe UI, Arial, Calibri
    font_paths = [
        "C:\\Windows\\Fonts\\segoeuib.ttf" if bold else "C:\\Windows\\Fonts\\segoeui.ttf",
        "C:\\Windows\\Fonts\\arialbd.ttf" if bold else "C:\\Windows\\Fonts\\arial.ttf",
        "C:\\Windows\\Fonts\\calibrib.ttf" if bold else "C:\\Windows\\Fonts\\calibri.ttf"
    ]
    for fp in font_paths:
        if os.path.exists(fp):
            try:
                return ImageFont.truetype(fp, size)
            except Exception:
                pass
    return ImageFont.load_default()

# Colors
BG_DARK = (15, 23, 42)          # Slate 900
CARD_DARK = (30, 41, 59)        # Slate 800
CARD_HEADER = (20, 30, 48)
BORDER_COLOR = (51, 65, 85)     # Slate 700

COLOR_BLUE = (59, 130, 246)     # Primary Blue
COLOR_CYAN = (6, 182, 212)      # Cyan
COLOR_GREEN = (16, 185, 129)    # Emerald Green
COLOR_AMBER = (245, 158, 11)    # Amber
COLOR_PURPLE = (168, 85, 247)   # Purple
COLOR_WHITE = (255, 255, 255)
COLOR_MUTED = (148, 163, 184)   # Slate 400

# ==============================================================
# 1. LINKEDIN COVER BANNER (1200 x 630)
# ==============================================================
def create_cover_banner():
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), BG_DARK)
    draw = ImageDraw.Draw(img)

    # Accent Top Line
    draw.rectangle([0, 0, W, 8], fill=COLOR_BLUE)

    # Decorative background grid lines
    for x in range(0, W, 80):
        draw.line([(x, 0), (x, H)], fill=(20, 28, 50), width=1)
    for y in range(0, H, 80):
        draw.line([(0, y), (W, y)], fill=(20, 28, 50), width=1)

    # Supertitle
    f_sub = get_font(18, bold=True)
    draw.text((80, 70), "SOA PROGRAMMING & MICROSERVICES • HACKATHON 2026", font=f_sub, fill=COLOR_CYAN)

    # Main Title
    f_title = get_font(46, bold=True)
    draw.text((80, 110), "Engineering a Multi-Tenant\nE-Commerce Marketplace", font=f_title, fill=COLOR_WHITE)

    # Subtitle
    f_lead = get_font(22, bold=False)
    draw.text((80, 240), "Spring Boot 3.3  •  Spring Cloud Gateway  •  Netflix Eureka  •  Design Thinking (DTI)", font=f_lead, fill=COLOR_MUTED)

    # Central Card with Project Details
    card_top = 310
    draw.rounded_rectangle([80, card_top, W - 80, card_top + 160], radius=16, fill=CARD_DARK, outline=COLOR_BLUE, width=2)
    
    f_badge = get_font(15, bold=True)
    f_val = get_font(18, bold=True)
    f_subval = get_font(14, bold=False)

    # Col 1: Project
    draw.text((120, card_top + 25), "PROJECT ID", font=f_badge, fill=COLOR_CYAN)
    draw.text((120, card_top + 55), "PS010 - MarketGrid", font=f_val, fill=COLOR_WHITE)
    draw.text((120, card_top + 90), "Multi-Tenant Marketplace", font=f_subval, fill=COLOR_MUTED)

    # Divider 1
    draw.line([(420, card_top + 20), (420, card_top + 140)], fill=BORDER_COLOR, width=1)

    # Col 2: Team Lead
    draw.text((460, card_top + 25), "TEAM LEAD", font=f_badge, fill=COLOR_AMBER)
    draw.text((460, card_top + 55), "P. S. Jagadeesh", font=f_val, fill=COLOR_WHITE)
    draw.text((460, card_top + 90), "ID: 2400032556", font=f_subval, fill=COLOR_MUTED)

    # Divider 2
    draw.line([(760, card_top + 20), (760, card_top + 140)], fill=BORDER_COLOR, width=1)

    # Col 3: Team Members
    draw.text((800, card_top + 25), "TEAM MEMBERS", font=f_badge, fill=COLOR_GREEN)
    draw.text((800, card_top + 55), "B. Chandra Sai Pavan (2400032054)", font=f_subval, fill=COLOR_WHITE)
    draw.text((800, card_top + 85), "B. Rohanraj (2400033042)", font=f_subval, fill=COLOR_WHITE)
    draw.text((800, card_top + 115), "Team ID: PS10-S73-20 | KLEF", font=f_subval, fill=COLOR_AMBER)

    # Bottom Tech Pills
    pills = ["Java 21 LTS", "Spring Cloud 2023", "JJWT Auth", "OpenFeign RPC", "PostgreSQL 18", "Dynamic ₹ INR"]
    px = 80
    f_pill = get_font(14, bold=True)
    for p in pills:
        bbox = draw.textbbox((0, 0), p, font=f_pill)
        pw = bbox[2] - bbox[0] + 30
        draw.rounded_rectangle([px, 510, px + pw, 550], radius=12, fill=CARD_HEADER, outline=BORDER_COLOR, width=1)
        draw.text((px + 15, 520), p, font=f_pill, fill=COLOR_WHITE)
        px += pw + 15

    filepath = os.path.join(OUTPUT_DIR, "01_linkedin_cover_banner.png")
    img.save(filepath, quality=95)
    print("Generated:", filepath)

# ==============================================================
# 2. DTI FRAMEWORK DIAGRAM (1200 x 600)
# ==============================================================
def create_dti_diagram():
    W, H = 1200, 600
    img = Image.new("RGB", (W, H), BG_DARK)
    draw = ImageDraw.Draw(img)

    f_top = get_font(16, bold=True)
    f_title = get_font(32, bold=True)
    f_sub = get_font(16, bold=False)

    draw.text((60, 40), "DESIGN THINKING & INNOVATION (DTI) FRAMEWORK", font=f_top, fill=COLOR_CYAN)
    draw.text((60, 70), "The 5-Stage Engineering Lifecycle", font=f_title, fill=COLOR_WHITE)
    draw.text((60, 115), "How MarketGrid transitioned from retail dilemma to cloud-native microservices architecture.", font=f_sub, fill=COLOR_MUTED)

    stages = [
        {"num": "01", "name": "EMPATHIZE", "desc": "Analyzed vendor isolation vs. single-cart customer shopping friction.", "color": COLOR_BLUE},
        {"num": "02", "name": "DEFINE", "desc": "Problem statement: Distributed tenancy with unified multi-vendor order checkout.", "color": COLOR_CYAN},
        {"num": "03", "name": "IDEATE", "desc": "Evaluated Netflix Eureka registry, edge API Gateway JWT filter, and OpenFeign RPC.", "color": COLOR_GREEN},
        {"num": "04", "name": "PROTOTYPE", "desc": "Built 5 Spring Boot 3 microservices with PostgreSQL isolated tenancy boundaries.", "color": COLOR_AMBER},
        {"num": "05", "name": "TEST", "desc": "Rigorous Postman test collections validating auth, token propagation & cross-tenant orders.", "color": COLOR_PURPLE}
    ]

    card_w = 200
    gap = 20
    start_x = 60
    card_top = 180
    card_h = 360

    f_num = get_font(36, bold=True)
    f_stage = get_font(18, bold=True)
    f_desc = get_font(14, bold=False)

    for i, s in enumerate(stages):
        cx = start_x + i * (card_w + gap)
        draw.rounded_rectangle([cx, card_top, cx + card_w, card_top + card_h], radius=14, fill=CARD_DARK, outline=s["color"], width=2)
        
        # Step header banner
        draw.rounded_rectangle([cx, card_top, cx + card_w, card_top + 60], radius=14, fill=CARD_HEADER)
        draw.text((cx + 20, card_top + 12), s["num"], font=f_num, fill=s["color"])

        # Stage title
        draw.text((cx + 20, card_top + 80), s["name"], font=f_stage, fill=COLOR_WHITE)

        # Body text (wrapped)
        words = s["desc"].split(" ")
        lines = []
        curr_line = ""
        for w in words:
            if len(curr_line + " " + w) > 18:
                lines.append(curr_line)
                curr_line = w
            else:
                curr_line = (curr_line + " " + w).strip()
        if curr_line:
            lines.append(curr_line)

        ly = card_top + 130
        for l in lines:
            draw.text((cx + 20, ly), l, font=f_desc, fill=COLOR_MUTED)
            ly += 24

        # Arrow connector between cards
        if i < len(stages) - 1:
            arrow_x = cx + card_w + 4
            arrow_y = card_top + card_h // 2
            draw.polygon([(arrow_x, arrow_y - 8), (arrow_x + 12, arrow_y), (arrow_x, arrow_y + 8)], fill=s["color"])

    filepath = os.path.join(OUTPUT_DIR, "02_dti_framework_diagram.png")
    img.save(filepath, quality=95)
    print("Generated:", filepath)

# ==============================================================
# 3. SYSTEM ARCHITECTURE DIAGRAM (1200 x 750)
# ==============================================================
def create_architecture_diagram():
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), BG_DARK)
    draw = ImageDraw.Draw(img)

    f_top = get_font(16, bold=True)
    f_title = get_font(32, bold=True)
    f_sub = get_font(16, bold=False)

    draw.text((60, 35), "DISTRIBUTED MICROSERVICES ARCHITECTURE", font=f_top, fill=COLOR_CYAN)
    draw.text((60, 65), "MarketGrid Cloud-Native Topology", font=f_title, fill=COLOR_WHITE)
    draw.text((60, 110), "Decoupled domain services with centralized Edge Gateway and dynamic Netflix Eureka registry.", font=f_sub, fill=COLOR_MUTED)

    f_box_h = get_font(16, bold=True)
    f_box_p = get_font(13, bold=False)

    # 1. Client Tier (Left)
    draw.rounded_rectangle([60, 180, 260, 560], radius=14, fill=CARD_DARK, outline=COLOR_BLUE, width=2)
    draw.text((80, 205), "CLIENT TIER", font=f_box_h, fill=COLOR_BLUE)
    draw.text((80, 240), "• Web Portal (Port 3000)", font=f_box_p, fill=COLOR_WHITE)
    draw.text((80, 275), "• Responsive Storefront", font=f_box_p, fill=COLOR_MUTED)
    draw.text((80, 305), "• 55+ Catalog Items", font=f_box_p, fill=COLOR_MUTED)
    draw.text((80, 335), "• Dynamic ₹ INR Toggle", font=f_box_p, fill=COLOR_MUTED)
    draw.text((80, 380), "• Postman API Client", font=f_box_p, fill=COLOR_WHITE)
    draw.text((80, 410), "• Admin & Vendor Auth", font=f_box_p, fill=COLOR_MUTED)
    draw.text((80, 440), "• Automated Test Suites", font=f_box_p, fill=COLOR_MUTED)

    # Ingress Arrow
    draw.line([(260, 370), (330, 370)], fill=COLOR_BLUE, width=3)
    draw.polygon([(330, 365), (345, 370), (330, 375)], fill=COLOR_BLUE)

    # 2. Spring Cloud Gateway (Center Left)
    draw.rounded_rectangle([345, 180, 620, 560], radius=14, fill=CARD_DARK, outline=COLOR_CYAN, width=2)
    draw.text((370, 205), "SPRING CLOUD GATEWAY", font=f_box_h, fill=COLOR_CYAN)
    draw.text((370, 235), "Port 8080 (Single Edge Ingress)", font=f_box_p, fill=COLOR_WHITE)
    draw.line([(370, 265), (595, 265)], fill=BORDER_COLOR, width=1)
    
    gw_bullets = [
        "✔ Centralized Entry Point",
        "✔ JWT AuthenticationFilter",
        "✔ HMAC-SHA256 Token Validation",
        "✔ Context Header Injection:",
        "    • X-User-Id",
        "    • X-User-Role",
        "    • X-Tenant-Id",
        "✔ CORS Policy & Error Handling",
        "✔ Dynamic lb:// routing dispatch"
    ]
    gy = 285
    for b in gw_bullets:
        draw.text((370, gy), b, font=f_box_p, fill=COLOR_MUTED if "•" in b else COLOR_WHITE)
        gy += 26

    # 3. Netflix Eureka (Top Right)
    draw.rounded_rectangle([700, 180, 1140, 280], radius=14, fill=CARD_DARK, outline=COLOR_GREEN, width=2)
    draw.text((725, 200), "NETFLIX EUREKA SERVICE REGISTRY (Port 8761)", font=f_box_h, fill=COLOR_GREEN)
    draw.text((725, 235), "Zero hardcoded IP addresses. Dynamic 30s heartbeat renewals.", font=f_box_p, fill=COLOR_WHITE)

    # Downstream arrow from Gateway to Services
    draw.line([(620, 370), (690, 370)], fill=COLOR_CYAN, width=3)
    draw.polygon([(690, 365), (700, 370), (690, 375)], fill=COLOR_CYAN)

    # 4. Downstream Microservices (Right Middle)
    services = [
        {"name": "USER-SERVICE (8081)", "tech": "BCrypt, JJWT, User & Admin Profiles", "color": COLOR_AMBER},
        {"name": "VENDOR-SERVICE (8082)", "tech": "Tenant Onboarding, KYC & Profile Scoping", "color": COLOR_PURPLE},
        {"name": "PRODUCT-SERVICE (8083)", "tech": "55+ Multi-Tenant Catalog & Stock Updates", "color": COLOR_CYAN},
        {"name": "ORDER-SERVICE (8084)", "tech": "OpenFeign Client & Multi-Vendor Checkout", "color": COLOR_GREEN}
    ]
    sy = 310
    for s in services:
        draw.rounded_rectangle([700, sy, 1140, sy + 58], radius=10, fill=CARD_HEADER, outline=s["color"], width=1)
        draw.text((720, sy + 10), s["name"], font=f_box_h, fill=s["color"])
        draw.text((720, sy + 32), s["tech"], font=f_box_p, fill=COLOR_MUTED)
        sy += 68

    # 5. Database Tier (Bottom)
    draw.rounded_rectangle([60, 600, 1140, 680], radius=14, fill=CARD_DARK, outline=BORDER_COLOR, width=2)
    draw.text((90, 625), "DATABASE PERSISTENCE: POSTGRESQL 18 (marketgrid_db : 5432)", font=f_box_h, fill=COLOR_WHITE)
    draw.text((90, 650), "Spring Data JPA & Hibernate 6 • Tenant-Isolated Schemas & Row-Level Boundaries • ACID Atomic Transactions", font=f_box_p, fill=COLOR_MUTED)

    filepath = os.path.join(OUTPUT_DIR, "03_microservices_architecture.png")
    img.save(filepath, quality=95)
    print("Generated:", filepath)

# ==============================================================
# 4. EUREKA SERVICE DISCOVERY (1200 x 600)
# ==============================================================
def create_eureka_diagram():
    W, H = 1200, 600
    img = Image.new("RGB", (W, H), BG_DARK)
    draw = ImageDraw.Draw(img)

    f_top = get_font(16, bold=True)
    f_title = get_font(32, bold=True)
    f_sub = get_font(16, bold=False)

    draw.text((60, 40), "DYNAMIC SERVICE DISCOVERY & HEALTH CHECKS", font=f_top, fill=COLOR_GREEN)
    draw.text((60, 70), "Netflix Eureka Registry (Port 8761)", font=f_title, fill=COLOR_WHITE)
    draw.text((60, 115), "Decoupling service locations with automated registration, heartbeats, and client-side load balancing.", font=f_sub, fill=COLOR_MUTED)

    boxes = [
        {"title": "Zero Hardcoded Addresses", "desc": "Microservices discover peers purely via registered Service IDs rather than fragile fixed hostnames or static ports.", "color": COLOR_CYAN},
        {"title": "Automated 30s Heartbeats", "desc": "Instances send periodic renewal pings. Unresponsive nodes are evicted within 90s, ensuring fault resilience.", "color": COLOR_GREEN},
        {"title": "Client-Side LoadBalancing", "desc": "Integrated Spring Cloud LoadBalancer distributes traffic evenly across healthy service instances with round-robin failover.", "color": COLOR_BLUE},
        {"title": "Live Management Dashboard", "desc": "Real-time web console at http://localhost:8761 showing active instances, lease expiration, and memory metrics.", "color": COLOR_AMBER}
    ]

    card_w = 520
    card_h = 160
    for i, b in enumerate(boxes):
        col = i % 2
        row = i // 2
        bx = 60 + col * (card_w + 40)
        by = 180 + row * (card_h + 30)

        draw.rounded_rectangle([bx, by, bx + card_w, by + card_h], radius=14, fill=CARD_DARK, outline=b["color"], width=2)
        f_bh = get_font(18, bold=True)
        f_bp = get_font(14, bold=False)

        draw.text((bx + 25, by + 20), b["title"], font=f_bh, fill=b["color"])
        
        words = b["desc"].split(" ")
        lines = []
        curr = ""
        for w in words:
            if len(curr + " " + w) > 45:
                lines.append(curr)
                curr = w
            else:
                curr = (curr + " " + w).strip()
        if curr:
            lines.append(curr)
        
        ly = by + 60
        for l in lines:
            draw.text((bx + 25, ly), l, font=f_bp, fill=COLOR_MUTED)
            ly += 24

    filepath = os.path.join(OUTPUT_DIR, "04_eureka_service_discovery.png")
    img.save(filepath, quality=95)
    print("Generated:", filepath)

# ==============================================================
# 5. GATEWAY SECURITY FLOW (1200 x 600)
# ==============================================================
def create_gateway_security_diagram():
    W, H = 1200, 600
    img = Image.new("RGB", (W, H), BG_DARK)
    draw = ImageDraw.Draw(img)

    f_top = get_font(16, bold=True)
    f_title = get_font(32, bold=True)
    f_sub = get_font(16, bold=False)

    draw.text((60, 40), "EDGE SECURITY & CONTEXT PROPAGATION", font=f_top, fill=COLOR_BLUE)
    draw.text((60, 70), "Spring Cloud Gateway JWT Security Pipeline", font=f_title, fill=COLOR_WHITE)
    draw.text((60, 115), "Zero-Trust edge architecture validating tokens and injecting tenant identity headers downstream.", font=f_sub, fill=COLOR_MUTED)

    steps = [
        {"step": "STEP 1", "title": "Client Ingress", "desc": "Client sends HTTP request with Bearer JWT token in Authorization header to Port 8080.", "color": COLOR_BLUE},
        {"step": "STEP 2", "title": "Route Validator", "desc": "Checks if route is public (/api/auth/**, /api/products) or secured (/api/orders, /api/users).", "color": COLOR_CYAN},
        {"step": "STEP 3", "title": "Token Signature Check", "desc": "Validates HMAC-SHA256 signature and expiration using centralized JWT secret key.", "color": COLOR_AMBER},
        {"step": "STEP 4", "title": "Header Injection", "desc": "Extracts claims and mutates request with X-User-Id, X-User-Role, and X-Tenant-Id headers.", "color": COLOR_GREEN}
    ]

    card_w = 250
    gap = 25
    start_x = 60
    card_top = 180
    card_h = 340

    f_s = get_font(14, bold=True)
    f_th = get_font(17, bold=True)
    f_tp = get_font(13, bold=False)

    for i, st in enumerate(steps):
        cx = start_x + i * (card_w + gap)
        draw.rounded_rectangle([cx, card_top, cx + card_w, card_top + card_h], radius=14, fill=CARD_DARK, outline=st["color"], width=2)
        
        draw.text((cx + 20, card_top + 20), st["step"], font=f_s, fill=st["color"])
        draw.text((cx + 20, card_top + 50), st["title"], font=f_th, fill=COLOR_WHITE)
        draw.line([(cx + 20, card_top + 90), (cx + card_w - 20, card_top + 90)], fill=BORDER_COLOR, width=1)

        words = st["desc"].split(" ")
        lines = []
        curr = ""
        for w in words:
            if len(curr + " " + w) > 22:
                lines.append(curr)
                curr = w
            else:
                curr = (curr + " " + w).strip()
        if curr:
            lines.append(curr)

        ly = card_top + 115
        for l in lines:
            draw.text((cx + 20, ly), l, font=f_tp, fill=COLOR_MUTED)
            ly += 24

        if i < len(steps) - 1:
            arrow_x = cx + card_w + 6
            arrow_y = card_top + card_h // 2
            draw.polygon([(arrow_x, arrow_y - 8), (arrow_x + 12, arrow_y), (arrow_x, arrow_y + 8)], fill=st["color"])

    filepath = os.path.join(OUTPUT_DIR, "05_gateway_security_flow.png")
    img.save(filepath, quality=95)
    print("Generated:", filepath)

if __name__ == "__main__":
    create_cover_banner()
    create_dti_diagram()
    create_architecture_diagram()
    create_eureka_diagram()
    create_gateway_security_diagram()
    print("ALL 5 LINKEDIN IMAGES CREATED SUCCESSFULLY!")
