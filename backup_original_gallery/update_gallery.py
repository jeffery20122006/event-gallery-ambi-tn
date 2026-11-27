import re, json

print("=== Starting Comprehensive Gallery Update ===")

# 1. Load Master Data from gallery-data.js to verify
with open('gallery-data.js', 'r', encoding='utf-8') as f:
    g_js = f.read()

start_pos = g_js.find('{')
end_pos = g_js.rfind('};') + 1
master_data = json.loads(g_js[start_pos:end_pos])
master_json_str = json.dumps(master_data, indent=2)

print(f"Master Data loaded: {len(master_data['albums'])} albums.")
pedigree_album = next(a for a in master_data['albums'] if a['id'] == 'pedigree-2025')
print(f"Pedigree cover in master data: {pedigree_album['coverImage']}")

# ==============================================================================
# 2. UPDATE index.html
# ==============================================================================
with open('index.html', 'r', encoding='utf-8') as f:
    idx_html = f.read()

# Replace Title
idx_html = re.sub(
    r'<title>.*?</title>',
    '<title>Event Gallery | AMBI TAMIL NADU</title>',
    idx_html
)

# Replace Hero Badge text
idx_html = idx_html.replace(
    '<span class="hero-badge-text">Association of Medical Biochemists of India &bull; Tamil Nadu Chapter</span>',
    '<span class="hero-badge-text">AMBI TAMIL NADU</span>'
)
idx_html = idx_html.replace(
    '<span class="hero-badge-text">Association of Medical Biochemists of India • Tamil Nadu Chapter</span>',
    '<span class="hero-badge-text">AMBI TAMIL NADU</span>'
)

# Replace embedded JSON fallback in index.html
start_tag = 'const data = (typeof AMBI_GALLERY_DATA !== \'undefined\') ? AMBI_GALLERY_DATA : {'
start_idx = idx_html.find(start_tag)
if start_idx != -1:
    brace_open = idx_html.find('{', start_idx)
    cnt = 0
    brace_close = -1
    for i in range(brace_open, len(idx_html)):
        if idx_html[i] == '{': cnt += 1
        elif idx_html[i] == '}':
            cnt -= 1
            if cnt == 0:
                brace_close = i + 1
                break
    if brace_close != -1:
        idx_html = idx_html[:brace_open] + master_json_str + idx_html[brace_close:]
        print("Updated embedded fallback JSON in index.html.")

# Update CSS in index.html
# Find the start of style and replace key sections
# Let's inspect style block
style_start = idx_html.find('<style>')
style_end = idx_html.find('</style>')
old_style = idx_html[style_start + 7:style_end]

