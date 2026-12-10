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
    
    # workspace start
    ws_idx = c.find('<!-- Left Main Workspace -->')
    div_match = re.search(r'<div class="[^"]*flex-1 min-w-0[^"]*">', c[ws_idx:])
    
    # footer start
    ftr_idx = c.find('<footer')
    
    # text right before footer
    tail = c[ftr_idx-150:ftr_idx]
    print(f"=== {p} ===")
    print("div_match:", div_match.group(0) if div_match else "NONE")
    print("tail:", repr(tail))
