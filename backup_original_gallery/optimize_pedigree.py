import os, json
from PIL import Image

dir_path = 'assets/pedigree-2025'
photos_meta = []

# List all original downloaded files
for i in range(1, 15):
    fname = f'pedigree-2025-{i:02d}.jpg'
    fpath = os.path.join(dir_path, fname)
    if not os.path.exists(fpath):
        continue
    
    # Create web optimized version (max 1800px)
    web_name = f'pedigree-web-{i:02d}.jpg'
    web_path = os.path.join(dir_path, web_name)
    
    # Create thumbnail (max 600px)
    thumb_name = f'pedigree-thumb-{i:02d}.jpg'
    thumb_path = os.path.join(dir_path, thumb_name)

    with Image.open(fpath) as im:
        orig_w, orig_h = im.size
        
        # Save web version
        if not os.path.exists(web_path):
            im_web = im.copy()
            im_web.thumbnail((1800, 1800), Image.Resampling.LANCZOS)
            im_web.save(web_path, 'JPEG', quality=85, optimize=True)
            print(f'Created web {web_name}: {im_web.size}')
        
        # Save thumb version
        if not os.path.exists(thumb_path):
            im_thumb = im.copy()
            im_thumb.thumbnail((600, 600), Image.Resampling.LANCZOS)
            im_thumb.save(thumb_path, 'JPEG', quality=80, optimize=True)
            print(f'Created thumb {thumb_name}: {im_thumb.size}')

    photos_meta.append({
        'id': f'pedigree-2025-p{i:02d}',
        'title': f'Pedigree 2025 Conference Session {i}',
        'caption': f'Pedigree 2025 - Annual State Conference & Academic Symposium of AMBI TN ({i})',
        'url': f'assets/pedigree-2025/{web_name}',
        'thumb': f'assets/pedigree-2025/{thumb_name}',
        'width': 1800,
        'height': int(1800 * orig_h / orig_w)
    })

with open('assets/pedigree_optimized_photos.json', 'w', encoding='utf-8') as f:
    json.dump(photos_meta, f, indent=2)

print('Done optimizing Pedigree photos!')
