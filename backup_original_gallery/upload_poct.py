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

dir_path = 'assets/poct-decoded-2026'
poct_files = sorted([os.path.join(dir_path, f).replace('\\', '/') for f in os.listdir(dir_path) if f.startswith('poct-')])

print(f"Total POCT files to upload: {len(poct_files)}")

for i, fpath in enumerate(poct_files):
    if fpath in cloud_cache:
        print(f"[{i+1}/{len(poct_files)}] Cached: {fpath} -> {cloud_cache[fpath]}")
        continue
    
    print(f"[{i+1}/{len(poct_files)}] Uploading {fpath}...")
    url = upload_file(fpath)
    if url:
        cloud_cache[fpath] = url
        print(f" -> OK: {url}")
        with open(cache_file, 'w', encoding='utf-8') as cf:
            json.dump(cloud_cache, cf, indent=2)
    else:
        print(f" -> FAILED: {fpath}")

print("Upload loop finished!")
