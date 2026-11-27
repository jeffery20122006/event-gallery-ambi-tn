import re

print("=== Applying Full Mobile Responsive Upgrades ===")

# Mobile styles for index.html (unscoped / standard)
index_mobile_css = """
    /* ========================================================
       PREMIER MOBILE RESPONSIVE SUITE (Phones & Tablets)
       ======================================================== */
    @media (max-width: 1024px) {
      .main-wrapper {
        padding: 30px 20px 60px 20px;
      }
      .masonry-gallery-grid {
        grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
        gap: 16px;
      }
      .albums-grid {
        grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
        gap: 22px;
      }
    }

    @media (max-width: 768px) {
      body {
        overflow-x: hidden;
        width: 100%;
      }

      .main-wrapper {
        padding: 16px 12px 48px 12px;
        max-width: 100vw;
        overflow-x: hidden;
      }

      /* Hero Section on Phones */
      .hero-section {
        margin-bottom: 24px;
        text-align: center;
      }
      .hero-badge-strip {
        padding: 6px 14px;
        font-size: 0.74rem;
        margin-bottom: 12px;
      }
      .hero-badge-text {
        font-size: 0.74rem;
        letter-spacing: 0.1em;
      }
      .hero-main-title {
        font-size: clamp(1.85rem, 8vw, 2.5rem);
        letter-spacing: -0.01em;
        margin-bottom: 6px;
      }
      .hero-subtitle {
        font-size: clamp(1.05rem, 4.2vw, 1.3rem);
        margin-bottom: 8px;
      }
      .hero-description {
        font-size: 0.88rem;
        line-height: 1.5;
        padding: 0 4px;
      }

      /* Featured Hero Carousel on Phones */
      .featured-hero-carousel {
        min-height: 490px;
        border-radius: 18px;
        margin-bottom: 28px;
        box-shadow: 0 14px 35px rgba(0, 0, 0, 0.6);
      }
      .hero-slides-wrapper,
      .hero-slide-item {
        min-height: 490px;
      }
      .hero-slide-bg-img {
        object-position: center 25%;
      }
      .hero-slide-content {
        padding: 20px 16px 24px 16px;
        width: 100%;
      }
      .hero-meta-badges {
        gap: 6px;
        margin-bottom: 10px;
      }
      .badge-pill {
        font-size: 0.7rem;
        padding: 4px 9px;
      }
      .hero-slide-title {
        font-size: clamp(1.25rem, 4.8vw, 1.6rem);
        line-height: 1.25;
        margin-bottom: 8px;
      }
      .hero-slide-desc {
        font-size: 0.84rem;
        line-height: 1.45;
        margin-bottom: 16px;
        display: -webkit-box;
        -webkit-line-clamp: 2;
        -webkit-box-orient: vertical;
        overflow: hidden;
      }
      .hero-slide-actions {
        display: flex;
        flex-direction: row;
        gap: 8px;
        width: 100%;
      }
      .btn-primary, .btn-secondary {
        padding: 10px 14px;
        font-size: 0.84rem;
        flex: 1;
        justify-content: center;
        border-radius: 10px;
      }

      /* Navigation arrows positioned cleanly on mobile hero */
      .carousel-nav-btn {
        width: 38px;
        height: 38px;
        top: 24px;
        transform: none;
        background: rgba(8, 15, 30, 0.75);
      }
      .carousel-nav-btn.prev { left: 14px; }
      .carousel-nav-btn.next { right: 14px; }

      .hero-carousel-pagination {
        bottom: 14px;
        right: 14px;
        padding: 5px 10px;
      }
      .hero-pagination-dot {
        width: 7px;
        height: 7px;
      }
      .hero-pagination-dot.active {
        width: 18px;
      }
      .hero-slide-counter-badge {
        font-size: 0.72rem;
        margin-left: 4px;
      }

      /* Filter Toolbar on Phones */
      .filter-toolbar {
        padding: 12px 14px;
        margin-bottom: 24px;
        border-radius: 14px;
        flex-direction: column;
        align-items: stretch;
        gap: 10px;
      }
      .filter-tabs-group {
        display: flex;
        overflow-x: auto;
        flex-wrap: nowrap;
        -webkit-overflow-scrolling: touch;
        gap: 6px;
        width: 100%;
        padding-bottom: 4px;
        scrollbar-width: none;
      }
      .filter-tabs-group::-webkit-scrollbar {
        display: none;
      }
      .filter-tab-btn {
        flex-shrink: 0;
        white-space: nowrap;
        padding: 6px 12px;
        font-size: 0.8rem;
        border-radius: 8px;
      }
      .filter-inputs-group {
        display: flex;
        flex-direction: row;
        gap: 8px;
        width: 100%;
      }
      .search-box-wrapper {
        flex: 1;
      }
      .search-input {
        width: 100%;
        font-size: 0.84rem;
        padding: 8px 10px 8px 34px;
      }
      .search-input:focus {
        width: 100%;
      }
      .search-icon {
        left: 10px;
        width: 14px;
        height: 14px;
      }
      .year-select {
        flex-shrink: 0;
        font-size: 0.84rem;
        padding: 8px 12px;
      }

      /* Albums Grid on Phones */
      .albums-section {
        margin-bottom: 36px;
      }
      .albums-section-header {
        margin-bottom: 18px;
      }
      .section-heading {
        font-size: 1.3rem;
      }
      .albums-count-badge {
        font-size: 0.75rem;
        padding: 3px 9px;
      }
      .albums-grid {
        grid-template-columns: 1fr;
        gap: 18px;
      }
      .album-card-cover {
        height: 200px;
      }
      .album-card-body {
        padding: 18px;
      }
      .album-card-title {
        font-size: 1.15rem;
      }
      .album-card-desc {
        font-size: 0.86rem;
        margin-bottom: 14px;
      }

      /* Album Modal on Phones */
      .modal-sticky-header {
        padding: 12px 14px;
      }
      .modal-btn-back {
        width: 36px;
        height: 36px;
      }
      .modal-album-title {
        font-size: 1.05rem;
        max-width: 170px;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
      }
      .modal-album-meta {
        font-size: 0.72rem;
      }
      .album-btn-drive {
        padding: 6px 10px;
        font-size: 0.75rem;
      }
      .modal-body-container {
        padding: 14px 10px 48px 10px;
      }
      .modal-banner-info {
        padding: 14px;
        border-radius: 12px;
        margin-bottom: 16px;
      }
      .banner-info-title {
        font-size: 1rem;
      }
      .banner-info-desc {
        font-size: 0.84rem;
        line-height: 1.45;
      }

      /* Perfect 2-column Masonry on Mobile Phones */
      .masonry-gallery-grid {
        grid-template-columns: repeat(2, 1fr) !important;
        gap: 10px !important;
      }
      .masonry-item {
        border-radius: 10px;
        aspect-ratio: 4 / 3;
      }
      .masonry-caption {
        font-size: 0.74rem;
        line-height: 1.25;
        padding: 0;
      }
      .masonry-overlay {
        padding: 8px 10px;
      }
      .masonry-zoom-indicator {
        top: 6px;
        right: 6px;
        width: 26px;
        height: 26px;
      }
      .masonry-zoom-indicator svg {
        width: 13px;
        height: 13px;
      }

      /* Lightbox Modal on Phones */
      .lightbox-top-bar {
        padding: 10px 14px;
      }
      .lightbox-counter {
        font-size: 0.78rem;
        padding: 4px 10px;
      }
      .lightbox-hd-tag {
        font-size: 0.68rem;
        padding: 2px 7px;
      }
      .lightbox-control-btn {
        width: 36px;
        height: 36px;
      }
      .lightbox-main-stage {
        padding: 8px 12px;
      }
      .lightbox-main-img {
        max-height: 70vh;
        max-width: 96vw;
        border-radius: 8px;
      }
      .lightbox-nav-arrow {
        width: 40px;
        height: 40px;
        background: rgba(8, 15, 30, 0.75);
      }
      .lightbox-nav-arrow.prev { left: 6px; }
      .lightbox-nav-arrow.next { right: 6px; }
      .lightbox-bottom-bar {
        padding: 8px 12px 14px 12px;
      }
      .lightbox-caption {
        font-size: 0.8rem;
        line-height: 1.35;
        -webkit-line-clamp: 2;
        display: -webkit-box;
        -webkit-box-orient: vertical;
        overflow: hidden;
      }
      .lightbox-filmstrip-wrapper {
        display: none !important;
      }

      /* Footer on Phones */
      .site-footer {
        padding: 32px 16px 24px 16px;
      }
      .footer-main-row {
        gap: 24px;
      }
    }

    @media (max-width: 400px) {
      .featured-hero-carousel,
      .hero-slides-wrapper,
      .hero-slide-item {
        min-height: 510px;
      }
      .hero-slide-title {
        font-size: 1.2rem;
      }
      .masonry-gallery-grid {
        grid-template-columns: repeat(2, 1fr) !important;
        gap: 8px !important;
      }
    }
"""

