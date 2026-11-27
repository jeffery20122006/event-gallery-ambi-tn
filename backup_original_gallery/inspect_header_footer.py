from bs4 import BeautifulSoup

with open('photo-gallery-raw.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

header = soup.find('header', id='SITE_HEADER')
print("SITE_HEADER found:", header is not None)
if header:
    nav_links = header.find_all('a')
    print("Header nav links:")
    for a in nav_links:
        print(" ", a.get_text(strip=True), "->", a.get('href'))

footer = soup.find('footer', id='SITE_FOOTER')
print("SITE_FOOTER found:", footer is not None)
if footer:
    footer_links = footer.find_all('a')
    print("Footer links:")
    for a in footer_links:
        print(" ", a.get_text(strip=True), "->", a.get('href'))

# Check fonts used
fonts = soup.find_all('link', rel=lambda x: x and 'font' in x.lower())
for font in fonts:
    print("Font link:", font.get('href'))
