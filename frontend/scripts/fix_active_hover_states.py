import re
import os

base_dir = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"

# 1. Update gallery.html
gallery_path = os.path.join(base_dir, "gallery.html")
if os.path.exists(gallery_path):
    with open(gallery_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Replace category filter pills section
    pills_regex = re.compile(r'<!-- CATEGORY FILTER PILLS -->\s*<section.*?</section>', re.DOTALL)
    new_gallery_pills = '''<!-- CATEGORY FILTER PILLS -->
    <section class="flex items-center justify-start sm:justify-center gap-2 overflow-x-auto pb-2 scrollbar-none" aria-label="فیلتر تکنیک‌ها">
      <button onclick="filterGallery('all', this)" class="gallery-filter-btn active px-4 py-2 rounded-xl text-xs font-bold whitespace-nowrap transition-all shadow-xs bg-[#d23284] text-white hover:bg-[#b0246b]">
        همه نمونه‌ها (۸)
      </button>
      <button onclick="filterGallery('collagen', this)" class="gallery-filter-btn px-4 py-2 rounded-xl text-xs font-medium whitespace-nowrap transition-all bg-white text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] border border-slate-200">
        نانو کلاژن و صافی
      </button>
      <button onclick="filterGallery('botox', this)" class="gallery-filter-btn px-4 py-2 rounded-xl text-xs font-medium whitespace-nowrap transition-all bg-white text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] border border-slate-200">
        بوتاکس و پروتئین سرد
      </button>
      <button onclick="filterGallery('caviar', this)" class="gallery-filter-btn px-4 py-2 rounded-xl text-xs font-medium whitespace-nowrap transition-all bg-white text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] border border-slate-200">
        خاویارتراپی و اسپا
      </button>
      <button onclick="filterGallery('color', this)" class="gallery-filter-btn px-4 py-2 rounded-xl text-xs font-medium whitespace-nowrap transition-all bg-white text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] border border-slate-200">
        رنگ و لایت روسی
      </button>
      <button onclick="filterGallery('extension', this)" class="gallery-filter-btn px-4 py-2 rounded-xl text-xs font-medium whitespace-nowrap transition-all bg-white text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] border border-slate-200">
        اکستنشن موی طبیعی
      </button>
    </section>'''

    content = pills_regex.sub(new_gallery_pills, content, count=1)

    # Update filterGallery script
    script_regex = re.compile(r'function filterGallery\(category\)\s*\{.*?\}\s*const cases', re.DOTALL)
    new_script = '''function filterGallery(category, btnElement) {
      const items = document.querySelectorAll('.gallery-item');
      const buttons = document.querySelectorAll('.gallery-filter-btn');
      const targetBtn = btnElement || (typeof event !== 'undefined' ? event.currentTarget : null);
      
      const activeClasses = ['active', 'bg-[#d23284]', 'text-white', 'hover:bg-[#b0246b]', 'shadow-xs', 'font-bold'];
      const inactiveClasses = ['bg-white', 'text-slate-700', 'border', 'border-slate-200', 'hover:bg-[#fff5f8]', 'hover:border-[#d23284]', 'hover:text-[#d23284]', 'font-medium'];

      buttons.forEach(btn => {
        btn.classList.remove(...activeClasses);
        btn.classList.add(...inactiveClasses);
      });

      if (targetBtn) {
        targetBtn.classList.remove(...inactiveClasses);
        targetBtn.classList.add(...activeClasses);
      }

      items.forEach(item => {
        if (category === 'all' || item.dataset.category === category) {
          item.style.display = 'flex';
        } else {
          item.style.display = 'none';
        }
      });
    }

    const cases'''
    content = script_regex.sub(new_script, content, count=1)

    with open(gallery_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated gallery.html")

# 2. Update shop.html
shop_path = os.path.join(base_dir, "shop.html")
if os.path.exists(shop_path):
    with open(shop_path, "r", encoding="utf-8") as f:
        content = f.read()

    toolbar_regex = re.compile(r'<!-- Sort & Filter Toolbar -->\s*<div.*?</button>\s*</div>\s*<span class="text-xs text-slate-400">', re.DOTALL)
    new_shop_toolbar = '''<!-- Sort & Filter Toolbar -->
        <div class="bg-white p-4 rounded-xl border border-[#debec8]/40 shadow-sm flex flex-col sm:flex-row items-center justify-between gap-4 text-right">
          <div class="flex items-center gap-2 flex-wrap text-xs sm:text-sm" id="shopSortToolbar">
            <span class="text-[#574048] font-medium">مرتب‌سازی:</span>
            <button onclick="setShopSort(this)" class="shop-sort-btn active px-3 py-1.5 rounded-lg bg-[#d23284] text-white font-semibold hover:bg-[#b0246b] transition-all shadow-xs">پرفروش‌ترین‌ها</button>
            <button onclick="setShopSort(this)" class="shop-sort-btn px-3 py-1.5 rounded-lg bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] font-medium transition-all">جدیدترین</button>
            <button onclick="setShopSort(this)" class="shop-sort-btn px-3 py-1.5 rounded-lg bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] font-medium transition-all">ارزان‌ترین</button>
            <button onclick="setShopSort(this)" class="shop-sort-btn px-3 py-1.5 rounded-lg bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] font-medium transition-all">گران‌ترین</button>
          </div>
          <span class="text-xs text-slate-400">'''
    content = toolbar_regex.sub(new_shop_toolbar, content, count=1)

    # Append setShopSort script if not present
    if "function setShopSort" not in content:
        shop_script = '''
  <script>
    function setShopSort(targetBtn) {
      const buttons = document.querySelectorAll('.shop-sort-btn');
      const activeClasses = ['active', 'bg-[#d23284]', 'text-white', 'hover:bg-[#b0246b]', 'shadow-xs', 'font-semibold'];
      const inactiveClasses = ['bg-white', 'border', 'border-slate-200', 'text-slate-700', 'hover:bg-[#fff5f8]', 'hover:border-[#d23284]', 'hover:text-[#d23284]', 'font-medium'];

      buttons.forEach(btn => {
        btn.classList.remove(...activeClasses);
        btn.classList.add(...inactiveClasses);
      });

      if (targetBtn) {
        targetBtn.classList.remove(...inactiveClasses);
        targetBtn.classList.add(...activeClasses);
      }
    }
  </script>
</body>'''
        content = content.replace("</body>", shop_script)

    with open(shop_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated shop.html")

# 3. Update services.html
services_path = os.path.join(base_dir, "services.html")
if os.path.exists(services_path):
    with open(services_path, "r", encoding="utf-8") as f:
        content = f.read()

    pills_regex = re.compile(r'<!-- Category Pill Navigation -->\s*<div id="categoryTabsContainer".*?</div>', re.DOTALL)
    new_services_pills = '''<!-- Category Pill Navigation -->
    <div class="mb-8 flex items-center gap-2 overflow-x-auto pb-2 scrollbar-none" id="categoryTabsContainer">
      <button onclick="filterServices('all', this)" class="category-pill active whitespace-nowrap px-4 py-2 rounded-xl text-xs font-semibold bg-[#d23284] text-white hover:bg-[#b0246b] shadow-xs flex items-center gap-1.5 shrink-0 transition-all" data-category="all">
        <span class="material-symbols-outlined text-[16px]">auto_awesome</span>
        <span>همه لاین‌ها (۱۸)</span>
      </button>
      <button onclick="filterServices('keratin', this)" class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] flex items-center gap-1.5 shrink-0 transition-all" data-category="keratin">
        <span class="material-symbols-outlined text-[16px] text-slate-400">water_drop</span>
        <span>کراتین و احیا</span>
      </button>
      <button onclick="filterServices('botox', this)" class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] flex items-center gap-1.5 shrink-0 transition-all" data-category="botox">
        <span class="material-symbols-outlined text-[16px] text-slate-400">spa</span>
        <span>بوتاکس و پروتئین</span>
      </button>
      <button onclick="filterServices('color', this)" class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] flex items-center gap-1.5 shrink-0 transition-all" data-category="color">
        <span class="material-symbols-outlined text-[16px] text-slate-400">palette</span>
        <span>رنگ و لایت ژورنالی</span>
      </button>
      <button onclick="filterServices('haircut', this)" class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] flex items-center gap-1.5 shrink-0 transition-all" data-category="haircut">
        <span class="material-symbols-outlined text-[16px] text-slate-400">content_cut</span>
        <span>کوتاهی و موخوره‌گیری</span>
      </button>
      <button onclick="filterServices('styling', this)" class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] flex items-center gap-1.5 shrink-0 transition-all" data-category="styling">
        <span class="material-symbols-outlined text-[16px] text-slate-400">face_retouching_natural</span>
        <span>شینیون و براشینگ</span>
      </button>
      <button onclick="filterServices('nail', this)" class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] flex items-center gap-1.5 shrink-0 transition-all" data-category="nail">
        <span class="material-symbols-outlined text-[16px] text-slate-400">dry</span>
        <span>کاشت و دیزاین ناخن</span>
      </button>
      <button onclick="filterServices('lash', this)" class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] flex items-center gap-1.5 shrink-0 transition-all" data-category="lash">
        <span class="material-symbols-outlined text-[16px] text-slate-400">visibility</span>
        <span>مژه و ابرو</span>
      </button>
      <button onclick="filterServices('skincare', this)" class="category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] flex items-center gap-1.5 shrink-0 transition-all" data-category="skincare">
        <span class="material-symbols-outlined text-[16px] text-slate-400">soap</span>
        <span>فیشیال و اسکین‌کر</span>
      </button>
    </div>'''
    content = pills_regex.sub(new_services_pills, content, count=1)

    if "function filterServices" not in content:
        services_script = '''
  <script>
    function filterServices(category, btnElement) {
      const pills = document.querySelectorAll('.category-pill');
      const activeClasses = ['active', 'bg-[#d23284]', 'text-white', 'hover:bg-[#b0246b]', 'shadow-xs', 'font-semibold'];
      const inactiveClasses = ['bg-white', 'border', 'border-slate-200', 'text-slate-700', 'hover:bg-[#fff5f8]', 'hover:border-[#d23284]', 'hover:text-[#d23284]', 'font-medium'];

      pills.forEach(p => {
        p.classList.remove(...activeClasses);
        p.classList.add(...inactiveClasses);
        const icon = p.querySelector('.material-symbols-outlined');
        if (icon && p.dataset.category !== 'all') {
          icon.classList.add('text-slate-400');
          icon.classList.remove('text-white');
        }
      });

      if (btnElement) {
        btnElement.classList.remove(...inactiveClasses);
        btnElement.classList.add(...activeClasses);
        const icon = btnElement.querySelector('.material-symbols-outlined');
        if (icon) {
          icon.classList.remove('text-slate-400');
          icon.classList.add('text-white');
        }
      }
    }
  </script>
</body>'''
        content = content.replace("</body>", services_script)

    with open(services_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated services.html")

# 4. Update courses.html
courses_path = os.path.join(base_dir, "courses.html")
if os.path.exists(courses_path):
    with open(courses_path, "r", encoding="utf-8") as f:
        content = f.read()

    courses_pills_regex = re.compile(r'<!-- Category Filter Pills -->\s*<div class="flex items-center gap-2 overflow-x-auto pb-2 text-xs">.*?</div>', re.DOTALL)
    new_courses_pills = '''<!-- Category Filter Pills -->
    <div class="flex items-center gap-2 overflow-x-auto pb-2 text-xs">
      <button type="button" onclick="filterCourses('all', this)" class="course-filter-btn active px-4 py-2 rounded-xl bg-[#d23284] text-white font-bold whitespace-nowrap shadow-xs hover:bg-[#b0246b] transition-all">
        همه دوره‌ها (۶)
      </button>
      <button type="button" onclick="filterCourses('vip', this)" class="course-filter-btn px-4 py-2 rounded-xl bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] font-medium whitespace-nowrap transition-all">
        مسترکلاس‌های حضوری VIP (۳)
      </button>
      <button type="button" onclick="filterCourses('lms', this)" class="course-filter-btn px-4 py-2 rounded-xl bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] font-medium whitespace-nowrap transition-all">
        دوره‌های ویدیویی آفلاین LMS (۲)
      </button>
      <button type="button" onclick="filterCourses('workshop', this)" class="course-filter-btn px-4 py-2 rounded-xl bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] font-medium whitespace-nowrap transition-all">
        ورکشاپ‌های ۱ روزه آپدیت (۱)
      </button>
    </div>'''
    content = courses_pills_regex.sub(new_courses_pills, content, count=1)

    if "function filterCourses" not in content:
        courses_script = '''
  <script>
    function filterCourses(category, btnElement) {
      const buttons = document.querySelectorAll('.course-filter-btn');
      const activeClasses = ['active', 'bg-[#d23284]', 'text-white', 'hover:bg-[#b0246b]', 'shadow-xs', 'font-bold'];
      const inactiveClasses = ['bg-white', 'border', 'border-slate-200', 'text-slate-700', 'hover:bg-[#fff5f8]', 'hover:border-[#d23284]', 'hover:text-[#d23284]', 'font-medium'];

      buttons.forEach(btn => {
        btn.classList.remove(...activeClasses);
        btn.classList.add(...inactiveClasses);
      });

      if (btnElement) {
        btnElement.classList.remove(...inactiveClasses);
        btnElement.classList.add(...activeClasses);
      }
    }
  </script>
</body>'''
        content = content.replace("</body>", courses_script)

    with open(courses_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated courses.html")

# 5. Update admin-cms.html
cms_path = os.path.join(base_dir, "admin-cms.html")
if os.path.exists(cms_path):
    with open(cms_path, "r", encoding="utf-8") as f:
        content = f.read()

    cms_tabs_regex = re.compile(r'<!-- 3\. INTERACTIVE 4-TAB WORKSPACE SWITCHER -->\s*<div class="flex items-center gap-2 overflow-x-auto pb-2 border-b border-slate-200">.*?</div>', re.DOTALL)
    new_cms_tabs = '''<!-- 3. INTERACTIVE 4-TAB WORKSPACE SWITCHER -->
      <div class="flex items-center gap-2 overflow-x-auto pb-2 border-b border-slate-200">
        <button id="tab-btn-blog" onclick="switchTab('tab-blog')" class="tab-btn active px-4 py-2.5 rounded-xl text-xs font-bold whitespace-nowrap transition-all bg-[#d23284] text-white hover:bg-[#b0246b] shadow-xs flex items-center gap-1.5">
          <span class="material-symbols-outlined text-[18px]">article</span>
          <span>۱. مقالات و وبلاگ تریکولوژی</span>
        </button>
        <button id="tab-btn-gallery" onclick="switchTab('tab-gallery')" class="tab-btn px-4 py-2.5 rounded-xl text-xs font-medium whitespace-nowrap transition-all bg-white text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] border border-slate-200 flex items-center gap-1.5">
          <span class="material-symbols-outlined text-[18px]">collections</span>
          <span>۲. گالری نمونه‌کارهای قبل و بعد</span>
        </button>
        <button id="tab-btn-courses" onclick="switchTab('tab-courses')" class="tab-btn px-4 py-2.5 rounded-xl text-xs font-medium whitespace-nowrap transition-all bg-white text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] border border-slate-200 flex items-center gap-1.5">
          <span class="material-symbols-outlined text-[18px]">school</span>
          <span>۳. دوره‌ها و ورکشاپ‌های آکادمی</span>
        </button>
        <button id="tab-btn-reviews" onclick="switchTab('tab-reviews')" class="tab-btn px-4 py-2.5 rounded-xl text-xs font-medium whitespace-nowrap transition-all bg-white text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] border border-slate-200 flex items-center gap-1.5">
          <span class="material-symbols-outlined text-[18px]">rate_review</span>
          <span>۴. دیدگاه‌ها، اعلان‌ها و بنرها</span>
        </button>
      </div>'''
    content = cms_tabs_regex.sub(new_cms_tabs, content, count=1)

    cms_script_regex = re.compile(r'function switchTab\(tabId\)\s*\{.*?\}', re.DOTALL)
    new_cms_script = '''function switchTab(tabId) {
      document.querySelectorAll('.tab-content').forEach(el => el.classList.add('hidden'));
      const activeClasses = ['active', 'bg-[#d23284]', 'text-white', 'hover:bg-[#b0246b]', 'shadow-xs', 'font-bold'];
      const inactiveClasses = ['bg-white', 'text-slate-700', 'border', 'border-slate-200', 'hover:bg-[#fff5f8]', 'hover:border-[#d23284]', 'hover:text-[#d23284]', 'font-medium'];
      
      document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove(...activeClasses);
        btn.classList.add(...inactiveClasses);
      });
      document.getElementById(tabId).classList.remove('hidden');
      const activeBtnId = 'tab-btn-' + tabId.replace('tab-', '');
      const activeBtn = document.getElementById(activeBtnId);
      if (activeBtn) {
        activeBtn.classList.remove(...inactiveClasses);
        activeBtn.classList.add(...activeClasses);
      }
    }'''
    content = cms_script_regex.sub(new_cms_script, content, count=1)

    with open(cms_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated admin-cms.html")

# 6. Update product-detail.html
product_path = os.path.join(base_dir, "product-detail.html")
if os.path.exists(product_path):
    with open(product_path, "r", encoding="utf-8") as f:
        content = f.read()

    prod_tabs_regex = re.compile(r'<div class="flex items-center gap-2 border-b border-slate-200 pb-3 overflow-x-auto scrollbar-none">\s*<button.*?id="tab-usage".*?</div>', re.DOTALL)
    new_prod_tabs = '''<div class="flex items-center gap-2 border-b border-slate-200 pb-3 overflow-x-auto scrollbar-none" id="productTabs">
        <button onclick="switchProductTab('usage', this)" class="tab-btn active px-4 py-2 rounded-xl text-xs font-semibold bg-[#d23284] text-white hover:bg-[#b0246b] shadow-xs whitespace-nowrap transition-all" id="tab-usage">
          راهنمای مصرف و پروتکل
        </button>
        <button onclick="switchProductTab('ingredients', this)" class="tab-btn px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] whitespace-nowrap transition-all" id="tab-ingredients">
          ترکیبات شیمیایی و فرمولاسیون
        </button>
        <button onclick="switchProductTab('reviews', this)" class="tab-btn px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] whitespace-nowrap transition-all" id="tab-reviews">
          نظرات خریداران (۱۲۴)
        </button>
        <button onclick="switchProductTab('faq', this)" class="tab-btn px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] whitespace-nowrap transition-all" id="tab-faq">
          سوالات متداول
        </button>
      </div>'''
    content = prod_tabs_regex.sub(new_prod_tabs, content, count=1)

    if "function switchProductTab" not in content:
        prod_script = '''
  <script>
    function switchProductTab(tabKey, targetBtn) {
      const buttons = document.querySelectorAll('#productTabs .tab-btn');
      const activeClasses = ['active', 'bg-[#d23284]', 'text-white', 'hover:bg-[#b0246b]', 'shadow-xs', 'font-semibold'];
      const inactiveClasses = ['bg-white', 'border', 'border-slate-200', 'text-slate-700', 'hover:bg-[#fff5f8]', 'hover:border-[#d23284]', 'hover:text-[#d23284]', 'font-medium'];

      buttons.forEach(btn => {
        btn.classList.remove(...activeClasses);
        btn.classList.add(...inactiveClasses);
      });

      if (targetBtn) {
        targetBtn.classList.remove(...inactiveClasses);
        targetBtn.classList.add(...activeClasses);
      }
    }
  </script>
</body>'''
        content = content.replace("</body>", prod_script)

    with open(product_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated product-detail.html")

print("All active hover isolation updates applied successfully!")
