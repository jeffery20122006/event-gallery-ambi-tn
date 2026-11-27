import re

with open('photo-gallery-raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

images = [
 "07059e_0017f0fb2a034045a6ef84940120313e~mv2.jpg",
 "07059e_15d859c458954dd3bfb65483e8ce3217~mv2.jpg",
 "07059e_4d6008f849bd45bdab31ef6579774211~mv2.jpg",
 "07059e_585ce496799648088107765d68184a39~mv2.jpg",
 "07059e_60db4aaf59434528bd5d9f959816a7f6~mv2.jpg",
 "07059e_6b9c198b26344b60bcf79e945d049db5~mv2.png",
 "07059e_70aec5d9e1ba4d3abc8ea44648637bc9~mv2.jpg",
 "07059e_8c580426454d45ff8f1147fd6a6ea346~mv2.jpg",
 "07059e_929f8c58dc1e4a81b8ab19078c848cf8~mv2.jpg",
 "07059e_a73e5221407441d2adbb751f84722cb1~mv2.jpg",
 "07059e_b54ae7ec9d92425aaf8dfa80e5bbfd76~mv2.jpg",
 "07059e_c84eec6e1ee346bf997ed260bbecaef0~mv2.jpg",
 "07059e_dd237f6f564e4c44bba32bf7dbde633b~mv2.jpg",
 "07059e_de0e01dffc0d41cdb51d255631cfc8a2~mv2.jpg",
 "07059e_e128d8c71f0e479da2cb968f0ffdf542~mv2.jpg"
]

for img in images:
    # find context where this appears
    idx = html.find(img)
    if idx != -1:
        start = max(0, idx - 200)
        end = min(len(html), idx + 200)
        context = html[start:end]
        # check if it's in header, footer, page background, etc.
        location = "unknown"
        if "SITE_HEADER" in html[max(0, idx-1000):idx]:
            location = "SITE_HEADER"
        elif "SITE_FOOTER" in html[max(0, idx-1000):idx]:
            location = "SITE_FOOTER"
        elif "pageBackground" in context:
            location = "pageBackground"
        elif "PAGES_CONTAINER" in html[max(0, idx-2000):idx]:
            location = "PAGES_CONTAINER"
        print(f"[{location}] {img}")
        # print snippet
        clean_snippet = ' '.join(context.split())
        print("  Snippet:", clean_snippet[:150])
