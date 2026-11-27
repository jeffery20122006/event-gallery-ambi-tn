import json, subprocess, os

print("=== Adding BIOMATRIX '26 to Gallery ===")

with open('assets/cloud_url_cache.json', 'r', encoding='utf-8') as f:
    cache = json.load(f)

photo_details = [
    {
        "id": "biomatrix-2026-p01",
        "title": "Grand Faculty & Organizing Committee Group Photograph",
        "caption": "Grand Faculty, Dignitaries & Organizing Committee Commemorative Group Photograph – BIOMATRIX '26, Government Medical College, Karur",
        "url": cache["assets/biomatrix-2026/biomatrix-web-01.jpg"],
        "thumb": cache["assets/biomatrix-2026/biomatrix-thumb-01.jpg"],
        "width": 1500,
        "height": 500
    },
    {
        "id": "biomatrix-2026-p02",
        "title": "Inaugural Ceremony & Dignitaries on Dais",
        "caption": "Inaugural Ceremony & Dignitaries on Dais – Department of Biochemistry, Government Medical College, Karur",
        "url": cache["assets/biomatrix-2026/biomatrix-web-02.jpg"],
        "thumb": cache["assets/biomatrix-2026/biomatrix-thumb-02.jpg"],
        "width": 800,
        "height": 800
    },
    {
        "id": "biomatrix-2026-p03",
        "title": "Welcome Address by Organizing Chairman Prof. Dr. N. Santhi",
        "caption": "Welcome Address & Presidential Remarks by Organizing Chairman Prof. Dr. N. Santhi (HOD, Biochemistry)",
        "url": cache["assets/biomatrix-2026/biomatrix-web-03.jpg"],
        "thumb": cache["assets/biomatrix-2026/biomatrix-thumb-03.jpg"],
        "width": 800,
        "height": 800
    },
    {
        "id": "biomatrix-2026-p04",
        "title": "Keynote Address on Molecular Diagnostics",
        "caption": "Keynote Lecture on Connecting the Molecular Dots in Clinical Laboratory Medicine",
        "url": cache["assets/biomatrix-2026/biomatrix-web-04.jpg"],
        "thumb": cache["assets/biomatrix-2026/biomatrix-thumb-04.jpg"],
        "width": 800,
        "height": 800
    },
    {
        "id": "biomatrix-2026-p05",
        "title": "Scientific Lecture on Precision Medicine & Biomarkers",
        "caption": "Scientific Session on Precision Diagnostics, Therapeutic Drug Monitoring & Genomic Biomarkers",
        "url": cache["assets/biomatrix-2026/biomatrix-web-05.jpg"],
        "thumb": cache["assets/biomatrix-2026/biomatrix-thumb-05.jpg"],
        "width": 800,
        "height": 800
    },
    {
        "id": "biomatrix-2026-p06",
        "title": "Organizing Secretary Address & Academic Presentation",
        "caption": "Organizing Secretary Dr. R. Kalaiselvi presenting Academic Highlights & Symposium Objectives",
        "url": cache["assets/biomatrix-2026/biomatrix-web-06.jpg"],
        "thumb": cache["assets/biomatrix-2026/biomatrix-thumb-06.jpg"],
        "width": 800,
        "height": 800
    },
    {
        "id": "biomatrix-2026-p07",
        "title": "Plenary Discussion & Valedictory Remarks",
        "caption": "Faculty Plenary Address, Interactive Academic Exchange with Postgraduates & Concluding Remarks",
        "url": cache["assets/biomatrix-2026/biomatrix-web-07.jpg"],
        "thumb": cache["assets/biomatrix-2026/biomatrix-thumb-07.jpg"],
        "width": 800,
        "height": 800
    },
    {
        "id": "biomatrix-2026-p08",
        "title": "Official CME Poster – BIOMATRIX '26",
        "caption": "Official State-Level CME Poster – BIOMATRIX '26: Connecting the Molecular Dots (Accredited with 2 TNMC Credit Hours & 5 TN Dr. M.G.R. Medical University Credit Points)",
        "url": cache["assets/biomatrix-2026/biomatrix-web-08.jpg"],
        "thumb": cache["assets/biomatrix-2026/biomatrix-thumb-08.jpg"],
        "width": 399,
        "height": 562
    },
    {
        "id": "biomatrix-2026-p09",
        "title": "Complete Conference Highlights & Composite Photographic Reel",
        "caption": "Comprehensive Photographic Montage Reel – Highlights of BIOMATRIX '26, Government Medical College, Karur",
        "url": cache["assets/biomatrix-2026/biomatrix-web-09.jpg"],
        "thumb": cache["assets/biomatrix-2026/biomatrix-thumb-09.jpg"],
        "width": 1024,
        "height": 1016
    }
]

