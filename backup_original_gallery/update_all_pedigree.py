import json, os

# 1. Load optimized photos
with open('assets/pedigree_optimized_photos.json', 'r', encoding='utf-8') as f:
    pedigree_photos = json.load(f)

# 2. Update gallery-data.js
with open('gallery-data.js', 'r', encoding='utf-8') as f:
    raw_js = f.read()

start = raw_js.find('{')
end = raw_js.rfind('};') + 1
data = json.loads(raw_js[start:end])

# Update pedigree album in data
for a in data['albums']:
    if a['id'] == 'pedigree-2025':
        a['coverImage'] = 'assets/pedigree-2025/pedigree-web-01.jpg'
        a['photoCount'] = len(pedigree_photos)
        a['photos'] = pedigree_photos

new_js = '/**\n * AMBI TN - Event Gallery Master Data\n */\nconst AMBI_GALLERY_DATA = ' + json.dumps(data, indent=2) + ';\n\nif (typeof module !== "undefined" && module.exports) {\n  module.exports = AMBI_GALLERY_DATA;\n}\n'

with open('gallery-data.js', 'w', encoding='utf-8') as f:
    f.write(new_js)
print('Updated gallery-data.js with local Pedigree photos!')

# 3. Update index.html and wix-embed-section.html
new_embedded_data_str = json.dumps(data, indent=2)

for fname in ['index.html', 'wix-embed-section.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        html = f.read()

    # Replace embedded data fallback
    start_d = html.find('const data = (typeof AMBI_GALLERY_DATA')
    if start_d != -1:
        # find the '{' that starts the JSON object
        json_start = html.find('{', start_d)
        # find matching closing brace
        brace_count = 0
        json_end = -1
        for i in range(json_start, len(html)):
            if html[i] == '{': brace_count += 1
            elif html[i] == '}':
                brace_count -= 1
                if brace_count == 0:
                    json_end = i + 1
                    break
        if json_end != -1:
            html = html[:json_start] + new_embedded_data_str + html[json_end:]

    # Improve img CSS so alt text doesn't overflow or clash
    if 'color: transparent;' not in html:
        html = html.replace('.album-card-img {', '.album-card-img {\n      color: transparent;\n      background: #0d1628;')

    with open(fname, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Updated {fname} with local Pedigree photos and robust image styling!')
