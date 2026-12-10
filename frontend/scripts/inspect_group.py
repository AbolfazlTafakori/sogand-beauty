import sys, os, re

sys.stdout.reconfigure(encoding='utf-8')
group4 = ['admin-reception.html', 'admin-calendar.html', 'pos-cashier.html', 'client-crm.html', 'staff-shifts.html', 'staff-portal.html', 'staff-commission.html', 'inventory.html', 'inventory-advanced.html']
for fn in group4:
    path = os.path.join('frontend', fn)
    with open(path, 'r', encoding='utf-8') as f:
        c = f.read()
    scripts = re.findall(r'<script.*?</script>', c, re.DOTALL)
    ids = re.findall(r'id=["\']([^"\']+)["\']', c)
    print(f'=== {fn} ===')
    print('  IDs:', ids[:15])
    inline_scripts = [s for s in scripts if 'src=' not in s and 'tailwind.config' not in s]
    print(f'  Inline script count: {len(inline_scripts)}')
    for s in inline_scripts:
        print('    Inline script:', s[:120].replace('\n', ' '))