# New Enhanced Animations and Lightbox CSS for index.html
enhanced_css = """
    /* CSS Reset & Global Styling */
    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    :root {
      --bg-navy: #080F1E;
      --surface-blue: #111D35;
      --surface-blue-elevated: #162544;
      --surface-glass: rgba(17, 29, 53, 0.75);
      --surface-glass-border: rgba(0, 200, 255, 0.16);
      --surface-glass-hover: rgba(22, 37, 68, 0.9);
      
      --accent-cyan: #00C8FF;
      --accent-cyan-glow: rgba(0, 200, 255, 0.35);
      --accent-gold: #F2B544;
      --accent-gold-glow: rgba(242, 181, 68, 0.3);
      
      --text-primary: #FFFFFF;
      --text-secondary: #94A3B8;
      --text-muted: #64748B;
      --border-subtle: rgba(255, 255, 255, 0.08);
      
      --font-main: 'Outfit', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      --font-serif: 'Playfair Display', Georgia, serif;
      --transition-smooth: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
    }

    body {
      font-family: var(--font-main);
      background-color: var(--bg-navy);
      background-image: 
        radial-gradient(circle at 10% 15%, rgba(0, 200, 255, 0.12) 0%, transparent 45%),
        radial-gradient(circle at 90% 25%, rgba(242, 181, 68, 0.09) 0%, transparent 40%),
        radial-gradient(circle at 50% 80%, rgba(30, 58, 138, 0.22) 0%, transparent 60%),
        var(--bg-navy);
      color: var(--text-primary);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      overflow-x: hidden;
      -webkit-font-smoothing: antialiased;
    }

    /* Ambient animated floating light orbs */
    .ambient-glow-mesh {
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: 0;
      overflow: hidden;
    }
    .ambient-orb-1 {
      position: absolute;
      top: 5%;
      left: 10%;
      width: 480px;
      height: 480px;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(0, 200, 255, 0.12) 0%, transparent 70%);
      animation: ambientFloat1 18s ease-in-out infinite alternate;
    }
    .ambient-orb-2 {
      position: absolute;
      top: 45%;
      right: 5%;
      width: 550px;
      height: 550px;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(242, 181, 68, 0.08) 0%, transparent 70%);
      animation: ambientFloat2 22s ease-in-out infinite alternate;
    }
    @keyframes ambientFloat1 {
      0% { transform: translate(0, 0) scale(1); }
      50% { transform: translate(50px, -40px) scale(1.15); }
      100% { transform: translate(-30px, 30px) scale(0.95); }
    }
    @keyframes ambientFloat2 {
      0% { transform: translate(0, 0) scale(1); }
      50% { transform: translate(-45px, 35px) scale(1.12); }
      100% { transform: translate(40px, -30px) scale(0.92); }
    }

    .main-wrapper {
      position: relative;
      z-index: 1;
      flex-grow: 1;
      max-width: 1400px;
      width: 100%;
      margin: 0 auto;
      padding: 40px 24px 80px 24px;
    }

    /* ---------------- SECTION 1: HERO ---------------- */
    .hero-section {
      margin-bottom: 50px;
    }

    .hero-badge-strip {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      padding: 7px 18px;
      background: rgba(0, 200, 255, 0.08);
      border: 1px solid rgba(0, 200, 255, 0.3);
      border-radius: 999px;
      margin-bottom: 20px;
      backdrop-filter: blur(12px);
      box-shadow: 0 0 16px rgba(0, 200, 255, 0.15);
      transition: all 0.3s ease;
    }
    .hero-badge-strip:hover {
      border-color: var(--accent-cyan);
      box-shadow: 0 0 22px rgba(0, 200, 255, 0.3);
    }

    .hero-pulse-dot {
      width: 8px;
      height: 8px;
      background: var(--accent-cyan);
      border-radius: 50%;
      box-shadow: 0 0 10px var(--accent-cyan);
      animation: pulseRadar 2s infinite ease-in-out;
    }

    @keyframes pulseRadar {
      0% { transform: scale(0.95); opacity: 0.9; box-shadow: 0 0 0 0 rgba(0, 200, 255, 0.6); }
      70% { transform: scale(1.2); opacity: 1; box-shadow: 0 0 0 10px rgba(0, 200, 255, 0); }
      100% { transform: scale(0.95); opacity: 0.9; box-shadow: 0 0 0 0 rgba(0, 200, 255, 0); }
    }

    .hero-badge-text {
      font-size: 0.82rem;
      font-weight: 700;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--accent-cyan);
    }

    .hero-main-title {
      font-size: clamp(2.4rem, 5vw, 4.2rem);
      font-weight: 800;
      letter-spacing: -0.02em;
      line-height: 1.1;
      text-transform: uppercase;
      background: linear-gradient(135deg, #FFFFFF 0%, #E2E8F0 45%, var(--accent-cyan) 80%, #FFFFFF 100%);
      background-size: 200% auto;
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      animation: textShimmer 8s ease-in-out infinite alternate;
      margin-bottom: 8px;
    }

    @keyframes textShimmer {
      0% { background-position: -200% 0; }
      100% { background-position: 200% 0; }
    }

    .hero-subtitle {
      font-family: var(--font-serif);
      font-size: clamp(1.35rem, 2.5vw, 2.1rem);
      font-weight: 600;
      font-style: italic;
      color: var(--accent-gold);
      margin-bottom: 12px;
      text-shadow: 0 2px 10px rgba(242, 181, 68, 0.2);
    }

    .hero-description {
      font-size: 1.1rem;
      color: var(--text-secondary);
      max-width: 680px;
      line-height: 1.65;
    }

    /* ---------------- SECTION 1: HERO SLIDER CAROUSEL ---------------- */
    .featured-hero-carousel {
      position: relative;
      border-radius: 24px;
      overflow: hidden;
      background: var(--surface-blue);
      border: 1px solid var(--surface-glass-border);
      min-height: 520px;
      display: flex;
      margin-bottom: 50px;
      box-shadow: 0 25px 60px rgba(0, 0, 0, 0.7), 0 0 40px rgba(0, 200, 255, 0.08);
      transition: all 0.4s ease;
    }

    .featured-hero-carousel:hover {
      border-color: rgba(0, 200, 255, 0.35);
      box-shadow: 0 30px 70px rgba(0, 0, 0, 0.8), 0 0 50px rgba(0, 200, 255, 0.15);
    }

    .hero-slides-wrapper {
      position: relative;
      width: 100%;
      min-height: 520px;
    }

    .hero-slide-item {
      position: absolute;
      inset: 0;
      opacity: 0;
      visibility: hidden;
      transition: opacity 0.7s cubic-bezier(0.16, 1, 0.3, 1), visibility 0.7s ease;
      display: flex;
      align-items: flex-end;
      z-index: 1;
    }

    .hero-slide-item.active {
      opacity: 1;
      visibility: visible;
      z-index: 2;
    }

    .hero-slide-bg-wrapper {
      position: absolute;
      inset: 0;
      z-index: 1;
      overflow: hidden;
    }

    .hero-slide-bg-img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center 30%;
      transform: scale(1.05);
      transition: transform 6s cubic-bezier(0.16, 1, 0.3, 1);
    }

    .hero-slide-item.active .hero-slide-bg-img {
      animation: kenBurnsZoom 7s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }

    @keyframes kenBurnsZoom {
      0% { transform: scale(1.08); }
      100% { transform: scale(1); }
    }

    .hero-slide-scrim {
      position: absolute;
      inset: 0;
      background: linear-gradient(
        180deg,
        rgba(8, 15, 30, 0.2) 0%,
        rgba(8, 15, 30, 0.55) 45%,
        rgba(8, 15, 30, 0.95) 100%
      );
    }

    .hero-slide-content {
      position: relative;
      z-index: 3;
      padding: 48px;
      max-width: 820px;
    }

    @keyframes heroFadeInUp {
      0% { opacity: 0; transform: translateY(22px); }
      100% { opacity: 1; transform: translateY(0); }
    }

    .hero-slide-item.active .hero-meta-badges {
      animation: heroFadeInUp 0.55s cubic-bezier(0.16, 1, 0.3, 1) 0.1s both;
    }
    .hero-slide-item.active .hero-slide-title {
      animation: heroFadeInUp 0.65s cubic-bezier(0.16, 1, 0.3, 1) 0.2s both;
    }
    .hero-slide-item.active .hero-slide-desc {
      animation: heroFadeInUp 0.65s cubic-bezier(0.16, 1, 0.3, 1) 0.3s both;
    }
    .hero-slide-item.active .hero-slide-actions {
      animation: heroFadeInUp 0.65s cubic-bezier(0.16, 1, 0.3, 1) 0.4s both;
    }

    .hero-meta-badges {
      display: flex;
      align-items: center;
      gap: 10px;
      margin-bottom: 16px;
      flex-wrap: wrap;
    }

    .badge-pill {
      font-size: 0.78rem;
      font-weight: 600;
      letter-spacing: 0.05em;
      padding: 5px 12px;
      border-radius: 999px;
      text-transform: uppercase;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      backdrop-filter: blur(8px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }

    .badge-pill.cyan {
      background: rgba(0, 200, 255, 0.15);
      color: var(--accent-cyan);
      border: 1px solid rgba(0, 200, 255, 0.35);
    }

    .badge-pill.gold {
      background: rgba(242, 181, 68, 0.15);
      color: var(--accent-gold);
      border: 1px solid rgba(242, 181, 68, 0.35);
    }

    .badge-pill.glass {
      background: rgba(255, 255, 255, 0.08);
      color: var(--text-primary);
      border: 1px solid rgba(255, 255, 255, 0.15);
    }

    .hero-slide-title {
      font-size: clamp(1.8rem, 3.2vw, 2.7rem);
      font-weight: 700;
      line-height: 1.2;
      margin-bottom: 12px;
      color: #FFFFFF;
      text-shadow: 0 2px 14px rgba(0, 0, 0, 0.7);
    }

    .hero-slide-desc {
      font-size: 1rem;
      color: #CBD5E1;
      line-height: 1.6;
      margin-bottom: 24px;
      max-width: 680px;
      text-shadow: 0 1px 4px rgba(0, 0, 0, 0.8);
    }

    .hero-slide-actions {
      display: flex;
      align-items: center;
      gap: 14px;
      flex-wrap: wrap;
    }

    .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      background: linear-gradient(135deg, var(--accent-cyan) 0%, #0099cc 100%);
      color: #080F1E;
      font-weight: 700;
      font-size: 0.95rem;
      padding: 13px 26px;
      border-radius: 12px;
      border: none;
      cursor: pointer;
      box-shadow: 0 8px 24px rgba(0, 200, 255, 0.35);
      transition: var(--transition-smooth);
      text-decoration: none;
    }

    .btn-primary:hover {
      transform: translateY(-2px);
      box-shadow: 0 12px 30px rgba(0, 200, 255, 0.55);
      background: linear-gradient(135deg, #33d4ff 0%, #00a8e0 100%);
    }

    .btn-secondary {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      background: var(--surface-glass);
      color: var(--text-primary);
      font-weight: 600;
      font-size: 0.95rem;
      padding: 13px 24px;
      border-radius: 12px;
      border: 1px solid var(--surface-glass-border);
      cursor: pointer;
      backdrop-filter: blur(12px);
      transition: var(--transition-smooth);
      text-decoration: none;
    }

    .btn-secondary:hover {
      background: var(--surface-glass-hover);
      border-color: var(--accent-cyan);
      color: var(--accent-cyan);
      transform: translateY(-2px);
      box-shadow: 0 8px 20px rgba(0, 200, 255, 0.2);
    }

    .btn-icon {
      width: 18px;
      height: 18px;
      fill: currentColor;
    }

    /* Carousel Arrow Controls */
    .carousel-nav-btn {
      position: absolute;
      top: 50%;
      transform: translateY(-50%);
      z-index: 10;
      width: 50px;
      height: 50px;
      border-radius: 50%;
      background: rgba(17, 29, 53, 0.85);
      border: 1px solid var(--surface-glass-border);
      color: #FFFFFF;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      backdrop-filter: blur(10px);
      transition: var(--transition-smooth);
    }

    .carousel-nav-btn:hover {
      background: var(--accent-cyan);
      color: #080F1E;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 24px var(--accent-cyan-glow);
      transform: translateY(-50%) scale(1.1);
    }

    .carousel-nav-btn.prev { left: 24px; }
    .carousel-nav-btn.next { right: 24px; }

    /* Carousel Pagination & Counter */
    .hero-carousel-pagination {
      position: absolute;
      bottom: 24px;
      right: 32px;
      z-index: 10;
      display: flex;
      align-items: center;
      gap: 8px;
      background: rgba(8, 15, 30, 0.7);
      padding: 8px 16px;
      border-radius: 999px;
      border: 1px solid var(--surface-glass-border);
      backdrop-filter: blur(10px);
    }

    .hero-pagination-dot {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: rgba(255, 255, 255, 0.25);
      border: none;
      cursor: pointer;
      transition: all 0.3s ease;
    }

    .hero-pagination-dot.active {
      width: 26px;
      border-radius: 999px;
      background: var(--accent-cyan);
      box-shadow: 0 0 12px var(--accent-cyan);
    }

    .hero-slide-counter-badge {
      margin-left: 8px;
      font-size: 0.82rem;
      font-weight: 700;
      color: var(--accent-gold);
      letter-spacing: 0.08em;
    }

    /* Auto-slide Progress Bar */
    .hero-slide-timer-bar {
      position: absolute;
      bottom: 0;
      left: 0;
      height: 3px;
      background: linear-gradient(90deg, var(--accent-cyan), var(--accent-gold));
      width: 0%;
      z-index: 20;
      box-shadow: 0 0 10px var(--accent-cyan);
    }

    /* ---------------- SECTION 4: FILTER CONTROLS BAR ---------------- */
    .filter-toolbar {
      background: var(--surface-blue);
      border: 1px solid var(--surface-glass-border);
      border-radius: 16px;
      padding: 16px 20px;
      margin-bottom: 40px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
      backdrop-filter: blur(12px);
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
    }

    .filter-tabs-group {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .filter-tab-btn {
      background: transparent;
      border: 1px solid transparent;
      color: var(--text-secondary);
      font-family: var(--font-main);
      font-size: 0.9rem;
      font-weight: 600;
      padding: 8px 16px;
      border-radius: 10px;
      cursor: pointer;
      transition: var(--transition-smooth);
    }

    .filter-tab-btn:hover {
      color: #FFFFFF;
      background: rgba(255, 255, 255, 0.05);
      border-color: rgba(255, 255, 255, 0.1);
      transform: translateY(-1px);
    }

    .filter-tab-btn.active {
      color: #080F1E;
      background: var(--accent-cyan);
      border-color: var(--accent-cyan);
      box-shadow: 0 0 18px var(--accent-cyan-glow);
    }

    .filter-inputs-group {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }

    .search-box-wrapper {
      position: relative;
      display: flex;
      align-items: center;
    }

    .search-icon {
      position: absolute;
      left: 14px;
      width: 16px;
      height: 16px;
      fill: var(--text-muted);
      pointer-events: none;
      transition: fill 0.3s ease;
    }

    .search-input {
      background: rgba(8, 15, 30, 0.8);
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      padding: 9px 14px 9px 38px;
      color: var(--text-primary);
      font-family: var(--font-main);
      font-size: 0.9rem;
      width: 220px;
      transition: var(--transition-smooth);
    }

    .search-input:focus {
      outline: none;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 18px var(--accent-cyan-glow);
      width: 260px;
    }

    .search-input:focus + .search-icon {
      fill: var(--accent-cyan);
    }

    .year-select {
      background: rgba(8, 15, 30, 0.8);
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      padding: 9px 16px;
      color: var(--text-primary);
      font-family: var(--font-main);
      font-size: 0.9rem;
      cursor: pointer;
      transition: var(--transition-smooth);
    }

    .year-select:focus {
      outline: none;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 16px var(--accent-cyan-glow);
    }

    /* ---------------- SECTION 2: EVENT ALBUMS GRID ---------------- */
    .albums-section {
      margin-bottom: 60px;
    }

    .albums-section-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 28px;
    }

    .section-heading {
      font-size: 1.6rem;
      font-weight: 700;
      color: #FFFFFF;
      letter-spacing: -0.01em;
    }

    .albums-count-badge {
      font-size: 0.85rem;
      color: var(--accent-cyan);
      background: rgba(0, 200, 255, 0.08);
      padding: 4px 12px;
      border-radius: 999px;
      border: 1px solid rgba(0, 200, 255, 0.2);
    }

    .albums-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(380px, 1fr));
      gap: 30px;
    }

    @media (max-width: 768px) {
      .albums-grid {
        grid-template-columns: 1fr;
      }
    }

    /* Album Card */
    .album-card {
      background: var(--surface-blue);
      border: 1px solid var(--surface-glass-border);
      border-radius: 20px;
      overflow: hidden;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.4);
      transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
      animation: cardEntrance 0.6s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    @keyframes cardEntrance {
      0% { opacity: 0; transform: translateY(24px) scale(0.96); }
      100% { opacity: 1; transform: translateY(0) scale(1); }
    }

    .album-card:hover {
      transform: translateY(-8px) scale(1.012);
      border-color: rgba(0, 200, 255, 0.45);
      box-shadow: 0 20px 45px rgba(0, 0, 0, 0.65), 0 0 32px rgba(0, 200, 255, 0.22);
    }

    .album-card-cover {
      position: relative;
      height: 240px;
      overflow: hidden;
      background: #0d1628;
    }

    .album-card-img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      color: transparent;
      background: #0d1628;
      transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
    }

    .album-card:hover .album-card-img {
      transform: scale(1.08);
    }

    .album-card-overlay {
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, rgba(8, 15, 30, 0.1) 0%, rgba(8, 15, 30, 0.7) 100%);
    }

    .album-badge-top-left {
      position: absolute;
      top: 14px;
      left: 14px;
      z-index: 2;
    }

    .album-badge-top-right {
      position: absolute;
      top: 14px;
      right: 14px;
      z-index: 2;
    }

    .album-card-body {
      padding: 24px;
      flex-grow: 1;
      display: flex;
      flex-direction: column;
    }

    .album-category-row {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 10px;
    }

    .album-category-tag {
      font-size: 0.78rem;
      font-weight: 700;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: var(--accent-cyan);
    }

    .album-card-title {
      font-size: 1.25rem;
      font-weight: 700;
      line-height: 1.35;
      margin-bottom: 10px;
      color: #FFFFFF;
      transition: color 0.3s ease;
    }

    .album-card:hover .album-card-title {
      color: var(--accent-cyan);
    }

    .album-card-desc {
      font-size: 0.92rem;
      color: var(--text-secondary);
      line-height: 1.55;
      margin-bottom: 20px;
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
      flex-grow: 1;
    }

    .album-card-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 16px;
      border-top: 1px solid var(--border-subtle);
    }

    .album-btn-view {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: transparent;
      border: none;
      color: var(--accent-cyan);
      font-weight: 600;
      font-size: 0.9rem;
      cursor: pointer;
      padding: 0;
      transition: var(--transition-smooth);
    }

    .album-btn-view:hover {
      gap: 10px;
      color: #FFFFFF;
    }

    .album-btn-drive {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--border-subtle);
      color: var(--text-secondary);
      font-size: 0.8rem;
      padding: 6px 12px;
      border-radius: 8px;
      text-decoration: none;
      transition: var(--transition-smooth);
    }

    .album-btn-drive:hover {
      background: rgba(0, 200, 255, 0.1);
      border-color: var(--accent-cyan);
      color: var(--accent-cyan);
      transform: translateY(-1px);
    }

    /* Empty state */
    .gallery-empty-state {
      grid-column: 1 / -1;
      text-align: center;
      padding: 80px 24px;
      background: var(--surface-blue);
      border-radius: 20px;
      border: 1px dashed var(--border-subtle);
    }

    .empty-icon {
      width: 48px;
      height: 48px;
      fill: var(--text-muted);
      margin-bottom: 16px;
    }

    .empty-title {
      font-size: 1.3rem;
      font-weight: 700;
      color: #FFFFFF;
      margin-bottom: 8px;
    }

    .empty-desc {
      font-size: 0.95rem;
      color: var(--text-secondary);
      max-width: 480px;
      margin: 0 auto;
    }

    /* ---------------- SECTION 3: INTERACTIVE ALBUM VIEWER MODAL ---------------- */
    .album-modal-overlay {
      position: fixed;
      inset: 0;
      z-index: 99999;
      background: rgba(5, 10, 20, 0.94);
      backdrop-filter: blur(24px);
      -webkit-backdrop-filter: blur(24px);
      display: flex;
      flex-direction: column;
      opacity: 0;
      visibility: hidden;
      transition: opacity 0.35s cubic-bezier(0.16, 1, 0.3, 1), visibility 0.35s ease;
      overflow-y: auto;
    }

    .album-modal-overlay.active {
      opacity: 1;
      visibility: visible;
    }

    .modal-sticky-header {
      position: sticky;
      top: 0;
      z-index: 100;
      background: rgba(14, 24, 44, 0.96);
      border-bottom: 1px solid var(--surface-glass-border);
      backdrop-filter: blur(18px);
      padding: 16px 28px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }

    .album-modal-overlay.active .modal-sticky-header {
      animation: headerSlideDown 0.4s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    @keyframes headerSlideDown {
      0% { opacity: 0; transform: translateY(-20px); }
      100% { opacity: 1; transform: translateY(0); }
    }

    .modal-header-left {
      display: flex;
      align-items: center;
      gap: 16px;
    }

    .modal-btn-back {
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid var(--border-subtle);
      color: #FFFFFF;
      width: 40px;
      height: 40px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: var(--transition-smooth);
    }

    .modal-btn-back:hover {
      background: var(--accent-cyan);
      color: #080F1E;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 16px var(--accent-cyan-glow);
      transform: scale(1.08);
    }

    .modal-title-stack {
      display: flex;
      flex-direction: column;
    }

    .modal-album-title {
      font-size: 1.25rem;
      font-weight: 700;
      color: #FFFFFF;
    }

    .modal-album-meta {
      font-size: 0.8rem;
      color: var(--accent-cyan);
    }

    .modal-header-actions {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .modal-body-container {
      max-width: 1400px;
      width: 100%;
      margin: 0 auto;
      padding: 32px 24px 60px 24px;
    }

    .modal-banner-info {
      background: var(--surface-blue);
      border: 1px solid var(--surface-glass-border);
      border-radius: 16px;
      padding: 24px;
      margin-bottom: 32px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 20px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
    }

    .banner-info-text {
      max-width: 800px;
    }

    .banner-info-title {
      font-size: 1.15rem;
      font-weight: 700;
      color: var(--accent-gold);
      margin-bottom: 6px;
    }

    .banner-info-desc {
      font-size: 0.95rem;
      color: var(--text-secondary);
      line-height: 1.6;
    }

    /* Modern Responsive Grid in Album Modal (No Empty Spaces!) */
    .masonry-gallery-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
      gap: 22px;
      width: 100%;
    }

    @media (max-width: 1024px) {
      .masonry-gallery-grid {
        grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
        gap: 16px;
      }
    }

    @media (max-width: 640px) {
      .masonry-gallery-grid {
        grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
        gap: 12px;
      }
    }

    .masonry-item {
      aspect-ratio: 4 / 3;
      position: relative;
      border-radius: 14px;
      overflow: hidden;
      background: var(--surface-blue);
      border: 1px solid var(--border-subtle);
      cursor: pointer;
      transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);
      animation: photoCardEnter 0.5s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    @keyframes photoCardEnter {
      0% { opacity: 0; transform: translateY(18px) scale(0.96); }
      100% { opacity: 1; transform: translateY(0) scale(1); }
    }

    .masonry-item:hover {
      border-color: var(--accent-cyan);
      box-shadow: 0 16px 36px rgba(0, 0, 0, 0.6), 0 0 24px rgba(0, 200, 255, 0.25);
      transform: translateY(-6px);
    }

    .masonry-item img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
      transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
      background: #0d1628;
    }

    .masonry-item:hover img {
      transform: scale(1.08);
    }

    .masonry-overlay {
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, transparent 40%, rgba(8, 15, 30, 0.9) 100%);
      opacity: 0;
      transition: opacity 0.3s ease;
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
      padding: 16px;
      z-index: 2;
    }

    .masonry-item:hover .masonry-overlay {
      opacity: 1;
    }

    .masonry-caption {
      font-size: 0.85rem;
      font-weight: 500;
      color: #FFFFFF;
      line-height: 1.4;
      text-shadow: 0 1px 4px rgba(0, 0, 0, 0.9);
      transform: translateY(8px);
      transition: transform 0.3s ease;
    }

    .masonry-item:hover .masonry-caption {
      transform: translateY(0);
    }

    .masonry-zoom-indicator {
      position: absolute;
      top: 12px;
      right: 12px;
      width: 34px;
      height: 34px;
      background: rgba(8, 15, 30, 0.85);
      border: 1px solid rgba(0, 200, 255, 0.5);
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--accent-cyan);
      opacity: 0;
      transform: scale(0.8);
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.5);
    }

    .masonry-item:hover .masonry-zoom-indicator {
      opacity: 1;
      transform: scale(1.1) rotate(90deg);
    }

    /* ---------------- SECTION 3: FULLSCREEN CINEMATIC LIGHTBOX ---------------- */
    .lightbox-modal {
      position: fixed;
      inset: 0;
      z-index: 100000;
      background: rgba(3, 7, 14, 0.96);
      backdrop-filter: blur(25px);
      -webkit-backdrop-filter: blur(25px);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      opacity: 0;
      visibility: hidden;
      transition: opacity 0.35s cubic-bezier(0.16, 1, 0.3, 1), visibility 0.35s ease;
      overflow: hidden;
    }

    .lightbox-modal.active {
      opacity: 1;
      visibility: visible;
      animation: lightboxFadeIn 0.35s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    @keyframes lightboxFadeIn {
      0% { opacity: 0; transform: scale(0.97); }
      100% { opacity: 1; transform: scale(1); }
    }

    /* Ambient dynamic glow behind photo */
    .lightbox-ambient-bg {
      position: absolute;
      inset: -50px;
      background-size: cover;
      background-position: center;
      filter: blur(65px) brightness(0.24) saturate(1.5);
      transform: scale(1.15);
      pointer-events: none;
      z-index: 1;
      opacity: 0.85;
      transition: background-image 0.4s ease, opacity 0.4s ease;
    }

    .lightbox-backdrop-scrim {
      position: absolute;
      inset: 0;
      background: radial-gradient(circle at center, rgba(8, 15, 30, 0.35) 0%, rgba(3, 7, 14, 0.94) 85%);
      pointer-events: none;
      z-index: 2;
    }

    .lightbox-top-bar {
      position: relative;
      z-index: 10;
      padding: 18px 32px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      background: linear-gradient(180deg, rgba(8, 15, 30, 0.92) 0%, transparent 100%);
    }

    .lightbox-badge-info {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .lightbox-pulse-dot {
      width: 8px;
      height: 8px;
      background: var(--accent-cyan);
      border-radius: 50%;
      box-shadow: 0 0 10px var(--accent-cyan);
      animation: pulseRadar 2s infinite ease-in-out;
    }

    .lightbox-counter {
      font-size: 0.9rem;
      font-weight: 700;
      letter-spacing: 0.06em;
      color: var(--accent-cyan);
      background: rgba(0, 200, 255, 0.12);
      padding: 6px 14px;
      border-radius: 999px;
      border: 1px solid rgba(0, 200, 255, 0.3);
      box-shadow: 0 0 12px rgba(0, 200, 255, 0.15);
    }

    .lightbox-hd-tag {
      font-size: 0.75rem;
      font-weight: 600;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--accent-gold);
      background: rgba(242, 181, 68, 0.12);
      padding: 4px 10px;
      border-radius: 6px;
      border: 1px solid rgba(242, 181, 68, 0.25);
    }

    .lightbox-actions {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .lightbox-control-btn {
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.16);
      color: #FFFFFF;
      width: 44px;
      height: 44px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
      backdrop-filter: blur(8px);
    }

    .lightbox-control-btn:hover {
      background: var(--accent-cyan);
      color: #080F1E;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 20px var(--accent-cyan-glow);
      transform: scale(1.08);
    }

    .lightbox-control-btn.close-btn:hover {
      transform: scale(1.08) rotate(90deg);
    }

    .lightbox-main-stage {
      flex: 1 1 auto;
      position: relative;
      z-index: 5;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 10px 80px;
      min-height: 0;
      overflow: hidden;
    }

    .lightbox-stage-center {
      position: relative;
      display: flex;
      align-items: center;
      justify-content: center;
      max-width: 100%;
      max-height: 100%;
    }

    .lightbox-main-img {
      max-width: 90vw;
      max-height: calc(100vh - 210px);
      width: auto;
      height: auto;
      object-fit: contain;
      border-radius: 12px;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.8), 0 0 35px rgba(0, 200, 255, 0.16);
      transition: opacity 0.24s ease, transform 0.24s cubic-bezier(0.16, 1, 0.3, 1);
      user-select: none;
      border: 1px solid rgba(0, 200, 255, 0.18);
    }

    .lightbox-main-img.slide-next {
      animation: photoSlideNext 0.28s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    .lightbox-main-img.slide-prev {
      animation: photoSlidePrev 0.28s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    @keyframes photoSlideNext {
      0% { opacity: 0; transform: translateX(36px) scale(0.97); }
      100% { opacity: 1; transform: translateX(0) scale(1); }
    }

    @keyframes photoSlidePrev {
      0% { opacity: 0; transform: translateX(-36px) scale(0.97); }
      100% { opacity: 1; transform: translateX(0) scale(1); }
    }

    .lightbox-nav-arrow {
      position: absolute;
      top: 50%;
      transform: translateY(-50%);
      width: 54px;
      height: 54px;
      background: rgba(17, 29, 53, 0.85);
      border: 1px solid rgba(0, 200, 255, 0.35);
      color: #FFFFFF;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
      z-index: 15;
      backdrop-filter: blur(12px);
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
    }

    .lightbox-nav-arrow:hover {
      background: var(--accent-cyan);
      color: #080F1E;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 28px var(--accent-cyan-glow);
      transform: translateY(-50%) scale(1.12);
    }

    .lightbox-nav-arrow:active {
      transform: translateY(-50%) scale(0.95);
    }

    .lightbox-nav-arrow.prev { left: 24px; }
    .lightbox-nav-arrow.next { right: 24px; }

    .lightbox-bottom-bar {
      position: relative;
      z-index: 10;
      padding: 14px 24px 20px 24px;
      background: linear-gradient(0deg, rgba(8, 15, 30, 0.96) 0%, transparent 100%);
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 12px;
    }

    .lightbox-caption {
      font-size: 0.95rem;
      color: #E2E8F0;
      text-align: center;
      max-width: 800px;
      font-weight: 500;
      letter-spacing: 0.01em;
      text-shadow: 0 2px 8px rgba(0, 0, 0, 0.8);
      transition: opacity 0.25s ease;
    }

    .lightbox-filmstrip-wrapper {
      max-width: 900px;
      width: 100%;
      overflow: hidden;
      display: flex;
      justify-content: center;
    }

    .lightbox-filmstrip {
      display: flex;
      gap: 10px;
      overflow-x: auto;
      max-width: 100%;
      padding: 6px 16px;
      scrollbar-width: thin;
      scrollbar-color: rgba(0, 200, 255, 0.25) transparent;
      scroll-behavior: smooth;
    }

    .lightbox-filmstrip::-webkit-scrollbar {
      height: 4px;
    }
    .lightbox-filmstrip::-webkit-scrollbar-thumb {
      background: rgba(0, 200, 255, 0.3);
      border-radius: 999px;
    }

    .filmstrip-thumb {
      width: 58px;
      height: 40px;
      border-radius: 8px;
      overflow: hidden;
      opacity: 0.45;
      cursor: pointer;
      border: 2px solid transparent;
      transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
      flex-shrink: 0;
      background: #0d1628;
    }

    .filmstrip-thumb:hover {
      opacity: 0.9;
      transform: translateY(-2px);
      border-color: rgba(0, 200, 255, 0.4);
    }

    .filmstrip-thumb.active {
      opacity: 1;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 14px var(--accent-cyan-glow);
      transform: translateY(-2px) scale(1.06);
    }

    .filmstrip-thumb img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }

    /* ---------------- FOOTER ---------------- */
    .site-footer {
      background: #050B15;
      border-top: 1px solid var(--border-subtle);
      padding: 48px 24px 32px 24px;
      margin-top: auto;
      position: relative;
      z-index: 1;
    }

    .footer-container {
      max-width: 1400px;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      gap: 32px;
    }

    .footer-main-row {
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 32px;
    }

    .footer-brand-col {
      max-width: 440px;
    }

    .brand-link-footer {
      display: inline-flex;
      align-items: center;
      gap: 12px;
      text-decoration: none;
      color: #FFFFFF;
      margin-bottom: 14px;
    }

    .brand-emblem-footer {
      width: 38px;
      height: 38px;
      background: linear-gradient(135deg, var(--accent-cyan), #0077b6);
      border-radius: 10px;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 0 15px rgba(0, 200, 255, 0.3);
    }

    .brand-emblem-footer svg {
      width: 22px;
      height: 22px;
      fill: #080F1E;
    }

    .footer-text {
      font-size: 0.9rem;
      color: var(--text-secondary);
      line-height: 1.6;
    }

    .footer-links-col {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .footer-links-title {
      font-size: 0.95rem;
      font-weight: 700;
      color: #FFFFFF;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 4px;
    }

    .footer-link {
      font-size: 0.9rem;
      color: var(--text-secondary);
      text-decoration: none;
      transition: color 0.2s ease;
    }

    .footer-link:hover {
      color: var(--accent-cyan);
    }

    .footer-bottom-bar {
      padding-top: 24px;
      border-top: 1px solid var(--border-subtle);
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 16px;
      font-size: 0.85rem;
      color: var(--text-muted);
    }
"""

