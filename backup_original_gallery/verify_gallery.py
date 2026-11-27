import json, subprocess, os

with open('gallery-data.js', 'r', encoding='utf-8') as f:
    raw = f.read()
    s = raw.find('{')
    e = raw.rfind('};') + 1
    data = json.loads(raw[s:e])

print('Total Albums:', len(data['albums']))
for a in data['albums']:
    print(f" - {a['title']} ({a['year']}) | {a['photoCount']} photos | Cover: {a['coverImage']}")

total_photos = sum(a['photoCount'] for a in data['albums'])
print(f"Total Photos in Gallery: {total_photos}")

# Verify JS syntax of index.html and wix-embed-section.html
for fn in ['index.html', 'wix-embed-section.html']:
    with open(fn, 'r', encoding='utf-8') as f:
        t = f.read()
    start_s = t.rfind('<script>')
    end_s = t.rfind('</script>')
    js_code = t[start_s + 8:end_s]
    with open('test_eval.js', 'w', encoding='utf-8') as out:
        out.write(js_code)
    res = subprocess.run(['node', '--check', 'test_eval.js'], capture_output=True, text=True)
    print(fn, 'Node syntax returncode:', res.returncode, 'stderr:', res.stderr.strip())

if os.path.exists('test_eval.js'):
    os.remove('test_eval.js')
