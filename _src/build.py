#!/usr/bin/env python3
"""Builds the Embodied Reclamation Studio site.

Each page body lives in _src/pages/*.html, starting with a small header:

    <!--
    path: /about/
    title: About the Studio
    description: One or two sentences for Google.
    hero: page            (page = navy banner with h1; home = full hero; none)
    eyebrow: Small line above the heading
    h1: Heading shown in the banner
    lead: Sentence under the heading
    -->

Run:  python3 _src/build.py   (writes <path>/index.html for every page,
plus sitemap.xml). The generated HTML files are what GitHub Pages serves.
"""
import html, os, re, glob, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.embodiedreclamationstudio.com'
SITE_NAME = 'Embodied Reclamation Studio'

NAV = [
    ('/about/', 'About the Studio'),
    ('/rrr-method/', 'The RRR Method™'),
    ('/work-with-me/', 'Work With Me'),
    ('/community/', 'Community'),
    ('/writing/', 'Writing'),
    ('/creative-studio/', 'Creative Studio'),
    ('/contact/', 'Contact'),
]

# Links still needed from Alynne. Fill these in, then rebuild.
LINKS = {
    'instagram': 'https://www.instagram.com/alynnedavis.counseling/',
    'substack': 'https://embodiedreclamation.substack.com',
    'facebook': 'https://www.facebook.com/Embodiedreclamationstudio',
    'etsy': 'https://www.etsy.com/shop/SoulArtByAlynneDavis',
    'amazon': 'https://www.amazon.com/dp/B0G2Y7GSW2',  # Soul Nourishment journal
    'ten_minutes': 'https://alynnedavis.com/ten-minutes/',
}

import hashlib as _hl
ASSET_V = _hl.md5((open(os.path.join(ROOT, 'assets/css/site.css'), 'rb').read() + open(os.path.join(ROOT, 'assets/js/site.js'), 'rb').read())).hexdigest()[:8]


def link(key, label, cls=''):
    url = LINKS.get(key)
    c = f' class="{cls}"' if cls else ''
    if url:
        return f'<a{c} href="{url}">{label}</a>'
    return f'<a{c} href="/contact/">{label} <span class="todo">(link needed)</span></a>'

def head(meta):
    title = meta['title']
    full = title if meta['path'] == '/' else f'{title} | {SITE_NAME}'
    desc = html.escape(meta.get('description', ''), quote=True)
    url = SITE + meta['path']
    og_img = SITE + meta.get('image', '/assets/img/social-share.jpg')
    noindex = '\n  <meta name="robots" content="noindex">' if meta.get('noindex') else ''
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(full)}</title>
  <meta name="description" content="{desc}">{noindex}
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="{meta.get('ogtype', 'website')}">
  <meta property="og:site_name" content="{SITE_NAME}">
  <meta property="og:title" content="{html.escape(full, quote=True)}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{og_img}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#1C2142">
  <link rel="icon" type="image/png" href="/assets/img/favicon.png">
  <link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600&family=Cormorant+Garamond:ital,wght@0,500;1,400;1,500&family=Jost:wght@400;500&family=Lora:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/css/site.css?v={ASSET_V}">
  <script src="/assets/js/site.js?v={ASSET_V}" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def topbar(meta):
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if meta['path'].startswith(href) else ''
        items.append(f'<a href="{href}"{cur}>{label}</a>')
    return f'''  <div class="topbar">
    <a class="brand" href="/" aria-label="{SITE_NAME}, home">
      <img src="/assets/img/emblem-gold-small.png" alt="" width="48" height="43">
      <span>Embodied Reclamation<small>Studio</small></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">
      {''.join(items)}
    </nav>
  </div>
'''