idx_html = idx_html[:style_start + 7] + enhanced_css + idx_html[style_end:]
print("Updated CSS in index.html.")

# Update HTML markup for Lightbox in index.html
old_lightbox_markup = re.search(r'<div class="lightbox-modal".*?<!-- SITE FOOTER -->', idx_html, re.DOTALL)
if old_lightbox_markup:
    new_lightbox_markup = """<div class="lightbox-modal" id="cinematic-lightbox" role="dialog" aria-modal="true" aria-label="Photo Lightbox">
    <!-- Dynamic Ambient Backdrop Glow -->
    <div class="lightbox-ambient-bg" id="lightbox-ambient-bg"></div>
    <div class="lightbox-backdrop-scrim"></div>

    <div class="lightbox-top-bar">
      <div class="lightbox-badge-info">
        <span class="lightbox-pulse-dot"></span>
        <span class="lightbox-counter" id="lightbox-counter">1 / 14</span>
        <span class="lightbox-hd-tag">HD Photograph</span>
      </div>
      <div class="lightbox-actions">
        <a id="lightbox-download-link" class="lightbox-control-btn" href="#" target="_blank" download title="Open / Download Original High-Res">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>
        </a>
        <button class="lightbox-control-btn close-btn" onclick="ambitnCloseLightbox()" title="Close (Esc)">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/></svg>
        </button>
      </div>
    </div>

    <div class="lightbox-main-stage">
      <button class="lightbox-nav-arrow prev" onclick="ambitnPrevPhoto(event)" aria-label="Previous photograph">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"/></svg>
      </button>

      <div class="lightbox-stage-center">
        <img id="lightbox-img" class="lightbox-main-img" src="" alt="Full view" loading="eager">
      </div>

      <button class="lightbox-nav-arrow next" onclick="ambitnNextPhoto(event)" aria-label="Next photograph">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M10 6L8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z"/></svg>
      </button>
    </div>

    <div class="lightbox-bottom-bar">
      <div class="lightbox-caption" id="lightbox-caption">Pedigree 2025</div>
      <div class="lightbox-filmstrip-wrapper">
        <div class="lightbox-filmstrip" id="lightbox-filmstrip">
          <!-- Rendered dynamically -->
        </div>
      </div>
    </div>
  </div>

  <!-- SITE FOOTER -->"""
    idx_html = idx_html[:old_lightbox_markup.start()] + new_lightbox_markup + idx_html[old_lightbox_markup.end():]
    print("Updated Lightbox HTML markup in index.html.")

