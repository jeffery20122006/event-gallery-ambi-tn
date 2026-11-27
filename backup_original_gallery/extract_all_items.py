import re
import json

with open('photo-gallery-raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

pos = html.find("07059e_0017f0fb2a034045a6ef84940120313e~mv2.jpg")
start = html.rfind('"items":[', 0, pos) + 8 # index of '['

bracket_count = 0
in_quote = False
escape = False
end = -1

for i in range(start, len(html)):
    char = html[i]
    if escape:
        escape = False
        continue
    if char == '\\':
        escape = True
        continue
    if char == '"':
        in_quote = not in_quote
        continue
    if not in_quote:
        if char == '[':
            bracket_count += 1
        elif char == ']':
            bracket_count -= 1
            if bracket_count == 0:
                end = i + 1
                break

json_text = html[start:end]
items = json.loads(json_text)
print(f"Successfully extracted {len(items)} gallery items!")
for idx, it in enumerate(items):
    meta = it.get('metaData', {})
    print(f"Item #{idx+1}:")
    print(f"  ID: {it.get('itemId')}")
    print(f"  Media: {it.get('mediaUrl')}")
    print(f"  Title: '{meta.get('title')}', Description: '{meta.get('description')}'")
    print(f"  Dimensions: {meta.get('width')}x{meta.get('height')}")
