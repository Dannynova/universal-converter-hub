"""
SITEMAP GENERATOR
Scans all HTML files in your site folder and generates sitemap.xml.
Run from your site root folder.
"""
import glob, os
from datetime import date

BASE_URL = 'https://converterhub.com.ng'
TODAY = date.today().isoformat()

# Priority map — higher = more important to Google
PRIORITY = {
    'index.html':               '1.0',
    'coordinate-converter.html':'0.9',
    'pdf-to-word.html':        '0.9',
    'word-to-pdf.html':        '0.9',
    'resume-builder.html':     '0.9',
    'loan-calculator.html':    '0.9',
    'background-remover.html': '0.9',
    'ocr-image-to-text.html':  '0.9',
    'image-to-pdf.html':       '0.9',
    'pdf-merge-split.html':    '0.9',
    'about.html':              '0.7',
    'contact.html':            '0.7',
    'privacy-policy.html':     '0.5',
    'guides.html':             '0.8',
}

# Pages to exclude
EXCLUDE = {'404.html', 'test.html', 'temp.html'}

# Change frequency map
CHANGEFREQ = {
    'index.html': 'weekly',
    'about.html': 'monthly',
    'contact.html': 'monthly',
    'privacy-policy.html': 'yearly',
}
DEFAULT_CHANGEFREQ = 'monthly'
DEFAULT_PRIORITY = '0.8'

html_files = sorted(
    f for f in glob.glob('*.html')
    if os.path.basename(f) not in EXCLUDE
)

urls = []
for filepath in html_files:
    fname = os.path.basename(filepath)
    url = BASE_URL + '/' + fname
    priority = PRIORITY.get(fname, DEFAULT_PRIORITY)
    changefreq = CHANGEFREQ.get(fname, DEFAULT_CHANGEFREQ)
    urls.append((url, priority, changefreq))

xml_lines = ['<?xml version="1.0" encoding="UTF-8"?>']
xml_lines.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"')
xml_lines.append('        xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"')
xml_lines.append('        xsi:schemaLocation="http://www.sitemaps.org/schemas/sitemap/0.9')
xml_lines.append('        http://www.sitemaps.org/schemas/sitemap/0.9/sitemap.xsd">')

for url, priority, changefreq in urls:
    xml_lines.append('  <url>')
    xml_lines.append(f'    <loc>{url}</loc>')
    xml_lines.append(f'    <lastmod>{TODAY}</lastmod>')
    xml_lines.append(f'    <changefreq>{changefreq}</changefreq>')
    xml_lines.append(f'    <priority>{priority}</priority>')
    xml_lines.append('  </url>')

xml_lines.append('</urlset>')

sitemap = '\n'.join(xml_lines)
with open('sitemap.xml', 'w', encoding='utf-8') as f:
    f.write(sitemap)

print(f'sitemap.xml generated with {len(urls)} URLs')
print('\nURLs included:')
for url, p, cf in urls:
    print(f'  {p}  {url}')

print('\nNext steps:')
print('1. Upload sitemap.xml to your site root')
print('2. Go to Google Search Console → Sitemaps')
print('3. Submit: https://converterhub.com.ng/sitemap.xml')
