import urllib.request, json, os, time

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

    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                res = resp.read().decode('utf-8').strip()
                if res.startswith('https://'):
                    return res
        except Exception as e:
            print(f'Retry {attempt+1} for {fname}: {e}')
            time.sleep(1)
    return None

# Load gallery-data.js
with open('gallery-data.js', 'r', encoding='utf-8') as f:
    js_raw = f.read()

start = js_raw.find('{')
end = js_raw.rfind('};') + 1
data = json.loads(js_raw[start:end])

# Map to store local -> cloud URL cache
cache_file = 'assets/cloud_url_cache.json'
cloud_cache = {}
if os.path.exists(cache_file):
    try:
        with open(cache_file, 'r', encoding='utf-8') as cf:
            cloud_cache = json.load(cf)
    except:
        pass

print(f"Loaded {len(cloud_cache)} cached cloud URLs.")

# Collect all files to upload
files_to_upload = set()
for album in data['albums']:
    if album['coverImage'] and not album['coverImage'].startswith('http'):
        files_to_upload.add(album['coverImage'])
    for p in album['photos']:
        if p['url'] and not p['url'].startswith('http'):
            files_to_upload.add(p['url'])
        if p.get('thumb') and not p['thumb'].startswith('http'):
            files_to_upload.add(p['thumb'])

files_list = sorted(list(files_to_upload))
print(f"Total unique images to upload to cloud: {len(files_list)}")

for i, fpath in enumerate(files_list):
    if fpath in cloud_cache:
        print(f"[{i+1}/{len(files_list)}] Using cached: {fpath} -> {cloud_cache[fpath]}")
        continue
    
    if not os.path.exists(fpath):
        print(f"[{i+1}/{len(files_list)}] Warning: Local file missing: {fpath}")
        continue

    print(f"[{i+1}/{len(files_list)}] Uploading {fpath} ({os.path.getsize(fpath)} bytes)...")
    cloud_url = upload_file(fpath)
    if cloud_url:
        cloud_cache[fpath] = cloud_url
        print(f"  -> SUCCESS: {cloud_url}")
    else:
        print(f"  -> FAILED to upload {fpath}")

    # Save cache incrementally
    with open(cache_file, 'w', encoding='utf-8') as cf:
        json.dump(cloud_cache, cf, indent=2)

print("Finished cloud uploads!")
