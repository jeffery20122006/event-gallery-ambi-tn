import json

with open('gallery-data.js', 'r', encoding='utf-8') as f:
    js_raw = f.read()

# Extract JSON from gallery-data.js
start = js_raw.find('{')
end = js_raw.rfind('};') + 1
data_json = js_raw[start:end]
data = json.loads(data_json)

print(f"Loaded {len(data['albums'])} albums for HTML generation.")