biomatrix_album = {
    "id": "biomatrix-2026",
    "title": "BIOMATRIX '26: Connecting the Molecular Dots",
    "shortTitle": "BIOMATRIX '26",
    "year": 2026,
    "category": "Academic Events",
    "categoryLabel": "State Level CME",
    "date": "26th November 2026",
    "location": "Auditorium, Government Medical College, Karur",
    "organizer": "Department of Biochemistry, Government Medical College, Karur",
    "description": "State-level CME on 'BIOMATRIX '26 – Connecting the Molecular Dots', presented by the Department of Biochemistry, Government Medical College, Karur in association with AMBI TN. Presided by Dean Prof. Dr. M. Bharathi Mohan, Organising Chairman Prof. Dr. N. Santhi (HOD, Biochemistry) and Organising Secretary Dr. R. Kalaiselvi. Accredited with 2 TNMC Credit Hours & 5 TN Dr. M.G.R. Medical University Credit Points.",
    "coverImage": cache["assets/biomatrix-2026/biomatrix-web-01.jpg"],
    "driveUrl": "https://www.ambitn.org",
    "badge": "State Level CME",
    "photoCount": len(photo_details),
    "photos": photo_details
}

# 1. Update gallery-data.js
with open('gallery-data.js', 'r', encoding='utf-8') as f:
    raw_js = f.read()

s = raw_js.find('{')
e = raw_js.rfind('};') + 1
master_data = json.loads(raw_js[s:e])

# Remove if already exists
master_data['albums'] = [a for a in master_data['albums'] if a['id'] != 'biomatrix-2026']

# Insert at index 0 as the newest 2026 event
master_data['albums'].insert(0, biomatrix_album)

new_js = "/**\n * AMBI TN - Event Gallery Master Data (Cloud CDN Powered)\n */\nconst AMBI_GALLERY_DATA = " + json.dumps(master_data, indent=2) + ";\n\nif (typeof module !== \"undefined\" && module.exports) {\n  module.exports = AMBI_GALLERY_DATA;\n}\n"

with open('gallery-data.js', 'w', encoding='utf-8') as f:
    f.write(new_js)
print("Updated gallery-data.js with BIOMATRIX '26!")

# 2. Update index.html
master_json_str = json.dumps(master_data, indent=2)

with open('index.html', 'r', encoding='utf-8') as f:
    idx_content = f.read()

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

# Verify JS syntax
for fn in ['index.html', 'wix-embed-section.html']:
    with open(fn, 'r', encoding='utf-8') as f:
        t = f.read()
    start_s = t.rfind('<script>')
    end_s = t.rfind('</script>')
    js_code = t[start_s + 8:end_s]
    with open('test_eval.js', 'w', encoding='utf-8') as out:
        out.write(js_code)
    res = subprocess.run(['node', '--check', 'test_eval.js'], capture_output=True, text=True)
    print(fn, 'Node syntax returncode:', res.returncode, 'stderr:', res.stderr.strip())

if os.path.exists('test_eval.js'):
    os.remove('test_eval.js')

print(f"Total Albums in Gallery: {len(master_data['albums'])}")
total_photos = sum(a['photoCount'] for a in master_data['albums'])
print(f"Total Photos in Gallery: {total_photos}")

print("=== BIOMATRIX '26 ADDED AND VERIFIED ===")
