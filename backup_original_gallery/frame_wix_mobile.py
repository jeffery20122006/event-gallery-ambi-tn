import re, json

# 1. Read existing wix-embed-section.html
with open('wix-embed-section.html', 'r', encoding='utf-8') as f:
    wix_raw = f.read()

# Extract the embedded JSON data
start_var = wix_raw.find('const galleryData =')
obj_start = wix_raw.find('{', start_var)
brace_count = 0
obj_end = -1
for i in range(obj_start, len(wix_raw)):
    if wix_raw[i] == '{': brace_count += 1
    elif wix_raw[i] == '}':
        brace_count -= 1
        if brace_count == 0:
            obj_end = i + 1
            break

data_json_str = wix_raw[obj_start:obj_end]

# Read desktop styles and markup
# Let's see the style section in wix-embed-section.html
style_start = wix_raw.find('<style>')
style_end = wix_raw.find('</style>')
existing_styles = wix_raw[style_start + 7:style_end]

# Remove the old un-scoped @media queries from existing_styles
mq_pos = existing_styles.rfind('@media (max-width: 1024px)')
if mq_pos != -1:
    desktop_styles = existing_styles[:mq_pos].strip()
else:
    desktop_styles = existing_styles.strip()

# Create complete, properly scoped Mobile CSS
mobile_responsive_css = """
    /* ========================================================
       PERFECT WIX MOBILE PHONE STYLES (Screen widths 320px - 768px)
       Properly scoped with #ambitn-gallery-root for 100% specificity
       ======================================================== */
    @media (max-width: 1024px) {
      #ambitn-gallery-root .masonry-gallery-grid { column-count: 2; }
    }

    @media (max-width: 768px) {
      /* Frame & Global Spacing */
      html, body {
        overflow-x: hidden !important;
        width: 100% !important;
        max-width: 100% !important;
      }

      #ambitn-gallery-root {
        width: 100% !important;
        max-width: 100% !important;
        overflow-x: hidden !important;
      }

      #ambitn-gallery-root .gallery-shell {
        padding: 12px 10px 48px 10px !important;
        max-width: 100% !important;
        width: 100% !important;
      }

      /* Hero Typography on Phones */
      #ambitn-gallery-root .hero-section {
        padding: 14px 0 20px 0 !important;
        text-align: center;
      }
      #ambitn-gallery-root .hero-badge-strip {
        font-size: 0.68rem !important;
        padding: 4px 10px !important;
        max-width: 100% !important;
        overflow: hidden !important;
        text-overflow: ellipsis !important;
        white-space: nowrap !important;
      }
      #ambitn-gallery-root .hero-main-title {
        font-size: clamp(1.85rem, 8vw, 2.5rem) !important;
        letter-spacing: -0.01em !important;
        margin-bottom: 4px !important;
      }
      #ambitn-gallery-root .hero-subtitle {
        font-size: clamp(0.92rem, 3.8vw, 1.15rem) !important;
        margin-bottom: 8px !important;
      }
      #ambitn-gallery-root .hero-description {
        font-size: 0.84rem !important;
        line-height: 1.4 !important;
        padding: 0 4px !important;
        margin-bottom: 18px !important;
      }

      /* Featured Hero Carousel on Phones (The Big Window) */
      #ambitn-gallery-root .featured-hero-carousel {
        min-height: 510px !important;
        border-radius: 16px !important;
        margin-bottom: 22px !important;
        box-shadow: 0 14px 35px rgba(0, 0, 0, 0.6) !important;
        width: 100% !important;
      }
      #ambitn-gallery-root .hero-slides-wrapper {
        min-height: 510px !important;
        width: 100% !important;
      }
      #ambitn-gallery-root .hero-slide-item {
        min-height: 510px !important;
        width: 100% !important;
      }
      #ambitn-gallery-root .hero-slide-content {
        padding: 16px 14px 62px 14px !important;
        gap: 8px !important;
        justify-content: flex-end !important;
      }
      #ambitn-gallery-root .hero-meta-badges {
        gap: 5px !important;
      }
      #ambitn-gallery-root .hero-meta-badges .badge-pill {
        font-size: 0.68rem !important;
        padding: 3px 8px !important;
      }
      #ambitn-gallery-root .hero-slide-title {
        font-size: clamp(1.15rem, 4.2vw, 1.45rem) !important;
        line-height: 1.25 !important;
        margin: 2px 0 !important;
      }
      #ambitn-gallery-root .hero-slide-desc {
        font-size: 0.8rem !important;
        line-height: 1.38 !important;
        display: -webkit-box !important;
        -webkit-line-clamp: 2 !important;
        -webkit-box-orient: vertical !important;
        overflow: hidden !important;
      }
      #ambitn-gallery-root .hero-slide-actions {
        flex-direction: column !important;
        width: 100% !important;
        gap: 8px !important;
        margin-top: 4px !important;
      }
      #ambitn-gallery-root .hero-slide-actions .btn-primary,
      #ambitn-gallery-root .hero-slide-actions .btn-secondary {
        width: 100% !important;
        justify-content: center !important;
        padding: 10px 14px !important;
        font-size: 0.82rem !important;
        border-radius: 10px !important;
      }

      /* Mobile Arrow Controls (Positioned Top-Right so they never obstruct content) */
      #ambitn-gallery-root .hero-nav-arrow {
        width: 36px !important;
        height: 36px !important;
        top: 12px !important;
        transform: none !important;
        background: rgba(8, 15, 30, 0.85) !important;
        border: 1px solid rgba(0, 200, 255, 0.3) !important;
        backdrop-filter: blur(8px) !important;
        -webkit-backdrop-filter: blur(8px) !important;
      }
      #ambitn-gallery-root .hero-nav-arrow.prev {
        left: auto !important;
        right: 52px !important;
      }
      #ambitn-gallery-root .hero-nav-arrow.next {
        right: 12px !important;
      }

      /* Bottom Slide Indicators on Phones */
      #ambitn-gallery-root .hero-carousel-pagination {
        bottom: 12px !important;
        right: 12px !important;
        gap: 5px !important;
      }
      #ambitn-gallery-root .hero-pagination-dot {
        width: 14px !important;
        height: 4px !important;
      }
      #ambitn-gallery-root .hero-pagination-dot.active {
        width: 24px !important;
      }
      #ambitn-gallery-root .hero-slide-counter-badge {
        font-size: 0.72rem !important;
        padding: 2px 6px !important;
      }

      /* Filter Toolbar - Horizontally Swipeable Pills on Phones */
      #ambitn-gallery-root .filter-toolbar {
        top: 6px !important;
        padding: 8px 10px !important;
        border-radius: 12px !important;
        gap: 8px !important;
        margin-bottom: 20px !important;
        flex-direction: column !important;
        align-items: stretch !important;
      }
      #ambitn-gallery-root .filter-tabs-group {
        overflow-x: auto !important;
        flex-wrap: nowrap !important;
        -webkit-overflow-scrolling: touch !important;
        scrollbar-width: none !important;
        width: 100% !important;
        padding-bottom: 2px !important;
        gap: 6px !important;
      }
      #ambitn-gallery-root .filter-tabs-group::-webkit-scrollbar {
        display: none !important;
      }
      #ambitn-gallery-root .filter-tab-btn {
        white-space: nowrap !important;
        flex-shrink: 0 !important;
        font-size: 0.78rem !important;
        padding: 6px 12px !important;
      }
      #ambitn-gallery-root .filter-inputs-group {
        display: flex !important;
        width: 100% !important;
        gap: 6px !important;
        align-items: center !important;
      }
      #ambitn-gallery-root .search-box-wrapper {
        flex: 1 !important;
        min-width: 0 !important;
      }
      #ambitn-gallery-root .search-input {
        height: 36px !important;
        font-size: 0.82rem !important;
        padding-left: 32px !important;
      }
      #ambitn-gallery-root .search-icon {
        left: 9px !important;
        width: 14px !important;
        height: 14px !important;
      }
      #ambitn-gallery-root .year-select {
        flex-shrink: 0 !important;
        height: 36px !important;
        font-size: 0.8rem !important;
        padding: 0 22px 0 8px !important;
        min-width: 88px !important;
      }

      /* Albums Grid (Clean 1-Column on Phones) */
      #ambitn-gallery-root .albums-section-header {
        margin-bottom: 14px !important;
      }
      #ambitn-gallery-root .section-heading {
        font-size: 1.3rem !important;
      }
      #ambitn-gallery-root .results-count {
        font-size: 0.78rem !important;
      }
      #ambitn-gallery-root .albums-grid {
        grid-template-columns: 1fr !important;
        gap: 16px !important;
        width: 100% !important;
      }
      #ambitn-gallery-root .album-card {
        border-radius: 14px !important;
        width: 100% !important;
      }
      #ambitn-gallery-root .album-card-cover {
        height: 195px !important;
      }
      #ambitn-gallery-root .album-card-body {
        padding: 14px 12px !important;
      }
      #ambitn-gallery-root .album-card-title {
        font-size: 1.1rem !important;
        line-height: 1.28 !important;
      }
      #ambitn-gallery-root .album-card-desc {
        font-size: 0.82rem !important;
        line-height: 1.4 !important;
        margin-bottom: 12px !important;
        display: -webkit-box !important;
        -webkit-line-clamp: 3 !important;
        -webkit-box-orient: vertical !important;
        overflow: hidden !important;
      }
      #ambitn-gallery-root .album-card-footer {
        padding-top: 10px !important;
        gap: 6px !important;
      }
      #ambitn-gallery-root .album-btn-view {
        padding: 7px 12px !important;
        font-size: 0.8rem !important;
      }
      #ambitn-gallery-root .album-btn-drive {
        padding: 7px 10px !important;
        font-size: 0.8rem !important;
      }

      /* Modal Album Viewer on Phones */
      #ambitn-gallery-root .modal-sticky-header {
        padding: 8px 10px !important;
        gap: 6px !important;
      }
      #ambitn-gallery-root .modal-album-title {
        font-size: 0.9rem !important;
        max-width: 145px !important;
        white-space: nowrap !important;
        overflow: hidden !important;
        text-overflow: ellipsis !important;
      }
      #ambitn-gallery-root .modal-album-meta {
        font-size: 0.7rem !important;
      }
      #ambitn-gallery-root .modal-btn-back {
        padding: 6px 8px !important;
        font-size: 0.78rem !important;
      }
      #ambitn-gallery-root .modal-btn-back span {
        display: none !important;
      }
      #ambitn-gallery-root .modal-body-container {
        padding: 12px 8px 45px 8px !important;
      }
      #ambitn-gallery-root .modal-banner-info {
        padding: 12px !important;
        border-radius: 12px !important;
        margin-bottom: 14px !important;
      }
      #ambitn-gallery-root .modal-banner-title {
        font-size: 1.1rem !important;
      }
      #ambitn-gallery-root .modal-banner-desc {
        font-size: 0.8rem !important;
      }
      #ambitn-gallery-root .modal-banner-meta-grid {
        grid-template-columns: 1fr !important;
        gap: 5px !important;
      }
      #ambitn-gallery-root .masonry-gallery-grid {
        column-count: 2 !important;
        column-gap: 8px !important;
      }
      #ambitn-gallery-root .masonry-item {
        margin-bottom: 8px !important;
        border-radius: 8px !important;
      }
      #ambitn-gallery-root .masonry-caption {
        font-size: 0.7rem !important;
        padding: 5px 6px !important;
      }

      /* Fullscreen Lightbox on Phones */
      #ambitn-gallery-root .lightbox-top-bar {
        padding: 8px 10px !important;
      }
      #ambitn-gallery-root .lightbox-counter {
        font-size: 0.75rem !important;
        padding: 2px 7px !important;
      }
      #ambitn-gallery-root .lightbox-btn-icon {
        width: 34px !important;
        height: 34px !important;
      }
      #ambitn-gallery-root .lightbox-main-stage {
        padding: 4px 6px !important;
      }
      #ambitn-gallery-root .lightbox-img {
        max-height: 65vh !important;
        max-width: 96vw !important;
        border-radius: 6px !important;
      }
      #ambitn-gallery-root .lightbox-caption-bar {
        padding: 6px 10px !important;
      }
      #ambitn-gallery-root .lightbox-caption {
        font-size: 0.78rem !important;
        line-height: 1.3 !important;
      }
      #ambitn-gallery-root .lightbox-nav-arrow {
        width: 36px !important;
        height: 36px !important;
        background: rgba(8, 15, 30, 0.75) !important;
      }
      #ambitn-gallery-root .lightbox-nav-arrow.prev { left: 4px !important; }
      #ambitn-gallery-root .lightbox-nav-arrow.next { right: 4px !important; }
      #ambitn-gallery-root .lightbox-filmstrip {
        display: none !important;
      }
    }

    @media (max-width: 400px) {
      #ambitn-gallery-root .masonry-gallery-grid {
        column-count: 1 !important;
      }
      #ambitn-gallery-root .hero-slide-title {
        font-size: 1.15rem !important;
      }
      #ambitn-gallery-root .featured-hero-carousel {
        min-height: 530px !important;
      }
      #ambitn-gallery-root .hero-slides-wrapper, 
      #ambitn-gallery-root .hero-slide-item {
        min-height: 530px !important;
      }
    }
"""

