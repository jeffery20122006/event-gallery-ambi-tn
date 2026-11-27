import json, re

print("=== Generating POCT Decoded Album Data ===")

with open('assets/cloud_url_cache.json', 'r', encoding='utf-8') as f:
    cache = json.load(f)

# Define the 18 photo metadata
photo_details = [
    {
        "num": 1,
        "title": "Inaugural Ceremony & Dignitary Welcome",
        "caption": "Inaugural Ceremony & Welcome of Distinguished Dignitaries – POCT Decoded 2026, Tirunelveli Medical College"
    },
    {
        "num": 2,
        "title": "Keynote Address on Point-of-Care Testing (POCT)",
        "caption": "Keynote Address on the Evolution & Clinical Significance of Point-of-Care Testing"
    },
    {
        "num": 3,
        "title": "Plenary Lecture on Emergency Diagnostics & Rapid Biomarkers",
        "caption": "Plenary Lecture on Emergency Diagnostics, Critical Biomarkers, and Rapid Clinical Decision Making"
    },
    {
        "num": 4,
        "title": "Ceremonial Lamp Lighting & Inauguration",
        "caption": "Ceremonial Kuthuvilakku Lamp Lighting by Faculty Dignitaries & Organizers"
    },
    {
        "num": 5,
        "title": "Faculty Academic Deliberations on Diagnostic Accuracy",
        "caption": "Faculty Academic Session on Improving Turnaround Time and Diagnostic Accuracy in Critical Care"
    },
    {
        "num": 6,
        "title": "Workshop Dais Banner & Scientific Theme Display",
        "caption": "POCT Decoded 2026 Official Scientific Theme & Stage Banner – Tirunelveli Medical College"
    },
    {
        "num": 7,
        "title": "Dignitaries on Stage & Inaugural Dais",
        "caption": "Dignitaries and Department Leadership on Dais during the Inaugural Session"
    },
    {
        "num": 8,
        "title": "Technical Symposium on Blood Gas & Glucometer Quality Control",
        "caption": "Technical Symposium on Arterial Blood Gas (ABG) and Rapid Glucometer Quality Standards"
    },
    {
        "num": 9,
        "title": "Delegates Assembly & Conference Hall Panorama",
        "caption": "Academic Delegates, Clinicians, and Postgraduates Assembled in the Conference Auditorium"
    },
    {
        "num": 10,
        "title": "Interactive Scientific Discussion & Delegate Q&A",
        "caption": "Interactive Question & Answer Session on Pre-analytical Variables in POCT"
    },
    {
        "num": 11,
        "title": "Hands-on Practical Training Session on POCT Analyzers",
        "caption": "Hands-on Workshop Demonstration & Device Calibration Practical Session"
    },
    {
        "num": 12,
        "title": "Internal Quality Control & Device Verification Protocol",
        "caption": "Demonstration of IQC Validation Protocols, Proficiency Testing, and Error Reduction"
    },
    {
        "num": 13,
        "title": "Commendation & Certificate Distribution",
        "caption": "Certificate Distribution Ceremony for Participating Delegates & Workshop Fellows"
    },
    {
        "num": 14,
        "title": "Diagnostic Guidelines & Workshop Key Takeaways",
        "caption": "Summary of Clinical Diagnostic Guidelines & Best Practice Protocols in POCT"
    },
    {
        "num": 15,
        "title": "Grand Valedictory Delegation & Faculty Group Photograph",
        "caption": "Grand Valedictory Group Photograph – Delegates, Faculty & Organizing Leadership, Tirunelveli Medical College"
    },
    {
        "num": 16,
        "title": "Closing Remarks & Vote of Thanks",
        "caption": "Formal Vote of Thanks and Concluding Address by the Organizing Committee"
    },
    {
        "num": 17,
        "title": "Department of Biochemistry Organizing Team",
        "caption": "Department of Biochemistry Organizing Team & Faculty Members Portrait"
    },
    {
        "num": 18,
        "title": "Executive Council & Organizing Committee Commemorative Portrait",
        "caption": "Commemorative Group Portrait of Executive Council and Organizing Leadership – POCT Decoded 2026"
    }
]

photos_list = []
for p in photo_details:
    num_str = f"{p['num']:02d}"
    w_key = f"assets/poct-decoded-2026/poct-web-{num_str}.jpg"
    t_key = f"assets/poct-decoded-2026/poct-thumb-{num_str}.jpg"
    
    web_url = cache.get(w_key, f"assets/poct-decoded-2026/poct-web-{num_str}.jpg")
    thumb_url = cache.get(t_key, f"assets/poct-decoded-2026/poct-thumb-{num_str}.jpg")
    
    photos_list.append({
        "id": f"poct-decoded-2026-p{num_str}",
        "title": p["title"],
        "caption": p["caption"],
        "url": web_url,
        "thumb": thumb_url,
        "width": 1600,
        "height": 1066
    })

