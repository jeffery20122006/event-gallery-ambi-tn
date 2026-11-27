from bs4 import BeautifulSoup
import json

with open('photo-gallery-raw.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

print("Page Title:", soup.title.string if soup.title else "No title")

# Find the main container or sections
# Let's inspect sections inside site-root / masterPage / Pinned layers / PAGES_CONTAINER
pages_container = soup.find(id="PAGES_CONTAINER")
if pages_container:
    print("\n--- PAGES_CONTAINER found ---")
    # find all images with src or wow-image
    imgs = pages_container.find_all(['img', 'wow-image'])
    print(f"Total img tags in PAGES_CONTAINER: {len(imgs)}")
    for i, img in enumerate(imgs[:30]):
        src = img.get('src') or img.get('data-image-info')
        alt = img.get('alt', '')
        print(f"Img {i}: alt='{alt}', src={src[:120] if src else 'None'}")

    # find all links
    links = pages_container.find_all('a')
    print(f"\nTotal links in PAGES_CONTAINER: {len(links)}")
    for a in links:
        print(f"Link: href='{a.get('href')}', text='{a.get_text(strip=True)}'")

    # find all headings/paragraphs
    texts = pages_container.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'span'])
    unique_texts = []
    for t in texts:
        txt = t.get_text(strip=True)
        if txt and len(txt) > 2 and txt not in unique_texts:
            unique_texts.append(txt)
    print(f"\nUnique texts in page ({len(unique_texts)}):")
    for ut in unique_texts[:40]:
        print("  *", ut)
else:
    print("PAGES_CONTAINER not found")
