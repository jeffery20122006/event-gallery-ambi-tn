import re
import json

with open('photo-gallery-raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find all image URLs
uris = set(re.findall(r'07059e_[a-zA-Z0-9~.]+', html))
print(f"Total wix media IDs: {len(uris)}")
for u in sorted(uris):
    print("https://static.wixstatic.com/media/" + u)

# Let's inspect text elements
text_matches = re.findall(r'>([^<]{4,100})<', html)
filtered_texts = [t.strip() for t in text_matches if any(k in t.lower() for k in ['pedigree', 'album', 'event', 'gallery', 'photo', 'amb'])]
print("\nKey texts found:")
for t in set(filtered_texts):
    print("-", t)

