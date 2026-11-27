import re
import json

with open('photo-gallery-raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's search for gallery items data or pro gallery data
pro_gallery_matches = re.findall(r'(\"items\"|\"images\"|\"gallery\"):\[(.*?)\]', html)
print(f"Found {len(pro_gallery_matches)} matches for gallery items array")

# Let's search for all wix image uris that end in jpg/png/webp
all_img_uris = set(re.findall(r'07059e_[a-zA-Z0-9~]+?\.(?:jpg|png|webp|jpeg)', html))
print(f"\nAll image files with extensions ({len(all_img_uris)}):")
for uri in sorted(all_img_uris):
    print(" - " + uri)

# Let's also check background image or banner images
bg_matches = re.findall(r'background-image:[^;]+', html)
print(f"\nBackground image styles: {len(bg_matches)}")
for bg in bg_matches[:5]:
    print(" - " + bg)
