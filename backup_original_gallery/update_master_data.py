import json

with open('assets/mo_photos.json', 'r', encoding='utf-8') as f:
    mo_photos = json.load(f)

# Read existing pedigree photos
with open('backup_original_gallery/original_extracted_data.json', 'r', encoding='utf-8') as f:
    orig = json.load(f)

pedigree_photos = []
for idx, p in enumerate(orig['originalEvent']['photos']):
    pedigree_photos.append({
        "id": f"pedigree-2025-{idx+1:02d}",
        "url": p['url'],
        "thumb": f"{p['url']}/v1/fill/w_800,h_533,al_c,q_85,enc_auto/{p['file']}",
        "caption": f"Pedigree 2025 - Curated Conference Moment #{idx+1}",
        "width": p.get('width', 6000),
        "height": p.get('height', 4000)
    })

data = {
    "albums": [
        {
            "id": "molecular-oncology-2026",
            "title": "Molecular Oncology: Translating Genomics into Clinical Medicine",
            "shortTitle": "Molecular Oncology Workshop",
            "year": 2026,
            "category": "Workshops",
            "categoryLabel": "CME & Hands-on Workshop",
            "date": "29th & 30th October 2026",
            "location": "Department of Biochemistry, Thanjavur Medical College",
            "coverImage": "./assets/molecular-oncology-2026/hands-on-lab-training.jpg",
            "description": "CME-cum-hands-on workshop on “Molecular Oncology – Translating Genomics into Clinical Medicine” successfully conducted on 29th and 30th October 2026 at the Department of Biochemistry, Thanjavur Medical College.",
            "driveUrl": "https://drive.google.com/drive/folders/1izUIBqwPCqahDxVSKZdmlPk8nwkugz8g?usp=sharing",
            "isFeatured": True,
            "photos": mo_photos
        },
        {
            "id": "pedigree-2025",
            "title": "Pedigree 2025",
            "shortTitle": "Pedigree 2025",
            "year": 2025,
            "category": "Conferences",
            "categoryLabel": "State Conference",
            "date": "February 2025",
            "location": "Tamil Nadu, India",
            "coverImage": "https://static.wixstatic.com/media/07059e_b54ae7ec9d92425aaf8dfa80e5bbfd76~mv2.jpg/v1/fill/w_900,h_600,al_c,q_85,enc_auto/07059e_b54ae7ec9d92425aaf8dfa80e5bbfd76~mv2.jpg",
            "description": "Annual State Conference & Academic Symposium of the Association of Medical Biochemists of India (AMBI) Tamil Nadu Chapter. Bringing together leading biochemists, medical educators, clinicians, and postgraduate scholars across the state.",
            "driveUrl": "https://drive.google.com/drive/folders/1izUIBqwPCqahDxVSKZdmlPk8nwkugz8g?usp=sharing",
            "isFeatured": True,
            "photos": pedigree_photos
        }
    ]
}

js_content = f"""/**
 * AMBI TN - Event Gallery Master Data
 * Easily add new albums and photos here.
 */
const AMBI_GALLERY_DATA = {json.dumps(data, indent=2)};

if (typeof module !== 'undefined' && module.exports) {{
  module.exports = AMBI_GALLERY_DATA;
}}
"""

with open('gallery-data.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

print(f"Updated gallery-data.js with {len(data['albums'])} albums:")
for a in data['albums']:
    print(f" - {a['title']} ({len(a['photos'])} photos)")