# Add ambient mesh to body if not present
if '<div class="ambient-glow-mesh">' not in idx_html:
    idx_html = idx_html.replace('<body>', '<body>\n  <div class="ambient-glow-mesh"><div class="ambient-orb-1"></div><div class="ambient-orb-2"></div></div>')
    print("Added ambient glow mesh to index.html.")

# Update JavaScript logic for Lightbox and Animations in index.html
# Look for function updateLightboxContent and replace with rock-solid, animation-rich logic
old_js_block = re.search(r'// ---------------- FULLSCREEN LIGHTBOX ----------------.*?window\.ambitnCloseLightbox = function\(\) {.*?};', idx_html, re.DOTALL)
if old_js_block:
    new_js_block = """// ---------------- FULLSCREEN LIGHTBOX ----------------
      function preloadAdjacentPhotos() {
        if (!activeAlbum || !activeAlbum.photos || activeAlbum.photos.length <= 1) return;
        const total = activeAlbum.photos.length;
        const nextIdx = (currentPhotoIndex + 1) % total;
        const prevIdx = (currentPhotoIndex - 1 + total) % total;
        const imgNext = new Image(); imgNext.src = activeAlbum.photos[nextIdx].url;
        const imgPrev = new Image(); imgPrev.src = activeAlbum.photos[prevIdx].url;
      }

      window.ambitnOpenLightbox = function(photoIndex) {
        if (!activeAlbum || !activeAlbum.photos[photoIndex]) return;
        currentPhotoIndex = photoIndex;

        // Build filmstrip
        lightboxFilmstrip.innerHTML = activeAlbum.photos.map((p, idx) => `
          <div class="filmstrip-thumb ${idx === photoIndex ? 'active' : ''}" onclick="ambitnJumpToPhoto(${idx}, event)">
            <img src="${p.thumb || p.url}" alt="thumb ${idx + 1}" loading="lazy">
          </div>
        `).join('');

        updateLightboxContent();
        lightbox.classList.add('active');
        document.body.style.overflow = 'hidden';
      };

      function updateLightboxContent(direction) {
        if (!activeAlbum || !activeAlbum.photos[currentPhotoIndex]) return;
        const photo = activeAlbum.photos[currentPhotoIndex];

        // 1. Ambient blurred background update
        const ambientBg = document.getElementById('lightbox-ambient-bg');
        if (ambientBg) {
          ambientBg.style.backgroundImage = `url('${photo.thumb || photo.url}')`;
        }

        // 2. Smooth directional slide animation
        lightboxImg.classList.remove('slide-next', 'slide-prev');
        if (direction === 'next') {
          void lightboxImg.offsetWidth;
          lightboxImg.classList.add('slide-next');
        } else if (direction === 'prev') {
          void lightboxImg.offsetWidth;
          lightboxImg.classList.add('slide-prev');
        }

        lightboxImg.style.opacity = '0.3';
        lightboxImg.src = photo.url;
        lightboxImg.onload = function() {
          lightboxImg.style.opacity = '1';
        };

        lightboxCaption.textContent = photo.caption || `${activeAlbum.title} — Photograph #${currentPhotoIndex + 1}`;
        lightboxCounter.textContent = `${currentPhotoIndex + 1} / ${activeAlbum.photos.length}`;
        lightboxDownload.href = photo.url;

        // 3. Filmstrip highlight & Smooth container scroll ONLY (NEVER shifts the parent page frame!)
        const thumbs = lightboxFilmstrip.querySelectorAll('.filmstrip-thumb');
        thumbs.forEach((t, i) => {
          if (i === currentPhotoIndex) {
            t.classList.add('active');
            if (lightboxFilmstrip) {
              const scrollTarget = t.offsetLeft - (lightboxFilmstrip.clientWidth / 2) + (t.clientWidth / 2);
              lightboxFilmstrip.scrollTo({ left: Math.max(0, scrollTarget), behavior: 'smooth' });
            }
          } else {
            t.classList.remove('active');
          }
        });

        preloadAdjacentPhotos();
      }

      window.ambitnNextPhoto = function(e) {
        if (e) { e.preventDefault(); e.stopPropagation(); }
        if (!activeAlbum || !activeAlbum.photos.length) return;
        currentPhotoIndex = (currentPhotoIndex + 1) % activeAlbum.photos.length;
        updateLightboxContent('next');
      };

      window.ambitnPrevPhoto = function(e) {
        if (e) { e.preventDefault(); e.stopPropagation(); }
        if (!activeAlbum || !activeAlbum.photos.length) return;
        currentPhotoIndex = (currentPhotoIndex - 1 + activeAlbum.photos.length) % activeAlbum.photos.length;
        updateLightboxContent('prev');
      };

      window.ambitnJumpToPhoto = function(idx, e) {
        if (e) { e.preventDefault(); e.stopPropagation(); }
        if (!activeAlbum || !activeAlbum.photos[idx]) return;
        const dir = idx >= currentPhotoIndex ? 'next' : 'prev';
        currentPhotoIndex = idx;
        updateLightboxContent(dir);
      };

      window.ambitnCloseLightbox = function() {
        lightbox.classList.remove('active');
        if (!albumModal.classList.contains('active')) {
          document.body.style.overflow = '';
        }
      };"""
    idx_html = idx_html[:old_js_block.start()] + new_js_block + idx_html[old_js_block.end():]
    print("Updated Lightbox JavaScript in index.html.")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(idx_html)
