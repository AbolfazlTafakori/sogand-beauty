import re

# 1. Read shop.html
with open('frontend/shop.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Target HTML to replace in shop.html:
old_slider_pattern = r'<!-- Price Range Slider.*?-->\s*<div class="space-y-3 pt-4 border-t border-slate-100">.*?</div>\s*</div>\s*(?=<!-- Smart Hair Quiz)'

new_slider_html = '''<!-- Price Range Slider (Robust Dual-Range Structure) -->
          <div class="space-y-4 pt-4 border-t border-slate-100">
            <div class="flex items-center justify-between text-xs font-medium text-slate-600">
              <span id="priceMinLabel">۳۵۰ هزار تومان</span>
              <span id="priceMaxLabel">۴,۵۰۰,۰۰۰ تومان</span>
            </div>
            
            <!-- Range Slider Track Container -->
            <div id="priceSliderTrackContainer" class="relative py-2">
              <!-- Background Track -->
              <div class="absolute inset-x-0 h-2 bg-slate-200 rounded-lg"></div>
              <!-- Active Range Highlight Track -->
              <div id="priceRangeActiveTrack" class="absolute h-2 bg-[#d23284] rounded-lg" style="left: 0%; right: 0%;"></div>
              
              <!-- Native Range Inputs (Overlaid) -->
              <input type="range" id="priceRangeMin" min="350000" max="4500000" step="50000" value="350000" 
                     class="absolute inset-0 w-full opacity-0 cursor-pointer pointer-events-auto z-20">
              <input type="range" id="priceRangeMax" min="350000" max="4500000" step="50000" value="4500000" 
                     class="absolute inset-0 w-full opacity-0 cursor-pointer pointer-events-auto z-20">
                     
              <!-- Custom Visible Thumbs -->
              <div id="priceThumbMax" class="absolute top-1/2 -translate-y-1/2 w-4 h-4 bg-white border-2 border-[#d23284] rounded-full shadow-md pointer-events-none transition-all" style="left: 0%;"></div>
              <div id="priceThumbMin" class="absolute top-1/2 -translate-y-1/2 w-4 h-4 bg-white border-2 border-[#d23284] rounded-full shadow-md pointer-events-none transition-all" style="right: 0%;"></div>
            </div>
            
            <div class="flex justify-between items-center text-[11px] text-slate-400">
              <span>۳۵۰ هزار</span>
              <span>۴.۵ میلیون تومان</span>
            </div>
          </div>

          '''

updated_content, count = re.subn(old_slider_pattern, lambda m: new_slider_html, content, flags=re.DOTALL)
if count == 0:
    print("WARNING: old_slider_pattern not found via regex! Attempting fallback replacement.")
    # Fallback substring replace
    target_start = '<!-- Price Range Slider'
    target_end = '<!-- Smart Hair Quiz'
    idx1 = content.find(target_start)
    idx2 = content.find(target_end)
    if idx1 != -1 and idx2 != -1:
        updated_content = content[:idx1] + new_slider_html + content[idx2:]
        print("Fallback replacement succeeded!")
    else:
        raise Exception("Could not find price slider in shop.html!")
else:
    print(f"Replaced price slider HTML block successfully ({count} replacement)!")

# Now update the JavaScript in shop.html
# Find the script block and replace price slider variables and events
old_js_vars = '''      const priceRange = document.getElementById('priceRangeInput');
      const priceValText = document.getElementById('priceSliderValue');
      const sortButtons = document.querySelectorAll('.shop-sort-btn');
      const productsGrid = document.getElementById('productsGrid');
      const noResultsBox = document.getElementById('noProductsFound');
      const countBadge = document.getElementById('productCountBadge');
      const clearFiltersBtn = document.getElementById('clearFiltersBtn');

      let currentCategory = 'all';
      let currentSort = 'bestselling';
      let searchQuery = '';
      let maxPrice = 3500000;

      function updatePriceDisplay(val) {
        if (!priceValText) return;
        priceValText.textContent = `تا ${toPersianDigits(Number(val).toLocaleString())} تومان`;
      }'''

new_js_vars = '''      const priceRangeMin = document.getElementById('priceRangeMin');
      const priceRangeMax = document.getElementById('priceRangeMax');
      const priceMinLabel = document.getElementById('priceMinLabel');
      const priceMaxLabel = document.getElementById('priceMaxLabel');
      const priceActiveTrack = document.getElementById('priceRangeActiveTrack');
      const priceThumbMin = document.getElementById('priceThumbMin');
      const priceThumbMax = document.getElementById('priceThumbMax');
      const sortButtons = document.querySelectorAll('.shop-sort-btn');
      const productsGrid = document.getElementById('productsGrid');
      const noResultsBox = document.getElementById('noProductsFound');
      const countBadge = document.getElementById('productCountBadge');
      const clearFiltersBtn = document.getElementById('clearFiltersBtn');

      const MIN_PRICE_LIMIT = 350000;
      const MAX_PRICE_LIMIT = 4500000;
      let minPrice = 350000;
      let maxPrice = 4500000;
      let currentCategory = 'all';
      let currentSort = 'bestselling';
      let searchQuery = '';

      function updatePriceDisplay() {
        const rangeSpan = MAX_PRICE_LIMIT - MIN_PRICE_LIMIT;
        const minPercent = Math.max(0, Math.min(100, ((minPrice - MIN_PRICE_LIMIT) / rangeSpan) * 100));
        const maxPercent = Math.max(0, Math.min(100, ((maxPrice - MIN_PRICE_LIMIT) / rangeSpan) * 100));

        // In RTL document:
        // Right is min (0%), Left is max (100%)
        const rightEdge = minPercent;
        const leftEdge = 100 - maxPercent;

        if (priceActiveTrack) {
          priceActiveTrack.style.right = rightEdge + '%';
          priceActiveTrack.style.left = leftEdge + '%';
        }
        if (priceThumbMin) {
          priceThumbMin.style.right = rightEdge + '%';
          priceThumbMin.style.left = 'auto';
        }
        if (priceThumbMax) {
          priceThumbMax.style.left = leftEdge + '%';
          priceThumbMax.style.right = 'auto';
        }
        if (priceMinLabel) {
          priceMinLabel.textContent = `${toPersianDigits(Number(minPrice).toLocaleString())} تومان`;
        }
        if (priceMaxLabel) {
          priceMaxLabel.textContent = `${toPersianDigits(Number(maxPrice).toLocaleString())} تومان`;
        }
      }'''

if old_js_vars in updated_content:
    updated_content = updated_content.replace(old_js_vars, new_js_vars)
    print("Replaced JS variables successfully!")
else:
    print("WARNING: old_js_vars not found verbatim, checking regex...")

# Update price match check
old_price_match = 'const priceMatch = (price <= maxPrice);'
new_price_match = 'const priceMatch = (price >= minPrice && price <= maxPrice);'
if old_price_match in updated_content:
    updated_content = updated_content.replace(old_price_match, new_price_match)
    print("Replaced priceMatch logic successfully!")

# Replace price slider input listener
old_slider_listener = '''      // Price slider input
      if (priceRange) {
        priceRange.addEventListener('input', (e) => {
          maxPrice = parseInt(e.target.value);
          updatePriceDisplay(maxPrice);
          filterAndSortProducts();
        });
      }'''

new_slider_listener = '''      // Price dual range slider listeners
      if (priceRangeMin) {
        priceRangeMin.addEventListener('input', (e) => {
          let val = parseInt(e.target.value);
          if (val > maxPrice - 50000) {
            val = maxPrice - 50000;
            priceRangeMin.value = val;
          }
          minPrice = val;
          updatePriceDisplay();
          filterAndSortProducts();
        });
      }

      if (priceRangeMax) {
        priceRangeMax.addEventListener('input', (e) => {
          let val = parseInt(e.target.value);
          if (val < minPrice + 50000) {
            val = minPrice + 50000;
            priceRangeMax.value = val;
          }
          maxPrice = val;
          updatePriceDisplay();
          filterAndSortProducts();
        });
      }

      // Dynamic z-index so overlapping thumbs are always grabbable
      const sliderTrackContainer = document.getElementById('priceSliderTrackContainer');
      if (sliderTrackContainer && priceRangeMin && priceRangeMax) {
        sliderTrackContainer.addEventListener('mousemove', (e) => {
          const rect = sliderTrackContainer.getBoundingClientRect();
          const distFromRight = ((rect.right - e.clientX) / rect.width) * 100;
          const rangeSpan = MAX_PRICE_LIMIT - MIN_PRICE_LIMIT;
          const minP = ((minPrice - MIN_PRICE_LIMIT) / rangeSpan) * 100;
          const maxP = ((maxPrice - MIN_PRICE_LIMIT) / rangeSpan) * 100;

          if (Math.abs(distFromRight - minP) < Math.abs(distFromRight - maxP)) {
            priceRangeMin.style.zIndex = '25';
            priceRangeMax.style.zIndex = '20';
          } else {
            priceRangeMax.style.zIndex = '25';
            priceRangeMin.style.zIndex = '20';
          }
        });
      }'''

if old_slider_listener in updated_content:
    updated_content = updated_content.replace(old_slider_listener, new_slider_listener)
    print("Replaced slider listeners successfully!")
else:
    print("WARNING: old_slider_listener not found verbatim!")

# Replace resetAllShopFilters logic
old_reset = '''        maxPrice = 3500000;

        if (searchInput) searchInput.value = '';
        if (priceRange) priceRange.value = 3500000;
        updatePriceDisplay(3500000);'''

new_reset = '''        minPrice = 350000;
        maxPrice = 4500000;

        if (searchInput) searchInput.value = '';
        if (priceRangeMin) priceRangeMin.value = 350000;
        if (priceRangeMax) priceRangeMax.value = 4500000;
        updatePriceDisplay();'''

if old_reset in updated_content:
    updated_content = updated_content.replace(old_reset, new_reset)
    print("Replaced resetAllShopFilters successfully!")
else:
    print("WARNING: old_reset not found verbatim!")

# Write updated shop.html
with open('frontend/shop.html', 'w', encoding='utf-8') as f:
    f.write(updated_content)

print("SUCCESS: frontend/shop.html updated with dual price range slider!")