# Apply to index.html
with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

# Replace old footer/media query with new index_mobile_css
style_end = idx.find('</style>')
# Remove old footer CSS if needed or append mobile styles right before </style>
if '@media (max-width: 768px)' in idx[:style_end]:
    # Replace existing media queries
    pos = idx.find('/* ---------------- FOOTER ---------------- */')
    if pos != -1:
        # Keep footer, replace everything after footer up to </style>
        footer_end = idx.find('}', idx.find('.footer-bottom-bar {')) + 1
        idx = idx[:footer_end] + "\n" + index_mobile_css + idx[style_end:]

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(idx)
print("Updated index.html with comprehensive mobile styles!")


# Scoped mobile styles for wix-embed-section.html
wix_mobile_css = """
    /* ========================================================
       PREMIER WIX MOBILE RESPONSIVE SUITE (Screen widths 320px - 768px)
       Properly scoped with #ambitn-gallery-root for 100% specificity
       ======================================================== */
    @media (max-width: 1024px) {
      #ambitn-gallery-root .gallery-shell {
        padding: 28px 18px 60px 18px !important;
      }
      #ambitn-gallery-root .masonry-gallery-grid {
        grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)) !important;
        gap: 16px !important;
      }
      #ambitn-gallery-root .albums-grid {
        grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)) !important;
        gap: 22px !important;
      }
    }

    @media (max-width: 768px) {
      html, body {
        overflow-x: hidden !important;
        width: 100% !important;
      }

      #ambitn-gallery-root {
        width: 100% !important;
        max-width: 100vw !important;
        overflow-x: hidden !important;
      }

      #ambitn-gallery-root .gallery-shell {
        padding: 16px 12px 48px 12px !important;
        max-width: 100vw !important;
        overflow-x: hidden !important;
      }

      /* Hero Section on Phones */
      #ambitn-gallery-root .hero-section {
        margin-bottom: 24px !important;
        text-align: center !important;
      }
      #ambitn-gallery-root .hero-badge-strip {
        padding: 6px 14px !important;
        font-size: 0.74rem !important;
        margin-bottom: 12px !important;
      }
      #ambitn-gallery-root .hero-badge-text {
        font-size: 0.74rem !important;
        letter-spacing: 0.1em !important;
      }
      #ambitn-gallery-root .hero-main-title {
        font-size: clamp(1.85rem, 8vw, 2.5rem) !important;
        letter-spacing: -0.01em !important;
        margin-bottom: 6px !important;
      }
      #ambitn-gallery-root .hero-subtitle {
        font-size: clamp(1.05rem, 4.2vw, 1.3rem) !important;
        margin-bottom: 8px !important;
      }
      #ambitn-gallery-root .hero-description {
        font-size: 0.88rem !important;
        line-height: 1.5 !important;
        padding: 0 4px !important;
      }

      /* Featured Hero Carousel on Phones */
      #ambitn-gallery-root .featured-hero-carousel {
        min-height: 490px !important;
        border-radius: 18px !important;
        margin-bottom: 28px !important;
        box-shadow: 0 14px 35px rgba(0, 0, 0, 0.6) !important;
      }
      #ambitn-gallery-root .hero-slides-wrapper,
      #ambitn-gallery-root .hero-slide-item {
        min-height: 490px !important;
      }
      #ambitn-gallery-root .hero-slide-bg-img {
        object-position: center 25% !important;
      }
      #ambitn-gallery-root .hero-slide-content {
        padding: 20px 16px 24px 16px !important;
        width: 100% !important;
      }
      #ambitn-gallery-root .hero-meta-badges {
        gap: 6px !important;
        margin-bottom: 10px !important;
      }
      #ambitn-gallery-root .badge-pill {
        font-size: 0.7rem !important;
        padding: 4px 9px !important;
      }
      #ambitn-gallery-root .hero-slide-title {
        font-size: clamp(1.25rem, 4.8vw, 1.6rem) !important;
        line-height: 1.25 !important;
        margin-bottom: 8px !important;
      }
      #ambitn-gallery-root .hero-slide-desc {
        font-size: 0.84rem !important;
        line-height: 1.45 !important;
        margin-bottom: 16px !important;
        display: -webkit-box !important;
        -webkit-line-clamp: 2 !important;
        -webkit-box-orient: vertical !important;
        overflow: hidden !important;
      }
      #ambitn-gallery-root .hero-slide-actions {
        display: flex !important;
        flex-direction: row !important;
        gap: 8px !important;
        width: 100% !important;
      }
      #ambitn-gallery-root .btn-primary, 
      #ambitn-gallery-root .btn-secondary {
        padding: 10px 14px !important;
        font-size: 0.84rem !important;
        flex: 1 !important;
        justify-content: center !important;
        border-radius: 10px !important;
      }

      #ambitn-gallery-root .carousel-nav-btn {
        width: 38px !important;
        height: 38px !important;
        top: 24px !important;
        transform: none !important;
        background: rgba(8, 15, 30, 0.75) !important;
      }
      #ambitn-gallery-root .carousel-nav-btn.prev { left: 14px !important; }
      #ambitn-gallery-root .carousel-nav-btn.next { right: 14px !important; }

      #ambitn-gallery-root .hero-carousel-pagination {
        bottom: 14px !important;
        right: 14px !important;
        padding: 5px 10px !important;
      }
      #ambitn-gallery-root .hero-pagination-dot {
        width: 7px !important;
        height: 7px !important;
      }
      #ambitn-gallery-root .hero-pagination-dot.active {
        width: 18px !important;
      }
      #ambitn-gallery-root .hero-slide-counter-badge {
        font-size: 0.72rem !important;
        margin-left: 4px !important;
      }

      /* Filter Toolbar on Phones */
      #ambitn-gallery-root .filter-toolbar {
        padding: 12px 14px !important;
        margin-bottom: 24px !important;
        border-radius: 14px !important;
        flex-direction: column !important;
        align-items: stretch !important;
        gap: 10px !important;
      }
      #ambitn-gallery-root .filter-tabs-group {
        display: flex !important;
        overflow-x: auto !important;
        flex-wrap: nowrap !important;
        -webkit-overflow-scrolling: touch !important;
        gap: 6px !important;
        width: 100% !important;
        padding-bottom: 4px !important;
        scrollbar-width: none !important;
      }
      #ambitn-gallery-root .filter-tabs-group::-webkit-scrollbar {
        display: none !important;
      }
      #ambitn-gallery-root .filter-tab-btn {
        flex-shrink: 0 !important;
        white-space: nowrap !important;
        padding: 6px 12px !important;
        font-size: 0.8rem !important;
        border-radius: 8px !important;
      }
      #ambitn-gallery-root .filter-inputs-group {
        display: flex !important;
        flex-direction: row !important;
        gap: 8px !important;
        width: 100% !important;
      }
      #ambitn-gallery-root .search-box-wrapper {
        flex: 1 !important;
      }
      #ambitn-gallery-root .search-input {
        width: 100% !important;
        font-size: 0.84rem !important;
        padding: 8px 10px 8px 34px !important;
      }
      #ambitn-gallery-root .search-input:focus {
        width: 100% !important;
      }
      #ambitn-gallery-root .search-icon {
        left: 10px !important;
        width: 14px !important;
        height: 14px !important;
      }
      #ambitn-gallery-root .year-select {
        flex-shrink: 0 !important;
        font-size: 0.84rem !important;
        padding: 8px 12px !important;
      }

      /* Albums Grid on Phones */
      #ambitn-gallery-root .albums-section {
        margin-bottom: 36px !important;
      }
      #ambitn-gallery-root .albums-section-header {
        margin-bottom: 18px !important;
      }
      #ambitn-gallery-root .section-heading {
        font-size: 1.3rem !important;
      }
      #ambitn-gallery-root .albums-count-badge {
        font-size: 0.75rem !important;
        padding: 3px 9px !important;
      }
      #ambitn-gallery-root .albums-grid {
        grid-template-columns: 1fr !important;
        gap: 18px !important;
      }
      #ambitn-gallery-root .album-card-cover {
        height: 200px !important;
      }
      #ambitn-gallery-root .album-card-body {
        padding: 18px !important;
      }
      #ambitn-gallery-root .album-card-title {
        font-size: 1.15rem !important;
      }
      #ambitn-gallery-root .album-card-desc {
        font-size: 0.86rem !important;
        margin-bottom: 14px !important;
      }

      /* Album Modal on Phones */
      #ambitn-gallery-root .modal-sticky-header {
        padding: 12px 14px !important;
      }
      #ambitn-gallery-root .modal-btn-back {
        width: 36px !important;
        height: 36px !important;
      }
      #ambitn-gallery-root .modal-album-title {
        font-size: 1.05rem !important;
        max-width: 170px !important;
        white-space: nowrap !important;
        overflow: hidden !important;
        text-overflow: ellipsis !important;
      }
      #ambitn-gallery-root .modal-album-meta {
        font-size: 0.72rem !important;
      }
      #ambitn-gallery-root .album-btn-drive {
        padding: 6px 10px !important;
        font-size: 0.75rem !important;
      }
      #ambitn-gallery-root .modal-body-container {
        padding: 14px 10px 48px 10px !important;
      }
      #ambitn-gallery-root .modal-banner-info {
        padding: 14px !important;
        border-radius: 12px !important;
        margin-bottom: 16px !important;
      }
      #ambitn-gallery-root .banner-info-title {
        font-size: 1rem !important;
      }
      #ambitn-gallery-root .banner-info-desc {
        font-size: 0.84rem !important;
        line-height: 1.45 !important;
      }

      /* Perfect 2-column Masonry on Mobile Phones */
      #ambitn-gallery-root .masonry-gallery-grid {
        grid-template-columns: repeat(2, 1fr) !important;
        gap: 10px !important;
      }
      #ambitn-gallery-root .masonry-item {
        border-radius: 10px !important;
        aspect-ratio: 4 / 3 !important;
      }
      #ambitn-gallery-root .masonry-caption {
        font-size: 0.74rem !important;
        line-height: 1.25 !important;
        padding: 0 !important;
      }
      #ambitn-gallery-root .masonry-overlay {
        padding: 8px 10px !important;
      }
      #ambitn-gallery-root .masonry-zoom-indicator {
        top: 6px !important;
        right: 6px !important;
        width: 26px !important;
        height: 26px !important;
      }
      #ambitn-gallery-root .masonry-zoom-indicator svg {
        width: 13px !important;
        height: 13px !important;
      }

      /* Lightbox Modal on Phones */
      #ambitn-gallery-root .lightbox-top-bar {
        padding: 10px 14px !important;
      }
      #ambitn-gallery-root .lightbox-counter {
        font-size: 0.78rem !important;
        padding: 4px 10px !important;
      }
      #ambitn-gallery-root .lightbox-hd-tag {
        font-size: 0.68rem !important;
        padding: 2px 7px !important;
      }
      #ambitn-gallery-root .lightbox-control-btn {
        width: 36px !important;
        height: 36px !important;
      }
      #ambitn-gallery-root .lightbox-main-stage {
        padding: 8px 12px !important;
      }
      #ambitn-gallery-root .lightbox-main-img {
        max-height: 70vh !important;
        max-width: 96vw !important;
        border-radius: 8px !important;
      }
      #ambitn-gallery-root .lightbox-nav-arrow {
        width: 40px !important;
        height: 40px !important;
        background: rgba(8, 15, 30, 0.75) !important;
      }
      #ambitn-gallery-root .lightbox-nav-arrow.prev { left: 6px !important; }
      #ambitn-gallery-root .lightbox-nav-arrow.next { right: 6px !important; }
      #ambitn-gallery-root .lightbox-bottom-bar {
        padding: 8px 12px 14px 12px !important;
      }
      #ambitn-gallery-root .lightbox-caption {
        font-size: 0.8rem !important;
        line-height: 1.35 !important;
        -webkit-line-clamp: 2 !important;
        display: -webkit-box !important;
        -webkit-box-orient: vertical !important;
        overflow: hidden !important;
      }
      #ambitn-gallery-root .lightbox-filmstrip-wrapper {
        display: none !important;
      }
    }

    @media (max-width: 400px) {
      #ambitn-gallery-root .featured-hero-carousel,
      #ambitn-gallery-root .hero-slides-wrapper,
      #ambitn-gallery-root .hero-slide-item {
        min-height: 510px !important;
      }
      #ambitn-gallery-root .hero-slide-title {
        font-size: 1.2rem !important;
      }
      #ambitn-gallery-root .masonry-gallery-grid {
        grid-template-columns: repeat(2, 1fr) !important;
        gap: 8px !important;
      }
    }
"""

with open('wix-embed-section.html', 'r', encoding='utf-8') as f:
    wix = f.read()

# Replace mobile section in wix
style_end = wix.find('</style>')
mq_start = wix.find('/* ========================================================\n       PERFECT WIX MOBILE PHONE STYLES')
if mq_start == -1:
    mq_start = wix.find('@media (max-width: 1024px)')

if mq_start != -1:
    wix = wix[:mq_start] + wix_mobile_css + "\n  " + wix[style_end:]

with open('wix-embed-section.html', 'w', encoding='utf-8') as f:
    f.write(wix)
print("Updated wix-embed-section.html with scoped mobile styles!")

print("=== ALL MOBILE STYLES APPLIED SUCCESSFULLY ===")