print("Successfully saved updated index.html!")

# ==============================================================================
# 3. UPDATE wix-embed-section.html
# ==============================================================================
with open('wix-embed-section.html', 'r', encoding='utf-8') as f:
    wix_html = f.read()

# Replace Hero Badge text in wix-embed-section.html
wix_html = wix_html.replace(
    '<span class="hero-badge-text">Association of Medical Biochemists of India &bull; Tamil Nadu Chapter</span>',
    '<span class="hero-badge-text">AMBI TAMIL NADU</span>'
)
wix_html = wix_html.replace(
    '<span class="hero-badge-text">Association of Medical Biochemists of India • Tamil Nadu Chapter</span>',
    '<span class="hero-badge-text">AMBI TAMIL NADU</span>'
)

# Update embedded fallback data in wix-embed-section.html
start_var = wix_html.find('const galleryData =')
if start_var != -1:
    brace_open = wix_html.find('{', start_var)
    cnt = 0
    brace_close = -1
    for i in range(brace_open, len(wix_html)):
        if wix_html[i] == '{': cnt += 1
        elif wix_html[i] == '}':
            cnt -= 1
            if cnt == 0:
                brace_close = i + 1
                break
    if brace_close != -1:
        wix_html = wix_html[:brace_open] + master_json_str + wix_html[brace_close:]
        print("Updated embedded fallback JSON in wix-embed-section.html.")

# Now update the scoped CSS in wix-embed-section.html
# First, let's build the full scoped desktop + mobile CSS
wix_style_start = wix_html.find('<style>')
wix_style_end = wix_html.find('</style>')

