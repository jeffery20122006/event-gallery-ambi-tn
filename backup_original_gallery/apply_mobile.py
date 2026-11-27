import re

# Comprehensive Mobile Phone Compatibility CSS
mobile_css = """
    /* ========================================================
       MOBILE PHONE OPTIMIZATIONS (Smartphones 320px - 768px)
       ======================================================== */
    @media (max-width: 768px) {
      .main-wrapper {
        padding: 16px 12px 60px 12px;
      }

      /* Hero Section Typography */
      .hero-section {
        padding: 20px 0 28px 0;
      }
      .hero-badge-strip {
        font-size: 0.72rem;
        padding: 5px 12px;
        max-width: 100%;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
      }
      .hero-main-title {
        font-size: clamp(2rem, 8.5vw, 3rem);
        letter-spacing: -0.01em;
        margin-bottom: 6px;
      }
      .hero-subtitle {
        font-size: clamp(0.95rem, 4vw, 1.25rem);
        margin-bottom: 10px;
      }
      .hero-description {
        font-size: 0.88rem;
        line-height: 1.45;
        padding: 0 4px;
        margin-bottom: 24px;
      }

      /* Hero Carousel (Sliding Window on Phones) */
      .featured-hero-carousel {
        min-height: 520px;
        border-radius: 18px;
        margin-bottom: 28px;
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.6);
      }
      .hero-slides-wrapper {
        min-height: 520px;
      }
      .hero-slide-item {
        min-height: 520px;
      }
      .hero-slide-content {
        padding: 20px 16px 70px 16px;
        gap: 10px;
      }
      .hero-meta-badges {
        gap: 6px;
      }
      .hero-meta-badges .badge-pill {
        font-size: 0.72rem;
        padding: 4px 10px;
      }
      .hero-slide-title {
        font-size: clamp(1.2rem, 4.5vw, 1.55rem);
        line-height: 1.25;
      }
      .hero-slide-desc {
        font-size: 0.85rem;
        line-height: 1.45;
        display: -webkit-box;
        -webkit-line-clamp: 3;
        -webkit-box-orient: vertical;
        overflow: hidden;
      }
      .hero-slide-actions {
        flex-direction: column;
        width: 100%;
        gap: 8px;
        margin-top: 4px;
      }
      .hero-slide-actions .btn-primary,
      .hero-slide-actions .btn-secondary {
        width: 100%;
        justify-content: center;
        padding: 11px 16px;
        font-size: 0.88rem;
      }

      /* Mobile Controls: Place Arrow Buttons in Top Right Corner */
      .hero-nav-arrow {
        width: 38px;
        height: 38px;
        top: 14px;
        transform: none;
        background: rgba(8, 15, 30, 0.8);
        border: 1px solid rgba(0, 200, 255, 0.3);
      }
      .hero-nav-arrow.prev {
        left: auto;
        right: 56px;
      }
      .hero-nav-arrow.next {
        right: 12px;
      }
      .hero-carousel-pagination {
        bottom: 14px;
        right: 14px;
        gap: 6px;
      }
      .hero-pagination-dot {
        width: 18px;
        height: 5px;
      }
      .hero-pagination-dot.active {
        width: 28px;
      }
      .hero-slide-counter-badge {
        font-size: 0.75rem;
        padding: 3px 8px;
      }

      /* Filter Toolbar - Smooth Horizontal Swipeable Tabs on Mobile */
      .filter-toolbar {
        top: 8px;
        padding: 10px 12px;
        border-radius: 14px;
        gap: 10px;
        margin-bottom: 24px;
      }
      .filter-tabs-group {
        overflow-x: auto;
        flex-wrap: nowrap;
        -webkit-overflow-scrolling: touch;
        scrollbar-width: none;
        width: 100%;
        padding-bottom: 2px;
      }
      .filter-tabs-group::-webkit-scrollbar {
        display: none;
      }
      .filter-tab-btn {
        white-space: nowrap;
        flex-shrink: 0;
        font-size: 0.82rem;
        padding: 6px 14px;
      }
      .filter-inputs-group {
        display: flex;
        width: 100%;
        gap: 8px;
      }
      .search-box-wrapper {
        flex: 1;
        min-width: 0;
      }
      .search-input {
        height: 38px;
        font-size: 0.85rem;
        padding-left: 36px;
      }
      .search-icon {
        left: 10px;
        width: 15px;
        height: 15px;
      }
      .year-select {
        flex-shrink: 0;
        height: 38px;
        font-size: 0.82rem;
        padding: 0 24px 0 10px;
        min-width: 95px;
      }

      /* Albums Grid on Phone */
      .albums-section-header {
        margin-bottom: 16px;
      }
      .section-heading {
        font-size: 1.4rem;
      }
      .results-count {
        font-size: 0.8rem;
      }
      .albums-grid {
        grid-template-columns: 1fr;
        gap: 18px;
      }
      .album-card {
        border-radius: 16px;
      }
      .album-card-cover {
        height: 200px;
      }
      .album-card-body {
        padding: 16px 14px;
      }
      .album-card-title {
        font-size: 1.15rem;
        line-height: 1.3;
      }
      .album-card-desc {
        font-size: 0.84rem;
        line-height: 1.45;
        margin-bottom: 14px;
      }
      .album-card-footer {
        padding-top: 12px;
      }
      .album-btn-view {
        padding: 8px 14px;
        font-size: 0.82rem;
      }
      .album-btn-drive {
        padding: 8px 12px;
        font-size: 0.82rem;
      }

      /* Modal Album Viewer on Phone */
      .modal-sticky-header {
        padding: 10px 12px;
        gap: 8px;
      }
      .modal-album-title {
        font-size: 0.95rem;
        max-width: 160px;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
      }
      .modal-album-meta {
        font-size: 0.72rem;
      }
      .modal-btn-back {
        padding: 6px 10px;
        font-size: 0.8rem;
      }
      .modal-btn-back span {
        display: none;
      }
      .modal-body-container {
        padding: 14px 10px 50px 10px;
      }
      .modal-banner-info {
        padding: 14px;
        border-radius: 14px;
        margin-bottom: 16px;
      }
      .modal-banner-title {
        font-size: 1.15rem;
      }
      .modal-banner-desc {
        font-size: 0.82rem;
      }
      .modal-banner-meta-grid {
        grid-template-columns: 1fr;
        gap: 6px;
      }
      .masonry-gallery-grid {
        column-count: 2;
        column-gap: 8px;
      }
      .masonry-item {
        margin-bottom: 8px;
        border-radius: 8px;
      }
      .masonry-caption {
        font-size: 0.72rem;
        padding: 6px 8px;
      }

      /* Lightbox on Phone */
      .lightbox-top-bar {
        padding: 10px 12px;
      }
      .lightbox-counter {
        font-size: 0.78rem;
        padding: 3px 8px;
      }
      .lightbox-btn-icon {
        width: 36px;
        height: 36px;
      }
      .lightbox-main-stage {
        padding: 6px 8px;
      }
      .lightbox-img {
        max-height: 68vh;
        max-width: 96vw;
        border-radius: 8px;
      }
      .lightbox-caption-bar {
        padding: 8px 12px;
      }
      .lightbox-caption {
        font-size: 0.8rem;
        line-height: 1.35;
      }
      .lightbox-nav-arrow {
        width: 38px;
        height: 38px;
        background: rgba(8, 15, 30, 0.75);
      }
      .lightbox-nav-arrow.prev { left: 6px; }
      .lightbox-nav-arrow.next { right: 6px; }
      .lightbox-filmstrip {
        display: none;
      }
    }

    @media (max-width: 400px) {
      .masonry-gallery-grid {
        column-count: 1;
      }
      .hero-slide-title {
        font-size: 1.18rem;
      }
      .featured-hero-carousel {
        min-height: 540px;
      }
      .hero-slides-wrapper, .hero-slide-item {
        min-height: 540px;
      }
    }
"""

