import os
import re
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

frontend_dir = r"c:\Users\Abolfazl\Desktop\Sogand Salon\frontend"

# 1. READ RAW OR CURRENT PRODUCTS FOR shop.html
with open(os.path.join(frontend_dir, "shop.html"), "r", encoding="utf-8") as f:
    current_shop = f.read()

# Extract product grid items from shop.html
product_cards_match = re.search(r'<!-- Product Cards Grid[^>]*>(.*?)<!-- Pagination', current_shop, re.DOTALL)
if not product_cards_match:
    product_cards_match = re.search(r'(<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3.*?>.*?</div>)\s*<!-- Pagination', current_shop, re.DOTALL)

# Let's inspect product cards in shop.html
print("Starting surgical UI fixes...")
