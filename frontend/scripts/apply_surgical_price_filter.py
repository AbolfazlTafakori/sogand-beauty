import re

# 1. Update theme.css
css_rules = '''
/* Dual Range Input Slider (Production-Grade Pointer-Events Isolation) */
.dual-range-input {
  pointer-events: none !important;
  -webkit-appearance: none !important;
  appearance: none !important;
  background: transparent !important;
  border: none !important;
  outline: none !important;
}

.dual-range-input::-webkit-slider-runnable-track {
  height: 8px !important;
  background: transparent !important;
  border: none !important;
}

.dual-range-input::-moz-range-track {
  height: 8px !important;
  background: transparent !important;
  border: none !important;
}

.dual-range-input::-webkit-slider-thumb {
  pointer-events: auto !important;
  -webkit-appearance: none !important;
  appearance: none !important;
  width: 18px !important;
  height: 18px !important;
  border-radius: 9999px !important;
  background-color: #ffffff !important;
  border: 2.5px solid #d23284 !important;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.25) !important;
  cursor: pointer !important;
  margin-top: -5px !important;
  transition: transform 0.15s ease, box-shadow 0.15s ease !important;
}

.dual-range-input::-moz-range-thumb {
  pointer-events: auto !important;
  width: 18px !important;
  height: 18px !important;
  border-radius: 9999px !important;
  background-color: #ffffff !important;
  border: 2.5px solid #d23284 !important;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.25) !important;
  cursor: pointer !important;
  transition: transform 0.15s ease, box-shadow 0.15s ease !important;
}

.dual-range-input:active::-webkit-slider-thumb {
  cursor: grabbing !important;
  transform: scale(1.2) !important;
  box-shadow: 0 2px 8px rgba(210, 50, 132, 0.4) !important;
}

.dual-range-input:active::-moz-range-thumb {
  cursor: grabbing !important;
  transform: scale(1.2) !important;
  box-shadow: 0 2px 8px rgba(210, 50, 132, 0.4) !important;
}
'''

with open('frontend/src/css/theme.css', 'r', encoding='utf-8') as f:
    theme_css = f.read()

if '.dual-range-input' not in theme_css:
    theme_css += css_rules
    with open('frontend/src/css/theme.css', 'w', encoding='utf-8') as f:
        f.write(theme_css)
    print("Added .dual-range-input styles to theme.css")
else:
    print(".dual-range-input already in theme.css")

