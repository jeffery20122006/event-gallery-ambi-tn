import os, json, urllib.request

target_dir = r'assets/pedigree-2025'
os.makedirs(target_dir, exist_ok=True)

with open('backup_original_gallery/original_extracted_data.json', 'r', encoding='utf-8') as f:
    d = json.load(f)

photos = d['originalEvent']['photos']
print(f'Starting download of {len(photos)} Pedigree photos to {target_dir}...')

downloaded_photos = []
for i, p in enumerate(photos):
    url = p['url']
    local_name = f'pedigree-2025-{i+1:02d}.jpg'
    local_path = os.path.join(target_dir, local_name).replace('\\', '/')
    
    if not os.path.exists(local_path) or os.path.getsize(local_path) == 0:
        print(f'Downloading photo {i+1}/{len(photos)}: {url}')
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
            with urllib.request.urlopen(req, timeout=15) as resp:
                with open(local_path, 'wb') as out_f:
                    out_f.write(resp.read())
            print(f'  Saved: {local_path} ({os.path.getsize(local_path)} bytes)')
        except Exception as e:
            print(f'  Error downloading {url}: {e}')
    else:
        print(f'Photo {i+1} already exists: {local_path}')

    downloaded_photos.append({
        'id': f'pedigree-2025-p{i+1:02d}',
        'title': p.get('title', f'Pedigree 2025 Conference Moment {i+1}'),
        'caption': p.get('caption', f'Pedigree 2025 - Annual State Conference & Academic Symposium ({i+1})'),
        'url': local_path,
        'thumb': local_path,
        'width': p.get('width', 6000),
        'height': p.get('height', 4000)
    })

with open('assets/pedigree_photos.json', 'w', encoding='utf-8') as f:
    json.dump(downloaded_photos, f, indent=2)

print('Successfully finished downloading and saved assets/pedigree_photos.json!')
