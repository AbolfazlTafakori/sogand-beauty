import os
import re

admin_pages = [
    'admin-reception.html',
    'admin-quick-booking.html',
    'admin-calendar.html',
    'admin-services.html',
    'admin-orders.html',
    'admin-cms.html',
    'pos-cashier.html',
    'client-crm.html',
    'client-profile.html',
    'staff-shifts.html',
    'staff-portal.html',
    'staff-commission.html',
    'inventory.html',
    'inventory-advanced.html',
    'admin-roles.html'
]

menu_items = [
    ('admin-reception.html', 'grid_view', 'داشبورد پذیرش'),
    ('admin-quick-booking.html', 'phone_in_talk', 'ثبت سریع نوبت تلفنی'),
    ('admin-calendar.html', 'calendar_month', 'تقویم و نوبت‌دهی'),
    ('admin-services.html', 'design_services', 'تعرفه خدمات و تخفیف‌ها'),
    ('admin-orders.html', 'local_shipping', 'سفارشات فروشگاه هوم‌کر'),
    ('admin-cms.html', 'post_add', 'مدیریت محتوا و مقالات (CMS)'),
    ('pos-cashier.html', 'payments', 'صندوق و پوز فروش'),
    ('client-crm.html', 'perm_contact_calendar', 'پرونده کلاینت‌ها (CRM)'),
    ('staff-shifts.html', 'schedule', 'شیفت و حضور پرسنل'),
    ('staff-portal.html', 'badge', 'پورتال آرتیست'),
    ('staff-commission.html', 'price_change', 'پورسانت و مالی'),
    ('inventory.html', 'inventory_2', 'انبار و ملزومات'),
    ('inventory-advanced.html', 'science', 'فرمولاسیون و میلی‌گرم'),
    ('admin-roles.html', 'admin_panel_settings', 'مدیران و دسترسی‌ها (RBAC)')
]

def build_nav(current_page):
    active_target = current_page
    if current_page == 'client-profile.html':
        active_target = 'client-crm.html'

    lines = ['        <nav class="flex flex-col gap-1 text-xs">']
    for href, icon, title in menu_items:
        if href == active_target:
            cls = 'flex items-center gap-2.5 px-3 py-2 rounded-xl transition-all whitespace-nowrap bg-[#d23284]/10 text-[#d23284] font-bold'
        else:
            cls = 'flex items-center gap-2.5 px-3 py-2 rounded-xl transition-all whitespace-nowrap text-slate-600 hover:bg-slate-50 hover:text-slate-900 font-medium'
        
        lines.append(f'          <a href="{href}" class="{cls}">')
        lines.append(f'            <span class="material-symbols-outlined text-[18px]">{icon}</span>')
        lines.append(f'            <span>{title}</span>')
        lines.append('          </a>')
    lines.append('        </nav>')
    return '\n'.join(lines)

nav_regex = re.compile(r'<nav class="flex flex-col gap-1 text-xs">.*?</nav>', re.DOTALL)

for page in admin_pages:
    path = os.path.join('frontend', page)
    if not os.path.exists(path):
        print(f"File not found: {page}")
        continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    new_nav = build_nav(page)
    if nav_regex.search(content):
        updated = nav_regex.sub(new_nav, content, count=1)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(updated)
        print(f"Updated nav in {page}")
    else:
        print(f"Warning: nav tag not matched in {page}")
