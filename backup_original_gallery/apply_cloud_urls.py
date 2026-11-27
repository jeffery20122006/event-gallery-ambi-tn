import json, re

with open('assets/cloud_url_cache.json', 'r', encoding='utf-8') as f:
    cache = json.load(f)

# Normalize cache keys (both with and without ./ and with backslashes)
normalized_cache = {}
for k, v in cache.items():
    clean_k = k.replace('\\', '/').lstrip('./')
    normalized_cache[clean_k] = v
    normalized_cache['assets/' + clean_k.split('assets/')[-1]] = v

print(f"Loaded {len(normalized_cache)} normalized cache mappings.")

def replace_with_cloud(path):
    if not path:
        return path
    if path.startswith('http'):
        return path
    clean = path.replace('\\', '/').lstrip('./')
    if clean in normalized_cache:
        return normalized_cache[clean]
    assets_key = 'assets/' + clean.split('assets/')[-1]
    if assets_key in normalized_cache:
        return normalized_cache[assets_key]
    print(f"Warning: No cloud URL found for: {path}")
    return path

# 1. Update gallery-data.js
with open('gallery-data.js', 'r', encoding='utf-8') as f:
    js_raw = f.read()

start = js_raw.find('{')
end = js_raw.rfind('};') + 1
data = json.loads(js_raw[start:end])

for album in data['albums']:
    album['coverImage'] = replace_with_cloud(album['coverImage'])
    for p in album['photos']:
        p['url'] = replace_with_cloud(p['url'])
        if 'thumb' in p:
            p['thumb'] = replace_with_cloud(p['thumb'])

new_data_json = json.dumps(data, indent=2)

new_js = '/**\n * AMBI TN - Event Gallery Master Data (Cloud CDN Powered)\n */\nconst AMBI_GALLERY_DATA = ' + new_data_json + ';\n\nif (typeof module !== "undefined" && module.exports) {\n  module.exports = AMBI_GALLERY_DATA;\n}\n'

with open('gallery-data.js', 'w', encoding='utf-8') as f:
    f.write(new_js)
print("Updated gallery-data.js with Cloud CDN URLs!")

# 2. Update wix-embed-section.html
with open('wix-embed-section.html', 'r', encoding='utf-8') as f:
    wix = f.read()

start_var = wix.find('const galleryData =')
obj_start = wix.find('{', start_var)
brace_count = 0
obj_end = -1
for i in range(obj_start, len(wix)):
    if wix[i] == '{': brace_count += 1
    elif wix[i] == '}':
        brace_count -= 1
        if brace_count == 0:
            obj_end = i + 1
            break

wix_new = wix[:obj_start] + new_data_json + wix[obj_end:]
with open('wix-embed-section.html', 'w', encoding='utf-8') as f:
    f.write(wix_new)
print("Updated wix-embed-section.html with Cloud CDN URLs!")

# 3. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    idx_html = f.read()

start_d = idx_html.find('const data = (typeof AMBI_GALLERY_DATA')
if start_d != -1:
    json_start = idx_html.find('{', start_d)
    brace_count = 0
    json_end = -1
    for i in range(json_start, len(idx_html)):
        if idx_html[i] == '{': brace_count += 1
        elif idx_html[i] == '}':
            brace_count -= 1
            if brace_count == 0:
                json_end = i + 1
                break
    if json_end != -1:
        idx_html = idx_html[:json_start] + new_data_json + idx_html[json_end:]
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(idx_html)
print("Updated index.html with Cloud CDN URLs!")