# Hero Touch Swipe JS on Phones
swipe_js = """
        // Touch swipe support for Hero Carousel on mobile phones
        let heroTouchStartX = 0;
        let heroTouchEndX = 0;
        const heroEl = document.getElementById('featured-hero-carousel');
        if (heroEl) {
          heroEl.addEventListener('touchstart', function(e) {
            heroTouchStartX = e.changedTouches[0].screenX;
          }, { passive: true });

          heroEl.addEventListener('touchend', function(e) {
            heroTouchEndX = e.changedTouches[0].screenX;
            if (heroTouchEndX < heroTouchStartX - 45) {
              ambitnNextHeroSlide();
            } else if (heroTouchEndX > heroTouchStartX + 45) {
              ambitnPrevHeroSlide();
            }
          }, { passive: true });
        }
"""

def update_mobile(file_path, is_wix=False):
    with open(file_path, 'r', encoding='utf-8') as f:
        c = f.read()

    # Prefix CSS selectors if Wix scoped
    target_css = mobile_css
    if is_wix:
        # Scoped selector replacements for Wix embed root
        pass

    # Replace the existing @media (max-width: 768px) block with our enhanced mobile styles
    mq_pos = c.rfind('@media (max-width: 768px)')
    if mq_pos != -1:
        # Find the end of this media query block
        brace_count = 0
        end_pos = -1
        first_brace = c.find('{', mq_pos)
        for i in range(first_brace, len(c)):
            if c[i] == '{': brace_count += 1
            elif c[i] == '}':
                brace_count -= 1
                if brace_count == 0:
                    end_pos = i + 1
                    break
        if end_pos != -1:
            c = c[:mq_pos] + target_css + c[end_pos:]

    # Inject hero touch swipe in JS
    if 'heroTouchStartX' not in c:
        anchor = 'touchStartX = e.changedTouches[0].screenX;'
        pos_touch = c.find(anchor)
        if pos_touch != -1:
            func_end = c.rfind('}', pos_touch) + 1
            c = c[:func_end] + '\n' + swipe_js + c[func_end:]

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(c)
    print(f'Successfully applied phone responsiveness to {file_path}!')

update_mobile('index.html', is_wix=False)
update_mobile('wix-embed-section.html', is_wix=True)
