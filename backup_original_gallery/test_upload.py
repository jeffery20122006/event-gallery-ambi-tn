import urllib.request, urllib.parse, os

# Test freeimage.host or catbox.moe
test_file = r'assets/molecular-oncology-2026/valedictory-delegates-group.jpg'
boundary = '----WebKitFormBoundary7MA4YWxkTrZu0gW'
with open(test_file, 'rb') as f:
    file_bytes = f.read()

body = (
    b'--' + boundary.encode() + b'\r\n'
    b'Content-Disposition: form-data; name="reqtype"\r\n\r\n'
    b'fileupload\r\n'
    b'--' + boundary.encode() + b'\r\n'
    b'Content-Disposition: form-data; name="fileToUpload"; filename="test.jpg"\r\n'
    b'Content-Type: image/jpeg\r\n\r\n' +
    file_bytes + b'\r\n'
    b'--' + boundary.encode() + b'--\r\n'
)

req = urllib.request.Request('https://catbox.moe/user/api.php', data=body, headers={
    'Content-Type': f'multipart/form-data; boundary={boundary}',
    'User-Agent': 'Mozilla/5.0'
})

try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        res = resp.read().decode('utf-8')
        print('Upload success! URL:', res)
except Exception as e:
    print('Upload error:', e)
