# -*- coding: utf-8 -*-
import os
import sys
import re

sys.stdout.reconfigure(encoding='utf-8')
frontend_dir = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"

pages = [
    'admin-reception.html', 'admin-calendar.html', 'admin-quick-booking.html',
    'pos-cashier.html', 'client-crm.html', 'staff-shifts.html',
    'staff-portal.html', 'staff-commission.html', 'inventory.html',
    'inventory-advanced.html'
]

for p in pages:
    path = os.path.join(frontend_dir, p)
    c = open(path, 'r', encoding='utf-8').read()
    hdr = re.search(r'<header.*?</header>', c, re.DOTALL)
    aside = re.search(r'<aside.*?</aside>', c, re.DOTALL)
    ftr = re.search(r'<footer.*?</footer\s*>', c, re.DOTALL)
    
    # Check left workspace marker
    left_marker = '<!-- Left Main Workspace -->' in c
    print(f"{p}: hdr={bool(hdr)}, aside={bool(aside)}, ftr={bool(ftr)}, left_marker={left_marker}")