# We will create the complete, flawlessly scoped CSS for wix-embed-section
wix_scoped_css = """
    /* CSS Variables & Scoped Reset */
    #ambitn-gallery-root {
      --bg-navy: #080F1E;
      --surface-blue: #111D35;
      --surface-blue-elevated: #162544;
      --surface-glass: rgba(17, 29, 53, 0.75);
      --surface-glass-border: rgba(0, 200, 255, 0.16);
      --surface-glass-hover: rgba(22, 37, 68, 0.9);
      
      --accent-cyan: #00C8FF;
      --accent-cyan-glow: rgba(0, 200, 255, 0.35);
      --accent-gold: #F2B544;
      --accent-gold-glow: rgba(242, 181, 68, 0.3);
      
      --text-primary: #FFFFFF;
      --text-secondary: #94A3B8;
      --text-muted: #64748B;
      --border-subtle: rgba(255, 255, 255, 0.08);
      
      --font-main: 'Outfit', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      --font-serif: 'Playfair Display', Georgia, serif;
      --transition-smooth: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);

      font-family: var(--font-main);
      background-color: var(--bg-navy);
      background-image: 
        radial-gradient(circle at 10% 15%, rgba(0, 200, 255, 0.12) 0%, transparent 45%),
        radial-gradient(circle at 90% 25%, rgba(242, 181, 68, 0.09) 0%, transparent 40%),
        radial-gradient(circle at 50% 80%, rgba(30, 58, 138, 0.22) 0%, transparent 60%),
        var(--bg-navy);
      color: var(--text-primary);
      width: 100%;
      min-height: 100vh;
      position: relative;
      overflow-x: hidden;
      -webkit-font-smoothing: antialiased;
    }

    #ambitn-gallery-root *, 
    #ambitn-gallery-root *::before, 
    #ambitn-gallery-root *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    #ambitn-gallery-root .gallery-shell {
      max-width: 1400px;
      margin: 0 auto;
      padding: 36px 24px 80px 24px;
      position: relative;
      z-index: 2;
    }

    /* Ambient animated floating light orbs */
    #ambitn-gallery-root .ambient-glow-mesh {
      position: absolute;
      inset: 0;
      pointer-events: none;
      z-index: 1;
      overflow: hidden;
    }
    #ambitn-gallery-root .ambient-orb-1 {
      position: absolute;
      top: 5%;
      left: 10%;
      width: 480px;
      height: 480px;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(0, 200, 255, 0.12) 0%, transparent 70%);
      animation: ambientFloat1 18s ease-in-out infinite alternate;
    }
    #ambitn-gallery-root .ambient-orb-2 {
      position: absolute;
      top: 45%;
      right: 5%;
      width: 550px;
      height: 550px;
      border-radius: 50%;
      background: radial-gradient(circle, rgba(242, 181, 68, 0.08) 0%, transparent 70%);
      animation: ambientFloat2 22s ease-in-out infinite alternate;
    }
    @keyframes ambientFloat1 {
      0% { transform: translate(0, 0) scale(1); }
      50% { transform: translate(50px, -40px) scale(1.15); }
      100% { transform: translate(-30px, 30px) scale(0.95); }
    }
    @keyframes ambientFloat2 {
      0% { transform: translate(0, 0) scale(1); }
      50% { transform: translate(-45px, 35px) scale(1.12); }
      100% { transform: translate(40px, -30px) scale(0.92); }
    }

    /* ---------------- SECTION 1: HERO ---------------- */
    #ambitn-gallery-root .hero-section {
      margin-bottom: 50px;
    }

    #ambitn-gallery-root .hero-badge-strip {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      padding: 7px 18px;
      background: rgba(0, 200, 255, 0.08);
      border: 1px solid rgba(0, 200, 255, 0.3);
      border-radius: 999px;
      margin-bottom: 20px;
      backdrop-filter: blur(12px);
      box-shadow: 0 0 16px rgba(0, 200, 255, 0.15);
      transition: all 0.3s ease;
    }
    #ambitn-gallery-root .hero-badge-strip:hover {
      border-color: var(--accent-cyan);
      box-shadow: 0 0 22px rgba(0, 200, 255, 0.3);
    }

    #ambitn-gallery-root .hero-pulse-dot {
      width: 8px;
      height: 8px;
      background: var(--accent-cyan);
      border-radius: 50%;
      box-shadow: 0 0 10px var(--accent-cyan);
      animation: pulseRadar 2s infinite ease-in-out;
    }

    @keyframes pulseRadar {
      0% { transform: scale(0.95); opacity: 0.9; box-shadow: 0 0 0 0 rgba(0, 200, 255, 0.6); }
      70% { transform: scale(1.2); opacity: 1; box-shadow: 0 0 0 10px rgba(0, 200, 255, 0); }
      100% { transform: scale(0.95); opacity: 0.9; box-shadow: 0 0 0 0 rgba(0, 200, 255, 0); }
    }

    #ambitn-gallery-root .hero-badge-text {
      font-size: 0.82rem;
      font-weight: 700;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: var(--accent-cyan);
    }

    #ambitn-gallery-root .hero-main-title {
      font-size: clamp(2.4rem, 5vw, 4.2rem);
      font-weight: 800;
      letter-spacing: -0.02em;
      line-height: 1.1;
      text-transform: uppercase;
      background: linear-gradient(135deg, #FFFFFF 0%, #E2E8F0 45%, var(--accent-cyan) 80%, #FFFFFF 100%);
      background-size: 200% auto;
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      animation: textShimmer 8s ease-in-out infinite alternate;
      margin-bottom: 8px;
    }

    @keyframes textShimmer {
      0% { background-position: -200% 0; }
      100% { background-position: 200% 0; }
    }

    #ambitn-gallery-root .hero-subtitle {
      font-family: var(--font-serif);
      font-size: clamp(1.35rem, 2.5vw, 2.1rem);
      font-weight: 600;
      font-style: italic;
      color: var(--accent-gold);
      margin-bottom: 12px;
      text-shadow: 0 2px 10px rgba(242, 181, 68, 0.2);
    }

    #ambitn-gallery-root .hero-description {
      font-size: 1.1rem;
      color: var(--text-secondary);
      max-width: 680px;
      line-height: 1.65;
    }

    /* ---------------- SECTION 1: HERO SLIDER CAROUSEL ---------------- */
    #ambitn-gallery-root .featured-hero-carousel {
      position: relative;
      border-radius: 24px;
      overflow: hidden;
      background: var(--surface-blue);
      border: 1px solid var(--surface-glass-border);
      min-height: 520px;
      display: flex;
      margin-bottom: 50px;
      box-shadow: 0 25px 60px rgba(0, 0, 0, 0.7), 0 0 40px rgba(0, 200, 255, 0.08);
      transition: all 0.4s ease;
    }

    #ambitn-gallery-root .featured-hero-carousel:hover {
      border-color: rgba(0, 200, 255, 0.35);
      box-shadow: 0 30px 70px rgba(0, 0, 0, 0.8), 0 0 50px rgba(0, 200, 255, 0.15);
    }

    #ambitn-gallery-root .hero-slides-wrapper {
      position: relative;
      width: 100%;
      min-height: 520px;
    }

    #ambitn-gallery-root .hero-slide-item {
      position: absolute;
      inset: 0;
      opacity: 0;
      visibility: hidden;
      transition: opacity 0.7s cubic-bezier(0.16, 1, 0.3, 1), visibility 0.7s ease;
      display: flex;
      align-items: flex-end;
      z-index: 1;
    }

    #ambitn-gallery-root .hero-slide-item.active {
      opacity: 1;
      visibility: visible;
      z-index: 2;
    }

    #ambitn-gallery-root .hero-slide-bg-wrapper {
      position: absolute;
      inset: 0;
      z-index: 1;
      overflow: hidden;
    }

    #ambitn-gallery-root .hero-slide-bg-img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center 30%;
      transform: scale(1.05);
      transition: transform 6s cubic-bezier(0.16, 1, 0.3, 1);
    }

    #ambitn-gallery-root .hero-slide-item.active .hero-slide-bg-img {
      animation: kenBurnsZoom 7s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }

    @keyframes kenBurnsZoom {
      0% { transform: scale(1.08); }
      100% { transform: scale(1); }
    }

    #ambitn-gallery-root .hero-slide-scrim {
      position: absolute;
      inset: 0;
      background: linear-gradient(
        180deg,
        rgba(8, 15, 30, 0.2) 0%,
        rgba(8, 15, 30, 0.55) 45%,
        rgba(8, 15, 30, 0.95) 100%
      );
    }

    #ambitn-gallery-root .hero-slide-content {
      position: relative;
      z-index: 3;
      padding: 48px;
      max-width: 820px;
    }

    #ambitn-gallery-root .hero-slide-item.active .hero-meta-badges {
      animation: heroFadeInUp 0.55s cubic-bezier(0.16, 1, 0.3, 1) 0.1s both;
    }
    #ambitn-gallery-root .hero-slide-item.active .hero-slide-title {
      animation: heroFadeInUp 0.65s cubic-bezier(0.16, 1, 0.3, 1) 0.2s both;
    }
    #ambitn-gallery-root .hero-slide-item.active .hero-slide-desc {
      animation: heroFadeInUp 0.65s cubic-bezier(0.16, 1, 0.3, 1) 0.3s both;
    }
    #ambitn-gallery-root .hero-slide-item.active .hero-slide-actions {
      animation: heroFadeInUp 0.65s cubic-bezier(0.16, 1, 0.3, 1) 0.4s both;
    }

    #ambitn-gallery-root .hero-meta-badges {
      display: flex;
      align-items: center;
      gap: 10px;
      margin-bottom: 16px;
      flex-wrap: wrap;
    }

    #ambitn-gallery-root .badge-pill {
      font-size: 0.78rem;
      font-weight: 600;
      letter-spacing: 0.05em;
      padding: 5px 12px;
      border-radius: 999px;
      text-transform: uppercase;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      backdrop-filter: blur(8px);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }

    #ambitn-gallery-root .badge-pill.cyan {
      background: rgba(0, 200, 255, 0.15);
      color: var(--accent-cyan);
      border: 1px solid rgba(0, 200, 255, 0.35);
    }

    #ambitn-gallery-root .badge-pill.gold {
      background: rgba(242, 181, 68, 0.15);
      color: var(--accent-gold);
      border: 1px solid rgba(242, 181, 68, 0.35);
    }

    #ambitn-gallery-root .badge-pill.glass {
      background: rgba(255, 255, 255, 0.08);
      color: var(--text-primary);
      border: 1px solid rgba(255, 255, 255, 0.15);
    }

    #ambitn-gallery-root .hero-slide-title {
      font-size: clamp(1.8rem, 3.2vw, 2.7rem);
      font-weight: 700;
      line-height: 1.2;
      margin-bottom: 12px;
      color: #FFFFFF;
      text-shadow: 0 2px 14px rgba(0, 0, 0, 0.7);
    }

    #ambitn-gallery-root .hero-slide-desc {
      font-size: 1rem;
      color: #CBD5E1;
      line-height: 1.6;
      margin-bottom: 24px;
      max-width: 680px;
      text-shadow: 0 1px 4px rgba(0, 0, 0, 0.8);
    }

    #ambitn-gallery-root .hero-slide-actions {
      display: flex;
      align-items: center;
      gap: 14px;
      flex-wrap: wrap;
    }

    #ambitn-gallery-root .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      background: linear-gradient(135deg, var(--accent-cyan) 0%, #0099cc 100%);
      color: #080F1E;
      font-weight: 700;
      font-size: 0.95rem;
      padding: 13px 26px;
      border-radius: 12px;
      border: none;
      cursor: pointer;
      box-shadow: 0 8px 24px rgba(0, 200, 255, 0.35);
      transition: var(--transition-smooth);
      text-decoration: none;
    }

    #ambitn-gallery-root .btn-primary:hover {
      transform: translateY(-2px);
      box-shadow: 0 12px 30px rgba(0, 200, 255, 0.55);
      background: linear-gradient(135deg, #33d4ff 0%, #00a8e0 100%);
    }

    #ambitn-gallery-root .btn-secondary {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      background: var(--surface-glass);
      color: var(--text-primary);
      font-weight: 600;
      font-size: 0.95rem;
      padding: 13px 24px;
      border-radius: 12px;
      border: 1px solid var(--surface-glass-border);
      cursor: pointer;
      backdrop-filter: blur(12px);
      transition: var(--transition-smooth);
      text-decoration: none;
    }

    #ambitn-gallery-root .btn-secondary:hover {
      background: var(--surface-glass-hover);
      border-color: var(--accent-cyan);
      color: var(--accent-cyan);
      transform: translateY(-2px);
      box-shadow: 0 8px 20px rgba(0, 200, 255, 0.2);
    }

    #ambitn-gallery-root .btn-icon {
      width: 18px;
      height: 18px;
      fill: currentColor;
    }

    #ambitn-gallery-root .carousel-nav-btn {
      position: absolute;
      top: 50%;
      transform: translateY(-50%);
      z-index: 10;
      width: 50px;
      height: 50px;
      border-radius: 50%;
      background: rgba(17, 29, 53, 0.85);
      border: 1px solid var(--surface-glass-border);
      color: #FFFFFF;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      backdrop-filter: blur(10px);
      transition: var(--transition-smooth);
    }

    #ambitn-gallery-root .carousel-nav-btn:hover {
      background: var(--accent-cyan);
      color: #080F1E;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 24px var(--accent-cyan-glow);
      transform: translateY(-50%) scale(1.1);
    }

    #ambitn-gallery-root .carousel-nav-btn.prev { left: 24px; }
    #ambitn-gallery-root .carousel-nav-btn.next { right: 24px; }

    #ambitn-gallery-root .hero-carousel-pagination {
      position: absolute;
      bottom: 24px;
      right: 32px;
      z-index: 10;
      display: flex;
      align-items: center;
      gap: 8px;
      background: rgba(8, 15, 30, 0.7);
      padding: 8px 16px;
      border-radius: 999px;
      border: 1px solid var(--surface-glass-border);
      backdrop-filter: blur(10px);
    }

    #ambitn-gallery-root .hero-pagination-dot {
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: rgba(255, 255, 255, 0.25);
      border: none;
      cursor: pointer;
      transition: all 0.3s ease;
    }

    #ambitn-gallery-root .hero-pagination-dot.active {
      width: 26px;
      border-radius: 999px;
      background: var(--accent-cyan);
      box-shadow: 0 0 12px var(--accent-cyan);
    }

    #ambitn-gallery-root .hero-slide-counter-badge {
      margin-left: 8px;
      font-size: 0.82rem;
      font-weight: 700;
      color: var(--accent-gold);
      letter-spacing: 0.08em;
    }

    /* ---------------- SECTION 4: FILTER CONTROLS BAR ---------------- */
    #ambitn-gallery-root .filter-toolbar {
      background: var(--surface-blue);
      border: 1px solid var(--surface-glass-border);
      border-radius: 16px;
      padding: 16px 20px;
      margin-bottom: 40px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
      backdrop-filter: blur(12px);
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
    }

    #ambitn-gallery-root .filter-tabs-group {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    #ambitn-gallery-root .filter-tab-btn {
      background: transparent;
      border: 1px solid transparent;
      color: var(--text-secondary);
      font-family: var(--font-main);
      font-size: 0.9rem;
      font-weight: 600;
      padding: 8px 16px;
      border-radius: 10px;
      cursor: pointer;
      transition: var(--transition-smooth);
    }

    #ambitn-gallery-root .filter-tab-btn:hover {
      color: #FFFFFF;
      background: rgba(255, 255, 255, 0.05);
      border-color: rgba(255, 255, 255, 0.1);
      transform: translateY(-1px);
    }

    #ambitn-gallery-root .filter-tab-btn.active {
      color: #080F1E;
      background: var(--accent-cyan);
      border-color: var(--accent-cyan);
      box-shadow: 0 0 18px var(--accent-cyan-glow);
    }

    #ambitn-gallery-root .filter-inputs-group {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }

    #ambitn-gallery-root .search-box-wrapper {
      position: relative;
      display: flex;
      align-items: center;
    }

    #ambitn-gallery-root .search-icon {
      position: absolute;
      left: 14px;
      width: 16px;
      height: 16px;
      fill: var(--text-muted);
      pointer-events: none;
      transition: fill 0.3s ease;
    }

    #ambitn-gallery-root .search-input {
      background: rgba(8, 15, 30, 0.8);
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      padding: 9px 14px 9px 38px;
      color: var(--text-primary);
      font-family: var(--font-main);
      font-size: 0.9rem;
      width: 220px;
      transition: var(--transition-smooth);
    }

    #ambitn-gallery-root .search-input:focus {
      outline: none;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 18px var(--accent-cyan-glow);
      width: 260px;
    }

    #ambitn-gallery-root .year-select {
      background: rgba(8, 15, 30, 0.8);
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      padding: 9px 16px;
      color: var(--text-primary);
      font-family: var(--font-main);
      font-size: 0.9rem;
      cursor: pointer;
      transition: var(--transition-smooth);
    }

    #ambitn-gallery-root .year-select:focus {
      outline: none;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 16px var(--accent-cyan-glow);
    }

    /* ---------------- SECTION 2: EVENT ALBUMS GRID ---------------- */
    #ambitn-gallery-root .albums-section {
      margin-bottom: 60px;
    }

    #ambitn-gallery-root .albums-section-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 28px;
    }

    #ambitn-gallery-root .section-heading {
      font-size: 1.6rem;
      font-weight: 700;
      color: #FFFFFF;
      letter-spacing: -0.01em;
    }

    #ambitn-gallery-root .albums-count-badge {
      font-size: 0.85rem;
      color: var(--accent-cyan);
      background: rgba(0, 200, 255, 0.08);
      padding: 4px 12px;
      border-radius: 999px;
      border: 1px solid rgba(0, 200, 255, 0.2);
    }

    #ambitn-gallery-root .albums-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(380px, 1fr));
      gap: 30px;
    }

    #ambitn-gallery-root .album-card {
      background: var(--surface-blue);
      border: 1px solid var(--surface-glass-border);
      border-radius: 20px;
      overflow: hidden;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.4);
      transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
      animation: cardEntrance 0.6s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    #ambitn-gallery-root .album-card:hover {
      transform: translateY(-8px) scale(1.012);
      border-color: rgba(0, 200, 255, 0.45);
      box-shadow: 0 20px 45px rgba(0, 0, 0, 0.65), 0 0 32px rgba(0, 200, 255, 0.22);
    }

    #ambitn-gallery-root .album-card-cover {
      position: relative;
      height: 240px;
      overflow: hidden;
      background: #0d1628;
    }

    #ambitn-gallery-root .album-card-img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      color: transparent;
      background: #0d1628;
      transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
    }

    #ambitn-gallery-root .album-card:hover .album-card-img {
      transform: scale(1.08);
    }

    #ambitn-gallery-root .album-card-overlay {
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, rgba(8, 15, 30, 0.1) 0%, rgba(8, 15, 30, 0.7) 100%);
    }

    #ambitn-gallery-root .album-badge-top-left {
      position: absolute;
      top: 14px;
      left: 14px;
      z-index: 2;
    }

    #ambitn-gallery-root .album-badge-top-right {
      position: absolute;
      top: 14px;
      right: 14px;
      z-index: 2;
    }

    #ambitn-gallery-root .album-card-body {
      padding: 24px;
      flex-grow: 1;
      display: flex;
      flex-direction: column;
    }

    #ambitn-gallery-root .album-category-row {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 10px;
    }

    #ambitn-gallery-root .album-category-tag {
      font-size: 0.78rem;
      font-weight: 700;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: var(--accent-cyan);
    }

    #ambitn-gallery-root .album-card-title {
      font-size: 1.25rem;
      font-weight: 700;
      line-height: 1.35;
      margin-bottom: 10px;
      color: #FFFFFF;
      transition: color 0.3s ease;
    }

    #ambitn-gallery-root .album-card:hover .album-card-title {
      color: var(--accent-cyan);
    }

    #ambitn-gallery-root .album-card-desc {
      font-size: 0.92rem;
      color: var(--text-secondary);
      line-height: 1.55;
      margin-bottom: 20px;
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
      flex-grow: 1;
    }

    #ambitn-gallery-root .album-card-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 16px;
      border-top: 1px solid var(--border-subtle);
    }

    #ambitn-gallery-root .album-btn-view {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: transparent;
      border: none;
      color: var(--accent-cyan);
      font-weight: 600;
      font-size: 0.9rem;
      cursor: pointer;
      padding: 0;
      transition: var(--transition-smooth);
    }

    #ambitn-gallery-root .album-btn-view:hover {
      gap: 10px;
      color: #FFFFFF;
    }

    #ambitn-gallery-root .album-btn-drive {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--border-subtle);
      color: var(--text-secondary);
      font-size: 0.8rem;
      padding: 6px 12px;
      border-radius: 8px;
      text-decoration: none;
      transition: var(--transition-smooth);
    }

    #ambitn-gallery-root .album-btn-drive:hover {
      background: rgba(0, 200, 255, 0.1);
      border-color: var(--accent-cyan);
      color: var(--accent-cyan);
      transform: translateY(-1px);
    }

    #ambitn-gallery-root .gallery-empty-state {
      grid-column: 1 / -1;
      text-align: center;
      padding: 80px 24px;
      background: var(--surface-blue);
      border-radius: 20px;
      border: 1px dashed var(--border-subtle);
    }

    #ambitn-gallery-root .empty-icon {
      width: 48px;
      height: 48px;
      fill: var(--text-muted);
      margin-bottom: 16px;
    }

    #ambitn-gallery-root .empty-title {
      font-size: 1.3rem;
      font-weight: 700;
      color: #FFFFFF;
      margin-bottom: 8px;
    }

    #ambitn-gallery-root .empty-desc {
      font-size: 0.95rem;
      color: var(--text-secondary);
      max-width: 480px;
      margin: 0 auto;
    }

    /* ---------------- SECTION 3: INTERACTIVE ALBUM VIEWER MODAL ---------------- */
    #ambitn-gallery-root .album-modal-overlay {
      position: fixed;
      inset: 0;
      z-index: 99999;
      background: rgba(5, 10, 20, 0.94);
      backdrop-filter: blur(24px);
      -webkit-backdrop-filter: blur(24px);
      display: flex;
      flex-direction: column;
      opacity: 0;
      visibility: hidden;
      transition: opacity 0.35s cubic-bezier(0.16, 1, 0.3, 1), visibility 0.35s ease;
      overflow-y: auto;
    }

    #ambitn-gallery-root .album-modal-overlay.active {
      opacity: 1;
      visibility: visible;
    }

    #ambitn-gallery-root .modal-sticky-header {
      position: sticky;
      top: 0;
      z-index: 100;
      background: rgba(14, 24, 44, 0.96);
      border-bottom: 1px solid var(--surface-glass-border);
      backdrop-filter: blur(18px);
      padding: 16px 28px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }

    #ambitn-gallery-root .album-modal-overlay.active .modal-sticky-header {
      animation: headerSlideDown 0.4s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    #ambitn-gallery-root .modal-header-left {
      display: flex;
      align-items: center;
      gap: 16px;
    }

    #ambitn-gallery-root .modal-btn-back {
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid var(--border-subtle);
      color: #FFFFFF;
      width: 40px;
      height: 40px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: var(--transition-smooth);
    }

    #ambitn-gallery-root .modal-btn-back:hover {
      background: var(--accent-cyan);
      color: #080F1E;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 16px var(--accent-cyan-glow);
      transform: scale(1.08);
    }

    #ambitn-gallery-root .modal-title-stack {
      display: flex;
      flex-direction: column;
    }

    #ambitn-gallery-root .modal-album-title {
      font-size: 1.25rem;
      font-weight: 700;
      color: #FFFFFF;
    }

    #ambitn-gallery-root .modal-album-meta {
      font-size: 0.8rem;
      color: var(--accent-cyan);
    }

    #ambitn-gallery-root .modal-header-actions {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    #ambitn-gallery-root .modal-body-container {
      max-width: 1400px;
      width: 100%;
      margin: 0 auto;
      padding: 32px 24px 60px 24px;
    }

    #ambitn-gallery-root .modal-banner-info {
      background: var(--surface-blue);
      border: 1px solid var(--surface-glass-border);
      border-radius: 16px;
      padding: 24px;
      margin-bottom: 32px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 20px;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
    }

    #ambitn-gallery-root .banner-info-text {
      max-width: 800px;
    }

    #ambitn-gallery-root .banner-info-title {
      font-size: 1.15rem;
      font-weight: 700;
      color: var(--accent-gold);
      margin-bottom: 6px;
    }

    #ambitn-gallery-root .banner-info-desc {
      font-size: 0.95rem;
      color: var(--text-secondary);
      line-height: 1.6;
    }

    /* Responsive Grid in Event Modal */
    #ambitn-gallery-root .masonry-gallery-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
      gap: 22px;
      width: 100%;
    }

    #ambitn-gallery-root .masonry-item {
      aspect-ratio: 4 / 3;
      position: relative;
      border-radius: 14px;
      overflow: hidden;
      background: var(--surface-blue);
      border: 1px solid var(--border-subtle);
      cursor: pointer;
      transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);
      animation: photoCardEnter 0.5s cubic-bezier(0.16, 1, 0.3, 1) both;
    }

    #ambitn-gallery-root .masonry-item:hover {
      border-color: var(--accent-cyan);
      box-shadow: 0 16px 36px rgba(0, 0, 0, 0.6), 0 0 24px rgba(0, 200, 255, 0.25);
      transform: translateY(-6px);
    }

    #ambitn-gallery-root .masonry-item img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
      transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
      background: #0d1628;
    }

    #ambitn-gallery-root .masonry-item:hover img {
      transform: scale(1.08);
    }

    #ambitn-gallery-root .masonry-overlay {
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, transparent 40%, rgba(8, 15, 30, 0.9) 100%);
      opacity: 0;
      transition: opacity 0.3s ease;
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
      padding: 16px;
      z-index: 2;
    }

    #ambitn-gallery-root .masonry-item:hover .masonry-overlay {
      opacity: 1;
    }

    #ambitn-gallery-root .masonry-caption {
      font-size: 0.85rem;
      font-weight: 500;
      color: #FFFFFF;
      line-height: 1.4;
      text-shadow: 0 1px 4px rgba(0, 0, 0, 0.9);
      transform: translateY(8px);
      transition: transform 0.3s ease;
    }

    #ambitn-gallery-root .masonry-item:hover .masonry-caption {
      transform: translateY(0);
    }

    #ambitn-gallery-root .masonry-zoom-indicator {
      position: absolute;
      top: 12px;
      right: 12px;
      width: 34px;
      height: 34px;
      background: rgba(8, 15, 30, 0.85);
      border: 1px solid rgba(0, 200, 255, 0.5);
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--accent-cyan);
      opacity: 0;
      transform: scale(0.8);
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.5);
    }

    #ambitn-gallery-root .masonry-item:hover .masonry-zoom-indicator {
      opacity: 1;
      transform: scale(1.1) rotate(90deg);
    }

    /* ---------------- SECTION 3: FULLSCREEN CINEMATIC LIGHTBOX (DESKTOP + MOBILE) ---------------- */
    #ambitn-gallery-root .lightbox-modal {
      position: fixed !important;
      inset: 0 !important;
      z-index: 100000 !important;
      background: rgba(3, 7, 14, 0.96) !important;
      backdrop-filter: blur(25px) !important;
      -webkit-backdrop-filter: blur(25px) !important;
      display: flex !important;
      flex-direction: column !important;
      justify-content: space-between !important;
      opacity: 0 !important;
      visibility: hidden !important;
      transition: opacity 0.35s cubic-bezier(0.16, 1, 0.3, 1), visibility 0.35s ease !important;
      overflow: hidden !important;
    }

    #ambitn-gallery-root .lightbox-modal.active {
      opacity: 1 !important;
      visibility: visible !important;
      animation: lightboxFadeIn 0.35s cubic-bezier(0.16, 1, 0.3, 1) both !important;
    }

    /* Ambient dynamic glow behind photo */
    #ambitn-gallery-root .lightbox-ambient-bg {
      position: absolute !important;
      inset: -50px !important;
      background-size: cover !important;
      background-position: center !important;
      filter: blur(65px) brightness(0.24) saturate(1.5) !important;
      transform: scale(1.15) !important;
      pointer-events: none !important;
      z-index: 1 !important;
      opacity: 0.85 !important;
      transition: background-image 0.4s ease, opacity 0.4s ease !important;
    }

    #ambitn-gallery-root .lightbox-backdrop-scrim {
      position: absolute !important;
      inset: 0 !important;
      background: radial-gradient(circle at center, rgba(8, 15, 30, 0.35) 0%, rgba(3, 7, 14, 0.94) 85%) !important;
      pointer-events: none !important;
      z-index: 2 !important;
    }

    #ambitn-gallery-root .lightbox-top-bar {
      position: relative !important;
      z-index: 10 !important;
      padding: 18px 32px !important;
      display: flex !important;
      align-items: center !important;
      justify-content: space-between !important;
      background: linear-gradient(180deg, rgba(8, 15, 30, 0.92) 0%, transparent 100%) !important;
    }

    #ambitn-gallery-root .lightbox-badge-info {
      display: flex !important;
      align-items: center !important;
      gap: 12px !important;
    }

    #ambitn-gallery-root .lightbox-pulse-dot {
      width: 8px !important;
      height: 8px !important;
      background: var(--accent-cyan) !important;
      border-radius: 50% !important;
      box-shadow: 0 0 10px var(--accent-cyan) !important;
      animation: pulseRadar 2s infinite ease-in-out !important;
    }

    #ambitn-gallery-root .lightbox-counter {
      font-size: 0.9rem !important;
      font-weight: 700 !important;
      letter-spacing: 0.06em !important;
      color: var(--accent-cyan) !important;
      background: rgba(0, 200, 255, 0.12) !important;
      padding: 6px 14px !important;
      border-radius: 999px !important;
      border: 1px solid rgba(0, 200, 255, 0.3) !important;
      box-shadow: 0 0 12px rgba(0, 200, 255, 0.15) !important;
    }

    #ambitn-gallery-root .lightbox-hd-tag {
      font-size: 0.75rem !important;
      font-weight: 600 !important;
      letter-spacing: 0.08em !important;
      text-transform: uppercase !important;
      color: var(--accent-gold) !important;
      background: rgba(242, 181, 68, 0.12) !important;
      padding: 4px 10px !important;
      border-radius: 6px !important;
      border: 1px solid rgba(242, 181, 68, 0.25) !important;
    }

    #ambitn-gallery-root .lightbox-actions {
      display: flex !important;
      align-items: center !important;
      gap: 12px !important;
    }

    #ambitn-gallery-root .lightbox-control-btn {
      background: rgba(255, 255, 255, 0.08) !important;
      border: 1px solid rgba(255, 255, 255, 0.16) !important;
      color: #FFFFFF !important;
      width: 44px !important;
      height: 44px !important;
      border-radius: 50% !important;
      display: flex !important;
      align-items: center !important;
      justify-content: center !important;
      cursor: pointer !important;
      transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important;
      backdrop-filter: blur(8px) !important;
    }

    #ambitn-gallery-root .lightbox-control-btn:hover {
      background: var(--accent-cyan) !important;
      color: #080F1E !important;
      border-color: var(--accent-cyan) !important;
      box-shadow: 0 0 20px var(--accent-cyan-glow) !important;
      transform: scale(1.08) !important;
    }

    #ambitn-gallery-root .lightbox-control-btn.close-btn:hover {
      transform: scale(1.08) rotate(90deg) !important;
    }

    #ambitn-gallery-root .lightbox-main-stage {
      flex: 1 1 auto !important;
      position: relative !important;
      z-index: 5 !important;
      display: flex !important;
      align-items: center !important;
      justify-content: center !important;
      padding: 10px 80px !important;
      min-height: 0 !important;
      overflow: hidden !important;
    }

    #ambitn-gallery-root .lightbox-stage-center {
      position: relative !important;
      display: flex !important;
      align-items: center !important;
      justify-content: center !important;
      max-width: 100% !important;
      max-height: 100% !important;
    }

    #ambitn-gallery-root .lightbox-main-img {
      max-width: 90vw !important;
      max-height: calc(100vh - 210px) !important;
      width: auto !important;
      height: auto !important;
      object-fit: contain !important;
      border-radius: 12px !important;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.8), 0 0 35px rgba(0, 200, 255, 0.16) !important;
      transition: opacity 0.24s ease, transform 0.24s cubic-bezier(0.16, 1, 0.3, 1) !important;
      user-select: none !important;
      border: 1px solid rgba(0, 200, 255, 0.18) !important;
    }

    #ambitn-gallery-root .lightbox-main-img.slide-next {
      animation: photoSlideNext 0.28s cubic-bezier(0.16, 1, 0.3, 1) both !important;
    }

    #ambitn-gallery-root .lightbox-main-img.slide-prev {
      animation: photoSlidePrev 0.28s cubic-bezier(0.16, 1, 0.3, 1) both !important;
    }

    #ambitn-gallery-root .lightbox-nav-arrow {
      position: absolute !important;
      top: 50% !important;
      transform: translateY(-50%) !important;
      width: 54px !important;
      height: 54px !important;
      background: rgba(17, 29, 53, 0.85) !important;
      border: 1px solid rgba(0, 200, 255, 0.35) !important;
      color: #FFFFFF !important;
      border-radius: 50% !important;
      display: flex !important;
      align-items: center !important;
      justify-content: center !important;
      cursor: pointer !important;
      transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important;
      z-index: 15 !important;
      backdrop-filter: blur(12px) !important;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5) !important;
    }

    #ambitn-gallery-root .lightbox-nav-arrow:hover {
      background: var(--accent-cyan) !important;
      color: #080F1E !important;
      border-color: var(--accent-cyan) !important;
      box-shadow: 0 0 28px var(--accent-cyan-glow) !important;
      transform: translateY(-50%) scale(1.12) !important;
    }

    #ambitn-gallery-root .lightbox-nav-arrow:active {
      transform: translateY(-50%) scale(0.95) !important;
    }

    #ambitn-gallery-root .lightbox-nav-arrow.prev { left: 24px !important; }
    #ambitn-gallery-root .lightbox-nav-arrow.next { right: 24px !important; }

    #ambitn-gallery-root .lightbox-bottom-bar {
      position: relative !important;
      z-index: 10 !important;
      padding: 14px 24px 20px 24px !important;
      background: linear-gradient(0deg, rgba(8, 15, 30, 0.96) 0%, transparent 100%) !important;
      display: flex !important;
      flex-direction: column !important;
      align-items: center !important;
      gap: 12px !important;
    }

    #ambitn-gallery-root .lightbox-caption {
      font-size: 0.95rem !important;
      color: #E2E8F0 !important;
      text-align: center !important;
      max-width: 800px !important;
      font-weight: 500 !important;
      letter-spacing: 0.01em !important;
      text-shadow: 0 2px 8px rgba(0, 0, 0, 0.8) !important;
      transition: opacity 0.25s ease !important;
    }

    #ambitn-gallery-root .lightbox-filmstrip-wrapper {
      max-width: 900px !important;
      width: 100% !important;
      overflow: hidden !important;
      display: flex !important;
      justify-content: center !important;
    }

    #ambitn-gallery-root .lightbox-filmstrip {
      display: flex !important;
      gap: 10px !important;
      overflow-x: auto !important;
      max-width: 100% !important;
      padding: 6px 16px !important;
      scrollbar-width: thin !important;
      scrollbar-color: rgba(0, 200, 255, 0.25) transparent !important;
      scroll-behavior: smooth !important;
    }

    #ambitn-gallery-root .filmstrip-thumb {
      width: 58px !important;
      height: 40px !important;
      border-radius: 8px !important;
      overflow: hidden !important;
      opacity: 0.45 !important;
      cursor: pointer !important;
      border: 2px solid transparent !important;
      transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important;
      flex-shrink: 0 !important;
      background: #0d1628 !important;
    }

    #ambitn-gallery-root .filmstrip-thumb:hover {
      opacity: 0.9 !important;
      transform: translateY(-2px) !important;
      border-color: rgba(0, 200, 255, 0.4) !important;
    }

    #ambitn-gallery-root .filmstrip-thumb.active {
      opacity: 1 !important;
      border-color: var(--accent-cyan) !important;
      box-shadow: 0 0 14px var(--accent-cyan-glow) !important;
      transform: translateY(-2px) scale(1.06) !important;
    }

    #ambitn-gallery-root .filmstrip-thumb img {
      width: 100% !important;
      height: 100% !important;
      object-fit: cover !important;
      display: block !important;
    }

    /* ========================================================
       PERFECT WIX MOBILE PHONE STYLES (Screen widths 320px - 768px)
       ======================================================== */
    @media (max-width: 1024px) {
      #ambitn-gallery-root .masonry-gallery-grid {
        grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)) !important;
        gap: 16px !important;
      }
    }

    @media (max-width: 768px) {
      #ambitn-gallery-root .gallery-shell {
        padding: 16px 12px 48px 12px !important;
      }
      #ambitn-gallery-root .hero-main-title {
        font-size: clamp(1.85rem, 8vw, 2.5rem) !important;
      }
      #ambitn-gallery-root .featured-hero-carousel {
        min-height: 480px !important;
      }
      #ambitn-gallery-root .hero-slides-wrapper,
      #ambitn-gallery-root .hero-slide-item {
        min-height: 480px !important;
      }
      #ambitn-gallery-root .hero-slide-content {
        padding: 24px 16px !important;
      }
      #ambitn-gallery-root .albums-grid {
        grid-template-columns: 1fr !important;
        gap: 18px !important;
      }
      #ambitn-gallery-root .masonry-gallery-grid {
        grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)) !important;
        gap: 12px !important;
      }
      #ambitn-gallery-root .lightbox-main-stage {
        padding: 10px 16px !important;
      }
      #ambitn-gallery-root .lightbox-nav-arrow {
        width: 42px !important;
        height: 42px !important;
      }
      #ambitn-gallery-root .lightbox-nav-arrow.prev { left: 8px !important; }
      #ambitn-gallery-root .lightbox-nav-arrow.next { right: 8px !important; }
      #ambitn-gallery-root .lightbox-filmstrip-wrapper {
        display: none !important;
      }
    }
"""

