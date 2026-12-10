import os
import re

public_pages = [
    'academy-exam.html',
    'academy-player.html',
    'auth.html',
    'blog-post.html',
    'blog.html',
    'booking.html',
    'bridal-packages.html',
    'careers-models.html',
    'cart.html',
    'contact.html',
    'courses.html',
    'gallery.html',
    'hair-quiz.html',
    'index.html',
    'payment-callback.html',
    'product-detail.html',
    'pwa-install.html',
    'review-rewards.html',
    'service-detail.html',
    'services.html',
    'shop-homecare.html',
    'shop.html',
    'therapy-compare.html',
    'user-dashboard.html',
    'vip-club.html',
    'workshop-booking.html'
]

nav_items = [
    ('index.html', 'صفحه اصلی'),
    ('services.html', 'خدمات سالن'),
    ('booking.html', 'رزرو آنلاین'),
    ('gallery.html', 'گالری نمونه‌کار'),
    ('courses.html', 'آکادمی'),
    ('shop.html', 'فروشگاه هوم‌کر'),
    ('hair-quiz.html', 'کوئیز مو'),
    ('blog.html', 'مجله تخصصی'),
    ('contact.html', 'تماس و شعب')
]

drawer_items = [
    ('index.html', '🌸', 'صفحه اصلی'),
    ('services.html', '✨', 'خدمات و منوی قیمت‌ها'),
    ('booking.html', '📅', 'رزرو آنلاین نوبت VIP'),
    ('gallery.html', '📸', 'گالری قبل و بعد'),
    ('courses.html', '🎓', 'آکادمی و دوره‌های آموزشی'),
    ('shop.html', '🛍️', 'فروشگاه هوم‌کر تخصصی مو'),
    ('hair-quiz.html', '🔬', 'تست هوشمند سلامت مو'),
    ('blog.html', '📖', 'مجله تخصصی مو'),
    ('contact.html', '📞', 'تماس و شعب VIP')
]

def build_desktop_nav(current_page):
    lines = ['      <!-- Desktop Navigation Links (Single Line, whitespace-nowrap) -->',
             '      <nav class="hidden xl:flex items-center gap-1 whitespace-nowrap" aria-label="ناوبری اصلی">']
    for href, title in nav_items:
        is_active = (href == current_page or 
                     (current_page == 'blog-post.html' and href == 'blog.html') or 
                     (current_page in ['product-detail.html', 'shop-homecare.html'] and href == 'shop.html') or 
                     (current_page in ['service-detail.html', 'bridal-packages.html', 'therapy-compare.html'] and href == 'services.html') or 
                     (current_page in ['academy-player.html', 'academy-exam.html', 'workshop-booking.html', 'careers-models.html'] and href == 'courses.html'))
        if is_active:
            cls = 'bg-[#d23284]/10 text-[#d23284] px-2.5 py-1.5 rounded-lg text-xs font-semibold whitespace-nowrap shrink-0 transition-colors'
            lines.append(f'        <a href="{href}" aria-current="page" class="{cls}">{title}</a>')
        else:
            cls = 'text-slate-600 hover:text-[#d23284] hover:bg-pink-50/50 px-2.5 py-1.5 rounded-lg text-xs font-medium whitespace-nowrap shrink-0 transition-colors'
            lines.append(f'        <a href="{href}" class="{cls}">{title}</a>')
    lines.append('      </nav>')
    return '\n'.join(lines)

def build_drawer_nav(current_page):
    lines = ['    <!-- Mobile Dropdown Navigation Drawer -->',
             '    <div id="mobile-nav-drawer" class="xl:hidden hidden border-t border-[#debec8]/50 bg-white/98 backdrop-blur-2xl shadow-xl px-4 py-4 space-y-1">']
    for href, icon, title in drawer_items:
        if href == current_page:
            cls = 'block px-4 py-2.5 rounded-xl text-sm font-bold text-[#d23284] bg-pink-50 hover:bg-[#ffe8ee] whitespace-nowrap'
        elif href == 'booking.html':
            cls = 'block px-4 py-2.5 rounded-xl text-sm font-bold text-[#b10e6b] bg-[#ffe8ee]/60 hover:bg-[#ffe8ee] whitespace-nowrap'
        else:
            cls = 'block px-4 py-2.5 rounded-xl text-sm font-bold text-[#28161d] hover:bg-[#ffe8ee] whitespace-nowrap'
        lines.append(f'      <a href="{href}" class="{cls}">{icon} {title}</a>')
    lines.append('      <div class="my-2 border-t border-[#debec8]/40"></div>')
    lines.append('      <a href="user-dashboard.html" class="block px-4 py-2.5 rounded-xl text-sm font-bold text-[#d23284] hover:bg-[#ffe8ee] whitespace-nowrap">👤 حساب کاربری و نوبت‌های من</a>')
    lines.append('    </div>')
    return '\n'.join(lines)

nav_regex = re.compile(r'(?:<!-- Desktop Navigation Links.*?-->\s*)?<nav[^>]*aria-label=[\'"]ناوبری اصلی[\'"][^>]*>.*?</nav>', re.DOTALL)
drawer_regex = re.compile(r'(?:<!-- Mobile Dropdown Navigation Drawer -->\s*)?<div id="mobile-nav-drawer".*?</div>(?:\s*</header>)?', re.DOTALL)

for page in public_pages:
    path = os.path.join('frontend', page)
    if not os.path.exists(path):
        continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    new_desktop = build_desktop_nav(page)
    new_drawer = build_drawer_nav(page)

    updated = content
    if nav_regex.search(updated):
        updated = nav_regex.sub(new_desktop, updated, count=1)
    else:
        print(f"Warning: desktop nav not matched in {page}")

    if drawer_regex.search(updated):
        updated = drawer_regex.sub(new_drawer, updated, count=1)
    else:
        print(f"Warning: mobile drawer not matched in {page}")

    # Ensure academy link in footers points to courses.html
    updated = updated.replace('href="academy-player.html">کاتالوگ دوره‌های آموزشی</a>',
                              'href="courses.html">کاتالوگ دوره‌های آموزشی</a>')
    updated = updated.replace('href="academy.html"', 'href="courses.html"')

    # Save
    with open(path, 'w', encoding='utf-8') as f:
        f.write(updated)
    print(f"Updated public nav in {page}")
