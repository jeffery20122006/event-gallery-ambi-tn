import json

with open('wix-embed-section.html', 'r', encoding='utf-8') as f:
    c = f.read()

start = c.find('const data =')
if start != -1:
    obj_start = c.find('{', start)
    brace_count = 0
    obj_end = -1
    for i in range(obj_start, len(c)):
        if c[i] == '{': brace_count += 1
        elif c[i] == '}':
            brace_count -= 1
            if brace_count == 0:
                obj_end = i + 1
                break
    data = json.loads(c[obj_start:obj_end])
    print('Albums in wix-embed-section.html:')
    for a in data['albums']:
        print(f" - {a['id']}: {a['title']} ({len(a['photos'])} photos)")
