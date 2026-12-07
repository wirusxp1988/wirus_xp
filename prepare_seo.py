"""Run: python prepare_seo.py https://USERNAME.github.io/REPOSITORY/"""
from pathlib import Path
from urllib.parse import urlsplit
from html import escape
import sys, re
from xml.sax.saxutils import escape as xml_escape
if len(sys.argv) != 2:
    raise SystemExit('Usage: python prepare_seo.py https://YOUR-PUBLIC-SITE/')
url = sys.argv[1].rstrip('/') + '/'
p = urlsplit(url)
if p.scheme != 'https' or not p.hostname or p.query or p.fragment or p.username or p.password or any(c.isspace() for c in url):
    raise SystemExit('Use the actual public HTTPS homepage URL without query or fragment.')
root = Path(__file__).resolve().parent
html_path = root / 'index.html'
html = html_path.read_text(encoding='utf-8')
html = re.sub(r'<!-- SEO_URL_START -->.*?<!-- SEO_URL_END -->\n?', '', html, flags=re.S)
seo = f'<!-- SEO_URL_START -->\n<link rel="canonical" href="{escape(url, quote=True)}">\n<meta property="og:url" content="{escape(url, quote=True)}">\n<!-- SEO_URL_END -->\n'
html_path.write_text(html.replace('</head>', seo+'</head>'), encoding='utf-8')
(root / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{xml_escape(url)}</loc></url></urlset>\n', encoding='utf-8')
(root / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+url+'sitemap.xml\n', encoding='utf-8')
print('SEO files updated for', url)
