#!/usr/bin/env python3
"""Makes a copy of the built site with relative links, for previewing as a claude.ai artifact."""
import os, re, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1]
shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(os.path.join(ROOT, 'assets'), os.path.join(OUT, 'assets'))
for dp, dn, fn in os.walk(ROOT):
    rel = os.path.relpath(dp, ROOT)
    if rel.startswith(('_src', 'assets', '.git')): continue
    for f in fn:
        if not f.endswith('.html'): continue
        depth = 0 if rel == '.' else rel.count('/') + 1
        pre = '../' * depth
        s = open(os.path.join(dp, f), encoding='utf-8').read()
        def fix(m):
            attr, path = m.group(1), m.group(2)
            path, _, frag = path.partition('#')
            path, _, query = path.partition('?')
            if path == '' or path.endswith('/'): path += 'index.html'
            path = path.lstrip('/')
            return f'{attr}="{pre}{path}' + (f'#{frag}' if frag else '') + '"'
        s = re.sub(r'(href|src)="(/(?!/)[^"]*)"', fix, s)
        s = s.replace('</title>', '</title>\n  <meta name="claude:search" content="Preview of the Embodied Reclamation Studio website: a coaching studio site in ink blue, antique gold, sage and parchment with ginkgo artwork. Click through every page: home, about, the RRR Method, coaching, the Series, community, writing and letters, creative studio and contact.">', 1)
        d = os.path.join(OUT, rel)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, f), 'w', encoding='utf-8').write(s)
print('ok')
