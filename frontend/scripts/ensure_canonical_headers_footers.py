import os
import glob
import re

frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
html_files = sorted(glob.glob(os.path.join(frontend_dir, '*.html')))

admin_files = [
    'admin-calendar.html', 'admin-cms.html', 'admin-login.html', 'admin-orders.html',
    'admin-quick-booking.html', 'admin-reception.html', 'admin-roles.html', 'admin-services.html',
    'client-crm.html', 'client-profile.html',
    'inventory.html', 'inventory-advanced.html',
    'pos-cashier.html',
    'staff-commission.html', 'staff-portal.html', 'staff-shifts.html'
]

print(f"Auditing and deduplicating headers & footers across {len(html_files)} HTML pages...")

fixed_count = 0

for file_path in html_files:
    fname = os.path.basename(file_path)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    is_admin = fname in admin_files
    headers = list(re.finditer(r'<header[\s>]', content, re.IGNORECASE))
    footers = list(re.finditer(r'<footer[\s>]', content, re.IGNORECASE))

    modified = False

    if is_admin:
        # Admin page: must have 0 headers and 0 footers
        if len(headers) > 0:
            print(f"[{fname}] WARNING: Admin page has {len(headers)} header(s). Removing...")
            content = re.sub(r'<header[\s>].*?</header>', '', content, flags=re.DOTALL | re.IGNORECASE)
            modified = True
        if len(footers) > 0:
            print(f"[{fname}] WARNING: Admin page has {len(footers)} footer(s). Removing...")
            content = re.sub(r'<footer[\s>].*?</footer>', '', content, flags=re.DOTALL | re.IGNORECASE)
            modified = True
    else:
        # Public page: must have strictly 1 header and 1 footer
        if len(headers) > 1:
            print(f"[{fname}] WARNING: Public page has {len(headers)} headers. Deduplicating to 1...")
            # Keep first canonical header, remove subsequent
            matches = list(re.finditer(r'<header[\s>].*?</header>', content, flags=re.DOTALL | re.IGNORECASE))
            if len(matches) > 1:
                # Keep matches[0], remove matches[1:]
                for m in reversed(matches[1:]):
                    content = content[:m.start()] + content[m.end():]
                modified = True

        if len(footers) > 1:
            print(f"[{fname}] WARNING: Public page has {len(footers)} footers. Deduplicating to 1...")
            # Keep the last canonical footer right before </body>, remove earlier
            matches = list(re.finditer(r'<footer[\s>].*?</footer>', content, flags=re.DOTALL | re.IGNORECASE))
            if len(matches) > 1:
                # Keep matches[-1], remove earlier matches
                for m in reversed(matches[:-1]):
                    content = content[:m.start()] + content[m.end():]
                modified = True

    if modified:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        fixed_count += 1
        print(f"[{fname}] Successfully fixed and saved.")

# Verification Phase
print("\n" + "="*50)
print("VERIFICATION AUDIT:")
all_passed = True
public_count = 0
admin_count = 0

for file_path in html_files:
    fname = os.path.basename(file_path)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    is_admin = fname in admin_files
    h_count = len(re.findall(r'<header[\s>]', content, re.IGNORECASE))
    f_count = len(re.findall(r'<footer[\s>]', content, re.IGNORECASE))

    if is_admin:
        admin_count += 1
        if h_count != 0 or f_count != 0:
            print(f"FAILED Admin: {fname} (headers: {h_count}, footers: {f_count})")
            all_passed = False
    else:
        public_count += 1
        if h_count != 1 or f_count != 1:
            print(f"FAILED Public: {fname} (headers: {h_count}, footers: {f_count})")
            all_passed = False

print(f"Total Pages Checked: {len(html_files)}")
print(f"Public Pages (1 Header, 1 Footer): {public_count}")
print(f"Admin Pages (0 Headers, 0 Footers): {admin_count}")
if all_passed:
    print("STATUS: 100% PASS - Architectural guardrails strictly satisfied across all 42 pages!")
else:
    print("STATUS: FAIL - Check errors above.")