# Extract the HTML markup from wix_raw (everything from <div class="gallery-shell" to end of modal/lightbox)
markup_start = wix_raw.find('<div class="gallery-shell"')
markup_end = wix_raw.find('<script>')
markup_html = wix_raw[markup_start:markup_end].strip()

# Extract JavaScript logic from wix_raw
js_start = wix_raw.find('<script>') + 8
js_end = wix_raw.find('</script>', js_start)
js_code = wix_raw[js_start:js_end].strip()

# Add Wix auto-resize reporter to JS
wix_resize_script = """
      // Auto-report iframe height to Wix Studio
      function reportHeightToWix() {
        try {
          const root = document.getElementById('ambitn-gallery-root');
          const h = (root ? root.scrollHeight : document.body.scrollHeight) || 800;
          if (window.parent && window.parent !== window) {
            window.parent.postMessage({ type: 'setHeight', height: h }, '*');
            window.parent.postMessage(h, '*');
          }
        } catch (e) {}
      }
      window.addEventListener('load', reportHeightToWix);
      window.addEventListener('resize', reportHeightToWix);
      if (typeof ResizeObserver !== 'undefined') {
        const obsEl = document.getElementById('ambitn-gallery-root') || document.body;
        new ResizeObserver(reportHeightToWix).observe(obsEl);
      }
"""

# Assemble the complete standalone framed HTML file for Wix
framed_wix_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0, viewport-fit=cover">
  <title>AMBI TN Event Gallery</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;0,700;1,600&display=swap" rel="stylesheet">

  <style>
    /* Base Resets for Wix iFrame */
    html, body {{
      margin: 0;
      padding: 0;
      width: 100%;
      min-height: 100%;
      background: #080F1E;
      color: #FFFFFF;
      overflow-x: hidden;
      -webkit-text-size-adjust: 100%;
      box-sizing: border-box;
    }}

    *, *::before, *::after {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    /* DESKTOP STYLES */
    {desktop_styles}

    /* MOBILE RESPONSIVE STYLES */
    {mobile_responsive_css}
  </style>
</head>
<body>

  <!-- SCOPED GALLERY ROOT -->
  <div id="ambitn-gallery-root">
    {markup_html}
  </div>

  <script>
    {js_code}
    {wix_resize_script}
  </script>
</body>
</html>
"""

with open('wix-embed-section.html', 'w', encoding='utf-8') as f:
    f.write(framed_wix_html)

print("Successfully generated framed, mobile-perfect wix-embed-section.html!")
