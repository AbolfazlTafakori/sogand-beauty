(function(){const t=document.createElement("link").relList;if(t&&t.supports&&t.supports("modulepreload"))return;for(const n of document.querySelectorAll('link[rel="modulepreload"]'))a(n);new MutationObserver(n=>{for(const s of n)if(s.type==="childList")for(const o of s.addedNodes)o.tagName==="LINK"&&o.rel==="modulepreload"&&a(o)}).observe(document,{childList:!0,subtree:!0});function i(n){const s={};return n.integrity&&(s.integrity=n.integrity),n.referrerPolicy&&(s.referrerPolicy=n.referrerPolicy),n.crossOrigin==="use-credentials"?s.credentials="include":n.crossOrigin==="anonymous"?s.credentials="omit":s.credentials="same-origin",s}function a(n){if(n.ep)return;n.ep=!0;const s=i(n);fetch(n.href,s)}})();const m={sanitizeHTML(e){if(!e)return"";const t=document.createElement("div");return t.textContent=e,t.innerHTML},validateIranianMobile(e){const t=String(e).replace(/\s+/g,"").replace(/^(\+98|0098)/,"0");return/^09\d{9}$/.test(t)},formatToman(e){return isNaN(e)?"۰":Number(e).toLocaleString("fa-IR")+" تومان"},toPersianDigits(e){const t=["۰","۱","۲","۳","۴","۵","۶","۷","۸","۹"];return String(e).replace(/[0-9]/g,i=>t[+i])}},l={STORAGE_KEY:"sogand_cart_items",getItems(){try{const e=localStorage.getItem(this.STORAGE_KEY);return e?JSON.parse(e):[{id:"olaplex-no3",title:"کرم پرفکتور ترمیم پیوندهای مو اولاپلکس No.3",category:"محصولات هوم‌کر مو",price:245e4,quantity:1,image:"https://lh3.googleusercontent.com/aida-public/AB6AXuDbSJXOCBG-PdqiNMuanBzwuwMJlXqrPNS5jUHrHyQF7oHwe_Du4Ujf0gMRUEiybt76FYtYoin4qyByl1gyFyYXfvBP956j3j3q-wbQKhrlE27lrT1PTP9AZFOevDPFeMjBv85jOufI--RrQifJn_bfAigDJhJR9K21_CzENGzpzbLl-HzDst4c2wRgvUTrinW7o4xtEnWBFV6nB4XN-WqRqKFTW5TjWRhxLJYjYJx4b8gy2b9zf3rXXw"},{id:"keratin-gold-service",title:"رزرو بیعانه کراتین و احیای ابریشمی مو",category:"خدمات سالن VIP",price:5e5,quantity:1,image:"https://lh3.googleusercontent.com/aida-public/AB6AXuDasc7ty5OMmuvLS33h5JYhPeBCeMBYVBpN8hgQzyLy3O6cSmWSWSMyQ96X1SooYSAa9jTmL1JlDHe785_mFB454bNf0-FEqsoH3V72qqmS_NacOEZAHpOixSeoIoslHHVfCiwpMnq8tbU8wL4otRVUaisc7KUlkJX9-gPusLvYM47Ufcx7uqdp1nOdni_FO-Oykbxk--0UoyqHcE2pXIXCyfWv8q3rM0LYziu31FVyuuArPw1CYMWJzg"}]}catch{return[]}},saveItems(e){try{localStorage.setItem(this.STORAGE_KEY,JSON.stringify(e)),this.updateBadges(),window.dispatchEvent(new CustomEvent("sogand_cart_updated",{detail:e}))}catch(t){console.error("Failed to save cart:",t)}},addItem(e){var a;const t=this.getItems(),i=t.find(n=>n.id===e.id);i?i.quantity+=e.quantity||1:t.push({...e,quantity:e.quantity||1}),this.saveItems(t),(a=window.showToast)==null||a.call(window,`«${e.title}» به سبد خرید افزوده شد ✨`,"success")},removeItem(e){var i;const t=this.getItems().filter(a=>a.id!==e);this.saveItems(t),(i=window.showToast)==null||i.call(window,"مورد از سبد خرید حذف شد","info")},updateQuantity(e,t){const i=this.getItems(),a=i.find(n=>n.id===e);if(a){if(a.quantity+=t,a.quantity<=0)return this.removeItem(e);this.saveItems(i)}},getTotalPrice(){return this.getItems().reduce((e,t)=>e+t.price*t.quantity,0)},updateBadges(){const t=this.getItems().reduce((a,n)=>a+n.quantity,0);document.querySelectorAll('a[href="cart.html"] span.bg-primary, button[aria-label="Cart"] span.bg-primary').forEach(a=>{a.textContent=m.toPersianDigits(t),a.style.display=t>0?"flex":"none"})}};window.showToast=function(e,t="success"){document.querySelectorAll(".sogand-toast-banner").forEach(s=>s.remove());const a=document.createElement("div");a.className=`sogand-toast-banner fixed top-24 left-1/2 -translate-x-1/2 z-[9999999] px-6 py-3.5 rounded-full shadow-[0_12px_36px_rgba(210,50,132,0.35)] flex items-center gap-3 backdrop-blur-2xl border font-bold text-sm transition-all duration-300 transform -translate-y-4 opacity-0 pointer-events-auto ${t==="success"?"bg-white/95 text-[#28161d] border-[#d23284]/50":t==="error"?"bg-rose-50 text-rose-900 border-rose-300":"bg-indigo-50 text-indigo-900 border-indigo-200"}`;const n=t==="success"?"🌸":t==="error"?"⚠️":"ℹ️";a.innerHTML=`
    <span class="text-base">${n}</span>
    <span>${m.sanitizeHTML(e)}</span>
  `,document.body.appendChild(a),requestAnimationFrame(()=>{a.classList.remove("-translate-y-4","opacity-0"),a.classList.add("translate-y-0","opacity-100")}),setTimeout(()=>{a.classList.remove("translate-y-0","opacity-100"),a.classList.add("-translate-y-4","opacity-0"),setTimeout(()=>a.remove(),300)},3200)};document.addEventListener("DOMContentLoaded",()=>{l.updateBadges(),document.querySelectorAll('button, a.btn, a[href*="booking"]').forEach(e=>{e.closest("#sogand-nav-widget")||e.addEventListener("click",t=>{if(e.hasAttribute("data-submitting")){t.preventDefault();return}e.setAttribute("data-submitting","true"),setTimeout(()=>e.removeAttribute("data-submitting"),1200)})}),document.querySelectorAll("button:not(#sogand-nav-close):not(#sogand-nav-trigger)").forEach(e=>{const t=e.textContent.trim();(t.includes("افزودن به سبد")||t.includes("خرید آنلاین")||t.includes("ثبت سفارش"))&&e.addEventListener("click",i=>{i.preventDefault();const a=e.closest(".group")||e.closest("div"),n=a?a.querySelector("h1, h2, h3, h4, .font-bold"):null,s=n?n.textContent.trim():"محصول تخصصی سالن";l.addItem({id:"item-"+Date.now(),title:s,category:"محصولات مراقبتی",price:185e4,quantity:1})})}),window.location.pathname.includes("cart.html")&&L(),window.location.pathname.includes("booking.html")&&E(),window.location.pathname.includes("hair-quiz.html")&&S(),window.location.pathname.includes("pos-cashier.html")&&q(),window.location.pathname.includes("admin-reception.html")&&N(),C()});function L(){const e=document.querySelector("main");if(!e)return;function t(){l.getItems();const i=l.getTotalPrice();e.querySelectorAll('.text-primary, [class*="text-headline"]').forEach(n=>{n.textContent.includes("تومان")&&!n.closest("header")&&(n.innerHTML=m.toPersianDigits(Number(i).toLocaleString("fa-IR"))+' <span class="text-xs font-normal">تومان</span>')}),e.querySelectorAll("button").forEach(n=>{const s=n.textContent.trim();s==="+"||n.innerHTML.includes("add")?n.onclick=()=>{const o=l.getItems();o.length>0&&l.updateQuantity(o[0].id,1),t()}:s==="-"||n.innerHTML.includes("remove")?n.onclick=()=>{const o=l.getItems();o.length>0&&l.updateQuantity(o[0].id,-1),t()}:(n.innerHTML.includes("delete")||s.includes("حذف"))&&(n.onclick=()=>{const o=l.getItems();o.length>0&&l.removeItem(o[0].id),t()})})}window.addEventListener("sogand_cart_updated",t)}function E(){let e=1;document.querySelectorAll('[class*="rounded-full"]');const t=document.querySelectorAll(".group.cursor-pointer, .border-primary-container");t.forEach(a=>{a.addEventListener("click",()=>{var s,o;t.forEach(u=>u.classList.remove("ring-2","ring-primary","bg-primary-container/10")),a.classList.add("ring-2","ring-primary","bg-primary-container/10");const n=((s=a.querySelector("h3, h4, .font-bold"))==null?void 0:s.textContent.trim())||"خدمت انتخابی";(o=window.showToast)==null||o.call(window,`لاین انتخابی: «${n}»`,"success")})}),document.querySelectorAll('button:has(.material-symbols-outlined), a[data-path="booking-wizard"], button').forEach(a=>{a.textContent.includes("مرحله بعد")||a.textContent.includes("تایید و ادامه")?a.addEventListener("click",n=>{var s;n.preventDefault(),e=Math.min(e+1,4),(s=window.showToast)==null||s.call(window,`ورود به مرحله ${m.toPersianDigits(e)} رزرو نوبت`,"info")}):a.textContent.includes("مرحله قبل")||a.textContent.includes("بازگشت")?a.addEventListener("click",n=>{var s;n.preventDefault(),e=Math.max(e-1,1),(s=window.showToast)==null||s.call(window,`بازگشت به مرحله ${m.toPersianDigits(e)}`,"info")}):(a.textContent.includes("پرداخت ودیعه")||a.textContent.includes("نهایی کردن رزرو"))&&a.addEventListener("click",n=>{var o;n.preventDefault();const s="SOG-"+Math.floor(1e5+Math.random()*9e5);(o=window.showToast)==null||o.call(window,`✅ نوبت شما با کد پیگیری ${m.toPersianDigits(s)} با موفقیت ثبت شد! پیامک تایید ارسال شد.`,"success")})})}function S(){document.querySelectorAll("button, .cursor-pointer").forEach(t=>{t.addEventListener("click",()=>{var a;const i=t.parentElement;i&&i.querySelectorAll(".cursor-pointer, button").forEach(n=>{n.classList.remove("ring-2","ring-primary","bg-primary-container/20")}),t.classList.add("ring-2","ring-primary","bg-primary-container/20"),(a=window.showToast)==null||a.call(window,"گزینه شما ثبت شد. در حال پردازش آنالیز تار مو...","info")})})}function q(){document.querySelectorAll("button").forEach(t=>{(t.textContent.includes("چاپ فاکتور")||t.innerHTML.includes("print"))&&t.addEventListener("click",i=>{i.preventDefault(),window.print()})})}function N(){const e=document.querySelector("[data-live-clock]");if(e){const i=()=>{const a=new Date;e.textContent=a.toLocaleTimeString("fa-IR")};i(),setInterval(i,1e3)}const t=document.querySelectorAll("button[data-queue-status]");t.forEach(i=>{i.addEventListener("click",()=>{var a;t.forEach(n=>n.classList.remove("bg-primary","text-white")),i.classList.add("bg-primary","text-white"),(a=window.showToast)==null||a.call(window,"فیلتر صف مراجعین اعمال شد","info")})})}function C(){const e=document.querySelector("header");if(!e||e.querySelector("#mobile-menu-btn"))return;const t=document.createElement("button");t.id="mobile-menu-btn",t.setAttribute("aria-label","Open navigation menu"),t.className="xl:hidden w-10 h-10 rounded-full flex items-center justify-center text-[#574048] hover:bg-[#ffe8ee] transition-colors ml-1",t.innerHTML='<span class="material-symbols-outlined text-[24px]">menu</span>';const i=e.querySelector(".flex.items-center.gap-3.shrink-0");i&&i.parentElement&&i.parentElement.insertBefore(t,i);const a=document.createElement("div");a.id="mobile-nav-drawer",a.className="xl:hidden fixed inset-x-0 top-[84px] bg-white/95 backdrop-blur-2xl border-b border-[#d23284]/20 shadow-2xl p-6 hidden flex-col gap-2.5 transition-all z-40 text-right font-bold",a.innerHTML=`
    <a href="index.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>🌸 صفحه اصلی</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="services.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>✨ خدمات و منوی سالن</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="booking.html" class="px-4 py-2.5 rounded-2xl text-[#b10e6b] bg-[#ffe8ee]/60 hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>📅 رزرو آنلاین نوبت</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="shop.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>🛍️ فروشگاه تخصصی مو</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="hair-quiz.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>🔬 تست هوشمند مو</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="therapy-compare.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>⚖️ مقایسه تراپی‌ها</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="academy-player.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>🎓 آکادمی و دوره‌ها</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <a href="vip-club.html" class="px-4 py-2.5 rounded-2xl text-[#28161d] hover:bg-[#ffe8ee] transition-colors flex items-center justify-between">
      <span>👑 باشگاه مشتریان VIP</span>
      <span class="text-xs text-[#d23284]">←</span>
    </a>
    <div class="my-2 border-t border-[#debec8]/50"></div>
    <a href="admin-reception.html" class="px-4 py-2.5 rounded-2xl text-[#795649] bg-[#ffd0bf]/40 hover:bg-[#ffd0bf]/70 transition-colors flex items-center justify-between">
      <span>💼 ورود به پنل مدیریت سالن</span>
      <span class="text-xs text-[#795649]">←</span>
    </a>
  `,e.appendChild(a),t.addEventListener("click",()=>{const n=a.classList.contains("hidden");a.classList.toggle("hidden",!n),a.classList.toggle("flex",n);const s=t.querySelector(".material-symbols-outlined");s&&(s.textContent=n?"close":"menu")})}(function(){const e=[{idx:11,filename:"index.html",cat:"customer",catName:"مشتریان و خدمات",title:"صفحه اصلی سالن و آکادمی",desc:"لندینگ پیج اصلی با معرفی لاین‌ها، بنتو گرید، رزرو آنلاین و باشگاه مشتریان"},{idx:26,filename:"services.html",cat:"customer",catName:"مشتریان و خدمات",title:"کاتالوگ جامع خدمات و منوی زیبایی",desc:"لیست کامل لاین‌های احیا، رنگ، کوپ، ناخن، مژه و استایلینگ با تعرفه قیمت"},{idx:3,filename:"service-detail.html",cat:"customer",catName:"مشتریان و خدمات",title:"جزئیات خدمت کراتین و احیای ابریشمی",desc:"اطلاعات تکمیلی، مراحل درمان شیشه‌ای، مواد ارگانیک، گارانتی و فرم رزرو"},{idx:12,filename:"booking.html",cat:"customer",catName:"مشتریان و خدمات",title:"ویزارد ۴ مرحله‌ای رزرو نوبت آنلاین",desc:"انتخاب خدمت، انتخاب مستر و آرتیست، تقویم و ساعت، و درگاه پرداخت ودیعه"},{idx:7,filename:"shop.html",cat:"customer",catName:"مشتریان و خدمات",title:"فروشگاه تخصصی محصولات و متریال مو",desc:"ماسک مو، روغن‌های درمانی، شامپوهای فاقد سولفات و متریال اورجینال"},{idx:6,filename:"shop-homecare.html",cat:"customer",catName:"مشتریان و خدمات",title:"محصولات مراقبت خانگی بعد از تراپی",desc:"پکیج‌های هوم‌کر خانگی جهت حفظ ماندگاری یکساله کراتین و دکلره"},{idx:14,filename:"product-detail.html",cat:"customer",catName:"مشتریان و خدمات",title:"جزئیات محصول اولاپلکس No.3",desc:"پرفکتور ترمیم پیوندهای دی‌سولفیدی مو، مشخصات مصرف، دیدگاه‌ها و خرید"},{idx:1,filename:"cart.html",cat:"customer",catName:"مشتریان و خدمات",title:"سبد خرید هوشمند و نوبت‌های من",desc:"مدیریت سبد خرید کالاها، مشاهده نوبت‌های رزروشده و فاکتور نهایی"},{idx:10,filename:"hair-quiz.html",cat:"customer",catName:"مشتریان و خدمات",title:"تست هوشمند مشاوره و آنالیز مو",desc:"کوئیز تریکولوژی دیجیتال، عارضه‌یابی تار مو و تجویز لاین مناسب"},{idx:17,filename:"therapy-compare.html",cat:"customer",catName:"مشتریان و خدمات",title:"مقایسه زنده و هوشمند تراپی‌های مو",desc:"جدول تطبیقی تفاوت ماندگاری، درصد صافی و احیای کراتین، بوتاکس و پروتئین"},{idx:21,filename:"bridal-packages.html",cat:"customer",catName:"مشتریان و خدمات",title:"پکیج‌های عروس و VIP گلَس دریم",desc:"سرویس‌های VIP فرمالیته، گریم عروس، شینیون ژورنالی و اسپا"},{idx:20,filename:"vip-club.html",cat:"customer",catName:"مشتریان و خدمات",title:"باشگاه مشتریان VIP دختران صورتی",desc:"پرتال اعضای VIP، گردونه شانس، امتیازهای شکوفه و کوپن‌های اختصاصی"},{idx:2,filename:"review-rewards.html",cat:"customer",catName:"مشتریان و خدمات",title:"ثبت نظر و پاداش باشگاه مشتریان",desc:"فرم ثبت تجربه مراجعین، امتیاز ستاره‌ای به مسترها و شارژ امتیاز شکوفه"},{idx:19,filename:"pwa-install.html",cat:"customer",catName:"مشتریان و خدمات",title:"راهنمای نصب وب‌اپلیکیشن (PWA)",desc:"آموزش گام‌به‌گام نصب اپلیکیشن سالن در iOS و Android و اعلان‌های نوبت"},{idx:25,filename:"careers-models.html",cat:"customer",catName:"مشتریان و خدمات",title:"ثبت‌نام مدل آموزشی و جذب همکار",desc:"فرم استخدام اساتید و دستیاران، و ثبت‌نام متقاضیان مدل رایگان خدمات"},{idx:4,filename:"academy-player.html",cat:"academy",catName:"آکادمی و آموزش",title:"پلتفرم دوره‌های تخصصی و پلیر ویدیویی",desc:"ال‌ام‌اس آکادمی، تماشای سرفصل‌های آموزشی با کیفیت 4K و یادداشت‌برداری"},{idx:16,filename:"workshop-booking.html",cat:"academy",catName:"آکادمی و آموزش",title:"ثبت‌نام ورکشاپ حضوری VIP و رزرو صندلی",desc:"نقشه صندلی‌های سالن همایش، انتخاب جایگاه VIP، اعطای مدرک QAL انگلستان"},{idx:24,filename:"academy-exam.html",cat:"academy",catName:"آکادمی و آموزش",title:"آزمون نهایی و ارسال پروژه عملی هنرجو",desc:"سامانه بارگذاری ژورنال مدل زنده هنرجویان و دریافت مدرک رسمی بین‌المللی"},{idx:5,filename:"admin-reception.html",cat:"admin",catName:"مدیریت و پرسنل",title:"داشبورد مدیریت و پذیرش سالن",desc:"میز پذیرش، صف نوبت‌های لحظه‌ای، وضعیت اشغال صندلی‌ها و درآمد روزانه"},{idx:15,filename:"admin-calendar.html",cat:"admin",catName:"مدیریت و پرسنل",title:"تقویم نوبت‌دهی و زمان‌بندی سالن",desc:"تقویم ماهانه و روزانه رزروها، شیفت‌های سالن و وضعیت کنسلی‌ها"},{idx:18,filename:"staff-shifts.html",cat:"admin",catName:"مدیریت و پرسنل",title:"تقویم شیفت و حضور پرسنل",desc:"جدول شیفت‌بندی مسترها، ساعات کاری، مرخصی‌ها و تقویم لاین‌ها"},{idx:13,filename:"staff-portal.html",cat:"admin",catName:"مدیریت و پرسنل",title:"پنل اختصاصی پرسنل و آرتیست‌ها",desc:"کارتابل هر آرتیست با نوبت‌های امروز، آلبوم کارهای انجام‌شده و امتیاز مشتری"},{idx:22,filename:"client-crm.html",cat:"admin",catName:"مدیریت و پرسنل",title:"مدیریت مشتریان و پرونده زیبایی CRM",desc:"تشکیل پرونده الکترونیک، سوابق حساسیت، فرمول رنگ قبلی و عکس‌های قبل/بعد"},{idx:23,filename:"pos-cashier.html",cat:"admin",catName:"مدیریت و پرسنل",title:"صندوق، تسویه حضوری و صدور فاکتور",desc:"نرم‌افزار صندوق سالن، پرداخت کارتی، اعمال بن تخفیف و چاپ فاکتور رسمی"},{idx:8,filename:"staff-commission.html",cat:"admin",catName:"مدیریت و پرسنل",title:"صندوق تسویه و پورسانت پرسنل",desc:"محاسبه درصد پورسانت هر مستر، سهم سالن، انعام و گزارش ماهانه دستمزد"},{idx:9,filename:"inventory.html",cat:"admin",catName:"مدیریت و پرسنل",title:"مدیریت انبار متریال و موجودی مخازن",desc:"ثبت وزن میلی‌گرمی مواد مصرفی در هر سر، موجودی اکسیدان و هشدارهای انبار"},{idx:27,filename:"inventory-advanced.html",cat:"admin",catName:"مدیریت و پرسنل",title:"مدیریت پیشرفته انبار متریال",desc:"داشبورد هوشمند استهلاک مواد، گزارش پرتی رنگ مو و نمودار مصرف هفتگی"}];function t(){const a=window.location.pathname;return a.substring(a.lastIndexOf("/")+1)||"index.html"}function i(){const a=t(),n=document.createElement("div");n.id="sogand-nav-widget",n.setAttribute("dir","rtl"),n.className='fixed bottom-5 right-5 z-[99999] font-["Vazirmatn",sans-serif] text-right';const s=document.createElement("button");s.id="sogand-nav-trigger",s.className="flex items-center gap-2.5 px-4 py-2.5 rounded-full bg-gradient-to-r from-[#d23284] to-[#b10e6b] text-white shadow-[0_8px_24px_rgba(210,50,132,0.4)] hover:shadow-[0_12px_32px_rgba(210,50,132,0.6)] hover:scale-105 active:scale-95 transition-all text-sm font-bold border border-white/30 backdrop-blur-md cursor-pointer",s.innerHTML=`
      <span class="text-base animate-bounce">🌸</span>
      <span>فهرست ۲۷ صفحه طرح</span>
      <span class="bg-white/20 text-white text-[11px] px-2 py-0.5 rounded-full font-semibold">۲۷ صفحه</span>
    `;const o=document.createElement("div");o.id="sogand-nav-modal",o.className="fixed inset-0 z-[100000] bg-black/60 backdrop-blur-md hidden items-center justify-center p-3 sm:p-6 transition-opacity duration-300",o.innerHTML=`
      <div class="relative w-full max-w-4xl max-h-[90vh] bg-[#fff8f8] border border-[#d23284]/30 rounded-3xl shadow-[0_24px_60px_rgba(210,50,132,0.3)] flex flex-col overflow-hidden text-[#28161d]">
        <!-- Header -->
        <div class="p-5 sm:p-6 bg-gradient-to-r from-[#ffe8ee] via-[#fff0f3] to-[#ffe0ea] border-b border-[#debec8]/60 flex items-center justify-between gap-4">
          <div class="flex items-center gap-3">
            <div class="w-11 h-11 rounded-2xl bg-gradient-to-tr from-[#d23284] to-[#ffb0cd] flex items-center justify-center text-white text-xl shadow-md">
              🌸
            </div>
            <div>
              <h2 class="text-lg sm:text-xl font-bold text-[#28161d]">سالن و آکادمی سوگند (Gloss Dream)</h2>
              <p class="text-xs sm:text-sm text-[#574048]">طراحی کامل و پیکسل به پیکسل ۲۷ صفحه تخصصی بر اساس دیزاین سیستم</p>
            </div>
          </div>
          <button id="sogand-nav-close" class="w-9 h-9 rounded-full bg-white/80 hover:bg-white text-[#574048] hover:text-[#b10e6b] flex items-center justify-center text-xl font-bold shadow-sm transition-all border border-[#debec8]">
            ✕
          </button>
        </div>

        <!-- Filter Bar -->
        <div class="p-4 bg-white/70 border-b border-[#debec8]/40 flex flex-col sm:flex-row items-center justify-between gap-3">
          <!-- Category Tabs -->
          <div class="flex items-center gap-1.5 overflow-x-auto w-full sm:w-auto pb-1 sm:pb-0" id="sogand-nav-tabs">
            <button data-cat="all" class="sogand-tab-btn active px-3.5 py-1.5 rounded-full text-xs font-bold transition-all bg-[#d23284] text-white shadow-sm">
              همه صفحات (۲۷)
            </button>
            <button data-cat="customer" class="sogand-tab-btn px-3.5 py-1.5 rounded-full text-xs font-bold transition-all bg-white hover:bg-[#ffe8ee] text-[#574048]">
              مشتریان و خدمات (۱۵)
            </button>
            <button data-cat="academy" class="sogand-tab-btn px-3.5 py-1.5 rounded-full text-xs font-bold transition-all bg-white hover:bg-[#ffe8ee] text-[#574048]">
              آکادمی و آموزش (۴)
            </button>
            <button data-cat="admin" class="sogand-tab-btn px-3.5 py-1.5 rounded-full text-xs font-bold transition-all bg-white hover:bg-[#ffe8ee] text-[#574048]">
              مدیریت و پرسنل (۸)
            </button>
          </div>

          <!-- Search Input -->
          <div class="relative w-full sm:w-64">
            <input type="text" id="sogand-nav-search" placeholder="جستجوی صفحه..." class="w-full text-xs py-2 pr-9 pl-3 rounded-full bg-white border border-[#debec8] focus:border-[#d23284] focus:outline-none focus:ring-2 focus:ring-[#d23284]/20 text-[#28161d]" />
            <span class="absolute right-3 top-2.5 text-xs text-[#8b7079]">🔍</span>
          </div>
        </div>

        <!-- Pages Grid -->
        <div class="p-4 sm:p-6 overflow-y-auto max-h-[60vh] space-y-3" id="sogand-nav-grid">
          <!-- Dynamically Populated -->
        </div>

        <!-- Footer -->
        <div class="p-3.5 bg-[#ffe8ee]/70 border-t border-[#debec8]/40 flex flex-col sm:flex-row items-center justify-between gap-2 text-xs text-[#574048]">
          <div class="flex items-center gap-2">
            <span class="inline-block w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
            <span>۲۷ صفحه آماده، واکنش‌گرا و متصل به ناوبری سراسری</span>
          </div>
          <div class="text-[11px] text-[#8b7079]">
            راهنما: با فشردن کلید <kbd class="px-1.5 py-0.5 bg-white border border-[#debec8] rounded text-[#28161d]">Esc</kbd> یا دکمه بالا پنجره بسته می‌شود.
          </div>
        </div>
      </div>
    `,document.body.appendChild(n),n.appendChild(s),document.body.appendChild(o);const u=o.querySelector("#sogand-nav-grid"),g=o.querySelector("#sogand-nav-search"),w=o.querySelector("#sogand-nav-close"),y=o.querySelectorAll(".sogand-tab-btn");let b="all",f="";function p(){u.innerHTML="";const c=e.filter(r=>{const h=b==="all"||r.cat===b,d=!f||r.title.includes(f)||r.desc.includes(f)||r.filename.includes(f);return h&&d});if(c.length===0){u.innerHTML=`
          <div class="p-8 text-center text-[#8b7079] text-sm">
            صفحه‌ای با این مشخصات یافت نشد!
          </div>
        `;return}c.forEach(r=>{const h=r.filename===a||a===""&&r.filename==="index.html",d=document.createElement("a");d.href=r.filename,d.className=`group block p-4 rounded-2xl border transition-all text-right no-underline ${h?"bg-gradient-to-r from-[#ffe0ea] to-[#fff0f3] border-[#d23284] shadow-[0_4px_16px_rgba(210,50,132,0.15)] ring-1 ring-[#d23284]":"bg-white hover:bg-[#fff0f3] border-[#debec8]/60 hover:border-[#d23284]/40 hover:shadow-md"}`,d.innerHTML=`
          <div class="flex items-start justify-between gap-3">
            <div class="flex-1">
              <div class="flex items-center gap-2 flex-wrap mb-1">
                <span class="w-6 h-6 rounded-full bg-[#ffe8ee] text-[#b10e6b] text-xs font-bold flex items-center justify-center">
                  ${r.idx}
                </span>
                <span class="text-sm font-bold text-[#28161d] group-hover:text-[#b10e6b] transition-colors">
                  ${r.title}
                </span>
                <span class="text-[10px] px-2 py-0.5 rounded-full ${r.cat==="customer"?"bg-[#ffdad6]/60 text-[#7a574a]":r.cat==="academy"?"bg-[#ede9fe] text-[#38645c]":"bg-[#ffd0bf]/60 text-[#795649]"}">
                  ${r.catName}
                </span>
                ${h?'<span class="text-[10px] bg-emerald-100 text-emerald-800 font-bold px-2 py-0.5 rounded-full border border-emerald-300">صفحه کنونی شما</span>':""}
              </div>
              <p class="text-xs text-[#574048] line-clamp-1 mb-2">${r.desc}</p>
              <div class="flex items-center justify-between text-[11px] text-[#8b7079]">
                <code class="text-[10px] bg-[#fff8f8] px-1.5 py-0.5 rounded border border-[#debec8]/40 text-[#b10e6b]">${r.filename}</code>
                <span class="group-hover:translate-x-1 group-hover:text-[#b10e6b] font-medium transition-transform">
                  مشاهده صفحه ←
                </span>
              </div>
            </div>
          </div>
        `,u.appendChild(d)})}function v(){o.classList.remove("hidden"),o.classList.add("flex"),p(),setTimeout(()=>g.focus(),100)}function x(){o.classList.remove("flex"),o.classList.add("hidden")}s.addEventListener("click",v),w.addEventListener("click",x),o.addEventListener("click",c=>{c.target===o&&x()}),document.addEventListener("keydown",c=>{c.key==="Escape"&&!o.classList.contains("hidden")&&x(),(c.ctrlKey||c.metaKey)&&c.key.toLowerCase()==="k"&&(c.preventDefault(),o.classList.contains("hidden")?v():x())}),g.addEventListener("input",c=>{f=c.target.value.trim(),p()}),y.forEach(c=>{c.addEventListener("click",()=>{y.forEach(r=>{r.classList.remove("active","bg-[#d23284]","text-white","shadow-sm"),r.classList.add("bg-white","text-[#574048]")}),c.classList.remove("bg-white","text-[#574048]"),c.classList.add("active","bg-[#d23284]","text-white","shadow-sm"),b=c.getAttribute("data-cat"),p()})}),p()}document.readyState==="loading"?document.addEventListener("DOMContentLoaded",i):i()})();
