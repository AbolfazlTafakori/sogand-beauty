# -*- coding: utf-8 -*-
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

FRONTEND_DIR = os.path.abspath('c:/Users/Abolfazl/Desktop/Sogand Salon/frontend')
html_files = [f for f in os.listdir(FRONTEND_DIR) if f.endswith('.html')]

print(f"Auditing {len(html_files)} production pages for file:// rendering health...")

errors = []
for hf in html_files:
    path = os.path.join(FRONTEND_DIR, hf)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. CDN Tailwind
    if 'cdn.tailwindcss.com' not in content:
        errors.append(f"{hf}: Missing cdn.tailwindcss.com in <head>")

    # 2. Tailwind Config
    if 'tailwind.config' not in content:
        errors.append(f"{hf}: Missing tailwind.config in <head>")

    # 3. Vazirmatn font
    if 'Vazirmatn' not in content:
        errors.append(f"{hf}: Missing Vazirmatn font link")

    # 4. RTL
    if 'dir="rtl"' not in content:
        errors.append(f"{hf}: Missing dir='rtl'")

    # 5. Check Header Logo dimension locking
    header_match = re.search(r'<header.*?</header>', content, re.DOTALL)
    if header_match:
        hdr = header_match.group(0)
        # Check img tags in header
        imgs = re.findall(r'<img[^>]*>', hdr)
        for img in imgs:
            if 'width=' not in img or 'height=' not in img:
                errors.append(f"{hf} Header Image missing width/height: {img[:50]}")

if errors:
    print(f"FAILED: Found {len(errors)} issues:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
else:
    print(f"SUCCESS: All {len(html_files)} pages pass 100% of file:// rendering & dimension locking checks!")
