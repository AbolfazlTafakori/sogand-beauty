import re

with open('frontend/services.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Enhance the search bar and ensure pristine SVG search icon
old_search_bar = r'<!-- Live Instant Search Bar.*?<!-- Micro suggestion tags -->'
new_search_bar = '''<!-- Live Instant Search Bar (Pristine SVG Search Icon, Zero Glitch) -->
        <div class="w-full max-w-xl relative mt-2">
          <div class="relative flex items-center bg-slate-50 border border-slate-200 rounded-2xl p-1.5 focus-within:bg-white focus-within:border-[#d23284] focus-within:ring-2 focus-within:ring-[#d23284]/20 transition-all shadow-xs">
            <!-- Pristine Inline SVG Magnifying Glass (Clean Vector - Zero font ligatures or _RK text glitches) -->
            <div class="flex items-center justify-center w-8 h-8 rounded-xl bg-pink-50 text-[#d23284] shrink-0 mr-1.5 ml-2">
              <svg width="18" height="18" class="w-4.5 h-4.5 text-[#d23284]" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24" aria-hidden="true">
                <path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-5.197-5.197m0 0A7.5 7.5 0 105.196 5.196a7.5 7.5 0 0010.607 10.607z"/>
              </svg>
            </div>
            <input autocomplete="off" class="w-full bg-transparent border-0 text-xs sm:text-sm text-slate-800 placeholder:text-slate-400 focus:outline-none pr-1 pl-2 font-medium" id="serviceSearchInput" placeholder="جستجوی هوشمند خدمت، لاین تخصصی یا تکنیک مورد نظر..." type="text"/>
            
            <!-- Clear Button -->
            <button id="clearSearchBtn" type="button" aria-label="پاک کردن جستجو" class="hidden w-7 h-7 rounded-lg bg-slate-200 hover:bg-slate-300 text-slate-600 items-center justify-center transition-colors shrink-0 mx-1 cursor-pointer">
              <svg width="14" height="14" class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/>
              </svg>
            </button>
            
            <!-- Smart Filter Trigger Button (#openSmartFilterBtn) -->
            <button id="openSmartFilterBtn" type="button" class="shrink-0 flex items-center gap-1.5 bg-white hover:bg-[#fff5f8] border border-slate-200 hover:border-[#d23284] px-3.5 py-2 rounded-xl text-[#d23284] text-xs font-bold cursor-pointer shadow-xs select-none transition-all group">
              <svg width="15" height="15" class="w-3.5 h-3.5 text-[#d23284] group-hover:rotate-45 transition-transform" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M12 6V4m0 2a2 2 0 100 4m0-4a2 2 0 110 4m-6 8a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4m6 6v10m6-2a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4"/>
              </svg>
              <span>فیلتر هوشمند</span>
              <span id="filterIndicatorDot" class="hidden w-2 h-2 rounded-full bg-[#d23284] animate-pulse"></span>
            </button>
          </div>

          <!-- Micro suggestion tags -->'''

html, count_search = re.subn(old_search_bar, new_search_bar, html, count=1, flags=re.DOTALL)
print(f"Replaced Search Bar: {count_search}")

# 2. Enhance Toolbar with Active Filter Badges Container & Styled Sorting Dropdown
old_toolbar = r'<!-- Section Counter & Sorting Bar.*?<!-- 8 Equal-Height Comprehensive Service Cards -->'
new_toolbar = '''<!-- Section Counter & Sorting Bar (Active Filter Badges & Styled Sort Dropdown) -->
        <div class="bg-white p-4 rounded-2xl border border-slate-200/80 shadow-xs flex flex-wrap items-center justify-between gap-4">
          <div class="flex items-center gap-2 flex-wrap" id="resultsToolbarLeft">
            <span class="text-xs font-bold text-slate-800">لیست لاین‌های تخصصی</span>
            <span class="bg-pink-50 text-[#d23284] text-xs font-semibold px-2.5 py-1 rounded-lg whitespace-nowrap" id="resultsCountBadge">۸ سرویس منتخب</span>
            
            <!-- Dynamic Active Smart Filter Badges Container (Part 2) -->
            <div id="activeFilterBadgesContainer" class="flex items-center gap-1.5 flex-wrap"></div>

            <!-- Legacy fallback badge for full backwards-compatibility -->
            <span id="smartFilterActiveBadge" class="hidden items-center gap-1.5 bg-[#fff0f6] border border-[#f5c2da] text-[#a81c64] text-xs font-semibold px-2.5 py-1 rounded-lg">
              <svg width="13" height="13" class="w-3.5 h-3.5 text-[#d23284]" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6V4m0 2a2 2 0 100 4m0-4a2 2 0 110 4m-6 8a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4m6 6v10m6-2a2 2 0 100-4m0 4a2 2 0 110-4m0 4v2m0-6V4"/>
              </svg>
              <span>فیلتر هوشمند فعال</span>
              <button id="removeSmartFilterPill" type="button" aria-label="حذف فیلتر هوشمند" class="text-[#a81c64] hover:text-rose-700 mr-1 cursor-pointer font-bold">✕</button>
            </span>
          </div>

          <!-- Sorting Dropdown -->
          <div class="flex items-center gap-2 text-xs">
            <span class="text-slate-500 whitespace-nowrap font-medium">مرتب‌سازی:</span>
            <div class="relative">
              <select id="serviceSortSelect" class="appearance-none bg-slate-50 border border-slate-200 hover:border-slate-300 rounded-xl pr-3 pl-8 py-2 text-xs text-slate-700 font-semibold focus:outline-none focus:border-[#d23284] focus:ring-2 focus:ring-[#d23284]/20 cursor-pointer transition-all">
                <option value="rating">محبوب‌ترین خدمات (پیش‌فرض)</option>
                <option value="price-asc">ارزان‌ترین تعرفه پایه (صعودی)</option>
                <option value="price-desc">لوکس‌ترین و VIP‌ترین تعرفه (نزولی)</option>
                <option value="duration">کوتاه‌ترین زمان اجرا</option>
              </select>
              <div class="pointer-events-none absolute left-2.5 top-1/2 -translate-y-1/2 text-slate-400">
                <svg width="14" height="14" class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7"/>
                </svg>
              </div>
            </div>
          </div>
        </div>

        <!-- 8 Equal-Height Comprehensive Service Cards -->'''

html, count_toolbar = re.subn(old_toolbar, new_toolbar, html, count=1, flags=re.DOTALL)
print(f"Replaced Toolbar: {count_toolbar}")

# 3. Upgrade Modal Container with Smooth Animation & ID for modalCard
old_modal_card = r'<div id="smartFilterModal" class="hidden fixed inset-0 z-50 bg-slate-900/50 backdrop-blur-xs flex items-center justify-center p-4">\s*<div class="bg-white rounded-2xl shadow-2xl border border-slate-200 w-full max-w-xl overflow-hidden flex flex-col max-h-\[90vh\] text-right" onclick="event\.stopPropagation\(\)">'
new_modal_card = '''<div id="smartFilterModal" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-sm flex items-center justify-center p-4 transition-opacity duration-200">
    <div id="smartFilterModalCard" class="bg-white rounded-2xl shadow-2xl border border-slate-200 w-full max-w-xl overflow-hidden flex flex-col max-h-[90vh] text-right transform transition-all duration-200 scale-95 opacity-0" onclick="event.stopPropagation()">'''

html, count_modal = re.subn(old_modal_card, new_modal_card, html, count=1)
print(f"Replaced Modal Card: {count_modal}")

# 4. Upgrade JavaScript in services.html
old_js_pattern = r'<script>\s*document\.addEventListener\(\'DOMContentLoaded\', \(\) => \{.*?\}\);\s*</script>'

new_js_html = '''<script>
    document.addEventListener('DOMContentLoaded', () => {
      const searchInput = document.getElementById('serviceSearchInput');
      const clearSearchBtn = document.getElementById('clearSearchBtn');
      const quickFilterBtns = document.querySelectorAll('.quick-filter-btn');
      const categoryPills = document.querySelectorAll('.category-pill');
      const sidebarCategoryBtns = document.querySelectorAll('.sidebar-category-btn');
      const sortSelect = document.getElementById('serviceSortSelect');
      const servicesGrid = document.getElementById('servicesGrid');
      const noResultsState = document.getElementById('noResultsState');
      const resultsCountBadge = document.getElementById('resultsCountBadge');
      const resetFiltersBtn = document.getElementById('resetFiltersBtn');

      // Smart Filter Elements
      const openSmartFilterBtn = document.getElementById('openSmartFilterBtn');
      const closeSmartFilterModal = document.getElementById('closeSmartFilterModal');
      const smartFilterModal = document.getElementById('smartFilterModal');
      const smartFilterModalCard = document.getElementById('smartFilterModalCard');
      const smartFilterActiveBadge = document.getElementById('smartFilterActiveBadge');
      const removeSmartFilterPill = document.getElementById('removeSmartFilterPill');
      const activeFilterBadgesContainer = document.getElementById('activeFilterBadgesContainer');
      const filterIndicatorDot = document.getElementById('filterIndicatorDot');
      const applySmartFilterBtn = document.getElementById('applySmartFilterBtn');
      const resetSmartFilterBtn = document.getElementById('resetSmartFilterBtn');
      const priceBtns = document.querySelectorAll('.smart-price-btn');
      const durationBtns = document.querySelectorAll('.smart-duration-btn');
      const featureCheckboxes = document.querySelectorAll('.smart-feature-checkbox');
      const straightnessBtns = document.querySelectorAll('.smart-straightness-btn');

      let currentCategory = 'all';
      let searchQuery = '';
      let currentSort = 'rating';

      // Smart filter selections
      let activePriceRange = null; // 'under-2m', '2m-4m', 'above-4m'
      let activeDurationRange = null; // 'under-1h', '1h-3h', 'above-3h'
      let activeFeatures = []; // ['herbal', 'guarantee', ...]
      let activeStraightness = null; // 'glass-straight', 'deep-repair', 'scalp-therapy'

      const priceLabels = {
        'under-2m': 'زیر ۲ میلیون',
        '2m-4m': '۲ تا ۴ میلیون',
        'above-4m': 'بالای ۴ میلیون'
      };

      const durationLabels = {
        'under-1h': 'کمتر از ۱ ساعت',
        '1h-3h': '۱ تا ۳ ساعت',
        'above-3h': 'بیش از ۳ ساعت'
      };

      const featureLabels = {
        'herbal': 'مواد گیاهی بدون بو',
        'guarantee': 'ضمانت ۱ ساله',
        'no-quarantine': 'بدون قرنطینه',
        'bleached': 'مناسب موهای دکلره'
      };

      const straightnessLabels = {
        'glass-straight': 'صافی ۱۰۰٪ شیشه‌ای',
        'deep-repair': 'احیا تخصصی تار مو',
        'scalp-therapy': 'درمان و احیا اسکالپ'
      };

      // Convert Latin digits to Persian digits
      const toPersianDigits = (num) => {
        const persianMap = ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹'];
        return String(num).replace(/[0-9]/g, d => persianMap[d]);
      };

      // Button toggle styling helper
      function toggleButtonSelection(btn, isSelected) {
        if (!btn) return;
        if (isSelected) {
          btn.classList.remove('bg-slate-50', 'text-slate-700', 'border-slate-200', 'font-medium');
          btn.classList.add('bg-[#d23284]', 'text-white', 'border-[#d23284]', 'font-bold', 'shadow-xs');
        } else {
          btn.classList.remove('bg-[#d23284]', 'text-white', 'border-[#d23284]', 'font-bold', 'shadow-xs');
          btn.classList.add('bg-slate-50', 'text-slate-700', 'border-slate-200', 'font-medium');
        }
      }

      // Single select toggle for button groups
      function wireButtonGroup(buttons, onSelect) {
        buttons.forEach(btn => {
          btn.addEventListener('click', () => {
            const isAlreadyActive = btn.classList.contains('bg-[#d23284]');
            buttons.forEach(b => toggleButtonSelection(b, false));
            if (!isAlreadyActive) {
              toggleButtonSelection(btn, true);
              onSelect(btn);
            } else {
              onSelect(null);
            }
          });
        });
      }

      wireButtonGroup(priceBtns, (btn) => {
        activePriceRange = btn ? btn.dataset.priceRange : null;
      });

      wireButtonGroup(durationBtns, (btn) => {
        activeDurationRange = btn ? btn.dataset.durationRange : null;
      });

      wireButtonGroup(straightnessBtns, (btn) => {
        activeStraightness = btn ? btn.dataset.straightness : null;
      });

      // Synchronize Category Active State (Pills + Sidebar)
      function updateActiveCategoryUI(cat) {
        currentCategory = cat;

        // 1. Update Horizontal Pills
        categoryPills.forEach(pill => {
          const match = (pill.dataset.category === cat);
          if (match) {
            pill.className = 'category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-semibold bg-[#d23284] text-white border border-[#d23284] shadow-xs flex items-center gap-1.5 shrink-0 transition-colors';
            const icon = pill.querySelector('svg');
            if (icon) icon.classList.remove('text-slate-400');
          } else {
            pill.className = 'category-pill whitespace-nowrap px-4 py-2 rounded-xl text-xs font-medium bg-white border border-slate-200 text-slate-700 hover:bg-[#fff5f8] hover:border-[#d23284] hover:text-[#d23284] flex items-center gap-1.5 shrink-0 transition-colors';
            const icon = pill.querySelector('svg');
            if (icon && pill.dataset.category !== 'all') icon.classList.add('text-slate-400');
          }
        });

        // 2. Update Sidebar Category Buttons
        sidebarCategoryBtns.forEach(btn => {
          const match = (btn.dataset.category === cat);
          if (match) {
            btn.className = 'sidebar-category-btn w-full flex items-center justify-between p-2.5 rounded-xl transition-all bg-[#fff0f6] text-[#d23284] font-bold border-r-4 border-[#d23284]';
          } else {
            btn.className = 'sidebar-category-btn w-full flex items-center justify-between p-2.5 rounded-xl transition-all hover:bg-slate-50 text-slate-600 border-r-4 border-transparent font-medium';
          }
        });
      }

      // Render Individual Active Filter Badges (Part 2)
      function renderActiveFilterBadges() {
        if (!activeFilterBadgesContainer) return;
        activeFilterBadgesContainer.innerHTML = '';

        const hasAnySmartFilter = Boolean(activePriceRange || activeDurationRange || activeFeatures.length > 0 || activeStraightness);

        if (filterIndicatorDot) {
          if (hasAnySmartFilter) filterIndicatorDot.classList.remove('hidden');
          else filterIndicatorDot.classList.add('hidden');
        }

        if (!hasAnySmartFilter) {
          if (smartFilterActiveBadge) smartFilterActiveBadge.classList.add('hidden');
          return;
        }

        // Price badge
        if (activePriceRange && priceLabels[activePriceRange]) {
          const badge = document.createElement('span');
          badge.className = 'inline-flex items-center gap-1.5 bg-[#fff0f6] border border-[#f5c2da] text-[#a81c64] text-xs font-semibold px-2.5 py-1 rounded-lg shadow-2xs';
          badge.innerHTML = `<span>قیمت: ${priceLabels[activePriceRange]}</span><button type="button" aria-label="حذف فیلتر قیمت" class="text-[#a81c64] hover:text-rose-700 font-bold text-xs cursor-pointer">✕</button>`;
          badge.querySelector('button').addEventListener('click', () => {
            activePriceRange = null;
            priceBtns.forEach(b => toggleButtonSelection(b, false));
            filterAndSortServices();
          });
          activeFilterBadgesContainer.appendChild(badge);
        }

        // Duration badge
        if (activeDurationRange && durationLabels[activeDurationRange]) {
          const badge = document.createElement('span');
          badge.className = 'inline-flex items-center gap-1.5 bg-[#fff0f6] border border-[#f5c2da] text-[#a81c64] text-xs font-semibold px-2.5 py-1 rounded-lg shadow-2xs';
          badge.innerHTML = `<span>زمان: ${durationLabels[activeDurationRange]}</span><button type="button" aria-label="حذف فیلتر زمان" class="text-[#a81c64] hover:text-rose-700 font-bold text-xs cursor-pointer">✕</button>`;
          badge.querySelector('button').addEventListener('click', () => {
            activeDurationRange = null;
            durationBtns.forEach(b => toggleButtonSelection(b, false));
            filterAndSortServices();
          });
          activeFilterBadgesContainer.appendChild(badge);
        }

        // Material Checkbox badges
        activeFeatures.forEach(featKey => {
          if (featureLabels[featKey]) {
            const badge = document.createElement('span');
            badge.className = 'inline-flex items-center gap-1.5 bg-[#fff0f6] border border-[#f5c2da] text-[#a81c64] text-xs font-semibold px-2.5 py-1 rounded-lg shadow-2xs';
            badge.innerHTML = `<span>${featureLabels[featKey]}</span><button type="button" aria-label="حذف فیلتر ${featureLabels[featKey]}" class="text-[#a81c64] hover:text-rose-700 font-bold text-xs cursor-pointer">✕</button>`;
            badge.querySelector('button').addEventListener('click', () => {
              activeFeatures = activeFeatures.filter(f => f !== featKey);
              featureCheckboxes.forEach(cb => {
                if (cb.value === featKey) cb.checked = false;
              });
              filterAndSortServices();
            });
            activeFilterBadgesContainer.appendChild(badge);
          }
        });

        // Straightness badge
        if (activeStraightness && straightnessLabels[activeStraightness]) {
          const badge = document.createElement('span');
          badge.className = 'inline-flex items-center gap-1.5 bg-[#fff0f6] border border-[#f5c2da] text-[#a81c64] text-xs font-semibold px-2.5 py-1 rounded-lg shadow-2xs';
          badge.innerHTML = `<span>${straightnessLabels[activeStraightness]}</span><button type="button" aria-label="حذف فیلتر صافی" class="text-[#a81c64] hover:text-rose-700 font-bold text-xs cursor-pointer">✕</button>`;
          badge.querySelector('button').addEventListener('click', () => {
            activeStraightness = null;
            straightnessBtns.forEach(b => toggleButtonSelection(b, false));
            filterAndSortServices();
          });
          activeFilterBadgesContainer.appendChild(badge);
        }

        // Clear All Chip
        const clearAllBtn = document.createElement('button');
        clearAllBtn.type = 'button';
        clearAllBtn.className = 'text-xs text-rose-600 hover:text-rose-800 hover:underline font-bold px-1.5 py-0.5 cursor-pointer';
        clearAllBtn.textContent = 'حذف همه فیلترها';
        clearAllBtn.addEventListener('click', () => {
          clearSmartFilters();
          filterAndSortServices();
        });
        activeFilterBadgesContainer.appendChild(clearAllBtn);
      }

      // Live Filtering and Sorting Core
      function filterAndSortServices() {
        if (!servicesGrid) return;
        const cards = Array.from(servicesGrid.querySelectorAll('.service-card'));
        const query = searchQuery.trim().toLowerCase();

        // Render badges
        renderActiveFilterBadges();

        let visibleCards = [];

        cards.forEach(card => {
          const category = card.dataset.category || '';
          const title = (card.querySelector('h3')?.textContent || '').toLowerCase();
          const desc = (card.querySelector('p')?.textContent || '').toLowerCase();
          const keywords = (card.dataset.keywords || '').toLowerCase();
          const badges = Array.from(card.querySelectorAll('span')).map(s => s.textContent.toLowerCase()).join(' ');
          const price = parseFloat(card.dataset.price || '0');
          const duration = parseFloat(card.dataset.duration || '0');
          const straightness = card.dataset.straightness || '';
          const features = (card.dataset.features || '').split(',').map(f => f.trim());

          // 1. Category Matching
          const categoryMatch = (currentCategory === 'all' || category === currentCategory);

          // 2. Search Matching
          const searchMatch = !query || title.includes(query) || desc.includes(query) || keywords.includes(query) || badges.includes(query);

          // 3. Smart Filter Matching
          let smartMatch = true;

          // Price range
          if (activePriceRange === 'under-2m' && price >= 2000000) smartMatch = false;
          if (activePriceRange === '2m-4m' && (price < 2000000 || price > 4000000)) smartMatch = false;
          if (activePriceRange === 'above-4m' && price <= 4000000) smartMatch = false;

          // Duration range
          if (activeDurationRange === 'under-1h' && duration > 60) smartMatch = false;
          if (activeDurationRange === '1h-3h' && (duration <= 60 || duration > 180)) smartMatch = false;
          if (activeDurationRange === 'above-3h' && duration <= 180) smartMatch = false;

          // Straightness level
          if (activeStraightness && straightness !== activeStraightness) smartMatch = false;

          // Features checkboxes
          if (activeFeatures.length > 0) {
            for (const reqFeature of activeFeatures) {
              if (!features.includes(reqFeature)) {
                smartMatch = false;
                break;
              }
            }
          }

          if (categoryMatch && searchMatch && smartMatch) {
            card.classList.remove('hidden');
            visibleCards.push(card);
          } else {
            card.classList.add('hidden');
          }
        });

        // Sorting
        visibleCards.sort((a, b) => {
          const priceA = parseFloat(a.dataset.price || '0');
          const priceB = parseFloat(b.dataset.price || '0');
          const ratingA = parseFloat(a.dataset.rating || '0');
          const ratingB = parseFloat(b.dataset.rating || '0');
          const durA = parseFloat(a.dataset.duration || '0');
          const durB = parseFloat(b.dataset.duration || '0');

          if (currentSort === 'rating') {
            return ratingB - ratingA;
          } else if (currentSort === 'price-asc') {
            return priceA - priceB;
          } else if (currentSort === 'price-desc') {
            return priceB - priceA;
          } else if (currentSort === 'duration') {
            return durA - durB;
          }
          return 0;
        });

        // Re-append sorted cards in DOM order
        visibleCards.forEach(card => servicesGrid.appendChild(card));

        // Update Counter in Persian Digits
        if (resultsCountBadge) {
          resultsCountBadge.textContent = `${toPersianDigits(visibleCards.length)} سرویس منتخب`;
        }

        // Toggle No Results State
        if (visibleCards.length === 0) {
          if (noResultsState) noResultsState.classList.remove('hidden');
          servicesGrid.classList.add('hidden');
        } else {
          if (noResultsState) noResultsState.classList.add('hidden');
          servicesGrid.classList.remove('hidden');
        }
      }

      // Horizontal Pills Click Event
      categoryPills.forEach(pill => {
        pill.addEventListener('click', () => {
          updateActiveCategoryUI(pill.dataset.category);
          filterAndSortServices();
        });
      });

      // Right Sidebar Category Buttons Click Event
      sidebarCategoryBtns.forEach(btn => {
        btn.addEventListener('click', () => {
          updateActiveCategoryUI(btn.dataset.category);
          filterAndSortServices();
        });
      });

      // Search Input Event
      if (searchInput) {
        searchInput.addEventListener('input', (e) => {
          searchQuery = e.target.value;
          if (clearSearchBtn) {
            if (searchQuery.trim().length > 0) {
              clearSearchBtn.classList.remove('hidden');
              clearSearchBtn.classList.add('flex');
            } else {
              clearSearchBtn.classList.add('hidden');
              clearSearchBtn.classList.remove('flex');
            }
          }
          filterAndSortServices();
        });
      }

      // Clear Search Button
      if (clearSearchBtn) {
        clearSearchBtn.addEventListener('click', () => {
          if (searchInput) {
            searchInput.value = '';
          }
          searchQuery = '';
          clearSearchBtn.classList.add('hidden');
          clearSearchBtn.classList.remove('flex');
          filterAndSortServices();
          searchInput?.focus();
        });
      }

      // Quick Search Tags Click Event
      quickFilterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
          const term = btn.dataset.search || btn.textContent.trim();
          if (searchInput) {
            searchInput.value = term;
          }
          searchQuery = term;
          if (clearSearchBtn) {
            clearSearchBtn.classList.remove('hidden');
            clearSearchBtn.classList.add('flex');
          }
          filterAndSortServices();
        });
      });

      // Sort Select Event
      if (sortSelect) {
        sortSelect.addEventListener('change', (e) => {
          currentSort = e.target.value;
          filterAndSortServices();
        });
      }

      // Open Smart Filter Modal with smooth scale & opacity
      function openModal() {
        if (!smartFilterModal || !smartFilterModalCard) return;
        smartFilterModal.classList.remove('hidden');
        requestAnimationFrame(() => {
          smartFilterModalCard.classList.remove('scale-95', 'opacity-0');
          smartFilterModalCard.classList.add('scale-100', 'opacity-100');
        });
      }

      // Close Smart Filter Modal
      function closeModal() {
        if (!smartFilterModal || !smartFilterModalCard) return;
        smartFilterModalCard.classList.remove('scale-100', 'opacity-100');
        smartFilterModalCard.classList.add('scale-95', 'opacity-0');
        setTimeout(() => {
          smartFilterModal.classList.add('hidden');
        }, 150);
      }

      if (openSmartFilterBtn) openSmartFilterBtn.addEventListener('click', openModal);
      if (closeSmartFilterModal) closeSmartFilterModal.addEventListener('click', closeModal);
      if (smartFilterModal) {
        smartFilterModal.addEventListener('click', (e) => {
          if (e.target === smartFilterModal) closeModal();
        });
      }
      document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && smartFilterModal && !smartFilterModal.classList.contains('hidden')) {
          closeModal();
        }
      });

      // Apply Smart Filter Button
      if (applySmartFilterBtn) {
        applySmartFilterBtn.addEventListener('click', () => {
          activeFeatures = Array.from(featureCheckboxes)
            .filter(cb => cb.checked)
            .map(cb => cb.value);
          closeModal();
          filterAndSortServices();
        });
      }

      // Reset Smart Filter Helper
      function clearSmartFilters() {
        activePriceRange = null;
        activeDurationRange = null;
        activeFeatures = [];
        activeStraightness = null;

        priceBtns.forEach(b => toggleButtonSelection(b, false));
        durationBtns.forEach(b => toggleButtonSelection(b, false));
        straightnessBtns.forEach(b => toggleButtonSelection(b, false));
        featureCheckboxes.forEach(cb => { cb.checked = false; });

        if (smartFilterActiveBadge) {
          smartFilterActiveBadge.classList.add('hidden');
          smartFilterActiveBadge.classList.remove('inline-flex');
        }
        if (filterIndicatorDot) {
          filterIndicatorDot.classList.add('hidden');
        }
        if (activeFilterBadgesContainer) {
          activeFilterBadgesContainer.innerHTML = '';
        }
      }

      // Reset Button inside modal
      if (resetSmartFilterBtn) {
        resetSmartFilterBtn.addEventListener('click', () => {
          clearSmartFilters();
          closeModal();
          filterAndSortServices();
        });
      }

      // Remove Smart Filter Pill on Toolbar
      if (removeSmartFilterPill) {
        removeSmartFilterPill.addEventListener('click', () => {
          clearSmartFilters();
          filterAndSortServices();
        });
      }

      // Reset Filters Button in No Results State
      if (resetFiltersBtn) {
        resetFiltersBtn.addEventListener('click', () => {
          if (searchInput) searchInput.value = '';
          searchQuery = '';
          if (clearSearchBtn) {
            clearSearchBtn.classList.add('hidden');
            clearSearchBtn.classList.remove('flex');
          }
          updateActiveCategoryUI('all');
          clearSmartFilters();
          if (sortSelect) {
            sortSelect.value = 'rating';
            currentSort = 'rating';
          }
          filterAndSortServices();
        });
      }

      // Initial Filter & Sort Execution
      filterAndSortServices();
    });
  </script>'''

html, count_js = re.subn(old_js_pattern, new_js_html, html, count=1, flags=re.DOTALL)
print(f"Replaced JS: {count_js}")

with open('frontend/services.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("services.html successfully updated!")