def header(meta):
    kind = meta.get('hero', 'page')
    if kind == 'home':
        return ('<header class="site-header">\n  <img class="flow" src="/assets/img/hero-flow.svg" alt="" aria-hidden="true">\n'
                + topbar(meta) + meta['hero_html'] + '\n</header>\n')
    lead = f'\n    <p class="lead">{meta["lead"]}</p>' if meta.get('lead') else ''
    eyebrow = f'\n    <p class="eyebrow">{meta["eyebrow"]}</p>' if meta.get('eyebrow') else ''
    extra = meta.get('hero_extra', '')
    return f'''<header class="site-header">
  <img class="flow" src="/assets/img/hero-flow.svg" alt="" aria-hidden="true">
{topbar(meta)}  <div class="page-hero">{eyebrow}
    <h1>{meta.get('h1', meta['title'])}</h1>{lead}{extra}
  </div>
</header>
'''

def footer():
    return f'''<footer class="site-footer">
  <div class="footer-grid">
    <div class="footer-col footer-brand">
      <img src="/assets/img/logo-full-light.png" alt="{SITE_NAME}. Remember, Return, Reclaim." width="220" height="167" loading="lazy">
      <p class="tag">The Art of Being HUMAN</p>
      <p><a href="mailto:hello@embodiedreclamationstudio.com">hello@embodiedreclamationstudio.com</a></p>
    </div>
    <div class="footer-col"><p class="head">Studio</p><a href="/about/">About the Studio</a><a href="/rrr-method/">The RRR Method™</a><a href="/work-with-me/">Work With Me</a><a href="/professional-education/">Professional Education</a></div>
    <div class="footer-col"><p class="head">Explore</p><a href="/community/">Community &amp; Experiences</a><a href="/writing/">Writing &amp; Inquiry</a><a href="/creative-studio/">The Creative Studio</a><a href="/contact/">Contact</a></div>
    <div class="footer-col"><p class="head">Follow</p>{link('substack', 'Substack')}{link('instagram', 'Instagram')}{link('facebook', 'Facebook')}{link('etsy', 'Etsy shop')}</div>
  </div>
  <div class="footer-base">
    <span>Coaching and education, not therapy. Looking for therapy in NC or SC? Visit <a href="https://alynnedavis.com">Alynne Davis, PLLC</a>. In crisis? Call or text 988.</span>
    <span>© {datetime.date.today().year} {SITE_NAME}</span>
  </div>
</footer>
</body>
</html>
'''

def parse(path):
    src = open(path, encoding='utf-8').read()
    m = re.match(r'\s*<!--(.*?)-->\s*', src, re.S)
    meta = {}
    for line in m.group(1).strip().splitlines():
        if ':' in line:
            k, v = line.split(':', 1)
            meta[k.strip()] = v.strip()
    body = src[m.end():]
    if meta.get('hero') == 'home':
        hm = re.search(r'<!-- hero -->(.*?)<!-- /hero -->', body, re.S)
        meta['hero_html'] = hm.group(1)
        body = body[:hm.start()] + body[hm.end():]
    hx = re.search(r'<!-- hero-extra -->(.*?)<!-- /hero-extra -->', body, re.S)
    if hx:
        meta['hero_extra'] = hx.group(1)
        body = body[:hx.start()] + body[hx.end():]
    # {{link:key|Label|class}} placeholders
    body = re.sub(r'\{\{link:(\w+)\|([^|}]*)(?:\|([^}]*))?\}\}', lambda x: link(x.group(1), x.group(2), x.group(3) or ''), body)
    return meta, body

def main():
    urls = []
    for f in sorted(glob.glob(os.path.join(ROOT, '_src', 'pages', '*.html'))):
        meta, body = parse(f)
        out = head(meta) + header(meta) + '<main id="main">\n' + body.strip() + '\n</main>\n' + footer()
        if meta['path'] == '/404/':
            dest = os.path.join(ROOT, '404.html')
        else:
            d = os.path.join(ROOT, meta['path'].strip('/'))
            os.makedirs(d, exist_ok=True)
            dest = os.path.join(d, 'index.html')
            if not meta.get('noindex'):
                urls.append(meta['path'])
        open(dest, 'w', encoding='utf-8').write(out)
        print('wrote', os.path.relpath(dest, ROOT))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in sorted(urls, key=lambda u: (u != '/', u)):
        sm.append(f'  <url><loc>{SITE}{u}</loc></url>')
    sm.append('</urlset>')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('\n'.join(sm) + '\n')

if __name__ == '__main__':
    main()