wix_html = wix_html[:wix_style_start + 7] + wix_scoped_css + wix_html[wix_style_end:]
print("Updated CSS in wix-embed-section.html.")

# Update HTML markup for Lightbox in wix-embed-section.html
old_wix_lightbox = re.search(r'<div class="lightbox-modal".*?<!-- SCRIPT: CORE GALLERY LOGIC -->', wix_html, re.DOTALL)
if old_wix_lightbox:
    new_wix_lightbox = """<div class="lightbox-modal" id="cinematic-lightbox" role="dialog" aria-modal="true" aria-label="Photo Lightbox">
    <!-- Dynamic Ambient Backdrop Glow -->
    <div class="lightbox-ambient-bg" id="lightbox-ambient-bg"></div>
    <div class="lightbox-backdrop-scrim"></div>

    <div class="lightbox-top-bar">
      <div class="lightbox-badge-info">
        <span class="lightbox-pulse-dot"></span>
        <span class="lightbox-counter" id="lightbox-counter">1 / 14</span>
        <span class="lightbox-hd-tag">HD Photograph</span>
      </div>
      <div class="lightbox-actions">
        <a id="lightbox-download-link" class="lightbox-control-btn" href="#" target="_blank" download title="Open / Download Original High-Res">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>
        </a>
        <button class="lightbox-control-btn close-btn" onclick="ambitnCloseLightbox()" title="Close (Esc)">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/></svg>
        </button>
      </div>
    </div>

    <div class="lightbox-main-stage">
      <button class="lightbox-nav-arrow prev" onclick="ambitnPrevPhoto(event)" aria-label="Previous photograph">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"/></svg>
      </button>

      <div class="lightbox-stage-center">
        <img id="lightbox-img" class="lightbox-main-img" src="" alt="Full view" loading="eager">
      </div>

      <button class="lightbox-nav-arrow next" onclick="ambitnNextPhoto(event)" aria-label="Next photograph">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M10 6L8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z"/></svg>
      </button>
    </div>

    <div class="lightbox-bottom-bar">
      <div class="lightbox-caption" id="lightbox-caption">Pedigree 2025</div>
      <div class="lightbox-filmstrip-wrapper">
        <div class="lightbox-filmstrip" id="lightbox-filmstrip">
          <!-- Rendered dynamically -->
        </div>
      </div>
    </div>
  </div>

  <!-- SCRIPT: CORE GALLERY LOGIC -->"""
    wix_html = wix_html[:old_wix_lightbox.start()] + new_wix_lightbox + wix_html[old_wix_lightbox.end():]
    print("Updated Lightbox HTML markup in wix-embed-section.html.")

# Update JS in wix-embed-section.html
old_wix_js = re.search(r'// ---------------- FULLSCREEN LIGHTBOX ----------------.*?window\.ambitnCloseLightbox = function\(\) {.*?};', wix_html, re.DOTALL)
if old_wix_js:
    wix_html = wix_html[:old_wix_js.start()] + new_js_block + wix_html[old_wix_js.end():]
    print("Updated Lightbox JavaScript in wix-embed-section.html.")

with open('wix-embed-section.html', 'w', encoding='utf-8') as f:
    f.write(wix_html)
print("Successfully saved updated wix-embed-section.html!")

print("=== ALL UPDATES COMPLETED SUCCESSFULLY ===")
