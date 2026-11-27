import os, json, time, urllib.request, shutil
from PIL import Image, ImageEnhance, ImageFilter

print("=== Processing Biomatrix '26 Event Photos ===")

raw_img_path = r'C:/Users/Jeffery/.gemini/antigravity/brain/b06f211c-fc5d-4bbf-b545-cad6a4595230/.user_uploaded/media_1795753015667_c9258888.jpg'
poster_path = r'C:/Users/Jeffery/OneDrive/Desktop/AMBI TN/amb yn/biomatrix-26-poster.jpg'
target_dir = 'assets/biomatrix-2026'
os.makedirs(target_dir, exist_ok=True)

im = Image.open(raw_img_path).convert('RGB')

# Define bounding boxes for the 7 individual panels
# Tier 1 (y: 3 to 167)
box_p1 = (4, 3, 170, 167)      # Top left: Dais with dignitaries & speaker
box_p2 = (174, 3, 338, 167)    # Top mid: Faculty speaker at podium
box_p3 = (341, 3, 506, 167)    # Top right: Speaker with slide

# Tier 2 (y: 171 to 335)
box_p4 = (4, 171, 506, 335)    # Middle: Wide group photo with balloon arch

# Tier 3 (y: 339 to 503)
box_p5 = (4, 339, 168, 503)    # Bottom left: Speaker in yellow saree with slide
box_p6 = (172, 339, 337, 503)  # Bottom mid: Speaker with BIOMA letter blocks
box_p7 = (340, 339, 506, 503)  # Bottom right: Speaker addressing assembly

crops = [
    ("biomatrix-web-01.jpg", "biomatrix-thumb-01.jpg", box_p4, (1500, 500)),   # Group photo
    ("biomatrix-web-02.jpg", "biomatrix-thumb-02.jpg", box_p1, (800, 800)),    # Dais
    ("biomatrix-web-03.jpg", "biomatrix-thumb-03.jpg", box_p2, (800, 800)),    # Speaker 1
    ("biomatrix-web-04.jpg", "biomatrix-thumb-04.jpg", box_p3, (800, 800)),    # Speaker 2
    ("biomatrix-web-05.jpg", "biomatrix-thumb-05.jpg", box_p5, (800, 800)),    # Speaker 3
    ("biomatrix-web-06.jpg", "biomatrix-thumb-06.jpg", box_p6, (800, 800)),    # Speaker 4 (BIOMA)
    ("biomatrix-web-07.jpg", "biomatrix-thumb-07.jpg", box_p7, (800, 800)),    # Speaker 5
]

for web_name, thumb_name, box, target_size in crops:
    cropped = im.crop(box)
    # Upscale with Lanczos for smooth clarity
    upscaled = cropped.resize(target_size, Image.Resampling.LANCZOS)
    # Slight unsharp mask for crisp presentation
    enhanced = upscaled.filter(ImageFilter.UnsharpMask(radius=1.2, percent=120, threshold=3))
    
    web_p = os.path.join(target_dir, web_name)
    thumb_p = os.path.join(target_dir, thumb_name)
    
    enhanced.save(web_p, 'JPEG', quality=90, optimize=True)
    # Thumb: 600x400 or proportional
    th = enhanced.copy()
    th.thumbnail((600, 400), Image.Resampling.LANCZOS)
    th.save(thumb_p, 'JPEG', quality=82, optimize=True)

# 8. Poster
poster_im = Image.open(poster_path).convert('RGB')
poster_web = os.path.join(target_dir, 'biomatrix-web-08.jpg')
poster_thumb = os.path.join(target_dir, 'biomatrix-thumb-08.jpg')
poster_im.save(poster_web, 'JPEG', quality=92, optimize=True)
p_th = poster_im.copy()
p_th.thumbnail((400, 600), Image.Resampling.LANCZOS)
p_th.save(poster_thumb, 'JPEG', quality=82, optimize=True)

# 9. Full Composite Collage
collage_web = os.path.join(target_dir, 'biomatrix-web-09.jpg')
collage_thumb = os.path.join(target_dir, 'biomatrix-thumb-09.jpg')
im.resize((1024, 1016), Image.Resampling.LANCZOS).save(collage_web, 'JPEG', quality=90, optimize=True)
c_th = im.copy()
c_th.thumbnail((600, 600), Image.Resampling.LANCZOS)
c_th.save(collage_thumb, 'JPEG', quality=82, optimize=True)

print("All 9 web images and 9 thumbnails generated successfully!")

# Upload to Catbox CDN
boundary = '----WebKitFormBoundary7MA4YWxkTrZu0gW'

def upload_file(file_path):
    with open(file_path, 'rb') as f:
        file_bytes = f.read()

    fname = os.path.basename(file_path)
    body = (
        b'--' + boundary.encode() + b'\r\n'
        b'Content-Disposition: form-data; name="reqtype"\r\n\r\n'
        b'fileupload\r\n'
        b'--' + boundary.encode() + b'\r\n'
        b'Content-Disposition: form-data; name="fileToUpload"; filename="' + fname.encode() + b'"\r\n'
        b'Content-Type: image/jpeg\r\n\r\n' +
        file_bytes + b'\r\n'
        b'--' + boundary.encode() + b'--\r\n'
    )

    req = urllib.request.Request('https://catbox.moe/user/api.php', data=body, headers={
        'Content-Type': f'multipart/form-data; boundary={boundary}',
        'User-Agent': 'Mozilla/5.0'
    })

    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                res = resp.read().decode('utf-8').strip()
                if res.startswith('https://'):
                    return res
        except Exception as e:
            print(f'Retry {attempt+1} for {fname}: {e}')
            time.sleep(1.5)
    return None

cache_file = 'assets/cloud_url_cache.json'
cloud_cache = {}
if os.path.exists(cache_file):
    try:
        with open(cache_file, 'r', encoding='utf-8') as cf:
            cloud_cache = json.load(cf)
    except:
        pass

biomatrix_files = sorted([os.path.join(target_dir, f).replace('\\', '/') for f in os.listdir(target_dir) if f.startswith('biomatrix-')])

print(f"Total Biomatrix files to upload: {len(biomatrix_files)}")

for i, fpath in enumerate(biomatrix_files):
    if fpath in cloud_cache:
        print(f"[{i+1}/{len(biomatrix_files)}] Cached: {fpath} -> {cloud_cache[fpath]}")
        continue
    
    print(f"[{i+1}/{len(biomatrix_files)}] Uploading {fpath}...")
    url = upload_file(fpath)
    if url:
        cloud_cache[fpath] = url
        print(f" -> OK: {url}")
        with open(cache_file, 'w', encoding='utf-8') as cf:
            json.dump(cloud_cache, cf, indent=2)
    else:
        print(f" -> FAILED: {fpath}")

print("Upload loop finished!")
