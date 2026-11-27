import json

with open('gallery-data.js', 'r', encoding='utf-8') as f:
    js_raw = f.read()

start = js_raw.find('{')
end = js_raw.rfind('};') + 1
data_json = js_raw[start:end]
data = json.loads(data_json)
embedded_data_str = json.dumps(data, indent=2)

def build_index_html():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Event Gallery | Association of Medical Biochemists of India - Tamil Nadu Chapter (AMBI TN)</title>
  <meta name="description" content="Cinematic Event Gallery of AMBI Tamil Nadu Chapter celebrating academic conferences, symposia, workshops and milestone achievements.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;0,700;1,600&display=swap" rel="stylesheet">
  
  <style>
    /* CSS Reset & Global Styling */
    *, *::before, *::after {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    :root {{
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
    }}

    body {{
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
    }}

    .main-wrapper {{
      flex-grow: 1;
      max-width: 1400px;
      width: 100%;
      margin: 0 auto;
      padding: 40px 24px 80px 24px;
    }}

    /* ---------------- SECTION 1: HERO ---------------- */
    .hero-section {{
      margin-bottom: 50px;
    }}

    .hero-badge-strip {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      padding: 6px 16px;
      background: rgba(0, 200, 255, 0.08);
      border: 1px solid rgba(0, 200, 255, 0.25);
      border-radius: 999px;
      margin-bottom: 20px;
      backdrop-filter: blur(8px);
    }}

    .hero-pulse-dot {{
      width: 8px;
      height: 8px;
      background: var(--accent-cyan);
      border-radius: 50%;
      box-shadow: 0 0 10px var(--accent-cyan);
      animation: pulseIndicator 2s infinite;
    }}

    @keyframes pulseIndicator {{
      0%, 100% {{ transform: scale(1); opacity: 1; box-shadow: 0 0 8px var(--accent-cyan); }}
      50% {{ transform: scale(1.3); opacity: 0.7; box-shadow: 0 0 18px var(--accent-cyan); }}
    }}

    .hero-badge-text {{
      font-size: 0.8rem;
      font-weight: 600;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--accent-cyan);
    }}

    .hero-main-title {{
      font-size: clamp(2.4rem, 5vw, 4.2rem);
      font-weight: 800;
      letter-spacing: -0.02em;
      line-height: 1.1;
      text-transform: uppercase;
      background: linear-gradient(135deg, #FFFFFF 30%, #E2E8F0 60%, var(--accent-cyan) 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 12px;
      display: block;
    }}

    .hero-subtitle {{
      font-family: var(--font-serif);
      font-size: clamp(1.35rem, 2.5vw, 2.1rem);
      font-weight: 600;
      font-style: italic;
      color: var(--accent-gold);
      margin-bottom: 14px;
      letter-spacing: 0.01em;
    }}

    .hero-description {{
      font-size: 1.1rem;
      color: var(--text-secondary);
      max-width: 680px;
      line-height: 1.65;
      margin-bottom: 36px;
    }}

    /* ---------------- SECTION 1: HERO SLIDER CAROUSEL (BIGGEST WINDOW) ---------------- */
    .featured-hero-carousel {{
      position: relative;
      border-radius: 24px;
      overflow: hidden;
      background: var(--surface-blue);
      border: 1px solid var(--surface-glass-border);
      box-shadow: 0 25px 60px rgba(0, 0, 0, 0.6), 0 0 40px rgba(0, 200, 255, 0.08);
      min-height: 480px;
      display: flex;
      align-items: stretch;
      transition: var(--transition-smooth);
    }}

    .featured-hero-carousel:hover {{
      border-color: rgba(0, 200, 255, 0.35);
      box-shadow: 0 30px 70px rgba(0, 0, 0, 0.75), 0 0 50px rgba(0, 200, 255, 0.16);
    }}

    .hero-slides-wrapper {{
      position: relative;
      width: 100%;
      min-height: 480px;
      display: flex;
    }}

    .hero-slide-item {{
      position: absolute;
      inset: 0;
      opacity: 0;
      visibility: hidden;
      transition: opacity 0.8s cubic-bezier(0.16, 1, 0.3, 1), transform 0.8s cubic-bezier(0.16, 1, 0.3, 1);
      transform: scale(1.02);
      display: flex;
      align-items: flex-end;
      z-index: 1;
    }}

    .hero-slide-item.active {{
      opacity: 1;
      visibility: visible;
      transform: scale(1);
      z-index: 2;
    }}

    .hero-slide-bg-wrapper {{
      position: absolute;
      inset: 0;
      z-index: 1;
    }}

    .hero-slide-bg-img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center 35%;
      transition: transform 6s cubic-bezier(0.25, 1, 0.5, 1);
    }}

    .hero-slide-item.active .hero-slide-bg-img {{
      transform: scale(1.04);
    }}

    .hero-slide-scrim {{
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, 
        rgba(8, 15, 30, 0.25) 0%, 
        rgba(8, 15, 30, 0.65) 50%, 
        rgba(8, 15, 30, 0.96) 100%);
      z-index: 2;
    }}

    .hero-slide-content {{
      position: relative;
      z-index: 3;
      padding: clamp(24px, 4vw, 44px);
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}

    .hero-meta-badges {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 12px;
    }}

    .badge-pill {{
      font-size: 0.8rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      padding: 5px 14px;
      border-radius: 999px;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }}

    .badge-pill.gold {{
      background: rgba(242, 181, 68, 0.15);
      color: var(--accent-gold);
      border: 1px solid rgba(242, 181, 68, 0.4);
    }}

    .badge-pill.cyan {{
      background: rgba(0, 200, 255, 0.15);
      color: var(--accent-cyan);
      border: 1px solid rgba(0, 200, 255, 0.4);
    }}

    .badge-pill.glass {{
      background: rgba(255, 255, 255, 0.1);
      color: #FFFFFF;
      border: 1px solid rgba(255, 255, 255, 0.15);
      backdrop-filter: blur(8px);
    }}

    .hero-slide-title {{
      font-size: clamp(1.8rem, 3.5vw, 2.7rem);
      font-weight: 800;
      color: #FFFFFF;
      letter-spacing: -0.01em;
      line-height: 1.2;
    }}

    .hero-slide-desc {{
      font-size: 1.05rem;
      color: #CBD5E1;
      max-width: 740px;
      line-height: 1.6;
    }}

    .hero-slide-actions {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 14px;
      margin-top: 8px;
    }}

    /* Buttons */
    .btn-primary {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      background: linear-gradient(135deg, #00C8FF 0%, #0088FE 100%);
      color: #080F1E;
      font-weight: 700;
      font-size: 0.95rem;
      letter-spacing: 0.03em;
      padding: 13px 26px;
      border-radius: 12px;
      border: none;
      cursor: pointer;
      box-shadow: 0 8px 24px var(--accent-cyan-glow);
      transition: var(--transition-smooth);
      text-decoration: none;
    }}

    .btn-primary:hover {{
      transform: translateY(-2px);
      box-shadow: 0 12px 32px rgba(0, 200, 255, 0.55);
      filter: brightness(1.08);
    }}

    .btn-secondary {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      background: rgba(17, 29, 53, 0.85);
      color: #FFFFFF;
      font-weight: 600;
      font-size: 0.95rem;
      padding: 12px 22px;
      border-radius: 12px;
      border: 1px solid rgba(255, 255, 255, 0.16);
      cursor: pointer;
      backdrop-filter: blur(10px);
      transition: var(--transition-smooth);
      text-decoration: none;
    }}

    .btn-secondary:hover {{
      background: rgba(22, 37, 68, 0.95);
      border-color: var(--accent-cyan);
      color: var(--accent-cyan);
      transform: translateY(-2px);
    }}

    .btn-icon {{
      width: 18px;
      height: 18px;
      fill: currentColor;
    }}

    /* Cool Manual Carousel Nav Buttons */
    .hero-nav-arrow {{
      position: absolute;
      top: 50%;
      transform: translateY(-50%);
      width: 52px;
      height: 52px;
      border-radius: 50%;
      background: rgba(14, 24, 44, 0.8);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border: 1px solid rgba(0, 200, 255, 0.35);
      color: var(--accent-cyan);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      z-index: 15;
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
    }}

    .hero-nav-arrow:hover {{
      background: var(--accent-cyan);
      color: #080F1E;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 30px var(--accent-cyan-glow);
      transform: translateY(-50%) scale(1.12);
    }}

    .hero-nav-arrow.prev {{ left: 20px; }}
    .hero-nav-arrow.next {{ right: 20px; }}

    /* Slide Indicators & Pagination */
    .hero-carousel-pagination {{
      position: absolute;
      bottom: 24px;
      right: 32px;
      display: flex;
      align-items: center;
      gap: 10px;
      z-index: 15;
      background: rgba(8, 15, 30, 0.65);
      backdrop-filter: blur(10px);
      padding: 6px 14px;
      border-radius: 999px;
      border: 1px solid rgba(255, 255, 255, 0.1);
    }}

    .hero-pagination-dot {{
      width: 24px;
      height: 6px;
      border-radius: 3px;
      background: rgba(255, 255, 255, 0.25);
      border: none;
      cursor: pointer;
      padding: 0;
      transition: all 0.4s ease;
    }}

    .hero-pagination-dot:hover {{
      background: rgba(255, 255, 255, 0.6);
    }}

    .hero-pagination-dot.active {{
      width: 48px;
      background: linear-gradient(90deg, var(--accent-cyan), var(--accent-gold));
      box-shadow: 0 0 12px var(--accent-cyan-glow);
    }}

    .hero-slide-counter-badge {{
      font-size: 0.78rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      color: var(--text-secondary);
      margin-left: 6px;
    }}

    /* ---------------- SECTION 4: FILTER CONTROLS BAR ---------------- */
    .filter-toolbar {{
      position: sticky;
      top: 16px;
      z-index: 40;
      background: rgba(17, 29, 53, 0.88);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid var(--surface-glass-border);
      border-radius: 18px;
      padding: 14px 20px;
      margin-bottom: 40px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      box-shadow: 0 16px 36px rgba(0, 0, 0, 0.4);
    }}

    .filter-tabs-group {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
    }}

    .filter-tab-btn {{
      background: transparent;
      border: 1px solid transparent;
      color: var(--text-secondary);
      font-family: var(--font-main);
      font-size: 0.88rem;
      font-weight: 600;
      padding: 8px 16px;
      border-radius: 999px;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    .filter-tab-btn:hover {{
      color: #FFFFFF;
      background: rgba(255, 255, 255, 0.05);
    }}

    .filter-tab-btn.active {{
      background: rgba(0, 200, 255, 0.15);
      color: var(--accent-cyan);
      border-color: rgba(0, 200, 255, 0.4);
      box-shadow: 0 0 16px rgba(0, 200, 255, 0.2);
    }}

    .filter-inputs-group {{
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }}

    .search-box-wrapper {{
      position: relative;
      min-width: 230px;
    }}

    .search-icon {{
      position: absolute;
      left: 12px;
      top: 50%;
      transform: translateY(-50%);
      width: 16px;
      height: 16px;
      fill: var(--text-muted);
      pointer-events: none;
    }}

    .search-input {{
      width: 100%;
      background: rgba(8, 15, 30, 0.7);
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      padding: 8px 14px 8px 36px;
      font-family: var(--font-main);
      font-size: 0.88rem;
      color: #FFFFFF;
      outline: none;
      transition: var(--transition-smooth);
    }}

    .search-input:focus {{
      border-color: var(--accent-cyan);
      box-shadow: 0 0 12px rgba(0, 200, 255, 0.25);
    }}

    .search-input::placeholder {{
      color: var(--text-muted);
    }}

    .year-select {{
      background: rgba(8, 15, 30, 0.7);
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      padding: 8px 14px;
      font-family: var(--font-main);
      font-size: 0.88rem;
      font-weight: 600;
      color: #FFFFFF;
      outline: none;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    .year-select:focus {{
      border-color: var(--accent-cyan);
    }}

    /* ---------------- SECTION 2: EVENT ALBUMS GRID ---------------- */
    .albums-section-header {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      margin-bottom: 24px;
    }}

    .section-heading {{
      font-size: 1.6rem;
      font-weight: 700;
      color: #FFFFFF;
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    .section-heading::before {{
      content: '';
      display: inline-block;
      width: 4px;
      height: 24px;
      background: linear-gradient(180deg, var(--accent-cyan), var(--accent-gold));
      border-radius: 2px;
    }}

    .albums-count-badge {{
      font-size: 0.88rem;
      color: var(--text-muted);
      font-weight: 500;
    }}

    .albums-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(360px, 1fr));
      gap: 28px;
    }}

    /* Album Card */
    .album-card {{
      background: var(--surface-blue);
      border: 1px solid var(--surface-glass-border);
      border-radius: 20px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      transition: var(--transition-smooth);
      position: relative;
      cursor: pointer;
    }}

    .album-card:hover {{
      transform: translateY(-6px);
      border-color: rgba(0, 200, 255, 0.4);
      box-shadow: 0 20px 45px rgba(0, 0, 0, 0.55), 0 0 30px rgba(0, 200, 255, 0.12);
    }}

    .album-card-cover {{
      position: relative;
      width: 100%;
      height: 240px;
      overflow: hidden;
      background: #0B1325;
    }}

    .album-card-img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
    }}

    .album-card:hover .album-card-img {{
      transform: scale(1.06);
    }}

    .album-card-overlay {{
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, rgba(8, 15, 30, 0.1) 0%, rgba(8, 15, 30, 0.8) 100%);
    }}

    .album-badge-top-left {{
      position: absolute;
      top: 14px;
      left: 14px;
      z-index: 2;
    }}

    .album-badge-top-right {{
      position: absolute;
      top: 14px;
      right: 14px;
      z-index: 2;
    }}

    .album-card-body {{
      padding: 24px;
      display: flex;
      flex-direction: column;
      flex-grow: 1;
      gap: 12px;
    }}

    .album-category-row {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .album-category-tag {{
      font-size: 0.75rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--accent-cyan);
    }}

    .album-card-title {{
      font-size: 1.35rem;
      font-weight: 700;
      color: #FFFFFF;
      line-height: 1.3;
    }}

    .album-card-desc {{
      font-size: 0.92rem;
      color: var(--text-secondary);
      line-height: 1.55;
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
      flex-grow: 1;
    }}

    .album-card-footer {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 16px;
      border-top: 1px solid var(--border-subtle);
      margin-top: auto;
    }}

    .album-btn-view {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: rgba(0, 200, 255, 0.12);
      color: var(--accent-cyan);
      border: 1px solid rgba(0, 200, 255, 0.3);
      font-size: 0.88rem;
      font-weight: 600;
      padding: 8px 18px;
      border-radius: 10px;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    .album-btn-view:hover {{
      background: var(--accent-cyan);
      color: #080F1E;
      box-shadow: 0 0 16px var(--accent-cyan-glow);
    }}

    .album-btn-drive {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      color: var(--accent-gold);
      font-size: 0.85rem;
      font-weight: 600;
      text-decoration: none;
      padding: 8px 12px;
      border-radius: 8px;
      background: rgba(242, 181, 68, 0.08);
      border: 1px solid rgba(242, 181, 68, 0.2);
      transition: var(--transition-smooth);
    }}

    .album-btn-drive:hover {{
      background: rgba(242, 181, 68, 0.2);
      color: #FFFFFF;
      border-color: var(--accent-gold);
    }}

    /* Empty state */
    .gallery-empty-state {{
      text-align: center;
      padding: 60px 20px;
      grid-column: 1 / -1;
      background: var(--surface-blue);
      border: 1px dashed var(--surface-glass-border);
      border-radius: 20px;
    }}

    .empty-icon {{
      width: 48px;
      height: 48px;
      fill: var(--text-muted);
      margin-bottom: 16px;
    }}

    .empty-title {{
      font-size: 1.25rem;
      font-weight: 700;
      color: #FFFFFF;
      margin-bottom: 8px;
    }}

    .empty-desc {{
      font-size: 0.95rem;
      color: var(--text-secondary);
      max-width: 420px;
      margin: 0 auto;
    }}

    /* ---------------- SECTION 3: INTERACTIVE ALBUM VIEWER MODAL ---------------- */
    .album-modal-overlay {{
      position: fixed;
      inset: 0;
      z-index: 99999;
      background: rgba(5, 10, 20, 0.92);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      display: flex;
      flex-direction: column;
      opacity: 0;
      visibility: hidden;
      transition: opacity 0.3s ease, visibility 0.3s ease;
      overflow-y: auto;
    }}

    .album-modal-overlay.active {{
      opacity: 1;
      visibility: visible;
    }}

    .modal-sticky-header {{
      position: sticky;
      top: 0;
      z-index: 100;
      background: rgba(14, 24, 44, 0.95);
      border-bottom: 1px solid var(--surface-glass-border);
      backdrop-filter: blur(16px);
      padding: 16px 28px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }}

    .modal-header-left {{
      display: flex;
      align-items: center;
      gap: 16px;
    }}

    .modal-btn-back {{
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.15);
      color: #FFFFFF;
      width: 40px;
      height: 40px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    .modal-btn-back:hover {{
      background: var(--accent-cyan);
      color: #080F1E;
      border-color: var(--accent-cyan);
    }}

    .modal-title-stack {{
      display: flex;
      flex-direction: column;
    }}

    .modal-album-title {{
      font-size: 1.25rem;
      font-weight: 700;
      color: #FFFFFF;
    }}

    .modal-album-meta {{
      font-size: 0.82rem;
      color: var(--accent-cyan);
      font-weight: 500;
    }}

    .modal-header-actions {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    .modal-body-container {{
      max-width: 1400px;
      width: 100%;
      margin: 0 auto;
      padding: 32px 24px 60px 24px;
    }}

    .modal-banner-info {{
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
    }}

    .banner-info-text {{
      max-width: 800px;
    }}

    .banner-info-title {{
      font-size: 1.15rem;
      font-weight: 700;
      color: var(--accent-gold);
      margin-bottom: 6px;
    }}

    .banner-info-desc {{
      font-size: 0.95rem;
      color: var(--text-secondary);
      line-height: 1.6;
    }}

    /* Masonry Grid */
    .masonry-gallery-grid {{
      column-count: 3;
      column-gap: 20px;
    }}

    @media (max-width: 1024px) {{
      .masonry-gallery-grid {{ column-count: 2; }}
    }}

    @media (max-width: 640px) {{
      .masonry-gallery-grid {{ column-count: 1; }}
    }}

    .masonry-item {{
      break-inside: avoid;
      margin-bottom: 20px;
      position: relative;
      border-radius: 14px;
      overflow: hidden;
      background: var(--surface-blue);
      border: 1px solid var(--border-subtle);
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    .masonry-item:hover {{
      border-color: var(--accent-cyan);
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.6), 0 0 20px rgba(0, 200, 255, 0.2);
      transform: translateY(-4px);
    }}

    .masonry-item img {{
      width: 100%;
      height: auto;
      display: block;
      transition: transform 0.5s ease;
    }}

    .masonry-item:hover img {{
      transform: scale(1.04);
    }}

    .masonry-overlay {{
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, transparent 40%, rgba(8, 15, 30, 0.88) 100%);
      opacity: 0;
      transition: opacity 0.3s ease;
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
      padding: 16px;
      z-index: 2;
    }}

    .masonry-item:hover .masonry-overlay {{
      opacity: 1;
    }}

    .masonry-caption {{
      font-size: 0.85rem;
      font-weight: 500;
      color: #FFFFFF;
      line-height: 1.4;
    }}

    .masonry-zoom-indicator {{
      position: absolute;
      top: 12px;
      right: 12px;
      width: 32px;
      height: 32px;
      background: rgba(8, 15, 30, 0.8);
      border: 1px solid rgba(0, 200, 255, 0.4);
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--accent-cyan);
      opacity: 0;
      transform: scale(0.8);
      transition: all 0.3s ease;
    }}

    .masonry-item:hover .masonry-zoom-indicator {{
      opacity: 1;
      transform: scale(1);
    }}

    /* ---------------- SECTION 3: FULLSCREEN LIGHTBOX ---------------- */
    .lightbox-modal {{
      position: fixed;
      inset: 0;
      z-index: 100000;
      background: rgba(3, 7, 14, 0.98);
      backdrop-filter: blur(25px);
      -webkit-backdrop-filter: blur(25px);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      opacity: 0;
      visibility: hidden;
      transition: opacity 0.3s ease, visibility 0.3s ease;
    }}

    .lightbox-modal.active {{
      opacity: 1;
      visibility: visible;
    }}

    .lightbox-top-bar {{
      padding: 18px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      background: linear-gradient(180deg, rgba(8, 15, 30, 0.9) 0%, transparent 100%);
      z-index: 10;
    }}

    .lightbox-counter {{
      font-size: 0.9rem;
      font-weight: 600;
      letter-spacing: 0.05em;
      color: var(--accent-cyan);
      background: rgba(0, 200, 255, 0.1);
      padding: 6px 14px;
      border-radius: 999px;
      border: 1px solid rgba(0, 200, 255, 0.25);
    }}

    .lightbox-actions {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    .lightbox-control-btn {{
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.15);
      color: #FFFFFF;
      width: 42px;
      height: 42px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    .lightbox-control-btn:hover {{
      background: var(--accent-cyan);
      color: #080F1E;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 16px var(--accent-cyan-glow);
    }}

    .lightbox-main-stage {{
      flex-grow: 1;
      position: relative;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px 80px;
      overflow: hidden;
    }}

    .lightbox-main-img {{
      max-width: 100%;
      max-height: 75vh;
      object-fit: contain;
      border-radius: 8px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.8), 0 0 40px rgba(0, 200, 255, 0.1);
      transition: transform 0.3s ease, opacity 0.25s ease;
    }}

    .lightbox-nav-arrow {{
      position: absolute;
      top: 50%;
      transform: translateY(-50%);
      width: 54px;
      height: 54px;
      background: rgba(17, 29, 53, 0.8);
      border: 1px solid rgba(0, 200, 255, 0.3);
      color: #FFFFFF;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: var(--transition-smooth);
      z-index: 15;
    }}

    .lightbox-nav-arrow:hover {{
      background: var(--accent-cyan);
      color: #080F1E;
      box-shadow: 0 0 24px var(--accent-cyan-glow);
      transform: translateY(-50%) scale(1.08);
    }}

    .lightbox-nav-arrow.prev {{ left: 24px; }}
    .lightbox-nav-arrow.next {{ right: 24px; }}

    .lightbox-bottom-bar {{
      padding: 16px 24px;
      background: linear-gradient(0deg, rgba(8, 15, 30, 0.95) 0%, transparent 100%);
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 12px;
      z-index: 10;
    }}

    .lightbox-caption {{
      font-size: 0.95rem;
      color: #E2E8F0;
      text-align: center;
      max-width: 700px;
    }}

    .lightbox-filmstrip {{
      display: flex;
      gap: 8px;
      overflow-x: auto;
      max-width: 100%;
      padding: 6px 12px;
    }}

    .filmstrip-thumb {{
      width: 52px;
      height: 38px;
      border-radius: 6px;
      overflow: hidden;
      opacity: 0.45;
      cursor: pointer;
      border: 2px solid transparent;
      transition: all 0.2s ease;
      flex-shrink: 0;
    }}

    .filmstrip-thumb:hover {{
      opacity: 0.85;
    }}

    .filmstrip-thumb.active {{
      opacity: 1;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 10px var(--accent-cyan-glow);
    }}

    .filmstrip-thumb img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
    }}

    /* ---------------- FOOTER ---------------- */
    .site-footer {{
      background: #050B15;
      border-top: 1px solid var(--border-subtle);
      padding: 48px 24px 32px 24px;
      margin-top: auto;
    }}

    .footer-container {{
      max-width: 1400px;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      gap: 32px;
    }}

    .footer-main-row {{
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 32px;
    }}

    .footer-brand-col {{
      max-width: 440px;
    }}

    .brand-link-footer {{
      display: flex;
      align-items: center;
      gap: 12px;
      color: #FFFFFF;
      text-decoration: none;
    }}

    .brand-emblem-footer {{
      width: 36px;
      height: 36px;
      border-radius: 8px;
      background: rgba(0, 200, 255, 0.15);
      border: 1px solid rgba(0, 200, 255, 0.3);
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .brand-emblem-footer svg {{
      width: 20px;
      height: 20px;
      fill: var(--accent-cyan);
    }}

    .footer-text {{
      color: var(--text-secondary);
      font-size: 0.9rem;
      line-height: 1.6;
      margin-top: 12px;
    }}

    .footer-links-col {{
      display: flex;
      flex-direction: column;
      gap: 10px;
    }}

    .footer-links-title {{
      font-size: 0.95rem;
      font-weight: 700;
      color: #FFFFFF;
      margin-bottom: 4px;
    }}

    .footer-link {{
      color: var(--text-secondary);
      text-decoration: none;
      font-size: 0.88rem;
      transition: var(--transition-smooth);
    }}

    .footer-link:hover {{
      color: var(--accent-cyan);
    }}

    .footer-bottom-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 16px;
      padding-top: 24px;
      border-top: 1px solid rgba(255, 255, 255, 0.05);
      font-size: 0.82rem;
      color: var(--text-muted);
    }}

    @media (max-width: 768px) {{
      .main-wrapper {{ padding: 24px 16px 60px 16px; }}
      .filter-toolbar {{ top: 12px; flex-direction: column; align-items: stretch; }}
      .filter-inputs-group {{ justify-content: space-between; }}
      .search-box-wrapper {{ flex-grow: 1; }}
      .featured-hero-carousel {{ min-height: 520px; }}
      .hero-nav-arrow {{ width: 44px; height: 44px; }}
      .hero-nav-arrow.prev {{ left: 10px; }}
      .hero-nav-arrow.next {{ right: 10px; }}
      .hero-carousel-pagination {{ bottom: 16px; right: 16px; }}
      .lightbox-main-stage {{ padding: 12px 20px; }}
      .lightbox-nav-arrow {{ width: 44px; height: 44px; }}
      .lightbox-nav-arrow.prev {{ left: 10px; }}
      .lightbox-nav-arrow.next {{ right: 10px; }}
      .lightbox-filmstrip {{ display: none; }}
    }}
  </style>
