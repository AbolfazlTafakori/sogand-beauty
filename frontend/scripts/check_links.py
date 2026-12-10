import glob
import re
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

frontend_dir = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"
html_files = [f for f in os.listdir(frontend_dir) if f.endswith('.html')]

broken = {}
for hf in html_files:
    content = open(os.path.join(frontend_dir, hf), 'r', encoding='utf-8').read()
    for m in re.finditer(r'href=["\']([^"\']+)["\']', content):
        href = m.group(1).strip()
        if (href == '#' or href.startswith('#') or href.startswith('tel:') or 
            href.startswith('mailto:') or href.startswith('javascript:') or 
            href.startswith('http://') or href.startswith('https://')):
            continue
        clean = href.split('?')[0].split('#')[0]
        if not clean:
            continue
        if not os.path.exists(os.path.join(frontend_dir, clean)):
            broken.setdefault(hf, []).append(href)

print("Broken links across current frontend HTML files:")
for f, links in broken.items():
    print(f, links)
if not broken:
    print("Zero broken links found!")
