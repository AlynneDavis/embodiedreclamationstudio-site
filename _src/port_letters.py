#!/usr/bin/env python3
"""One-time port of the letters from alynnedavis-site into _src/pages.
Usage: python3 _src/port_letters.py /path/to/alynnedavis-site"""
import re, sys, os, html
from PIL import Image
SRC = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ['what-is-an-embodied-reclamation', 'the-first-relationship-we-leave', 'the-person-who-stays',
         'when-being-human-feels-like-failure', 'when-a-stranger-names-the-future', 'when-the-mask-becomes-a-cage', 'i-am-the-one']
TITLES = {}
for i, slug in enumerate(ORDER):
    s = open(f'{SRC}/embodied-reclamation-studio/letters/{slug}/index.html', encoding='utf-8').read()
    title = re.search(r'<title>(.*?)</title>', s).group(1).split(' | ')[0]
    TITLES[slug] = html.unescape(title)
for i, slug in enumerate(ORDER):
    s = open(f'{SRC}/embodied-reclamation-studio/letters/{slug}/index.html', encoding='utf-8').read()
    desc = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    desc = desc.replace(', LCMHC', '').replace('From Letters from the Studio by Alynne Davis', 'From Letters from Embodied Reclamation Studio by Alynne Davis')
    main = re.search(r'<main>(.*)</main>', s, re.S).group(1)
    hero = re.search(r'<section class="page-hero".*?</section>', main, re.S).group(0)
    meta_line = re.search(r'<p class="letter-meta">(.*?)</p>', hero).group(1)
    h1 = re.search(r'<h1>(.*?)</h1>', hero, re.S).group(1)
    lead = re.search(r'</h1>\s*<p>(.*?)</p>', hero, re.S).group(1)
    body = main[main.index(hero) + len(hero):].strip()
    # Drop the closing "more from the studio" section; we add our own nav.
    body = re.sub(r'<section class="section section-warm" aria-label="Continue">.*?</section>', '', body, flags=re.S)
    body = re.sub(r'<section class="section section-warm"[^>]*>\s*<div class="container">\s*<div class="content-narrow[^"]*"[^>]*>.*?</div>\s*</div>\s*</section>', '', body, flags=re.S)
    body = body.replace('class="section section-warm"', 'class="section bg-mist"').replace('class="section"', 'class="section bg-parchment"')
    body = body.replace('<div class="container">', '<div class="narrow">').replace('<div class="letter">', '<div class="prose letter">')
    body = re.sub(r'class="content-narrow[^"]*"', 'class="narrow prose"', body)
    body = body.replace('var(--color-border)', 'var(--line)').replace('var(--color-text-light)', 'var(--muted)')
    body = body.replace('href="/embodied-reclamation-studio/letters/"', 'href="/writing/"')
    def img(m):
        name = os.path.basename(m.group(1))
        dest = f'{ROOT}/assets/img/letters/{name}'
        im = Image.open(f'{SRC}/images/{name}').convert('RGB')
        if im.width > 900: im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
        im.save(dest, 'JPEG', quality=80, optimize=True, progressive=True)
        return f'src="/assets/img/letters/{name}"'
    body = re.sub(r'src="/images/([^"]+)"', img, body)
    body = re.sub(r'width="\d+" height="\d+"', lambda m: m.group(0), body)
    body = re.sub(r'\s+onerror="[^"]*"', '', body)
    body = re.sub(r'\n\s*\n+', '\n', body)
    prev_ = ORDER[i - 1] if i > 0 else None
    next_ = ORDER[i + 1] if i + 1 < len(ORDER) else None
    nav = '<section class="section bg-parchment tight"><div class="narrow"><div class="letter-nav">'
    nav += f'<a href="/writing/{prev_}/">← {TITLES[prev_]}</a>' if prev_ else '<span></span>'
    nav += f'<a href="/writing/{next_}/">{TITLES[next_]} →</a>' if next_ else '<a href="/writing/">All letters →</a>'
    nav += '</div></div></section>'
    sub = ('<section class="section bg-teal tight"><div class="narrow center stack" style="align-items:center">'
           '<h2 class="h-italic">Letters arrive first by email.</h2>'
           '<p>Each letter is written and sent from Letters from Embodied Reclamation on Substack. A few land here afterward.</p>'
           '<a class="btn btn-cream" href="https://embodiedreclamation.substack.com">Read and subscribe on Substack</a></div></section>')
    page = f'''<!--
path: /writing/{slug}/
title: {TITLES[slug]}
description: {html.unescape(desc)}
ogtype: article
eyebrow: {html.unescape(meta_line)}
h1: {h1.strip()}
lead: {' '.join(lead.split())}
-->
{body}
{nav}
{sub}
'''
    open(f'{ROOT}/_src/pages/6{i+1}-letter-{slug}.html', 'w', encoding='utf-8').write(page)
    print(slug, len(page))