</head>
<body>

  <!-- MAIN GALLERY CONTAINER -->
  <div class="main-wrapper" id="gallery">

    <!-- SECTION 1: CINEMATIC HERO -->
    <section class="hero-section">
      <div class="hero-badge-strip">
        <span class="hero-pulse-dot"></span>
        <span class="hero-badge-text">Association of Medical Biochemists of India &bull; Tamil Nadu Chapter</span>
      </div>

      <h1 class="hero-main-title">EVENT GALLERY</h1>
      <div class="hero-subtitle">Moments. Memories. Milestones.</div>
      <p class="hero-description">
        Celebrating the academic journey, achievements and unforgettable moments of AMBI Tamil Nadu.
      </p>

      <!-- AUTOMATIC SLIDING HERO CAROUSEL (BIGGEST WINDOW) -->
      <div class="featured-hero-carousel" id="featured-hero-carousel" 
           onmouseenter="ambitnPauseHeroSlider()" 
           onmouseleave="ambitnResumeHeroSlider()" 
           aria-label="Featured Events Carousel" 
           role="region">
        
        <!-- Slides Track (Generated Dynamically) -->
        <div class="hero-slides-wrapper" id="hero-slides-container">
          <!-- Slide items injected by JS -->
        </div>

        <!-- Cool Manual Navigation Controls -->
        <button class="hero-nav-arrow prev" onclick="ambitnPrevHeroSlide()" aria-label="Previous Featured Event" title="Previous Event">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"/></svg>
        </button>

        <button class="hero-nav-arrow next" onclick="ambitnNextHeroSlide()" aria-label="Next Featured Event" title="Next Event">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M10 6L8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z"/></svg>
        </button>

        <!-- Slide Indicators & Pagination -->
        <div class="hero-carousel-pagination" id="hero-carousel-pagination">
          <!-- Dots injected by JS -->
        </div>
      </div>
    </section>

    <!-- SECTION 4: FILTER CONTROLS BAR -->
    <nav class="filter-toolbar" aria-label="Gallery Filters">
      <div class="filter-tabs-group" id="filter-tabs">
        <button class="filter-tab-btn active" data-category="ALL" onclick="ambitnFilterCategory('ALL', this)">All Albums</button>
        <button class="filter-tab-btn" data-category="Conferences" onclick="ambitnFilterCategory('Conferences', this)">Conferences</button>
        <button class="filter-tab-btn" data-category="Workshops" onclick="ambitnFilterCategory('Workshops', this)">Workshops</button>
        <button class="filter-tab-btn" data-category="Academic Events" onclick="ambitnFilterCategory('Academic Events', this)">Academic Events</button>
        <button class="filter-tab-btn" data-category="Other Activities" onclick="ambitnFilterCategory('Other Activities', this)">Other Activities</button>
      </div>

      <div class="filter-inputs-group">
        <div class="search-box-wrapper">
          <svg class="search-icon" viewBox="0 0 24 24"><path d="M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z"/></svg>
          <input type="text" 
                 id="gallery-search-input" 
                 class="search-input" 
                 placeholder="Search albums..." 
                 oninput="ambitnHandleSearch(this.value)">
        </div>

        <select id="gallery-year-select" class="year-select" onchange="ambitnFilterYear(this.value)" aria-label="Filter by Year">
          <option value="ALL" selected>All Years</option>
          <option value="2026">2026</option>
          <option value="2025">2025</option>
        </select>
      </div>
    </nav>

    <!-- SECTION 2: EVENT ALBUMS GRID -->
    <main class="albums-section">
      <div class="albums-section-header">
        <h2 class="section-heading">Event Archives</h2>
        <div class="albums-count-badge" id="albums-results-count">Showing 2 Albums (46 Photographs)</div>
      </div>

      <div class="albums-grid" id="albums-grid-container">
        <!-- Rendered dynamically -->
      </div>
    </main>

  </div>

  <!-- SECTION 3: INTERACTIVE ALBUM VIEWER (OVERLAY MODAL) -->
  <div class="album-modal-overlay" id="album-viewer-modal" role="dialog" aria-modal="true" aria-labelledby="modal-album-title">
    <div class="modal-sticky-header">
      <div class="modal-header-left">
        <button class="modal-btn-back" onclick="ambitnCloseAlbumModal()" aria-label="Close album viewer">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/></svg>
        </button>
        <div class="modal-title-stack">
          <span class="modal-album-title" id="modal-album-title">Pedigree 2025</span>
          <span class="modal-album-meta" id="modal-album-meta">Conferences &bull; 2025 &bull; 14 Photographs</span>
        </div>
      </div>

      <div class="modal-header-actions">
        <a id="modal-drive-btn" class="album-btn-drive" href="#" target="_blank" rel="noopener noreferrer">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z"/></svg>
          <span>Open Full Drive Album</span>
        </a>
      </div>
    </div>

    <div class="modal-body-container">
      <div class="modal-banner-info">
        <div class="banner-info-text">
          <h3 class="banner-info-title" id="modal-banner-heading">Album Highlights</h3>
          <p class="banner-info-desc" id="modal-banner-desc">
            Browse through curated conference moments. Click any photograph to view in high definition or navigate through the complete reel.
          </p>
        </div>
        <div>
          <span class="badge-pill gold">&#9881; High Definition Collection</span>
        </div>
      </div>

      <!-- Responsive Masonry Grid -->
      <div class="masonry-gallery-grid" id="modal-masonry-grid">
        <!-- Rendered dynamically -->
      </div>
    </div>
  </div>

  <!-- SECTION 3: FULLSCREEN CINEMATIC LIGHTBOX -->
  <div class="lightbox-modal" id="cinematic-lightbox" role="dialog" aria-modal="true" aria-label="Photo Lightbox">
    <div class="lightbox-top-bar">
      <div class="lightbox-counter" id="lightbox-counter">1 / 14</div>
      <div class="lightbox-actions">
        <a id="lightbox-download-link" class="lightbox-control-btn" href="#" target="_blank" download title="Open Original High-Res">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>
        </a>
        <button class="lightbox-control-btn" onclick="ambitnCloseLightbox()" title="Close (Esc)">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/></svg>
        </button>
      </div>
    </div>

    <div class="lightbox-main-stage">
      <button class="lightbox-nav-arrow prev" onclick="ambitnPrevPhoto()" aria-label="Previous photograph">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"/></svg>
      </button>

      <img id="lightbox-img" class="lightbox-main-img" src="" alt="Full view" loading="eager">

      <button class="lightbox-nav-arrow next" onclick="ambitnNextPhoto()" aria-label="Next photograph">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M10 6L8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z"/></svg>
      </button>
    </div>

    <div class="lightbox-bottom-bar">
      <div class="lightbox-caption" id="lightbox-caption">Pedigree 2025</div>
      <div class="lightbox-filmstrip" id="lightbox-filmstrip">
        <!-- Rendered dynamically -->
      </div>
    </div>
  </div>

  <!-- SITE FOOTER -->
  <footer class="site-footer">
    <div class="footer-container">
      <div class="footer-main-row">
        <div class="footer-brand-col">
          <div class="brand-link-footer">
            <div class="brand-emblem-footer">
              <svg viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z"/></svg>
            </div>
            <div>
              <div style="font-weight:700;letter-spacing:0.04em;">AMBI TN</div>
              <div style="font-size:0.75rem;color:var(--accent-gold);text-transform:uppercase;">Tamil Nadu Chapter</div>
            </div>
          </div>
          <p class="footer-text">
            Association of Medical Biochemists of India (AMBI) Tamil Nadu Chapter. Fostering excellence in medical biochemistry education, clinical laboratory research, and diagnostic medicine.
          </p>
        </div>

        <div class="footer-links-col">
          <h4 class="footer-links-title">Quick Links</h4>
          <a href="https://www.ambitn.org" class="footer-link">Home</a>
          <a href="https://www.ambitn.org/about-tn" class="footer-link">About Chapter</a>
          <a href="https://www.ambitn.org/academic-events" class="footer-link">Academic Events</a>
          <a href="#gallery" class="footer-link">Event Gallery</a>
          <a href="https://www.ambitn.org/downloads" class="footer-link">Downloads</a>
        </div>

        <div class="footer-links-col">
          <h4 class="footer-links-title">Official Media</h4>
          <a href="https://drive.google.com/drive/folders/1izUIBqwPCqahDxVSKZdmlPk8nwkugz8g?usp=sharing" target="_blank" rel="noopener noreferrer" class="footer-link">Pedigree 2025 Google Drive</a>
          <a href="https://www.ambitn.org/announcements" class="footer-link">Official Announcements</a>
          <a href="https://www.ambitn.org/ambi-tn-awards" class="footer-link">State Awards</a>
        </div>
      </div>

      <div class="footer-bottom-bar">
        <span>&copy; 2025 Association of Medical Biochemists of India - Tamil Nadu Chapter. All Rights Reserved.</span>
        <span>Designed with Cinematic Dark Navy &amp; Cyan Aesthetics</span>
      </div>
    </div>
  </footer>

  <!-- SCRIPT -->
  <script src="gallery-data.js"></script>
  <script>
    (function() {{
      // Master Data fallback
      const data = (typeof AMBI_GALLERY_DATA !== 'undefined') ? AMBI_GALLERY_DATA : {embedded_data_str};

      // State Management
      let currentCategory = 'ALL';
      let currentYear = 'ALL';
      let currentSearch = '';
      let activeAlbum = null;
      let currentPhotoIndex = 0;

      // Hero Carousel State
      let currentHeroSlideIndex = 0;
      let heroSlideTimer = null;
      const heroSlideInterval = 5500; // 5.5 seconds per slide

      // DOM Elements
      const heroSlidesContainer = document.getElementById('hero-slides-container');
      const heroPagination = document.getElementById('hero-carousel-pagination');
      const albumsGrid = document.getElementById('albums-grid-container');
      const resultsCount = document.getElementById('albums-results-count');
      const albumModal = document.getElementById('album-viewer-modal');
      const masonryGrid = document.getElementById('modal-masonry-grid');
      const lightbox = document.getElementById('cinematic-lightbox');
      const lightboxImg = document.getElementById('lightbox-img');
      const lightboxCaption = document.getElementById('lightbox-caption');
      const lightboxCounter = document.getElementById('lightbox-counter');
      const lightboxDownload = document.getElementById('lightbox-download-link');
      const lightboxFilmstrip = document.getElementById('lightbox-filmstrip');

      // Initialize
      function init() {{
        renderHeroCarousel();
        renderAlbums();
        setupKeyboardNavigation();
        startHeroSliderTimer();
      }}

      // ---------------- HERO SLIDER CAROUSEL LOGIC ----------------
      function renderHeroCarousel() {{
        if (!data.albums || data.albums.length === 0) return;

        // Render Slides
        heroSlidesContainer.innerHTML = data.albums.map((album, idx) => `
          <div class="hero-slide-item ${{idx === currentHeroSlideIndex ? 'active' : ''}}" data-slide-index="${{idx}}">
            <div class="hero-slide-bg-wrapper">
              <img class="hero-slide-bg-img" src="${{album.coverImage}}" alt="${{album.title}}" loading="${{idx === 0 ? 'eager' : 'lazy'}}">
              <div class="hero-slide-scrim"></div>
            </div>

            <div class="hero-slide-content">
              <div class="hero-meta-badges">
                <span class="badge-pill gold">&#9733; Featured Event</span>
                <span class="badge-pill cyan">${{album.year}}</span>
                <span class="badge-pill glass">&#128247; ${{album.photos.length}} Curated Photographs</span>
              </div>

              <h2 class="hero-slide-title">${{album.title}}</h2>
              <p class="hero-slide-desc">${{album.description}}</p>

              <div class="hero-slide-actions">
                <button class="btn-primary" onclick="ambitnOpenAlbum('${{album.id}}')">
                  <svg class="btn-icon" viewBox="0 0 24 24"><path d="M4 6H2v14c0 1.1.9 2 2 2h14v-2H4V6zm16-4H8c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm0 14H8V4h12v12zm-6-1l-3-4-2 3h10l-4-5-3 4-2-2z"/></svg>
                  <span>Explore Album</span>
                </button>
                <a class="btn-secondary" href="${{album.driveUrl}}" target="_blank" rel="noopener noreferrer">
                  <svg class="btn-icon" viewBox="0 0 24 24"><path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z"/></svg>
                  <span>Google Drive Cloud Album</span>
                </a>
              </div>
            </div>
          </div>
        `).join('');

        // Render Pagination Dots & Slide Counter
        heroPagination.innerHTML = data.albums.map((album, idx) => `
          <button class="hero-pagination-dot ${{idx === currentHeroSlideIndex ? 'active' : ''}}" 
                  onclick="ambitnGoToHeroSlide(${{idx}})" 
                  title="${{album.title}}" 
                  aria-label="Go to slide ${{idx + 1}}">
          </button>
        `).join('') + `
          <span class="hero-slide-counter-badge" id="hero-slide-counter">
            ${{String(currentHeroSlideIndex + 1).padStart(2, '0')}} / ${{String(data.albums.length).padStart(2, '0')}}
          </span>
        `;
      }}

      function updateHeroSlide(newIndex) {{
        const slides = heroSlidesContainer.querySelectorAll('.hero-slide-item');
        const dots = heroPagination.querySelectorAll('.hero-pagination-dot');
        const counter = document.getElementById('hero-slide-counter');

        if (slides.length === 0) return;

        slides[currentHeroSlideIndex].classList.remove('active');
        if (dots[currentHeroSlideIndex]) dots[currentHeroSlideIndex].classList.remove('active');

        currentHeroSlideIndex = (newIndex + slides.length) % slides.length;

        slides[currentHeroSlideIndex].classList.add('active');
        if (dots[currentHeroSlideIndex]) dots[currentHeroSlideIndex].classList.add('active');

        if (counter) {{
          counter.textContent = `${{String(currentHeroSlideIndex + 1).padStart(2, '0')}} / ${{String(slides.length).padStart(2, '0')}}`;
        }}
      }}

      window.ambitnNextHeroSlide = function() {{
        updateHeroSlide(currentHeroSlideIndex + 1);
        resetHeroSliderTimer();
      }};

      window.ambitnPrevHeroSlide = function() {{
        updateHeroSlide(currentHeroSlideIndex - 1);
        resetHeroSliderTimer();
      }};

      window.ambitnGoToHeroSlide = function(idx) {{
        updateHeroSlide(idx);
        resetHeroSliderTimer();
      }};

      function startHeroSliderTimer() {{
        if (heroSlideTimer) clearInterval(heroSlideTimer);
        heroSlideTimer = setInterval(() => {{
          updateHeroSlide(currentHeroSlideIndex + 1);
        }}, heroSlideInterval);
      }}

      function resetHeroSliderTimer() {{
        startHeroSliderTimer();
      }}

      window.ambitnPauseHeroSlider = function() {{
        if (heroSlideTimer) clearInterval(heroSlideTimer);
      }};

      window.ambitnResumeHeroSlider = function() {{
        startHeroSliderTimer();
      }};

      // ---------------- ALBUMS FILTER & GRID ----------------
      function renderAlbums() {{
        const filtered = data.albums.filter(album => {{
          const matchCategory = (
            currentCategory === 'ALL' || 
            album.category.toLowerCase() === currentCategory.toLowerCase() ||
            (currentCategory.toLowerCase() === 'academic events' && (album.category.toLowerCase() === 'conferences' || album.category.toLowerCase() === 'workshops'))
          );
          const matchYear = (currentYear === 'ALL' || String(album.year) === String(currentYear));
          const matchSearch = (!currentSearch || 
            album.title.toLowerCase().includes(currentSearch.toLowerCase()) || 
            album.description.toLowerCase().includes(currentSearch.toLowerCase()) ||
            album.category.toLowerCase().includes(currentSearch.toLowerCase()) ||
            (album.location && album.location.toLowerCase().includes(currentSearch.toLowerCase())) ||
            (album.organizer && album.organizer.toLowerCase().includes(currentSearch.toLowerCase())) ||
            (album.topics && album.topics.some(t => t.toLowerCase().includes(currentSearch.toLowerCase())))
          );
          return matchCategory && matchYear && matchSearch;
        }});

        // Update count text
        const totalPhotos = filtered.reduce((acc, a) => acc + a.photos.length, 0);
        resultsCount.textContent = `Showing ${{filtered.length}} Album${{filtered.length === 1 ? '' : 's'}} (${{totalPhotos}} Photographs)`;

        if (filtered.length === 0) {{
          albumsGrid.innerHTML = `
            <div class="gallery-empty-state">
              <svg class="empty-icon" viewBox="0 0 24 24"><path d="M19 5v14H5V5h14m0-2H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-4.86 8.86l-3 3.87L9 13.14 6 17h12l-3.86-5.14z"/></svg>
              <h3 class="empty-title">No matching albums found</h3>
              <p class="empty-desc">Try clearing your search query or selecting a different category filter above.</p>
            </div>
          `;
          return;
        }}

        albumsGrid.innerHTML = filtered.map(album => `
          <article class="album-card" onclick="ambitnOpenAlbum('${{album.id}}')">
            <div class="album-card-cover">
              <img class="album-card-img" src="${{album.coverImage}}" alt="${{album.title}}" loading="lazy">
              <div class="album-card-overlay"></div>
              <div class="album-badge-top-left">
                <span class="badge-pill gold">${{album.year}}</span>
              </div>
              <div class="album-badge-top-right">
                <span class="badge-pill glass">&#128247; ${{album.photos.length}} Photos</span>
              </div>
            </div>

            <div class="album-card-body">
              <div class="album-category-row">
                <span class="album-category-tag">${{album.categoryLabel || album.category}}</span>
                <span style="color:var(--text-muted);font-size:0.75rem;">&bull;</span>
                <span style="color:var(--text-muted);font-size:0.8rem;">${{album.date}}</span>
              </div>

              <h3 class="album-card-title">${{album.title}}</h3>
              <p class="album-card-desc">${{album.description}}</p>

              <div class="album-card-footer" onclick="event.stopPropagation()">
                <button class="album-btn-view" onclick="ambitnOpenAlbum('${{album.id}}')">
                  <span>View Album</span>
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M8.59 16.59L13.17 12 8.59 7.41 10 6l6 6-6 6-1.41-1.41z"/></svg>
                </button>
                <a class="album-btn-drive" href="${{album.driveUrl}}" target="_blank" rel="noopener noreferrer" title="Direct Google Drive Folder">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z"/></svg>
                  <span>Drive</span>
                </a>
              </div>
            </div>
          </article>
        `).join('');
      }}

      // Filter Handlers
      window.ambitnFilterCategory = function(cat, btn) {{
        currentCategory = cat;
        document.querySelectorAll('#filter-tabs .filter-tab-btn').forEach(b => b.classList.remove('active'));
        if (btn) btn.classList.add('active');
        renderAlbums();
      }};

      window.ambitnFilterYear = function(yr) {{
        currentYear = yr;
        renderAlbums();
      }};

      window.ambitnHandleSearch = function(val) {{
        currentSearch = val.trim();
        renderAlbums();
      }};

      // ---------------- INTERACTIVE ALBUM VIEWER MODAL ----------------
      window.ambitnOpenAlbum = function(albumId) {{
        const album = data.albums.find(a => a.id === albumId);
        if (!album) return;
        activeAlbum = album;

        // Populate modal headers
        document.getElementById('modal-album-title').textContent = album.title;
        document.getElementById('modal-album-meta').textContent = `${{album.category}} • ${{album.year}} • ${{album.photos.length}} High-Res Photographs`;
        document.getElementById('modal-banner-heading').textContent = `${{album.shortTitle || album.title}} — Photographic Highlights`;
        document.getElementById('modal-banner-desc').textContent = album.description;
        const mDriveBtn = document.getElementById('modal-drive-btn');
        const isDriveModal = (album.driveUrl && album.driveUrl.indexOf('drive.google.com') !== -1);
        mDriveBtn.href = album.driveUrl;
        mDriveBtn.title = isDriveModal ? 'Open Google Drive Folder' : 'Open Details & Registration';
        mDriveBtn.innerHTML = `
          <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
            <path d="${isDriveModal ? 'M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z' : 'M19 19H5V5h7V3H5c-1.11 0-2-.9-2-2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z'}"/>
          </svg>
          <span>${isDriveModal ? 'Google Drive Folder' : 'Details & Registration'}</span>
        `;

        // Render Masonry Grid
        masonryGrid.innerHTML = album.photos.map((p, idx) => `
          <div class="masonry-item" onclick="ambitnOpenLightbox(${{idx}})">
            <img src="${{p.thumb}}" alt="${{p.caption || album.title}}" loading="lazy">
            <div class="masonry-overlay">
              <span class="masonry-caption">${{p.caption || `${{album.title}} #${{idx + 1}}`}}</span>
            </div>
            <div class="masonry-zoom-indicator">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z"/></svg>
            </div>
          </div>
        `).join('');

        albumModal.classList.add('active');
        document.body.style.overflow = 'hidden';
      }};

      window.ambitnCloseAlbumModal = function() {{
        albumModal.classList.remove('active');
        document.body.style.overflow = '';
      }};

      // ---------------- FULLSCREEN LIGHTBOX ----------------
      window.ambitnOpenLightbox = function(photoIndex) {{
        if (!activeAlbum || !activeAlbum.photos[photoIndex]) return;
        currentPhotoIndex = photoIndex;
        updateLightboxContent();

        // Build filmstrip
        lightboxFilmstrip.innerHTML = activeAlbum.photos.map((p, idx) => `
          <div class="filmstrip-thumb ${{idx === photoIndex ? 'active' : ''}}" onclick="ambitnJumpToPhoto(${{idx}})">
            <img src="${{p.thumb}}" alt="thumb ${{idx + 1}}">
          </div>
        `).join('');

        lightbox.classList.add('active');
      }};

      function updateLightboxContent() {{
        const photo = activeAlbum.photos[currentPhotoIndex];
        lightboxImg.style.opacity = '0.4';
        lightboxImg.src = photo.url;
        lightboxImg.onload = function() {{
          lightboxImg.style.opacity = '1';
        }};

        lightboxCaption.textContent = photo.caption || `${{activeAlbum.title}} — Photograph #${{currentPhotoIndex + 1}}`;
        lightboxCounter.textContent = `${{currentPhotoIndex + 1}} / ${{activeAlbum.photos.length}}`;
        lightboxDownload.href = photo.url;

        // Update active thumb
        const thumbs = lightboxFilmstrip.querySelectorAll('.filmstrip-thumb');
        thumbs.forEach((t, i) => {{
          if (i === currentPhotoIndex) {{
            t.classList.add('active');
            t.scrollIntoView({{ behavior: 'smooth', block: 'nearest', inline: 'center' }});
          }} else {{
            t.classList.remove('active');
          }}
        }});
      }}

      window.ambitnNextPhoto = function() {{
        if (!activeAlbum) return;
        currentPhotoIndex = (currentPhotoIndex + 1) % activeAlbum.photos.length;
        updateLightboxContent();
      }};

      window.ambitnPrevPhoto = function() {{
        if (!activeAlbum) return;
        currentPhotoIndex = (currentPhotoIndex - 1 + activeAlbum.photos.length) % activeAlbum.photos.length;
        updateLightboxContent();
      }};

      window.ambitnJumpToPhoto = function(idx) {{
        currentPhotoIndex = idx;
        updateLightboxContent();
      }};

      window.ambitnCloseLightbox = function() {{
        lightbox.classList.remove('active');
      }};

      // Keyboard & Gesture Navigation
      function setupKeyboardNavigation() {{
        window.addEventListener('keydown', function(e) {{
          if (lightbox.classList.contains('active')) {{
            if (e.key === 'ArrowRight') {{
              ambitnNextPhoto();
            }} else if (e.key === 'ArrowLeft') {{
              ambitnPrevPhoto();
            }} else if (e.key === 'Escape') {{
              ambitnCloseLightbox();
            }}
          }} else if (albumModal.classList.contains('active')) {{
            if (e.key === 'Escape') {{
              ambitnCloseAlbumModal();
            }}
          }}
        }});

        // Touch swipe support for lightbox on mobile
        let touchStartX = 0;
        let touchEndX = 0;
        lightbox.addEventListener('touchstart', function(e) {{
          touchStartX = e.changedTouches[0].screenX;
        }}, {{ passive: true }});

        lightbox.addEventListener('touchend', function(e) {{
          touchEndX = e.changedTouches[0].screenX;
          if (touchEndX < touchStartX - 40) {{
            ambitnNextPhoto();
          }} else if (touchEndX > touchStartX + 40) {{
            ambitnPrevPhoto();
          }}
        }}, {{ passive: true }});
      }}

      // Start on DOM ready
      if (document.readyState === 'loading') {{
        document.addEventListener('DOMContentLoaded', init);
      }} else {{
        init();
      }}
    }})();
  </script>
</body>
</html>"""

def build_wix_embed_html():
    return f"""<!-- =======================================================================
     AMBI TN - PREMIER CINEMATIC EVENT GALLERY EMBED
     Scope-Isolated for Wix Studio & Wix Editor Embed HTML / iframe Component
     Theme: Dark Navy (#080F1E) | Deep Blue (#111D35) | Cyan (#00C8FF) | Gold (#F2B544)
     ======================================================================= -->
<div id="ambitn-gallery-root">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;0,700;1,600&display=swap" rel="stylesheet">

  <style>
    /* CSS Variables & Reset */
    #ambitn-gallery-root {{
      --bg-navy: #080F1E;
      --surface-blue: #111D35;
      --surface-blue-elevated: #162544;
      --surface-glass: rgba(17, 29, 53, 0.72);
      --surface-glass-border: rgba(0, 200, 255, 0.16);
      --surface-glass-hover: rgba(22, 37, 68, 0.88);
      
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
        radial-gradient(circle at 15% 10%, rgba(0, 200, 255, 0.10) 0%, transparent 45%),
        radial-gradient(circle at 85% 25%, rgba(242, 181, 68, 0.08) 0%, transparent 40%),
        radial-gradient(circle at 50% 70%, rgba(30, 58, 138, 0.18) 0%, transparent 60%),
        var(--bg-navy);
      color: var(--text-primary);
      margin: 0;
      padding: 0;
      box-sizing: border-box;
      line-height: 1.6;
      position: relative;
      overflow-x: hidden;
      width: 100%;
      min-height: 100vh;
      -webkit-font-smoothing: antialiased;
    }}

    #ambitn-gallery-root *,
    #ambitn-gallery-root *::before,
    #ambitn-gallery-root *::after {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    /* Container wrapper */
    #ambitn-gallery-root .gallery-shell {{
      max-width: 1400px;
      margin: 0 auto;
      padding: 32px 24px 80px 24px;
    }}

    /* ---------------- SECTION 1: CINEMATIC HERO ---------------- */
    #ambitn-gallery-root .hero-section {{
      position: relative;
      margin-bottom: 50px;
    }}

    #ambitn-gallery-root .hero-badge-strip {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      padding: 6px 16px;
      background: rgba(0, 200, 255, 0.08);
      border: 1px solid rgba(0, 200, 255, 0.25);
      border-radius: 999px;
      margin-bottom: 20px;
      backdrop-filter: blur(8px);
    }}

    #ambitn-gallery-root .hero-pulse-dot {{
      width: 8px;
      height: 8px;
      background: var(--accent-cyan);
      border-radius: 50%;
      box-shadow: 0 0 10px var(--accent-cyan);
      animation: ambitnPulse 2s infinite;
    }}

    @keyframes ambitnPulse {{
      0%, 100% {{ transform: scale(1); opacity: 1; box-shadow: 0 0 8px var(--accent-cyan); }}
      50% {{ transform: scale(1.3); opacity: 0.7; box-shadow: 0 0 16px var(--accent-cyan); }}
    }}

    #ambitn-gallery-root .hero-badge-text {{
      font-size: 0.8rem;
      font-weight: 600;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: var(--accent-cyan);
    }}

    #ambitn-gallery-root .hero-title-group {{
      margin-bottom: 32px;
    }}

    #ambitn-gallery-root .hero-main-title {{
      font-size: clamp(2.4rem, 5vw, 4.2rem);
      font-weight: 800;
      letter-spacing: -0.02em;
      line-height: 1.1;
      text-transform: uppercase;
      background: linear-gradient(135deg, #FFFFFF 30%, #E2E8F0 60%, var(--accent-cyan) 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 12px;
      display: block;
    }}

    #ambitn-gallery-root .hero-subtitle {{
      font-family: var(--font-serif);
      font-size: clamp(1.35rem, 2.5vw, 2.1rem);
      font-weight: 600;
      font-style: italic;
      color: var(--accent-gold);
      margin-bottom: 14px;
      letter-spacing: 0.01em;
    }}

    #ambitn-gallery-root .hero-description {{
      font-size: 1.1rem;
      color: var(--text-secondary);
      max-width: 680px;
      line-height: 1.65;
    }}

    /* ---------------- SECTION 1: HERO SLIDER CAROUSEL (BIGGEST WINDOW) ---------------- */
    #ambitn-gallery-root .featured-hero-carousel {{
      position: relative;
      border-radius: 24px;
      overflow: hidden;
      background: var(--surface-blue);
      border: 1px solid var(--surface-glass-border);
      box-shadow: 0 25px 60px rgba(0, 0, 0, 0.6), 0 0 40px rgba(0, 200, 255, 0.08);
      min-height: 480px;
      display: flex;
      align-items: stretch;
      transition: var(--transition-smooth);
    }}

    #ambitn-gallery-root .featured-hero-carousel:hover {{
      border-color: rgba(0, 200, 255, 0.35);
      box-shadow: 0 30px 70px rgba(0, 0, 0, 0.75), 0 0 50px rgba(0, 200, 255, 0.16);
    }}

    #ambitn-gallery-root .hero-slides-wrapper {{
      position: relative;
      width: 100%;
      min-height: 480px;
      display: flex;
    }}

    #ambitn-gallery-root .hero-slide-item {{
      position: absolute;
      inset: 0;
      opacity: 0;
      visibility: hidden;
      transition: opacity 0.8s cubic-bezier(0.16, 1, 0.3, 1), transform 0.8s cubic-bezier(0.16, 1, 0.3, 1);
      transform: scale(1.02);
      display: flex;
      align-items: flex-end;
      z-index: 1;
    }}

    #ambitn-gallery-root .hero-slide-item.active {{
      opacity: 1;
      visibility: visible;
      transform: scale(1);
      z-index: 2;
    }}

    #ambitn-gallery-root .hero-slide-bg-wrapper {{
      position: absolute;
      inset: 0;
      z-index: 1;
    }}

    #ambitn-gallery-root .hero-slide-bg-img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center 35%;
      transition: transform 6s cubic-bezier(0.25, 1, 0.5, 1);
    }}

    #ambitn-gallery-root .hero-slide-item.active .hero-slide-bg-img {{
      transform: scale(1.04);
    }}

    #ambitn-gallery-root .hero-slide-scrim {{
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, 
        rgba(8, 15, 30, 0.25) 0%, 
        rgba(8, 15, 30, 0.65) 50%, 
        rgba(8, 15, 30, 0.96) 100%);
      z-index: 2;
    }}

    #ambitn-gallery-root .hero-slide-content {{
      position: relative;
      z-index: 3;
      padding: clamp(24px, 4vw, 44px);
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}

    #ambitn-gallery-root .hero-meta-badges {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 12px;
    }}

    #ambitn-gallery-root .badge-pill {{
      font-size: 0.8rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      padding: 5px 14px;
      border-radius: 999px;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }}

    #ambitn-gallery-root .badge-pill.gold {{
      background: rgba(242, 181, 68, 0.15);
      color: var(--accent-gold);
      border: 1px solid rgba(242, 181, 68, 0.4);
    }}

    #ambitn-gallery-root .badge-pill.cyan {{
      background: rgba(0, 200, 255, 0.15);
      color: var(--accent-cyan);
      border: 1px solid rgba(0, 200, 255, 0.4);
    }}

    #ambitn-gallery-root .badge-pill.glass {{
      background: rgba(255, 255, 255, 0.1);
      color: #FFFFFF;
      border: 1px solid rgba(255, 255, 255, 0.15);
      backdrop-filter: blur(8px);
    }}

    #ambitn-gallery-root .hero-slide-title {{
      font-size: clamp(1.8rem, 3.5vw, 2.7rem);
      font-weight: 800;
      color: #FFFFFF;
      letter-spacing: -0.01em;
      line-height: 1.2;
    }}

    #ambitn-gallery-root .hero-slide-desc {{
      font-size: 1.05rem;
      color: #CBD5E1;
      max-width: 740px;
      line-height: 1.6;
    }}

    #ambitn-gallery-root .hero-slide-actions {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 14px;
      margin-top: 8px;
    }}

    /* Buttons */
    #ambitn-gallery-root .btn-primary {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      background: linear-gradient(135deg, #00C8FF 0%, #0088FE 100%);
      color: #080F1E;
      font-weight: 700;
      font-size: 0.95rem;
      letter-spacing: 0.03em;
      padding: 13px 26px;
      border-radius: 12px;
      border: none;
      cursor: pointer;
      box-shadow: 0 8px 24px var(--accent-cyan-glow);
      transition: var(--transition-smooth);
      text-decoration: none;
    }}

    #ambitn-gallery-root .btn-primary:hover {{
      transform: translateY(-2px);
      box-shadow: 0 12px 32px rgba(0, 200, 255, 0.55);
      filter: brightness(1.08);
    }}

    #ambitn-gallery-root .btn-secondary {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      background: rgba(17, 29, 53, 0.85);
      color: #FFFFFF;
      font-weight: 600;
      font-size: 0.95rem;
      padding: 12px 22px;
      border-radius: 12px;
      border: 1px solid rgba(255, 255, 255, 0.16);
      cursor: pointer;
      backdrop-filter: blur(10px);
      transition: var(--transition-smooth);
      text-decoration: none;
    }}

    #ambitn-gallery-root .btn-secondary:hover {{
      background: rgba(22, 37, 68, 0.95);
      border-color: var(--accent-cyan);
      color: var(--accent-cyan);
      transform: translateY(-2px);
    }}

    #ambitn-gallery-root .btn-icon {{
      width: 18px;
      height: 18px;
      fill: currentColor;
    }}

    /* Cool Manual Carousel Nav Buttons */
    #ambitn-gallery-root .hero-nav-arrow {{
      position: absolute;
      top: 50%;
      transform: translateY(-50%);
      width: 52px;
      height: 52px;
      border-radius: 50%;
      background: rgba(14, 24, 44, 0.8);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border: 1px solid rgba(0, 200, 255, 0.35);
      color: var(--accent-cyan);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      z-index: 15;
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      box-shadow: 0 10px 25px rgba(0, 0, 0, 0.5);
    }}

    #ambitn-gallery-root .hero-nav-arrow:hover {{
      background: var(--accent-cyan);
      color: #080F1E;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 30px var(--accent-cyan-glow);
      transform: translateY(-50%) scale(1.12);
    }}

    #ambitn-gallery-root .hero-nav-arrow.prev {{ left: 20px; }}
    #ambitn-gallery-root .hero-nav-arrow.next {{ right: 20px; }}

    /* Slide Indicators & Pagination */
    #ambitn-gallery-root .hero-carousel-pagination {{
      position: absolute;
      bottom: 24px;
      right: 32px;
      display: flex;
      align-items: center;
      gap: 10px;
      z-index: 15;
      background: rgba(8, 15, 30, 0.65);
      backdrop-filter: blur(10px);
      padding: 6px 14px;
      border-radius: 999px;
      border: 1px solid rgba(255, 255, 255, 0.1);
    }}

    #ambitn-gallery-root .hero-pagination-dot {{
      width: 24px;
      height: 6px;
      border-radius: 3px;
      background: rgba(255, 255, 255, 0.25);
      border: none;
      cursor: pointer;
      padding: 0;
      transition: all 0.4s ease;
    }}

    #ambitn-gallery-root .hero-pagination-dot:hover {{
      background: rgba(255, 255, 255, 0.6);
    }}

    #ambitn-gallery-root .hero-pagination-dot.active {{
      width: 48px;
      background: linear-gradient(90deg, var(--accent-cyan), var(--accent-gold));
      box-shadow: 0 0 12px var(--accent-cyan-glow);
    }}

    #ambitn-gallery-root .hero-slide-counter-badge {{
      font-size: 0.78rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      color: var(--text-secondary);
      margin-left: 6px;
    }}

    /* ---------------- SECTION 4: FILTER CONTROLS BAR ---------------- */
    #ambitn-gallery-root .filter-toolbar {{
      position: sticky;
      top: 16px;
      z-index: 40;
      background: rgba(17, 29, 53, 0.88);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid var(--surface-glass-border);
      border-radius: 18px;
      padding: 14px 20px;
      margin-bottom: 40px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      box-shadow: 0 16px 36px rgba(0, 0, 0, 0.4);
    }}

    #ambitn-gallery-root .filter-tabs-group {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 8px;
    }}

    #ambitn-gallery-root .filter-tab-btn {{
      background: transparent;
      border: 1px solid transparent;
      color: var(--text-secondary);
      font-family: var(--font-main);
      font-size: 0.88rem;
      font-weight: 600;
      padding: 8px 16px;
      border-radius: 999px;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    #ambitn-gallery-root .filter-tab-btn:hover {{
      color: #FFFFFF;
      background: rgba(255, 255, 255, 0.05);
    }}

    #ambitn-gallery-root .filter-tab-btn.active {{
      background: rgba(0, 200, 255, 0.15);
      color: var(--accent-cyan);
      border-color: rgba(0, 200, 255, 0.4);
      box-shadow: 0 0 16px rgba(0, 200, 255, 0.2);
    }}

    #ambitn-gallery-root .filter-inputs-group {{
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }}

    #ambitn-gallery-root .search-box-wrapper {{
      position: relative;
      min-width: 230px;
    }}

    #ambitn-gallery-root .search-icon {{
      position: absolute;
      left: 12px;
      top: 50%;
      transform: translateY(-50%);
      width: 16px;
      height: 16px;
      fill: var(--text-muted);
      pointer-events: none;
    }}

    #ambitn-gallery-root .search-input {{
      width: 100%;
      background: rgba(8, 15, 30, 0.7);
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      padding: 8px 14px 8px 36px;
      font-family: var(--font-main);
      font-size: 0.88rem;
      color: #FFFFFF;
      outline: none;
      transition: var(--transition-smooth);
    }}

    #ambitn-gallery-root .search-input:focus {{
      border-color: var(--accent-cyan);
      box-shadow: 0 0 12px rgba(0, 200, 255, 0.25);
    }}

    #ambitn-gallery-root .search-input::placeholder {{
      color: var(--text-muted);
    }}

    #ambitn-gallery-root .year-select {{
      background: rgba(8, 15, 30, 0.7);
      border: 1px solid var(--border-subtle);
      border-radius: 10px;
      padding: 8px 14px;
      font-family: var(--font-main);
      font-size: 0.88rem;
      font-weight: 600;
      color: #FFFFFF;
      outline: none;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    #ambitn-gallery-root .year-select:focus {{
      border-color: var(--accent-cyan);
    }}

    /* ---------------- SECTION 2: EVENT ALBUMS GRID ---------------- */
    #ambitn-gallery-root .albums-section-header {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      margin-bottom: 24px;
    }}

    #ambitn-gallery-root .section-heading {{
      font-size: 1.6rem;
      font-weight: 700;
      color: #FFFFFF;
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    #ambitn-gallery-root .section-heading::before {{
      content: '';
      display: inline-block;
      width: 4px;
      height: 24px;
      background: linear-gradient(180deg, var(--accent-cyan), var(--accent-gold));
      border-radius: 2px;
    }}

    #ambitn-gallery-root .albums-count-badge {{
      font-size: 0.88rem;
      color: var(--text-muted);
      font-weight: 500;
    }}

    #ambitn-gallery-root .albums-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(360px, 1fr));
      gap: 28px;
    }}

    /* Album Card */
    #ambitn-gallery-root .album-card {{
      background: var(--surface-blue);
      border: 1px solid var(--surface-glass-border);
      border-radius: 20px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      transition: var(--transition-smooth);
      position: relative;
      cursor: pointer;
    }}

    #ambitn-gallery-root .album-card:hover {{
      transform: translateY(-6px);
      border-color: rgba(0, 200, 255, 0.4);
      box-shadow: 0 20px 45px rgba(0, 0, 0, 0.55), 0 0 30px rgba(0, 200, 255, 0.12);
    }}

    #ambitn-gallery-root .album-card-cover {{
      position: relative;
      width: 100%;
      height: 240px;
      overflow: hidden;
      background: #0B1325;
    }}

    #ambitn-gallery-root .album-card-img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
    }}

    #ambitn-gallery-root .album-card:hover .album-card-img {{
      transform: scale(1.06);
    }}

    #ambitn-gallery-root .album-card-overlay {{
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, rgba(8, 15, 30, 0.1) 0%, rgba(8, 15, 30, 0.8) 100%);
    }}

    #ambitn-gallery-root .album-badge-top-left {{
      position: absolute;
      top: 14px;
      left: 14px;
      z-index: 2;
    }}

    #ambitn-gallery-root .album-badge-top-right {{
      position: absolute;
      top: 14px;
      right: 14px;
      z-index: 2;
    }}

    #ambitn-gallery-root .album-card-body {{
      padding: 24px;
      display: flex;
      flex-direction: column;
      flex-grow: 1;
      gap: 12px;
    }}

    #ambitn-gallery-root .album-category-row {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    #ambitn-gallery-root .album-category-tag {{
      font-size: 0.75rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--accent-cyan);
    }}

    #ambitn-gallery-root .album-card-title {{
      font-size: 1.35rem;
      font-weight: 700;
      color: #FFFFFF;
      line-height: 1.3;
    }}

    #ambitn-gallery-root .album-card-desc {{
      font-size: 0.92rem;
      color: var(--text-secondary);
      line-height: 1.55;
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
      flex-grow: 1;
    }}

    #ambitn-gallery-root .album-card-footer {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 16px;
      border-top: 1px solid var(--border-subtle);
      margin-top: auto;
    }}

    #ambitn-gallery-root .album-btn-view {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: rgba(0, 200, 255, 0.12);
      color: var(--accent-cyan);
      border: 1px solid rgba(0, 200, 255, 0.3);
      font-size: 0.88rem;
      font-weight: 600;
      padding: 8px 18px;
      border-radius: 10px;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    #ambitn-gallery-root .album-btn-view:hover {{
      background: var(--accent-cyan);
      color: #080F1E;
      box-shadow: 0 0 16px var(--accent-cyan-glow);
    }}

    #ambitn-gallery-root .album-btn-drive {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      color: var(--accent-gold);
      font-size: 0.85rem;
      font-weight: 600;
      text-decoration: none;
      padding: 8px 12px;
      border-radius: 8px;
      background: rgba(242, 181, 68, 0.08);
      border: 1px solid rgba(242, 181, 68, 0.2);
      transition: var(--transition-smooth);
    }}

    #ambitn-gallery-root .album-btn-drive:hover {{
      background: rgba(242, 181, 68, 0.2);
      color: #FFFFFF;
      border-color: var(--accent-gold);
    }}

    /* Empty state */
    #ambitn-gallery-root .gallery-empty-state {{
      text-align: center;
      padding: 60px 20px;
      grid-column: 1 / -1;
      background: var(--surface-blue);
      border: 1px dashed var(--surface-glass-border);
      border-radius: 20px;
    }}

    #ambitn-gallery-root .empty-icon {{
      width: 48px;
      height: 48px;
      fill: var(--text-muted);
      margin-bottom: 16px;
    }}

    #ambitn-gallery-root .empty-title {{
      font-size: 1.25rem;
      font-weight: 700;
      color: #FFFFFF;
      margin-bottom: 8px;
    }}

    #ambitn-gallery-root .empty-desc {{
      font-size: 0.95rem;
      color: var(--text-secondary);
      max-width: 420px;
      margin: 0 auto;
    }}

    /* ---------------- SECTION 3: INTERACTIVE ALBUM VIEWER MODAL ---------------- */
    #ambitn-gallery-root .album-modal-overlay {{
      position: fixed;
      inset: 0;
      z-index: 99999;
      background: rgba(5, 10, 20, 0.92);
      backdrop-filter: blur(20px);
      -webkit-backdrop-filter: blur(20px);
      display: flex;
      flex-direction: column;
      opacity: 0;
      visibility: hidden;
      transition: opacity 0.3s ease, visibility 0.3s ease;
      overflow-y: auto;
    }}

    #ambitn-gallery-root .album-modal-overlay.active {{
      opacity: 1;
      visibility: visible;
    }}

    #ambitn-gallery-root .modal-sticky-header {{
      position: sticky;
      top: 0;
      z-index: 100;
      background: rgba(14, 24, 44, 0.95);
      border-bottom: 1px solid var(--surface-glass-border);
      backdrop-filter: blur(16px);
      padding: 16px 28px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }}

    #ambitn-gallery-root .modal-header-left {{
      display: flex;
      align-items: center;
      gap: 16px;
    }}

    #ambitn-gallery-root .modal-btn-back {{
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.15);
      color: #FFFFFF;
      width: 40px;
      height: 40px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    #ambitn-gallery-root .modal-btn-back:hover {{
      background: var(--accent-cyan);
      color: #080F1E;
      border-color: var(--accent-cyan);
    }}

    #ambitn-gallery-root .modal-title-stack {{
      display: flex;
      flex-direction: column;
    }}

    #ambitn-gallery-root .modal-album-title {{
      font-size: 1.25rem;
      font-weight: 700;
      color: #FFFFFF;
    }}

    #ambitn-gallery-root .modal-album-meta {{
      font-size: 0.82rem;
      color: var(--accent-cyan);
      font-weight: 500;
    }}

    #ambitn-gallery-root .modal-header-actions {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    #ambitn-gallery-root .modal-body-container {{
      max-width: 1400px;
      width: 100%;
      margin: 0 auto;
      padding: 32px 24px 60px 24px;
    }}

    #ambitn-gallery-root .modal-banner-info {{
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
    }}

    #ambitn-gallery-root .banner-info-text {{
      max-width: 800px;
    }}

    #ambitn-gallery-root .banner-info-title {{
      font-size: 1.15rem;
      font-weight: 700;
      color: var(--accent-gold);
      margin-bottom: 6px;
    }}

    #ambitn-gallery-root .banner-info-desc {{
      font-size: 0.95rem;
      color: var(--text-secondary);
      line-height: 1.6;
    }}

    /* Masonry Grid */
    #ambitn-gallery-root .masonry-gallery-grid {{
      column-count: 3;
      column-gap: 20px;
    }}

    @media (max-width: 1024px) {{
      #ambitn-gallery-root .masonry-gallery-grid {{ column-count: 2; }}
    }}

    @media (max-width: 640px) {{
      #ambitn-gallery-root .masonry-gallery-grid {{ column-count: 1; }}
    }}

    #ambitn-gallery-root .masonry-item {{
      break-inside: avoid;
      margin-bottom: 20px;
      position: relative;
      border-radius: 14px;
      overflow: hidden;
      background: var(--surface-blue);
      border: 1px solid var(--border-subtle);
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    #ambitn-gallery-root .masonry-item:hover {{
      border-color: var(--accent-cyan);
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.6), 0 0 20px rgba(0, 200, 255, 0.2);
      transform: translateY(-4px);
    }}

    #ambitn-gallery-root .masonry-item img {{
      width: 100%;
      height: auto;
      display: block;
      transition: transform 0.5s ease;
    }}

    #ambitn-gallery-root .masonry-item:hover img {{
      transform: scale(1.04);
    }}

    #ambitn-gallery-root .masonry-overlay {{
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, transparent 40%, rgba(8, 15, 30, 0.88) 100%);
      opacity: 0;
      transition: opacity 0.3s ease;
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
      padding: 16px;
      z-index: 2;
    }}

    #ambitn-gallery-root .masonry-item:hover .masonry-overlay {{
      opacity: 1;
    }}

    #ambitn-gallery-root .masonry-caption {{
      font-size: 0.85rem;
      font-weight: 500;
      color: #FFFFFF;
      line-height: 1.4;
    }}

    #ambitn-gallery-root .masonry-zoom-indicator {{
      position: absolute;
      top: 12px;
      right: 12px;
      width: 32px;
      height: 32px;
      background: rgba(8, 15, 30, 0.8);
      border: 1px solid rgba(0, 200, 255, 0.4);
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--accent-cyan);
      opacity: 0;
      transform: scale(0.8);
      transition: all 0.3s ease;
    }}

    #ambitn-gallery-root .masonry-item:hover .masonry-zoom-indicator {{
      opacity: 1;
      transform: scale(1);
    }}

    /* ---------------- SECTION 3: FULLSCREEN LIGHTBOX ---------------- */
    #ambitn-gallery-root .lightbox-modal {{
      position: fixed;
      inset: 0;
      z-index: 100000;
      background: rgba(3, 7, 14, 0.98);
      backdrop-filter: blur(25px);
      -webkit-backdrop-filter: blur(25px);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      opacity: 0;
      visibility: hidden;
      transition: opacity 0.3s ease, visibility 0.3s ease;
    }}

    #ambitn-gallery-root .lightbox-modal.active {{
      opacity: 1;
      visibility: visible;
    }}

    #ambitn-gallery-root .lightbox-top-bar {{
      padding: 18px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      background: linear-gradient(180deg, rgba(8, 15, 30, 0.9) 0%, transparent 100%);
      z-index: 10;
    }}

    #ambitn-gallery-root .lightbox-counter {{
      font-size: 0.9rem;
      font-weight: 600;
      letter-spacing: 0.05em;
      color: var(--accent-cyan);
      background: rgba(0, 200, 255, 0.1);
      padding: 6px 14px;
      border-radius: 999px;
      border: 1px solid rgba(0, 200, 255, 0.25);
    }}

    #ambitn-gallery-root .lightbox-actions {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    #ambitn-gallery-root .lightbox-control-btn {{
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.15);
      color: #FFFFFF;
      width: 42px;
      height: 42px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    #ambitn-gallery-root .lightbox-control-btn:hover {{
      background: var(--accent-cyan);
      color: #080F1E;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 16px var(--accent-cyan-glow);
    }}

    #ambitn-gallery-root .lightbox-main-stage {{
      flex-grow: 1;
      position: relative;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px 80px;
      overflow: hidden;
    }}

    #ambitn-gallery-root .lightbox-main-img {{
      max-width: 100%;
      max-height: 75vh;
      object-fit: contain;
      border-radius: 8px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.8), 0 0 40px rgba(0, 200, 255, 0.1);
      transition: transform 0.3s ease, opacity 0.25s ease;
    }}

    #ambitn-gallery-root .lightbox-nav-arrow {{
      position: absolute;
      top: 50%;
      transform: translateY(-50%);
      width: 54px;
      height: 54px;
      background: rgba(17, 29, 53, 0.8);
      border: 1px solid rgba(0, 200, 255, 0.3);
      color: #FFFFFF;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: var(--transition-smooth);
      z-index: 15;
    }}

    #ambitn-gallery-root .lightbox-nav-arrow:hover {{
      background: var(--accent-cyan);
      color: #080F1E;
      box-shadow: 0 0 24px var(--accent-cyan-glow);
      transform: translateY(-50%) scale(1.08);
    }}

    #ambitn-gallery-root .lightbox-nav-arrow.prev {{ left: 24px; }}
    #ambitn-gallery-root .lightbox-nav-arrow.next {{ right: 24px; }}

    #ambitn-gallery-root .lightbox-bottom-bar {{
      padding: 16px 24px;
      background: linear-gradient(0deg, rgba(8, 15, 30, 0.95) 0%, transparent 100%);
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 12px;
      z-index: 10;
    }}

    #ambitn-gallery-root .lightbox-caption {{
      font-size: 0.95rem;
      color: #E2E8F0;
      text-align: center;
      max-width: 700px;
    }}

    #ambitn-gallery-root .lightbox-filmstrip {{
      display: flex;
      gap: 8px;
      overflow-x: auto;
      max-width: 100%;
      padding: 6px 12px;
    }}

    #ambitn-gallery-root .filmstrip-thumb {{
      width: 52px;
      height: 38px;
      border-radius: 6px;
      overflow: hidden;
      opacity: 0.45;
      cursor: pointer;
      border: 2px solid transparent;
      transition: all 0.2s ease;
      flex-shrink: 0;
    }}

    #ambitn-gallery-root .filmstrip-thumb:hover {{
      opacity: 0.85;
    }}

    #ambitn-gallery-root .filmstrip-thumb.active {{
      opacity: 1;
      border-color: var(--accent-cyan);
      box-shadow: 0 0 10px var(--accent-cyan-glow);
    }}

    #ambitn-gallery-root .filmstrip-thumb img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
    }}

    @media (max-width: 768px) {{
      #ambitn-gallery-root .gallery-shell {{ padding: 24px 16px 60px 16px; }}
      #ambitn-gallery-root .filter-toolbar {{ top: 12px; flex-direction: column; align-items: stretch; }}
      #ambitn-gallery-root .filter-inputs-group {{ justify-content: space-between; }}
      #ambitn-gallery-root .search-box-wrapper {{ flex-grow: 1; }}
      #ambitn-gallery-root .featured-hero-carousel {{ min-height: 520px; }}
      #ambitn-gallery-root .hero-nav-arrow {{ width: 44px; height: 44px; }}
      #ambitn-gallery-root .hero-nav-arrow.prev {{ left: 10px; }}
      #ambitn-gallery-root .hero-nav-arrow.next {{ right: 10px; }}
      #ambitn-gallery-root .hero-carousel-pagination {{ bottom: 16px; right: 16px; }}
      #ambitn-gallery-root .lightbox-main-stage {{ padding: 12px 20px; }}
      #ambitn-gallery-root .lightbox-nav-arrow {{ width: 44px; height: 44px; }}
      #ambitn-gallery-root .lightbox-nav-arrow.prev {{ left: 10px; }}
      #ambitn-gallery-root .lightbox-nav-arrow.next {{ right: 10px; }}
      #ambitn-gallery-root .lightbox-filmstrip {{ display: none; }}
    }}
  </style>

  <!-- MAIN GALLERY WRAPPER -->
  <div class="gallery-shell">
    
    <!-- SECTION 1: CINEMATIC HERO -->
    <header class="hero-section">
      <div class="hero-badge-strip">
        <span class="hero-pulse-dot"></span>
        <span class="hero-badge-text">Association of Medical Biochemists of India &bull; Tamil Nadu Chapter</span>
      </div>

      <div class="hero-title-group">
        <h1 class="hero-main-title">EVENT GALLERY</h1>
        <div class="hero-subtitle">Moments. Memories. Milestones.</div>
        <p class="hero-description">
          Celebrating the academic journey, achievements and unforgettable moments of AMBI Tamil Nadu.
        </p>
      </div>

      <!-- AUTOMATIC SLIDING HERO CAROUSEL (BIGGEST WINDOW) -->
      <div class="featured-hero-carousel" id="featured-hero-carousel" 
           onmouseenter="ambitnPauseHeroSlider()" 
           onmouseleave="ambitnResumeHeroSlider()" 
           aria-label="Featured Events Carousel" 
           role="region">
        
        <!-- Slides Track (Generated Dynamically) -->
        <div class="hero-slides-wrapper" id="hero-slides-container">
          <!-- Slide items injected by JS -->
        </div>

        <!-- Cool Manual Navigation Controls -->
        <button class="hero-nav-arrow prev" onclick="ambitnPrevHeroSlide()" aria-label="Previous Featured Event" title="Previous Event">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"/></svg>
        </button>

        <button class="hero-nav-arrow next" onclick="ambitnNextHeroSlide()" aria-label="Next Featured Event" title="Next Event">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M10 6L8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z"/></svg>
        </button>

        <!-- Slide Indicators & Pagination -->
        <div class="hero-carousel-pagination" id="hero-carousel-pagination">
          <!-- Dots injected by JS -->
        </div>
      </div>
    </header>

    <!-- SECTION 4: FILTER CONTROLS BAR -->
    <nav class="filter-toolbar" aria-label="Gallery Filters">
      <div class="filter-tabs-group" id="filter-tabs">
        <button class="filter-tab-btn active" data-category="ALL" onclick="ambitnFilterCategory('ALL', this)">All Albums</button>
        <button class="filter-tab-btn" data-category="Conferences" onclick="ambitnFilterCategory('Conferences', this)">Conferences</button>
        <button class="filter-tab-btn" data-category="Workshops" onclick="ambitnFilterCategory('Workshops', this)">Workshops</button>
        <button class="filter-tab-btn" data-category="Academic Events" onclick="ambitnFilterCategory('Academic Events', this)">Academic Events</button>
        <button class="filter-tab-btn" data-category="Other Activities" onclick="ambitnFilterCategory('Other Activities', this)">Other Activities</button>
      </div>

      <div class="filter-inputs-group">
        <div class="search-box-wrapper">
          <svg class="search-icon" viewBox="0 0 24 24"><path d="M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z"/></svg>
          <input type="text" 
                 id="gallery-search-input" 
                 class="search-input" 
                 placeholder="Search albums..." 
                 oninput="ambitnHandleSearch(this.value)">
        </div>

        <select id="gallery-year-select" class="year-select" onchange="ambitnFilterYear(this.value)" aria-label="Filter by Year">
          <option value="ALL" selected>All Years</option>
          <option value="2026">2026</option>
          <option value="2025">2025</option>
        </select>
      </div>
    </nav>

    <!-- SECTION 2: EVENT ALBUMS GRID -->
    <main class="albums-section">
      <div class="albums-section-header">
        <h2 class="section-heading">Event Archives</h2>
        <div class="albums-count-badge" id="albums-results-count">Showing 2 Albums (46 Photographs)</div>
      </div>

      <div class="albums-grid" id="albums-grid-container">
        <!-- Rendered dynamically by JavaScript -->
      </div>
    </main>
  </div>

  <!-- SECTION 3: INTERACTIVE ALBUM VIEWER (OVERLAY MODAL) -->
  <div class="album-modal-overlay" id="album-viewer-modal" role="dialog" aria-modal="true" aria-labelledby="modal-album-title">
    <div class="modal-sticky-header">
      <div class="modal-header-left">
        <button class="modal-btn-back" onclick="ambitnCloseAlbumModal()" aria-label="Close album viewer">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/></svg>
        </button>
        <div class="modal-title-stack">
          <span class="modal-album-title" id="modal-album-title">Pedigree 2025</span>
          <span class="modal-album-meta" id="modal-album-meta">Conferences &bull; 2025 &bull; 14 Photographs</span>
        </div>
      </div>

      <div class="modal-header-actions">
        <a id="modal-drive-btn" class="album-btn-drive" href="#" target="_blank" rel="noopener noreferrer">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z"/></svg>
          <span>Open Full Drive Album</span>
        </a>
      </div>
    </div>

    <div class="modal-body-container">
      <div class="modal-banner-info">
        <div class="banner-info-text">
          <h3 class="banner-info-title" id="modal-banner-heading">Album Highlights</h3>
          <p class="banner-info-desc" id="modal-banner-desc">
            Browse through curated conference moments. Click any photograph to view in high definition or navigate through the complete reel.
          </p>
        </div>
        <div>
          <span class="badge-pill gold">&#9881; High Definition Collection</span>
        </div>
      </div>

      <!-- Responsive Masonry Grid -->
      <div class="masonry-gallery-grid" id="modal-masonry-grid">
        <!-- Rendered dynamically -->
      </div>
    </div>
  </div>

  <!-- SECTION 3: FULLSCREEN CINEMATIC LIGHTBOX -->
  <div class="lightbox-modal" id="cinematic-lightbox" role="dialog" aria-modal="true" aria-label="Photo Lightbox">
    <div class="lightbox-top-bar">
      <div class="lightbox-counter" id="lightbox-counter">1 / 14</div>
      <div class="lightbox-actions">
        <a id="lightbox-download-link" class="lightbox-control-btn" href="#" target="_blank" download title="Open Original High-Res">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M19 9h-4V3H9v6H5l7 7 7-7zM5 18v2h14v-2H5z"/></svg>
        </a>
        <button class="lightbox-control-btn" onclick="ambitnCloseLightbox()" title="Close (Esc)">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/></svg>
        </button>
      </div>
    </div>

    <div class="lightbox-main-stage">
      <button class="lightbox-nav-arrow prev" onclick="ambitnPrevPhoto()" aria-label="Previous photograph">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"/></svg>
      </button>

      <img id="lightbox-img" class="lightbox-main-img" src="" alt="Full view" loading="eager">

      <button class="lightbox-nav-arrow next" onclick="ambitnNextPhoto()" aria-label="Next photograph">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M10 6L8.59 7.41 13.17 12l-4.58 4.59L10 18l6-6z"/></svg>
      </button>
    </div>

    <div class="lightbox-bottom-bar">
      <div class="lightbox-caption" id="lightbox-caption">Pedigree 2025</div>
      <div class="lightbox-filmstrip" id="lightbox-filmstrip">
        <!-- Rendered dynamically -->
      </div>
    </div>
  </div>

  <!-- SCRIPT: CORE GALLERY LOGIC -->
  <script>
    (function() {{
      // MASTER DATA
      const galleryData = {embedded_data_str};

      // State Management
      let currentCategory = 'ALL';
      let currentYear = 'ALL';
      let currentSearch = '';
      let activeAlbum = null;
      let currentPhotoIndex = 0;

      // Hero Carousel State
      let currentHeroSlideIndex = 0;
      let heroSlideTimer = null;
      const heroSlideInterval = 5500; // 5.5s slide interval

      // DOM Elements
      const heroSlidesContainer = document.getElementById('hero-slides-container');
      const heroPagination = document.getElementById('hero-carousel-pagination');
      const albumsGrid = document.getElementById('albums-grid-container');
      const resultsCount = document.getElementById('albums-results-count');
      const albumModal = document.getElementById('album-viewer-modal');
      const masonryGrid = document.getElementById('modal-masonry-grid');
      const lightbox = document.getElementById('cinematic-lightbox');
      const lightboxImg = document.getElementById('lightbox-img');
      const lightboxCaption = document.getElementById('lightbox-caption');
      const lightboxCounter = document.getElementById('lightbox-counter');
      const lightboxDownload = document.getElementById('lightbox-download-link');
      const lightboxFilmstrip = document.getElementById('lightbox-filmstrip');

      // Initialize
      function init() {{
        renderHeroCarousel();
        renderAlbums();
        setupKeyboardNavigation();
        startHeroSliderTimer();
      }}

      // ---------------- HERO SLIDER CAROUSEL LOGIC ----------------
      function renderHeroCarousel() {{
        if (!galleryData.albums || galleryData.albums.length === 0) return;

        // Render Slides
        heroSlidesContainer.innerHTML = galleryData.albums.map((album, idx) => `
          <div class="hero-slide-item ${{idx === currentHeroSlideIndex ? 'active' : ''}}" data-slide-index="${{idx}}">
            <div class="hero-slide-bg-wrapper">
              <img class="hero-slide-bg-img" src="${{album.coverImage}}" alt="${{album.title}}" loading="${{idx === 0 ? 'eager' : 'lazy'}}">
              <div class="hero-slide-scrim"></div>
            </div>

            <div class="hero-slide-content">
              <div class="hero-meta-badges">
                <span class="badge-pill gold">&#9733; Featured Event</span>
                <span class="badge-pill cyan">${{album.year}}</span>
                <span class="badge-pill glass">&#128247; ${{album.photos.length}} Curated Photographs</span>
              </div>

              <h2 class="hero-slide-title">${{album.title}}</h2>
              <p class="hero-slide-desc">${{album.description}}</p>

              <div class="hero-slide-actions">
                <button class="btn-primary" onclick="ambitnOpenAlbum('${{album.id}}')">
                  <svg class="btn-icon" viewBox="0 0 24 24"><path d="M4 6H2v14c0 1.1.9 2 2 2h14v-2H4V6zm16-4H8c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zm0 14H8V4h12v12zm-6-1l-3-4-2 3h10l-4-5-3 4-2-2z"/></svg>
                  <span>Explore Album</span>
                </button>
                <a class="btn-secondary" href="${{album.driveUrl}}" target="_blank" rel="noopener noreferrer">
                  <svg class="btn-icon" viewBox="0 0 24 24"><path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z"/></svg>
                  <span>Google Drive Cloud Album</span>
                </a>
              </div>
            </div>
          </div>
        `).join('');

        // Render Pagination Dots & Slide Counter
        heroPagination.innerHTML = galleryData.albums.map((album, idx) => `
          <button class="hero-pagination-dot ${{idx === currentHeroSlideIndex ? 'active' : ''}}" 
                  onclick="ambitnGoToHeroSlide(${{idx}})" 
                  title="${{album.title}}" 
                  aria-label="Go to slide ${{idx + 1}}">
          </button>
        `).join('') + `
          <span class="hero-slide-counter-badge" id="hero-slide-counter">
            ${{String(currentHeroSlideIndex + 1).padStart(2, '0')}} / ${{String(galleryData.albums.length).padStart(2, '0')}}
          </span>
        `;
      }}

      function updateHeroSlide(newIndex) {{
        const slides = heroSlidesContainer.querySelectorAll('.hero-slide-item');
        const dots = heroPagination.querySelectorAll('.hero-pagination-dot');
        const counter = document.getElementById('hero-slide-counter');

        if (slides.length === 0) return;

        slides[currentHeroSlideIndex].classList.remove('active');
        if (dots[currentHeroSlideIndex]) dots[currentHeroSlideIndex].classList.remove('active');

        currentHeroSlideIndex = (newIndex + slides.length) % slides.length;

        slides[currentHeroSlideIndex].classList.add('active');
        if (dots[currentHeroSlideIndex]) dots[currentHeroSlideIndex].classList.add('active');

        if (counter) {{
          counter.textContent = `${{String(currentHeroSlideIndex + 1).padStart(2, '0')}} / ${{String(slides.length).padStart(2, '0')}}`;
        }}
      }}

      window.ambitnNextHeroSlide = function() {{
        updateHeroSlide(currentHeroSlideIndex + 1);
        resetHeroSliderTimer();
      }};

      window.ambitnPrevHeroSlide = function() {{
        updateHeroSlide(currentHeroSlideIndex - 1);
        resetHeroSliderTimer();
      }};

      window.ambitnGoToHeroSlide = function(idx) {{
        updateHeroSlide(idx);
        resetHeroSliderTimer();
      }};

      function startHeroSliderTimer() {{
        if (heroSlideTimer) clearInterval(heroSlideTimer);
        heroSlideTimer = setInterval(() => {{
          updateHeroSlide(currentHeroSlideIndex + 1);
        }}, heroSlideInterval);
      }}

      function resetHeroSliderTimer() {{
        startHeroSliderTimer();
      }}

      window.ambitnPauseHeroSlider = function() {{
        if (heroSlideTimer) clearInterval(heroSlideTimer);
      }};

      window.ambitnResumeHeroSlider = function() {{
        startHeroSliderTimer();
      }};

      // ---------------- ALBUMS FILTER & GRID ----------------
      function renderAlbums() {{
        const filtered = galleryData.albums.filter(album => {{
          const matchCategory = (
            currentCategory === 'ALL' || 
            album.category.toLowerCase() === currentCategory.toLowerCase() ||
            (currentCategory.toLowerCase() === 'academic events' && (album.category.toLowerCase() === 'conferences' || album.category.toLowerCase() === 'workshops'))
          );
          const matchYear = (currentYear === 'ALL' || String(album.year) === String(currentYear));
          const matchSearch = (!currentSearch || 
            album.title.toLowerCase().includes(currentSearch.toLowerCase()) || 
            album.description.toLowerCase().includes(currentSearch.toLowerCase()) ||
            album.category.toLowerCase().includes(currentSearch.toLowerCase()) ||
            (album.location && album.location.toLowerCase().includes(currentSearch.toLowerCase())) ||
            (album.organizer && album.organizer.toLowerCase().includes(currentSearch.toLowerCase())) ||
            (album.topics && album.topics.some(t => t.toLowerCase().includes(currentSearch.toLowerCase())))
          );
          return matchCategory && matchYear && matchSearch;
        }});

        // Update count text
        const totalPhotos = filtered.reduce((acc, a) => acc + a.photos.length, 0);
        resultsCount.textContent = `Showing ${{filtered.length}} Album${{filtered.length === 1 ? '' : 's'}} (${{totalPhotos}} Photographs)`;

        if (filtered.length === 0) {{
          albumsGrid.innerHTML = `
            <div class="gallery-empty-state">
              <svg class="empty-icon" viewBox="0 0 24 24"><path d="M19 5v14H5V5h14m0-2H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-4.86 8.86l-3 3.87L9 13.14 6 17h12l-3.86-5.14z"/></svg>
              <h3 class="empty-title">No matching albums found</h3>
              <p class="empty-desc">Try clearing your search query or selecting a different category filter above.</p>
            </div>
          `;
          return;
        }}

        albumsGrid.innerHTML = filtered.map(album => `
          <article class="album-card" onclick="ambitnOpenAlbum('${{album.id}}')">
            <div class="album-card-cover">
              <img class="album-card-img" src="${{album.coverImage}}" alt="${{album.title}}" loading="lazy">
              <div class="album-card-overlay"></div>
              <div class="album-badge-top-left">
                <span class="badge-pill gold">${{album.year}}</span>
              </div>
              <div class="album-badge-top-right">
                <span class="badge-pill glass">&#128247; ${{album.photos.length}} Photos</span>
              </div>
            </div>

            <div class="album-card-body">
              <div class="album-category-row">
                <span class="album-category-tag">${{album.categoryLabel || album.category}}</span>
                <span style="color:var(--text-muted);font-size:0.75rem;">&bull;</span>
                <span style="color:var(--text-muted);font-size:0.8rem;">${{album.date}}</span>
              </div>

              <h3 class="album-card-title">${{album.title}}</h3>
              <p class="album-card-desc">${{album.description}}</p>

              <div class="album-card-footer" onclick="event.stopPropagation()">
                <button class="album-btn-view" onclick="ambitnOpenAlbum('${{album.id}}')">
                  <span>View Album</span>
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M8.59 16.59L13.17 12 8.59 7.41 10 6l6 6-6 6-1.41-1.41z"/></svg>
                </button>
                <a class="album-btn-drive" href="${{album.driveUrl}}" target="_blank" rel="noopener noreferrer" title="Direct Google Drive Folder">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z"/></svg>
                  <span>Drive</span>
                </a>
              </div>
            </div>
          </article>
        `).join('');
      }}

      // Filter Handlers
      window.ambitnFilterCategory = function(cat, btn) {{
        currentCategory = cat;
        document.querySelectorAll('#filter-tabs .filter-tab-btn').forEach(b => b.classList.remove('active'));
        if (btn) btn.classList.add('active');
        renderAlbums();
      }};

      window.ambitnFilterYear = function(yr) {{
        currentYear = yr;
        renderAlbums();
      }};

      window.ambitnHandleSearch = function(val) {{
        currentSearch = val.trim();
        renderAlbums();
      }};

      // ---------------- INTERACTIVE ALBUM VIEWER MODAL ----------------
      window.ambitnOpenAlbum = function(albumId) {{
        const album = galleryData.albums.find(a => a.id === albumId);
        if (!album) return;
        activeAlbum = album;

        // Populate modal headers
        document.getElementById('modal-album-title').textContent = album.title;
        document.getElementById('modal-album-meta').textContent = `${{album.category}} • ${{album.year}} • ${{album.photos.length}} High-Res Photographs`;
        document.getElementById('modal-banner-heading').textContent = `${{album.shortTitle || album.title}} — Photographic Highlights`;
        document.getElementById('modal-banner-desc').textContent = album.description;
        const mDriveBtn = document.getElementById('modal-drive-btn');
        const isDriveModal = (album.driveUrl && album.driveUrl.indexOf('drive.google.com') !== -1);
        mDriveBtn.href = album.driveUrl;
        mDriveBtn.title = isDriveModal ? 'Open Google Drive Folder' : 'Open Details & Registration';
        mDriveBtn.innerHTML = `
          <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
            <path d="${isDriveModal ? 'M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z' : 'M19 19H5V5h7V3H5c-1.11 0-2-.9-2-2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z'}"/>
          </svg>
          <span>${isDriveModal ? 'Google Drive Folder' : 'Details & Registration'}</span>
        `;

        // Render Masonry Grid
        masonryGrid.innerHTML = album.photos.map((p, idx) => `
          <div class="masonry-item" onclick="ambitnOpenLightbox(${{idx}})">
            <img src="${{p.thumb}}" alt="${{p.caption || album.title}}" loading="lazy">
            <div class="masonry-overlay">
              <span class="masonry-caption">${{p.caption || `${{album.title}} #${{idx + 1}}`}}</span>
            </div>
            <div class="masonry-zoom-indicator">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z"/></svg>
            </div>
          </div>
        `).join('');

        albumModal.classList.add('active');
        document.body.style.overflow = 'hidden';
      }};

      window.ambitnCloseAlbumModal = function() {{
        albumModal.classList.remove('active');
        document.body.style.overflow = '';
      }};

      // ---------------- FULLSCREEN LIGHTBOX ----------------
      window.ambitnOpenLightbox = function(photoIndex) {{
        if (!activeAlbum || !activeAlbum.photos[photoIndex]) return;
        currentPhotoIndex = photoIndex;
        updateLightboxContent();

        // Build filmstrip
        lightboxFilmstrip.innerHTML = activeAlbum.photos.map((p, idx) => `
          <div class="filmstrip-thumb ${{idx === photoIndex ? 'active' : ''}}" onclick="ambitnJumpToPhoto(${{idx}})">
            <img src="${{p.thumb}}" alt="thumb ${{idx + 1}}">
          </div>
        `).join('');

        lightbox.classList.add('active');
      }};

      function updateLightboxContent() {{
        const photo = activeAlbum.photos[currentPhotoIndex];
        lightboxImg.style.opacity = '0.4';
        lightboxImg.src = photo.url;
        lightboxImg.onload = function() {{
          lightboxImg.style.opacity = '1';
        }};

        lightboxCaption.textContent = photo.caption || `${{activeAlbum.title}} — Photograph #${{currentPhotoIndex + 1}}`;
        lightboxCounter.textContent = `${{currentPhotoIndex + 1}} / ${{activeAlbum.photos.length}}`;
        lightboxDownload.href = photo.url;

        // Update active thumb
        const thumbs = lightboxFilmstrip.querySelectorAll('.filmstrip-thumb');
        thumbs.forEach((t, i) => {{
          if (i === currentPhotoIndex) {{
            t.classList.add('active');
            t.scrollIntoView({{ behavior: 'smooth', block: 'nearest', inline: 'center' }});
          }} else {{
            t.classList.remove('active');
          }}
        }});
      }}

      window.ambitnNextPhoto = function() {{
        if (!activeAlbum) return;
        currentPhotoIndex = (currentPhotoIndex + 1) % activeAlbum.photos.length;
        updateLightboxContent();
      }};

      window.ambitnPrevPhoto = function() {{
        if (!activeAlbum) return;
        currentPhotoIndex = (currentPhotoIndex - 1 + activeAlbum.photos.length) % activeAlbum.photos.length;
        updateLightboxContent();
      }};

      window.ambitnJumpToPhoto = function(idx) {{
        currentPhotoIndex = idx;
        updateLightboxContent();
      }};

      window.ambitnCloseLightbox = function() {{
        lightbox.classList.remove('active');
      }};

      // Keyboard & Gesture Navigation
      function setupKeyboardNavigation() {{
        window.addEventListener('keydown', function(e) {{
          if (lightbox.classList.contains('active')) {{
            if (e.key === 'ArrowRight') {{
              ambitnNextPhoto();
            }} else if (e.key === 'ArrowLeft') {{
              ambitnPrevPhoto();
            }} else if (e.key === 'Escape') {{
              ambitnCloseLightbox();
            }}
          }} else if (albumModal.classList.contains('active')) {{
            if (e.key === 'Escape') {{
              ambitnCloseAlbumModal();
            }}
          }}
        }});

        // Touch swipe support for lightbox on mobile
        let touchStartX = 0;
        let touchEndX = 0;
        lightbox.addEventListener('touchstart', function(e) {{
          touchStartX = e.changedTouches[0].screenX;
        }}, {{ passive: true }});

        lightbox.addEventListener('touchend', function(e) {{
          touchEndX = e.changedTouches[0].screenX;
          if (touchEndX < touchStartX - 40) {{
            ambitnNextPhoto();
          }} else if (touchEndX > touchStartX + 40) {{
            ambitnPrevPhoto();
          }}
        }}, {{ passive: true }});
      }}

      // Start on DOM ready
      if (document.readyState === 'loading') {{
        document.addEventListener('DOMContentLoaded', init);
      }} else {{
        init();
      }}
    }})();
  </script>
</div>
<!-- =======================================================================
     END OF AMBI TN PREMIER CINEMATIC EVENT GALLERY EMBED
     ======================================================================= -->"""

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(build_index_html())

with open('wix-embed-section.html', 'w', encoding='utf-8') as f:
    f.write(build_wix_embed_html())

print("Successfully written index.html and wix-embed-section.html!")
