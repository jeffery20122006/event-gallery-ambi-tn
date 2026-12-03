import zipfile, os, json, urllib.request, subprocess
from PIL import Image, ImageOps

print("=== Processing & Adding KAPV BIO CME 02.12.2026 to Gallery ===")

zpath = r'C:\Users\Jeffery\.gemini\antigravity\brain\b06f211c-fc5d-4bbf-b545-cad6a4595230\.user_uploaded\media_1796282213244_0ad6af4d.zip'
out_dir = 'assets/kapv-bio-cme-2026'
os.makedirs(out_dir, exist_ok=True)

with zipfile.ZipFile(zpath, 'r') as z:
    z.extractall(out_dir)

files = sorted([f for f in os.listdir(out_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png')) and not f.startswith('kapv-')])
print(f"Extracted {len(files)} images")

with open('assets/cloud_url_cache.json', 'r', encoding='utf-8') as f:
    cache = json.load(f)

def upload_catbox(filepath):
    boundary = '----WebKitFormBoundary7MA4YWxkTrZu0gW'
    filename = os.path.basename(filepath)
    with open(filepath, 'rb') as f:
        file_data = f.read()
    body = (
        f'--{boundary}\r\n'
        f'Content-Disposition: form-data; name="reqtype"\r\n\r\n'
        f'fileupload\r\n'
        f'--{boundary}\r\n'
        f'Content-Disposition: form-data; name="fileToUpload"; filename="{filename}"\r\n'
        f'Content-Type: image/jpeg\r\n\r\n'
    ).encode('utf-8') + file_data + f'\r\n--{boundary}--\r\n'.encode('utf-8')
    req = urllib.request.Request('https://catbox.moe/user/api.php', data=body)
    req.add_header('Content-Type', f'multipart/form-data; boundary={boundary}')
    req.add_header('User-Agent', 'Mozilla/5.0')
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode('utf-8').strip()

photo_details = []
for idx, fname in enumerate(files, 1):
    src = os.path.join(out_dir, fname)
    img = Image.open(src)
    img = ImageOps.exif_transpose(img).convert('RGB')
    
    web_img = img.copy()
    web_img.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
    web_path = f'{out_dir}/kapv-web-{idx:02d}.jpg'
    web_img.save(web_path, 'JPEG', quality=88, optimize=True)
    w, h = web_img.size
    
    thumb_img = img.copy()
    thumb_img.thumbnail((500, 500), Image.Resampling.LANCZOS)
    thumb_path = f'{out_dir}/kapv-thumb-{idx:02d}.jpg'
    thumb_img.save(thumb_path, 'JPEG', quality=82, optimize=True)
    
    if web_path not in cache:
        cache[web_path] = upload_catbox(web_path)
    if thumb_path not in cache:
        cache[thumb_path] = upload_catbox(thumb_path)
        
    print(f"  [{idx:02d}/{len(files)}] {w}x{h} -> {cache[web_path]}")
    photo_details.append({
        "id": f"kapv-bio-cme-2026-p{idx:02d}",
        "title": f"KAPV BIO CME 2026 – Event Highlight {idx}",
        "caption": f"KAPV BIO CME 02.12.2026 – Academic Sessions & Highlights (Photo {idx})",
        "url": cache[web_path],
        "thumb": cache[thumb_path],
        "width": w,
        "height": h
    })

with open('assets/cloud_url_cache.json', 'w', encoding='utf-8') as f:
    json.dump(cache, f, indent=2)

kapv_album = {
    "id": "kapv-bio-cme-2026",
    "title": "KAPV BIO CME 2026",
    "shortTitle": "KAPV BIO CME '26",
    "year": 2026,
    "category": "Academic Events",
    "categoryLabel": "State Level CME",
    "date": "2nd December 2026",
    "location": "K.A.P. Viswanatham Government Medical College, Tiruchirappalli",
    "organizer": "Department of Biochemistry, KAPVGMC & AMBI TN",
    "description": "State-level CME 'KAPV BIO CME 2026' held on 02.12.2026 at K.A.P. Viswanatham Government Medical College, Tiruchirappalli in association with AMBI Tamil Nadu Chapter.",
    "coverImage": photo_details[0]["url"],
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

master_data['albums'] = [a for a in master_data['albums'] if a['id'] != 'kapv-bio-cme-2026']
master_data['albums'].insert(0, kapv_album)

new_js = "/**\n * AMBI TN - Event Gallery Master Data (Cloud CDN Powered)\n */\nconst AMBI_GALLERY_DATA = " + json.dumps(master_data, indent=2) + ";\n\nif (typeof module !== \"undefined\" && module.exports) {\n  module.exports = AMBI_GALLERY_DATA;\n}\n"
with open('gallery-data.js', 'w', encoding='utf-8') as f:
    f.write(new_js)
print("Updated gallery-data.js!")

# 2. Update index.html & wix-embed-section.html
master_json_str = json.dumps(master_data, indent=2)

with open('index.html', 'r', encoding='utf-8') as f:
    idx_content = f.read()

start_tag = "const data = (typeof AMBI_GALLERY_DATA !== 'undefined') ? AMBI_GALLERY_DATA : {"
start_idx = idx_content.find(start_tag)
if start_idx == -1:
    raise ValueError("Could not find start_tag in index.html")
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
idx_content = idx_content[:brace_open] + master_json_str + idx_content[brace_close:]
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(idx_content)
print("Updated index.html!")

with open('wix-embed-section.html', 'r', encoding='utf-8') as f:
    wix_content = f.read()

start_var = wix_content.find('const galleryData =')
if start_var == -1:
    raise ValueError("Could not find 'const galleryData =' in wix-embed-section.html")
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
wix_content = wix_content[:brace_open] + master_json_str + wix_content[brace_close:]
with open('wix-embed-section.html', 'w', encoding='utf-8') as f:
    f.write(wix_content)
print("Updated wix-embed-section.html!")

total_photos = sum(a.get('photoCount', len(a.get('photos', []))) for a in master_data['albums'])
print(f"Total Albums: {len(master_data['albums'])}, Total Photos: {total_photos}")
