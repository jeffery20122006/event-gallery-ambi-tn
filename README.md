# AMBI TN - Premier Cinematic Event Gallery

A world-class, premium redesign of the **Association of Medical Biochemists of India – Tamil Nadu Chapter (AMBI TN) Event Gallery**. Built with a cinematic dark navy aesthetic, auto-sliding hero showcase, responsive masonry gallery, and full-screen lightbox.

---

## 🎨 Design System

- **Background Navy**: `#080F1E`
- **Surface Deep Blue**: `#111D35` / `#162544`
- **Cyan Accent**: `#00C8FF` (with glowing soft shadows)
- **Gold Accent**: `#F2B544` (AMBI TN academic prestige)
- **Typography**: `Outfit` (Modern UI) + `Playfair Display` (Editorial heading accents)

---

## 🏛️ Integrated Event Albums (99 Total High-Definition Photos)

1. **KAPV BIO CME 2026**
   - **Date**: 2nd December 2026
   - **Venue**: K.A.P. Viswanatham Government Medical College, Tiruchirappalli
   - **Organiser**: Department of Biochemistry, KAPVGMC & AMBI TN
   - **Photos**: 8 curated photos in [`assets/kapv-bio-cme-2026/`](assets/kapv-bio-cme-2026/) (High-res cloud CDN enabled)
   - **Action**: Direct link to Details & Registration ([ambitn.org](https://www.ambitn.org))

2. **BIOMATRIX '26 - CME ("Connecting the Molecular Dots")**
   - **Date**: 26th November 2026
   - **Venue**: Auditorium, Government Medical College, Karur
   - **Organiser**: Department of Biochemistry, Government Medical College, Karur & AMBI TN
   - **Accreditation**: 2 TNMC Credit Hours & 5 TN Dr. M.G.R. Medical University Credit Points
   - **Topics**: Molecular Diagnostics, Clinical Biochemistry, Point-of-Care Insights, Case Discussions
   - **Photos**: 9 curated photos in [`assets/biomatrix-2026/`](assets/biomatrix-2026/) (High-res cloud CDN enabled)
   - **Action**: Direct link to Details & Registration ([ambitn.org](https://www.ambitn.org))

2. **POCT Decoded 2026 (CME & Hands-on Workshop)**
   - **Date**: 13th November 2026
   - **Venue**: Tirunelveli Medical College, Tirunelveli
   - **Organiser**: Department of Biochemistry, Tirunelveli Medical College & AMBI TN
   - **Topics**: Point-of-Care Testing (POCT), Diagnostic Accuracy, Rapid Testing Technologies, Device Calibration, Quality Control
   - **Photos**: 18 curated photos in [`assets/poct-decoded-2026/`](assets/poct-decoded-2026/)
   - **Action**: Direct link to Details & Registration ([ambitn.org](https://www.ambitn.org))

3. **3rd TN State AMBI Conference (TAMBICON 2026)**
   - **Date**: 26/10/2026 – 28/10/2026
   - **Venue**: Madras Medical College (MMC), Chennai
   - **Organiser**: Institute of Biochemistry
   - **Topics**: LCMS, ABG, ISO Certification, AI in Diagnostic Medicine
   - **Photos**: 18 curated photos in [`assets/tambicon-2026/`](assets/tambicon-2026/)
   - **Action**: Direct link to Details & Registration ([ambitn.org](https://www.ambitn.org))

4. **Molecular Oncology Workshop 2026**
   - **Date**: 29th & 30th October 2026
   - **Venue**: Department of Biochemistry, Thanjavur Medical College
   - **Category**: CME-cum-Hands-on Workshop
   - **Photos**: 32 curated photos in [`assets/molecular-oncology-2026/`](assets/molecular-oncology-2026/)

5. **Pedigree 2025**
   - **Category**: Annual State Conference & Academic Symposium
   - **Photos**: 14 web-optimized photos in [`assets/pedigree-2025/`](assets/pedigree-2025/)
   - **Cloud Link**: Direct Google Drive folder

---

## ✨ Features & Capabilities

- **Automatic Sliding Hero Showcase**: Automatically rotates through all events every 5.5s with smart pause-on-hover, glassmorphic `<` and `>` arrow navigation, live counter badge (`01 / 04`), and indicator pills.
- **Full Mobile Phone Compatibility**:
  - Native touch-swipe gestures on the hero carousel (swipe left/right to change events).
  - Native touch-swipe on the full-screen lightbox (swipe left/right to browse photos).
  - Horizontal swipeable category chips (`All Albums`, `Conferences`, `Workshops`, `Academic Events`, `Other Activities`).
  - Dual-column masonry on phones and single-column on compact screens.
- **Smart Search & Filters**: Live search across event titles, venues, organizers, and scientific topics (*LCMS, ABG, ISO, AI, Genomics*).
- **Fullscreen Lightbox**: Includes keyboard arrow navigation (`←` / `→` / `Esc`), high-res photo download, fullscreen toggle, and captions.
- **Zero Framework Bloat**: 100% pure HTML5, CSS3, and vanilla JavaScript for lightning-fast performance and seamless embeddability in Wix Studio.

---

## 📁 Files Overview

| File | Purpose |
|------|---------|
| [`index.html`](index.html) | Standalone browser-ready gallery page. Open in Chrome, Safari, Edge, or mobile browsers. |
| [`wix-embed-section.html`](wix-embed-section.html) | Self-contained, scoped embed block for Wix Studio / Wix Editor HTML embed components. |
| [`gallery-data.js`](gallery-data.js) | Central JSON data file for easily adding new events, photos, descriptions, and links. |
| [`assets/`](assets/) | Local organized directories of all event photos, thumbnails, and covers. |
| [`backup_original_gallery/`](backup_original_gallery/) | Archives of the original Wix page HTML, raw extracted data, and migration scripts. |

---

## 🚀 How to Embed in Wix Studio

1. Open your site in **Wix Studio / Wix Editor**.
2. Navigate to your **Photo Gallery / Event Gallery** page.
3. In the left panel, click **+ Add Elements** &rarr; **Embed & Social** &rarr; **Embed HTML**.
4. Click **Enter Code** and paste the entire contents of [`wix-embed-section.html`](wix-embed-section.html).
5. Set container width to **100%** and adjust the section height as needed.
6. Click **Apply** and Preview.

---

## ➕ Adding Future Events

To add a new event in the future, simply open [`gallery-data.js`](gallery-data.js) and add a new entry to the `albums` array:

```javascript
{
  "id": "my-new-event-2027",
  "title": "Title of the Event",
  "shortTitle": "Short Title",
  "year": 2027,
  "category": "Conferences",
  "categoryLabel": "Annual Conference",
  "date": "15th – 17th March 2027",
  "location": "Venue Name, City",
  "organizer": "Organizing Institution",
  "description": "Short overview of the event...",
  "coverImage": "assets/my-new-event/cover.jpg",
  "driveUrl": "https://drive.google.com/...",
  "photoCount": 10,
  "photos": [
    {
      "id": "p01",
      "title": "Photo Title",
      "caption": "Photo Caption",
      "url": "assets/my-new-event/photo1.jpg",
      "thumb": "assets/my-new-event/thumb1.jpg"
    }
  ]
}
```
The gallery will automatically update the hero carousel, count badge, cards, and filters!
