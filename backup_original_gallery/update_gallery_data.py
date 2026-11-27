import json

# Load molecular oncology photos
with open('assets/mo_photos.json', 'r', encoding='utf-8') as f:
    mo_photos = json.load(f)

# Load tambicon photos
with open('assets/tambicon_photos.json', 'r', encoding='utf-8') as f:
    tambicon_photos = json.load(f)

# Load pedigree photos from existing backup
with open('backup_original_gallery/original_extracted_data.json', 'r', encoding='utf-8') as f:
    pedigree_data = json.load(f)
pedigree_photos = pedigree_data['originalEvent']['photos']

albums = [
    {
        'id': 'tambicon-2026',
        'title': '3rd TN State AMBI Conference (TAMBICON 2026)',
        'shortTitle': 'TAMBICON 2026',
        'year': 2026,
        'category': 'Conferences',
        'categoryLabel': 'State Conference',
        'date': '26th – 28th October 2026',
        'location': 'Madras Medical College, Chennai',
        'organizer': 'Institute of Biochemistry',
        'description': 'The 3rd Tamil Nadu State AMBI Conference (TAMBICON 2026) hosted at Madras Medical College, Chennai by the Institute of Biochemistry. Highlighting advanced symposiums on LCMS, ABG, ISO Certification, and Artificial Intelligence.',
        'coverImage': 'assets/tambicon-2026/tambicon-2026-01.jpeg',
        'driveUrl': 'https://www.ambitn.org',
        'badge': 'State Conference',
        'photoCount': len(tambicon_photos),
        'photos': tambicon_photos
    },
    {
        'id': 'molecular-oncology-2026',
        'title': 'Molecular Oncology: Translating Genomics into Clinical Medicine',
        'shortTitle': 'Molecular Oncology Workshop',
        'year': 2026,
        'category': 'Workshops',
        'categoryLabel': 'CME & Hands-on Workshop',
        'date': '29th & 30th October 2026',
        'location': 'Department of Biochemistry, Thanjavur Medical College',
        'organizer': 'Department of Biochemistry, TMC & AMBI TN Chapter',
        'description': 'CME-cum-hands-on workshop on "Molecular Oncology – Translating Genomics into Clinical Medicine" successfully conducted at the Department of Biochemistry, Thanjavur Medical College.',
        'coverImage': 'assets/molecular-oncology-2026/valedictory-delegates-group.jpg',
        'driveUrl': 'https://drive.google.com/drive/folders/1izUIBqwPCqahDxVSKZdmlPk8nwkugz8g',
        'badge': 'Hands-on CME',
        'photoCount': len(mo_photos),
        'photos': mo_photos
    },
    {
        'id': 'pedigree-2025',
        'title': 'Pedigree 2025: Annual State Conference & Academic Symposium',
        'shortTitle': 'Pedigree 2025',
        'year': 2025,
        'category': 'Conferences',
        'categoryLabel': 'Annual Conference',
        'date': 'Annual State Meet 2025',
        'location': 'Tamil Nadu Chapter Assembly',
        'organizer': 'AMBI Tamil Nadu Chapter',
        'description': 'The flagship Annual State Conference and Academic Symposium of AMBI TN. A landmark gathering honoring research pioneers, clinical milestones, and the ongoing advancement of medical biochemistry education.',
        'coverImage': 'https://static.wixstatic.com/media/31c9e8_8f86feaa1bf34874b0be3395aafe5a7a~mv2.jpg/v1/fill/w_1920,h_1080,al_c,q_85,enc_avif,quality_auto/31c9e8_8f86feaa1bf34874b0be3395aafe5a7a~mv2.jpg',
        'driveUrl': 'https://drive.google.com/drive/folders/1izUIBqwPCqahDxVSKZdmlPk8nwkugz8g',
        'badge': 'Annual Conference',
        'photoCount': len(pedigree_photos),
        'photos': pedigree_photos
    }
]

master_data = {
    'site': {
        'name': 'AMBI Tamil Nadu Chapter',
        'tagline': 'Association of Medical Biochemists of India',
        'title': 'Event Gallery',
        'subtitle': 'Moments. Memories. Milestones.',
        'description': 'Celebrating the academic journey, achievements and unforgettable moments of AMBI Tamil Nadu.'
    },
    'categories': ['All Albums', 'Conferences', 'Workshops', 'Academic Events', 'Other Activities'],
    'years': ['All Years', 2026, 2025],
    'albums': albums
}

js_content = '/**\n * AMBI TN - Event Gallery Master Data\n */\nconst AMBI_GALLERY_DATA = ' + json.dumps(master_data, indent=2) + ';\n\nif (typeof module !== "undefined" && module.exports) {\n  module.exports = AMBI_GALLERY_DATA;\n}\n'

with open('gallery-data.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

print(f'Successfully updated gallery-data.js with {len(albums)} albums:')
for a in albums:
    print(f" - {a['title']}: {len(a['photos'])} photos")