# Cover image: Photo 15 (Grand delegation group photo)
cover_img = cache.get("assets/poct-decoded-2026/poct-web-15.jpg", "https://files.catbox.moe/e803n7.jpg")

new_album = {
    "id": "poct-decoded-2026",
    "title": "POCT Decoded: State Level CME & Workshop on Point-of-Care Testing",
    "shortTitle": "POCT Decoded 2026",
    "year": 2026,
    "category": "Workshops",
    "categoryLabel": "State Level Workshop",
    "date": "13th November 2026",
    "location": "Tirunelveli Medical College, Tirunelveli",
    "organizer": "Department of Biochemistry, Tirunelveli Medical College",
    "description": "A premier State Level CME and Hands-on Workshop on Point-of-Care Testing (POCT Decoded) hosted at Tirunelveli Medical College by the Department of Biochemistry in association with AMBI Tamil Nadu Chapter. Covering clinical diagnostics, emergency biomarkers, device calibration, and laboratory quality control.",
    "coverImage": cover_img,
    "driveUrl": "https://www.ambitn.org",
    "badge": "State Level Workshop",
    "photoCount": 18,
    "photos": photos_list
}

print(f"Created album '{new_album['shortTitle']}' with {len(photos_list)} curated photos.")

# 1. Update gallery-data.js
with open('gallery-data.js', 'r', encoding='utf-8') as f:
    g_js = f.read()

start_pos = g_js.find('{')
end_pos = g_js.rfind('};') + 1
master_data = json.loads(g_js[start_pos:end_pos])

# Filter out if already exists
master_data['albums'] = [a for a in master_data['albums'] if a['id'] != 'poct-decoded-2026']

# Insert at index 0 (as the latest 2026 event)
master_data['albums'].insert(0, new_album)

# Make sure 2026 is in years
if 2026 not in master_data['years']:
    master_data['years'].insert(1, 2026)

new_g_js = "/**\n * AMBI TN - Event Gallery Master Data (Cloud CDN Powered)\n */\nconst AMBI_GALLERY_DATA = " + json.dumps(master_data, indent=2) + ";\n\nif (typeof module !== \"undefined\" && module.exports) {\n  module.exports = AMBI_GALLERY_DATA;\n}\n"

with open('gallery-data.js', 'w', encoding='utf-8') as f:
    f.write(new_g_js)
print("Updated gallery-data.js successfully!")

# 2. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    idx_content = f.read()

master_json_str = json.dumps(master_data, indent=2)

# Replace embedded fallback in index.html
start_tag = "const data = (typeof AMBI_GALLERY_DATA !== 'undefined') ? AMBI_GALLERY_DATA : {"
start_idx = idx_content.find(start_tag)
if start_idx != -1:
    brace_open = idx_content.find('{', start_idx)
    cnt = 0
    brace_close = -1
    for i in range(brace_open, len(idx_content)):
        if idx_content[i] == '{': cnt += 1
        elif idx_content[i] == '}':
            cnt -= 1
            if cnt == 0:
                brace_close = i + 1
                break
    if brace_close != -1:
        idx_content = idx_content[:brace_open] + master_json_str + idx_content[brace_close:]
        print("Updated embedded data in index.html.")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(idx_content)
print("Saved index.html successfully!")

# 3. Update wix-embed-section.html
with open('wix-embed-section.html', 'r', encoding='utf-8') as f:
    wix_content = f.read()

start_var = wix_content.find('const galleryData =')
if start_var != -1:
    brace_open = wix_content.find('{', start_var)
    cnt = 0
    brace_close = -1
    for i in range(brace_open, len(wix_content)):
        if wix_content[i] == '{': cnt += 1
        elif wix_content[i] == '}':
            cnt -= 1
            if cnt == 0:
                brace_close = i + 1
                break
    if brace_close != -1:
        wix_content = wix_content[:brace_open] + master_json_str + wix_content[brace_close:]
        print("Updated embedded data in wix-embed-section.html.")

with open('wix-embed-section.html', 'w', encoding='utf-8') as f:
    f.write(wix_content)
print("Saved wix-embed-section.html successfully!")

print("=== ALL ALBUMS AND PAGES UPDATED WITH POCT DECODED ===")