# 2. Update shop.html
with open('frontend/shop.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace HTML structure
old_block_regex = r'(?:<!-- Price Range Slider.*?-->\s*)?<div class="space-y-4 pt-4 border-t border-slate-100">.*?</div>\s*</div>\s*(?=<!-- Smart Hair Quiz)'

new_html_block = '''<!-- بخش محدوده قیمت استاندارد و حرفهای -->
          <div class="pt-5 border-t border-slate-100" id="shopPriceFilterWidget">
            <div class="flex items-center justify-between mb-3.5">
              <h4 class="text-xs font-extrabold text-slate-800 flex items-center gap-1.5">
                <span class="w-1.5 h-1.5 rounded-full bg-[#d23284]"></span>
                محدوده قیمت
              </h4>
              <span class="text-[11px] font-medium text-slate-400">تومان</span>
            </div>

            <!-- باکسهای نمایش بازه انتخابی (از / تا) -->
            <div class="grid grid-cols-2 gap-2.5 mb-4">
              <div class="bg-slate-50 border border-slate-200/90 rounded-xl px-3 py-2 flex flex-col">
                <span class="text-[10px] font-medium text-slate-400 mb-0.5">از (حداقل)</span>
                <div class="flex items-center justify-between">
                  <span id="priceMinDisplay" class="text-xs font-extrabold text-slate-800">۳۵۰,۰۰۰</span>
                  <span class="text-[10px] text-slate-400">تومان</span>
                </div>
              </div>
              <div class="bg-[#fff0f6]/70 border border-[#f5c2da] rounded-xl px-3 py-2 flex flex-col">
                <span class="text-[10px] font-medium text-[#a81c64] mb-0.5">تا (حداکثر)</span>
                <div class="flex items-center justify-between">
                  <span id="priceMaxDisplay" class="text-xs font-extrabold text-[#d23284]">۴,۵۰۰,۰۰۰</span>
                  <span class="text-[10px] text-[#a81c64]">تومان</span>
                </div>
              </div>
            </div>

            <!-- اسلایدر دوطرفه استاندارد (LTR ایزوله برای دقت ۱۰۰٪ مختصات) -->
            <div class="px-1 py-2" dir="ltr">
              <div class="relative h-2 w-full rounded-full bg-slate-200">
                <!-- نوار رنگی فعال بین دو دستگیره -->
                <div id="priceRangeProgress" class="absolute h-full bg-gradient-to-r from-[#d23284] to-[#f06292] rounded-full" style="left: 0%; right: 0%;"></div>

                <!-- دو اینپوت رنج واقعی با pointer-events فقط روی دایره دستگیره -->
                <input
                  type="range"
                  id="priceRangeMin"
                  min="350000"
                  max="4500000"
                  step="50000"
                  value="350000"
                  aria-label="حداقل قیمت"
                  class="dual-range-input absolute inset-0 w-full h-2 appearance-none bg-transparent pointer-events-none m-0"
                />
                <input
                  type="range"
                  id="priceRangeMax"
                  min="350000"
                  max="4500000"
                  step="50000"
                  value="4500000"
                  aria-label="حداکثر قیمت"
                  class="dual-range-input absolute inset-0 w-full h-2 appearance-none bg-transparent pointer-events-none m-0"
                />
              </div>

              <!-- راهنمای ظریف ابتدا و انتهای بازه -->
              <div class="flex items-center justify-between text-[10px] text-slate-400 mt-2.5 font-medium">
                <span>ارزانترین (۳۵۰ هزار)</span>
                <span>لوکسترین (۴.۵ میلیون)</span>
              </div>
            </div>
          </div>

          '''

html, count = re.subn(old_block_regex, lambda m: new_html_block, html, flags=re.DOTALL)
print(f"Replaced price widget HTML: {count} matches")

# Inject inline style in <head> for instant rendering
style_block = '''  <style>
    .dual-range-input {
      pointer-events: none !important;
      -webkit-appearance: none !important;
      appearance: none !important;
      background: transparent !important;
      border: none !important;
      outline: none !important;
    }
    .dual-range-input::-webkit-slider-runnable-track {
      height: 8px !important;
      background: transparent !important;
      border: none !important;
    }
    .dual-range-input::-moz-range-track {
      height: 8px !important;
      background: transparent !important;
      border: none !important;
    }
    .dual-range-input::-webkit-slider-thumb {
      pointer-events: auto !important;
      -webkit-appearance: none !important;
      appearance: none !important;
      width: 18px !important;
      height: 18px !important;
      border-radius: 9999px !important;
      background-color: #ffffff !important;
      border: 2.5px solid #d23284 !important;
      box-shadow: 0 1px 4px rgba(0, 0, 0, 0.25) !important;
      cursor: pointer !important;
      margin-top: -5px !important;
      transition: transform 0.15s ease, box-shadow 0.15s ease !important;
    }
    .dual-range-input::-moz-range-thumb {
      pointer-events: auto !important;
      width: 18px !important;
      height: 18px !important;
      border-radius: 9999px !important;
      background-color: #ffffff !important;
      border: 2.5px solid #d23284 !important;
      box-shadow: 0 1px 4px rgba(0, 0, 0, 0.25) !important;
      cursor: pointer !important;
      transition: transform 0.15s ease, box-shadow 0.15s ease !important;
    }
    .dual-range-input:active::-webkit-slider-thumb {
      cursor: grabbing !important;
      transform: scale(1.2) !important;
      box-shadow: 0 2px 8px rgba(210, 50, 132, 0.4) !important;
    }
    .dual-range-input:active::-moz-range-thumb {
      cursor: grabbing !important;
      transform: scale(1.2) !important;
      box-shadow: 0 2px 8px rgba(210, 50, 132, 0.4) !important;
    }
  </style>
</head>'''

if '</head>' in html and '.dual-range-input' not in html:
    html = html.replace('</head>', style_block)
    print("Injected style block into head")

# Now update the JS in shop.html
old_js_section_regex = r'const priceRangeMin = document\.getElementById\(\'priceRangeMin\'\);.*?filterAndSortProducts\(\);\s*\}\s*\}'

new_js_section = '''const priceRangeMin = document.getElementById('priceRangeMin');
      const priceRangeMax = document.getElementById('priceRangeMax');
      const priceMinDisplay = document.getElementById('priceMinDisplay');
      const priceMaxDisplay = document.getElementById('priceMaxDisplay');
      const priceProgress = document.getElementById('priceRangeProgress');
      const sortButtons = document.querySelectorAll('.shop-sort-btn');
      const productsGrid = document.getElementById('productsGrid');
      const noResultsBox = document.getElementById('noProductsFound');
      const countBadge = document.getElementById('productCountBadge');
      const clearFiltersBtn = document.getElementById('clearFiltersBtn');

      const MIN_PRICE_LIMIT = 350000;
      const MAX_PRICE_LIMIT = 4500000;
      const PRICE_GAP = 50000;
      let minPrice = 350000;
      let maxPrice = 4500000;
      let currentCategory = 'all';
      let currentSort = 'bestselling';
      let searchQuery = '';

      function updatePriceSlider() {
        const span = MAX_PRICE_LIMIT - MIN_PRICE_LIMIT;
        const leftPercent = Math.max(0, Math.min(100, ((minPrice - MIN_PRICE_LIMIT) / span) * 100));
        const rightPercent = Math.max(0, Math.min(100, 100 - ((maxPrice - MIN_PRICE_LIMIT) / span) * 100));

        if (priceProgress) {
          priceProgress.style.left = leftPercent + '%';
          priceProgress.style.right = rightPercent + '%';
        }
        if (priceMinDisplay) {
          priceMinDisplay.textContent = toPersianDigits(Number(minPrice).toLocaleString());
        }
        if (priceMaxDisplay) {
          priceMaxDisplay.textContent = toPersianDigits(Number(maxPrice).toLocaleString());
        }
      }'''

html, count_js1 = re.subn(old_js_section_regex, lambda m: new_js_section, html, flags=re.DOTALL)
print(f"Replaced JS slider state/function: {count_js1} matches")

old_listeners_regex = r'// Price dual range slider listeners.*?// Search input'

new_listeners = '''// Price dual range slider listeners
      if (priceRangeMin) {
        priceRangeMin.addEventListener('input', (e) => {
          let val = parseInt(e.target.value);
          if (val > maxPrice - PRICE_GAP) {
            val = maxPrice - PRICE_GAP;
            priceRangeMin.value = val;
          }
          minPrice = val;
          priceRangeMin.style.zIndex = '35';
          if (priceRangeMax) priceRangeMax.style.zIndex = '30';
          updatePriceSlider();
          filterAndSortProducts();
        });
      }

      if (priceRangeMax) {
        priceRangeMax.addEventListener('input', (e) => {
          let val = parseInt(e.target.value);
          if (val < minPrice + PRICE_GAP) {
            val = minPrice + PRICE_GAP;
            priceRangeMax.value = val;
          }
          maxPrice = val;
          priceRangeMax.style.zIndex = '35';
          if (priceRangeMin) priceRangeMin.style.zIndex = '30';
          updatePriceSlider();
          filterAndSortProducts();
        });
      }

      // Track hovering / clicking z-index adjustment (LTR coordinates)
      const sliderTrackWrapper = priceRangeMin ? priceRangeMin.parentElement : null;
      if (sliderTrackWrapper && priceRangeMin && priceRangeMax) {
        sliderTrackWrapper.addEventListener('mousemove', (e) => {
          const rect = sliderTrackWrapper.getBoundingClientRect();
          const clickX = e.clientX - rect.left;
          const clickPercent = (clickX / rect.width) * 100;
          const span = MAX_PRICE_LIMIT - MIN_PRICE_LIMIT;
          const minP = ((minPrice - MIN_PRICE_LIMIT) / span) * 100;
          const maxP = ((maxPrice - MIN_PRICE_LIMIT) / span) * 100;

          if (Math.abs(clickPercent - minP) < Math.abs(clickPercent - maxP)) {
            priceRangeMin.style.zIndex = '35';
            priceRangeMax.style.zIndex = '30';
          } else {
            priceRangeMax.style.zIndex = '35';
            priceRangeMin.style.zIndex = '30';
          }
        });
      }

      // Search input'''

html, count_js2 = re.subn(old_listeners_regex, lambda m: new_listeners, html, flags=re.DOTALL)
print(f"Replaced JS slider listeners: {count_js2} matches")

# Update reset function
old_reset_regex = r'minPrice = 350000;\s*maxPrice = 4500000;.*?updatePriceDisplay\(\);'
new_reset = '''minPrice = 350000;
        maxPrice = 4500000;

        if (searchInput) searchInput.value = '';
        if (priceRangeMin) priceRangeMin.value = 350000;
        if (priceRangeMax) priceRangeMax.value = 4500000;
        updatePriceSlider();'''

html, count_js3 = re.subn(old_reset_regex, lambda m: new_reset, html, flags=re.DOTALL)
print(f"Replaced resetAllShopFilters: {count_js3} matches")

# Update initial execution
old_init_regex = r'// Initial execution\s*updatePriceDisplay\(\);\s*filterAndSortProducts\(\);'
new_init = '''// Initial execution
      updatePriceSlider();
      filterAndSortProducts();'''

html, count_js4 = re.subn(old_init_regex, lambda m: new_init, html, flags=re.DOTALL)
print(f"Replaced initial execution: {count_js4} matches")

with open('frontend/shop.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("SUCCESS: shop.html updated surgically with production-grade dual range filter!")
