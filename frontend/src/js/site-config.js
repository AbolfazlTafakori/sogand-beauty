/**
 * Sogand Luxury Beauty Salon & Academy (Gloss Dream)
 * Centralized Site Configuration, CMS Content & Public Layout Hydration Engine
 * Storage Key: sogand_site_config_v1 (API-ready adapter design)
 */

import { Security } from './main.js';
import { SogandAPI } from './api-client.js';

export const SITE_CONFIG_STORAGE_KEY = 'sogand_site_config_v1';

const LOGO_URL = 'https://lh3.googleusercontent.com/aida-public/AB6AXuBgThp5O9f6Tn2uDjsALJrL_AWXJFNmkF7Udx2Gm4XoyYzrIo_j9APD9SnVgvgyqtxWZFeCEHGum8NiA7jWDXAs9UaKcuDXoMdbVaHb6E2A0uQejv8ws7J83ACQtx6Dt3KF8nsTsNqvhfha23KzO7t8RAhfayA2HJ30JxgVjUgJBQD7mbXdeLXirNWW4Zgu8fO1jm2K7Udlqjin26ozTm4e-AeSTXodqzh04z6h158LMIdJPdpGAcX9gw';

export const DEFAULT_SITE_CONFIG = {
  brand: {
    siteName: 'سالن و آکادمی سوگند',
    siteSubtitle: 'مرکز تخصصی مو، ناخن و مژه',
    announcementEnabled: true,
    announcementText: '🌸 جشنواره فصلی احیا و کراتین سوگند: ویزیت رایگان تریکولوژی + تا ۲۰٪ تخفیف پکیج‌های VIP',
    announcementLink: 'booking.html',
    certificateBadge: 'دارای سرتیفیکیت رسمی QAL انگلیس',
    copyrightText: '© ۱۴۰۳ تمامی حقوق مادی و معنوی متعلق به سالن و آکادمی تخصصی سوگند است.',
    logoUrl: LOGO_URL
  },
  primaryFooterBranchId: 'fereshteh',
  branches: [
    {
      id: 'fereshteh',
      badge: 'شعبه ۱ (VIP کلاینت‌ها و خدمات مو)',
      title: 'سالن زیبایی و هیر اسپا سوگند فرشته',
      address: 'تهران، فرشته، برج نماد الهیه، طبقه ۴ VIP (خیابان فیاضی، برج سناتور، پلاک ۴۲)',
      phonePrimary: '021 - 22 01 85 40',
      phoneSecondary: '0912 - 123 4567',
      workingHours: 'شنبه تا پنج‌شنبه: ۱۰:۰۰ الی ۲۰:۰۰ (جمعه‌ها با رزرو قبلی)',
      neshanUrl: 'https://neshan.org',
      googleMapsUrl: 'https://maps.google.com',
      amenities: [
        'پارکینگ اختصاصی رایگان',
        'اتاق آنالیز و مشاوره خصوصی',
        'کافی‌بار و پذیرایی نوشیدنی',
        'دستگاه تصفیه هوای کراتین'
      ]
    },
    {
      id: 'elahieh',
      badge: 'شعبه ۲ (آکادمی بین‌المللی و آموزش)',
      title: 'آکادمی تریکولوژی و آموزش سوگند الهیه',
      address: 'تهران، الهیه، انتهای خیابان مریم شرقی، پلاک ۱۸، ساختمان تخصصی سوگند، طبقه ۲ و ۳',
      phonePrimary: '021 - 22 05 77 90',
      phoneSecondary: '0919 - 876 5432',
      workingHours: 'شنبه تا چهارشنبه: ۹:۰۰ الی ۱۸:۰۰ (ویژه هنرجویان)',
      neshanUrl: 'https://neshan.org',
      googleMapsUrl: 'https://maps.google.com',
      amenities: [
        'سالن تمرین عملی مجهز به ۳۰ یونیت',
        'دستگاه‌های تریکولوژی و میکروسکوپ مو',
        'دفتر صدور مدارک بین‌المللی QAL',
        'تامین رایگان مدل زنده برای هنرجو'
      ]
    }
  ],
  home: {
    heroBadge: 'سالن زیبایی و آکادمی تخصصی سوگند (گَلَس دریم)',
    heroTitle: 'درخشش ابریشمی و شاین شیشه‌ای؛ معجزه احیای سلامت تارهای موی شما',
    heroSubtitle: 'نخستین مرکز تخصصی تریکولوژی، نانوریباندینگ و فیلرتراپی ارگانیک در شمال تهران. با تکنولوژی انحصاری گلس هیر، موهای آسیب‌دیده، وز و دکلره شده را به لطافت حریر بازمی‌گردانیم.',
    heroCtaPrimary: 'رزرو آنلاین وقت مشاوره و نوبت',
    heroCtaSecondary: 'کوئیز هوشمند آنالیز مو',
    kpis: [
      { value: '+۵,۲۰۰', label: 'کلاینت راضی در سال جاری' },
      { value: '۱۰۰٪', label: 'تضمین سلامت بدون فرمالدئید' },
      { value: '۱۲ ماه', label: 'ماندگاری با گارانتی کتبی' }
    ],
    servicesSectionBadge: 'لاین‌های تخصصی سالن',
    servicesSectionTitle: 'خدمات منتخب و پرطرفدار گلس دریم',
    academyBadge: 'آکادمی بین‌المللی گلس دریم + مدرک معتبر CPD انگلستان',
    academyTitle: 'ورکشاپ‌های جامع تخصصی احیا، صافی و رنگ مو',
    academySubtitle: 'از صفر تا تبدیل شدن به یک متخصص حرفه‌ای مو در کنار برترین مدرسین خاورمیانه. آموزش آنلاین در اسپات‌پلیر همراه با کارگاه عملی روی مدل زنده در سالن الهیه.',
    academyCertTitle: 'سرتیفیکیت بین‌المللی',
    academyCertDesc: 'امکان استعلام آنلاین کد مدرک در سامانه QAL و ورود تضمینی به بازار کار سالنی.',
    vipClubTitle: 'باشگاه وفاداری دختران صورتی',
    vipClubSubtitle: 'با هر بار مراجعه به سالن، معرفی دوستان یا خرید محصولات هوم‌کر، امتیاز شکوفه کسب کنید و خدمات رایگان مانند براشینگ سلطنتی دریافت نمایید.',
    vipWelcomeBonusText: 'پاداش ورود اولیه: ۵۰۰ امتیاز خوش‌آمدگویی',
    testimonials: [
      {
        name: 'مینا شمس‌آبادی',
        date: '۲ روز پیش',
        text: '«موهای من بعد از ۲ بار دکلره کاملاً سوخته و آدامسی شده بود. بعد از بوتاکس سرد سوگند جون، معجزه شد و دوباره شانه کشیده میشه.»'
      },
      {
        name: 'دکتر آناهیتا فرهمند',
        date: '۱ هفته پیش',
        text: '«محیط سالن بی‌نهایت آرامش‌بخش، پذیرایی عالی و مهم‌تر از همه مواد بدون بو و اشک! به شدت توصیه می‌کنم.»'
      }
    ]
  },
  policies: {
    warrantyTitle: 'شرایط شفاف خدمات و ضمانت‌نامه ۱ ساله سوگند بیوتی',
    warrantyItems: [
      {
        title: 'تضمین ۱۰۰٪ اصالت مواد',
        desc: 'تمامی متریال کراتین و بوتاکس در حضور کلاینت از بسته‌بندی پلمپ و دارای کد رجیستری باز می‌شوند.'
      },
      {
        title: 'ضمانت‌نامه کتبی ۱۲ ماهه',
        desc: 'در صورت رعایت روتین خانگی بدون سولفات، ماندگاری نتیجه صافی و احیا تا ۱ سال به صورت کتبی تضمین می‌شود.'
      },
      {
        title: 'تست رایگان الاستیسیته',
        desc: 'پیش از هر تراپی، تار مو با دستگاه میکروسکوپ تریکولوژی اسکن شده و میزان آسیب به صورت رایگان گزارش می‌شود.'
      },
      {
        title: 'حق تغییر یا لغو نوبت',
        desc: 'امکان جابجایی تاریخ رزرو یا استرداد کامل بیعانه تا ۲۴ ساعت پیش از موعد سانس بدون هیچ‌گونه جریمه وجود دارد.'
      }
    ],
    bookingCancelPolicy: 'لغو یا جابجایی نوبت تا ۲۴ ساعت قبل از ساعت رزرو رایگان است و بیعانه تماماً عودت داده می‌شود.',
    loyaltyPointValueToman: 10000,
    loyaltySignupBonus: 500
  },
  faqs: {
    serviceDetail: [
      {
        q: 'ماندگاری کراتین نانوریباندینگ چقدر است؟',
        a: 'در صورت شستشو با شامپو بدون سولفات و رعایت مراقبت‌های خانگی توصیه‌شده توسط متخصصان سالن، ماندگاری بخش صافی دائمی تا رشد ریشه مو (۹ الی ۱۲ ماه) است.'
      },
      {
        q: 'آیا بعد از انجام کراتین قرنطینه وجود دارد؟',
        a: 'خیر! کلیه مواد درمانی سالن گلس دریم با جدیدترین تکنولوژی روز شستشو در همان روز (بدون قرنطینه ۳ روزه، بدون گاز شیمیایی و بدون ایجاد چربی روی مو) اجرا می‌شوند.'
      }
    ],
    shopHomecare: [
      {
        q: 'چرا پس از کراتین و پروتئین باید حتماً از شامپو فری‌سولفات استفاده کنیم؟',
        a: 'شوینده‌های حاوی سدیم لوریل سولفات (SLS) و کلرید سدیم باعث باز شدن فلس‌های کوتیکول و شسته شدن سریع مواد کراتین و بوتاکس از ساقه مو می‌شوند.'
      },
      {
        q: 'چگونه از اصالت محصولات هوم‌کر فروشگاه سوگند مطمئن شویم؟',
        a: 'تمام محصولات این صفحه دارای هولوگرام واردات رسمی و کد QR رجیستری کارخانه سازنده روی جعبه هستند و همراه با ضمانت اصالت مادام‌العمر عرضه می‌شوند.'
      }
    ],
    blogPost: [
      {
        q: 'آیا می‌توان با موی کراتین شده به استخر رفت؟',
        a: 'کلر استخر و نمک آب دریا لایه کراتین را تخریب می‌کنند. حتماً قبل از رفتن به آب، ساقه مو را با روغن آرگان اصل یا سرم محافظ چرب کرده و از کلاه شنای ضدآب سیلیکونی استفاده کنید.'
      },
      {
        q: 'چند وقت یک‌بار باید موهایم را بشویم؟',
        a: 'شستشوی ۲ الی ۳ بار در هفته ایده‌آل‌ترین حالت است. شستشوی هر روزه حتی با شامپوی بدون سولفات روند فرسایش مواد احیا را افزایش می‌دهد.'
      }
    ]
  },
  bridal: {
    heroBadge: 'استودیو رویال عروس گلَس دریم • کالکشن ۲۰۲۵',
    heroTitle: 'درخشش رویایی در به‌یادماندنی‌ترین شب زندگی‌تان 👑✨',
    heroSubtitle: 'تلفیق شکوه هنر آرایش نچرال اروپایی، ماندگاری متریال ضدآب ۴۸ ساعته و احساس آرامش مطلق در سوئیت اختصاصی VIP؛ جایی که ظرافت چهره شما در کانون نگاه‌ها جاودانه می‌شود.',
    packages: [
      {
        id: 'silver',
        badge: 'سیلور رویال',
        level: 'سطح کلاسیک',
        title: 'پکیج سیلور رویال عروس',
        desc: 'مناسب برای مراسم‌های عقد، نامزدی مجلل یا جشن‌های خودمانی‌تر.',
        price: '۸,۵۰۰,۰۰۰',
        priceNum: 8500000,
        highlighted: false,
        features: [
          'میکاپ حرفه‌ای نچرال اروپایی (متریال Estée Lauder)',
          'شینیون یا براشینگ هالیوودی ماندگار',
          'نصب تور، تاج و اکسسوری‌های سر',
          'کاشت موقت مژه تکی و فرم‌دهی ابرو'
        ]
      },
      {
        id: 'golden',
        badge: 'گلدن پرنسس',
        level: 'سطح پریمیوم',
        title: 'پکیج گلدن پرنسس VIP',
        desc: 'کامل‌ترین انتخاب عروس‌ها با تست گریم و خدمات پوستی و ناخن قبل مراسم.',
        price: '۱۲,۸۰۰,۰۰۰',
        priceNum: 12800000,
        highlighted: true,
        features: [
          'کلیه خدمات پکیج سیلور رویال با آپگرید متریال لوکس',
          'فیشیال تخصصی و آبرسانی عمیق یک روز قبل مراسم',
          'کاشت/ژلیش مانیکور و پدیکور روسی عروس',
          'جلسه تست کامل میکاپ و هیر استایل با تایید نهایی',
          'سوئیت اختصاصی VIP همراه با پذیرایی بار صورتی و عکاسی'
        ]
      },
      {
        id: 'diamond',
        badge: 'دایموند VIP',
        level: 'سطح امپریال',
        title: 'پکیج دایموند امپریال سوپر VIP',
        desc: 'تجربه‌ای تشریفاتی با همراهی مستر آرتیست تا لحظه ورود به تالار.',
        price: '۱۸,۵۰۰,۰۰۰',
        priceNum: 18500000,
        highlighted: false,
        features: [
          'کلیه خدمات پکیج گلدن پرنسس بدون هیچ محدودیتی',
          'اجرای مستقیم میکاپ و شینیون توسط مستر آرتیست بین‌المللی',
          'پروتکل کامل اسپا، ماساژ ریلکسی و حمام شیر و عسل',
          'اعزام دستیار اختصاصی تا تالار جهت تاچ‌آپ نهایی'
        ]
      }
    ]
  },
  careers: {
    heroBadge: 'جذب مدل ورکشاپ و استخدام مستر آرتیست در شعبه الهیه',
    heroTitle: 'همکاری با سالن و آکادمی تخصصی سوگند ✨',
    modelBenefits: [
      'احیای کامل و صافی ۱۰۰٪ مو کاملاً رایگان یا با هزینه ناچیز متریال',
      'استفاده از برترین برندهای اورجینال برزیلی و اولاپلکس آمریکا',
      'نظارت مستقیم و اجرای مستر آرتیست ارشد بین‌المللی',
      'پک هدیه شامپو و ماسک هوم‌کر برای مراقبت در منزل'
    ],
    careerBenefits: [
      'محیط کاری لوکس، دوستانه و بدون حاشیه در منطقه الهیه',
      'پورسانت بالا و پرداخت تسویه‌حساب هفتگی منظم',
      'آموزش آپدیت تکنیک‌ها و متدهای سالنی به صورت رایگان'
    ]
  },
  academy: {
    heroBadge: 'آکادمی بین‌المللی سوگند — تحت نظارت QAL انگلستان و سازمان فنی و حرفه‌ای',
    heroTitle: 'کاتالوگ جامع دوره‌های تخصصی احیا، تریکولوژی و رنگ مو',
    certVerifyBannerTitle: 'استعلام اصالت مدرک بین‌المللی و آزمون نهایی QAL',
    certVerifyBannerDesc: 'هنرجویان فارغ‌التحصیل و سالن‌های همکار می‌توانند از طریق سامانه آزمون و گواهینامه آنلاین، کد ریجستری مدرک را استعلام کنند.',
    courses: [
      {
        id: 'course-1',
        category: 'vip',
        badge: 'حضوری VIP',
        title: 'مسترکلاس جامع صفر تا صد صافی، احیا و تریکولوژی',
        instructor: 'استاد سوگند احمدی',
        duration: '۳ روز کامل (۳۰ ساعت عملی)',
        certificate: 'مدرک QAL انگلیس + فنی‌حرفه‌ای',
        tags: ['تکنیک شاین شیشه‌ای', 'متریال‌شناسی بدون بو', 'مدل زنده اختصاصی'],
        priceText: '۱۴,۸۰۰,۰۰۰ تومان',
        priceSub: 'پرداخت در ۴ قسط بدون کارمزد',
        capacityText: '۱۲ / ۳ صندلی',
        status: 'ثبت‌نام باز است',
        targetUrl: 'workshop-booking.html',
        ctaText: 'رزرو صندلی و ثبت‌نام ورکشاپ',
        image: 'https://images.unsplash.com/photo-1560066984-138dadb4c035?auto=format&fit=crop&w=600&q=80'
      },
      {
        id: 'course-2',
        category: 'lms',
        badge: 'آنلاین آفلاین (LMS)',
        title: 'دوره جامع ویدیویی فرمولاسیون شیمیایی و متریال‌شناسی',
        instructor: 'دکتر بهناز صبوری',
        duration: '۲۴ اپیزود Full HD (دسترسی دائمی)',
        certificate: 'گواهینامه دیجیتال آکادمی سوگند',
        tags: ['شناخت پیوندها', 'تست الاستیسیته', 'جزوه فرمولاسیون PDF'],
        priceText: '۳,۸۵۰,۰۰۰ تومان',
        priceSub: 'دسترسی فوری پس از خرید',
        capacityText: 'نامحدود (۱۴۰ هنرجو)',
        status: 'فعال در پلیر',
        targetUrl: 'academy-player.html',
        ctaText: 'مشاهده سرفصل‌ها و پلیر آنلاین',
        image: 'https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?auto=format&fit=crop&w=600&q=80'
      },
      {
        id: 'course-3',
        category: 'vip',
        badge: 'حضوری VIP',
        title: 'مسترکلاس تکنیک‌های روز رنگ و لایت روسی و بالیاژ ایرتاچ',
        instructor: 'مستر مونا کاظمی',
        duration: '۲ روز عملی روی مدل زنده (۱۶ ساعت)',
        certificate: 'سرتیفیکیت معتبر آکادمی سوگند',
        tags: ['تکنیک AirTouch', 'پوشش ۱۰۰٪ سفیدی', 'کاسه ترکیب متریال'],
        priceText: '۱۱,۵۰۰,۰۰۰ تومان',
        priceSub: 'امکان پرداخت اقساطی',
        capacityText: '۱۰ / ۱ صندلی',
        status: 'در آستانه تکمیل',
        targetUrl: 'workshop-booking.html',
        ctaText: 'رزرو صندلی و ثبت‌نام ورکشاپ',
        image: 'https://images.unsplash.com/photo-1521590832167-7bcbfaa6381f?auto=format&fit=crop&w=600&q=80'
      },
      {
        id: 'course-4',
        category: 'lms',
        badge: 'آنلاین با وبینار',
        title: 'دوره تخصصی درمان اسکالپ، اوزون‌تراپی و درمان ریزش مو',
        instructor: 'استاد پریا طاهری',
        duration: '۱۶ جلسه ویدیویی + ۲ وبینار رفع اشکال',
        certificate: 'مدرک سرتیفیکیت بین‌المللی',
        tags: ['دستگاه میکرومیست', 'درمان شوره و چربی', 'تجویز هوم‌کر'],
        priceText: '۴,۲۰۰,۰۰۰ تومان',
        priceSub: 'پشتیبانی ۶ ماهه تلگرامی',
        capacityText: 'نامحدود (۹۸ هنرجو)',
        status: 'ثبت‌نام باز است',
        targetUrl: 'academy-player.html',
        ctaText: 'مشاهده سرفصل‌ها و پلیر آنلاین',
        image: 'https://images.unsplash.com/photo-1595476108010-b4d1f102b1b1?auto=format&fit=crop&w=600&q=80'
      },
      {
        id: 'course-5',
        category: 'workshop',
        badge: 'ورکشاپ ۱ روزه فشرده',
        title: 'ورکشاپ آپدیت تکنیک‌های اتوکشی نانو و سرعت‌بخشی',
        instructor: 'استاد سوگند احمدی',
        duration: '۱ روز کامل (۸ ساعت متمرکز)',
        certificate: 'تاییدیه آپدیت مهارت سالن',
        tags: ['کشش زاویه‌ای', 'کاهش زمان اتوکشی', 'بدون آسیب'],
        priceText: '۴,۸۰۰,۰۰۰ تومان',
        priceSub: 'ویژه همکاران و آرایشگران شاغل',
        capacityText: '۸ / ۲ صندلی',
        status: 'ثبت‌نام باز است',
        targetUrl: 'workshop-booking.html',
        ctaText: 'رزرو صندلی و ثبت‌نام ورکشاپ',
        image: 'https://images.unsplash.com/photo-1562322140-8baeececf3df?auto=format&fit=crop&w=600&q=80'
      },
      {
        id: 'course-6',
        category: 'vip',
        badge: 'حضوری خصوصی',
        title: 'دوره جامع اکستنشن موی طبیعی با کراتین لیزری و بافت',
        instructor: 'مستر شیوا رضایی',
        duration: '۲ روز (۱۵ ساعت عملی با کیت ابزار)',
        certificate: 'مدرک QAL انگلستان',
        tags: ['دستگاه لیزری نانو', 'نصب موی طبیعی ۱۰۰٪', 'ریمو بدون آسیب'],
        priceText: '۹,۹۰۰,۰۰۰ تومان',
        priceSub: 'همراه با اهدای کیت کامل دستگاه',
        capacityText: '۶ / ۲ صندلی',
        status: 'ثبت‌نام باز است',
        targetUrl: 'workshop-booking.html',
        ctaText: 'رزرو صندلی و ثبت‌نام ورکشاپ',
        image: 'https://images.unsplash.com/photo-1519699047748-de8e457a634e?auto=format&fit=crop&w=600&q=80'
      }
    ]
  },
  blogPosts: [
    {
      id: 'post-featured',
      slug: 'post-keratin-homecare-protocol',
      category: 'homecare',
      categoryLabel: 'مراقبت هوم‌کر',
      title: 'راهنمای جامع مراقبت‌های خانگی پس از کراتین و بوتاکس: راز ماندگاری ۱۲ ماهه ابریشمی',
      excerpt: 'بیش از ۷۰٪ دوام و ماندگاری نتیجه سالنی کراتین و بوتاکس به روتین شستشو و محصولات بعد از سالن وابسته است. در این مقاله تخصصی، تفاوت سولفات‌های مخرب، نحوه کنترل حرارت باد سشوار و پروتکل دقیق ماسک‌های تثبیت‌کننده کوتیکول را موشکافی می‌کنیم.',
      body: '## ۱. چرا ۷۲ ساعت اول پس از احیا سرنوشت‌ساز است؟\nبلافاصله پس از تثبیت حرارتی نانوذرات کراتین، فلس‌های کوتیکول مو در وضعیت حساس تثبیت پیوندهای هیدروژنی قرار دارند.\n\n## ۲. نکات کلیدی شستشو و حوله‌پیچی\n- از شامپوی بدون سولفات و فاقد سدیم کلراید استفاده کنید.\n- موها را با حوله زبر مالش ندهید و حتماً پس از استحمام با باد ملایم سشوار خشک نمایید.',
      author: 'مستر سوگند احمدی',
      date: '۲ آبان ۱۴۰۳',
      readTime: '۶ دقیقه مطالعه',
      views: '۵,۴۲۰',
      featured: true,
      status: 'published',
      metaTitle: 'راهنمای جامع مراقبت‌های خانگی پس از کراتین و بوتاکس | مجله سوگند',
      metaDescription: 'پروتکل رسمی کلینیکال هوم‌کر پس از کراتین و بوتاکس برای ماندگاری ۱۲ ماهه و حفظ شاین آینه‌ای موها.',
      metaKeywords: 'مراقبت بعد از کراتین, شامپو فری سولفات, هوم کر مو',
      coverImage: ''
    },
    {
      id: 'post-1',
      slug: 'botox-vs-keratin-differences',
      category: 'trichology',
      categoryLabel: 'تریکولوژی و درمان مو',
      title: 'تفاوت اصلی بوتاکس مو و کراتین چیست و کدام برای شما مناسب‌تر است؟',
      excerpt: 'مقایسه علمی ترکیبات آمینواسیدی، درصد صافی و قدرت ترمیم‌کنندگی برای انتخاب صحیح بر اساس میزان آسیب‌دیدگی و تخلخل تار مو.',
      body: 'تفاوت اصلی بوتاکس مو و کراتین در نوع هدف درمانی است؛ بوتاکس تمرکز بالایی بر بازسازی کوتیکول، آب‌رسانی کورتکس و رفع کشسانی دارد، در حالی که نانوکراتین علاوه بر احیا تا ۱۰۰٪ صافی شیشه‌ای ایجاد می‌کند.',
      author: 'مستر مهسا نوری',
      date: '۱۴۰۳/۰۸/۰۵',
      readTime: '۵ دقیقه مطالعه',
      views: '۳,۲۱۰',
      featured: false,
      status: 'published',
      metaTitle: 'تفاوت بوتاکس مو و کراتین چیست؟',
      metaDescription: 'مقایسه تخصصی بوتاکس سرد و کراتین برای موهای دکلره و وز.',
      metaKeywords: 'بوتاکس مو, کراتین, تریکولوژی',
      coverImage: ''
    },
    {
      id: 'post-2',
      slug: 'split-ends-caviar-spa',
      category: 'trichology',
      categoryLabel: 'اسپا و احیا',
      title: 'علت خشکی نوک موها بعد از دکلره و نحوه درمان فوری با خاویارتراپی',
      excerpt: 'چرا پس از روشن‌کردن مو با دکلره ساقه مو دهیدراته می‌شود و چگونه با ویتامین‌درمانی سرد و اوزون طراوت ابریشمی را برگردانیم؟',
      body: 'دکلره پیوندهای دی‌سولفیدی مو را تحت فشار قرار می‌دهد. ترکیب خاویار طبیعی با مایکرومیست اوزون رطوبت از دست‌رفته کورتکس را به سرعت جایگزین می‌کند.',
      author: 'مستر مریم سعادتی',
      date: '۱۴۰۳/۰۷/۲۸',
      readTime: '۴ دقیقه مطالعه',
      views: '۲,۸۹۰',
      featured: false,
      status: 'published',
      metaTitle: 'درمان خشکی موهای دکلره شده با خاویارتراپی',
      metaDescription: 'راهکار کلینیکال رفع خشکی و موخوره ساقه مو بعد از دکلره.',
      metaKeywords: 'دکلره, خاویارتراپی, موخوره',
      coverImage: ''
    },
    {
      id: 'post-3',
      slug: '5-keratin-washing-mistakes',
      category: 'homecare',
      categoryLabel: 'مراقبت هوم‌کر',
      title: '۵ اشتباه مرگبار در شستشوی موهای کراتین شده با شامپوهای معمولی',
      excerpt: 'چگونه یک اشتباه ساده در انتخاب شوینده حاوی سدیم کلراید می‌تواند ظرف دو هفته اثر تراپی ۵ میلیون تومانی را از بین ببرد.',
      body: 'شستشو با آب بسیار داغ، استفاده از شامپوهای حاوی نمک و SLS، رها کردن مو به صورت خیس و استفاده از شامپوی بدن روی سر باعث کاهش چشمگیر عمر کراتین می‌شود.',
      author: 'دکتر سوگند احمدی',
      date: '۱۴۰۳/۰۷/۱۸',
      readTime: '۷ دقیقه مطالعه',
      views: '۴,۱۲۰',
      featured: false,
      status: 'published',
      metaTitle: '۵ اشتباه رایج پس از کراتین مو',
      metaDescription: 'شناخت مواد مخرب کراتین در شامپوهای روزمره و روش صحیح نگهداری.',
      metaKeywords: 'شامپو بدون سولفات, نگهداری کراتین',
      coverImage: ''
    },
    {
      id: 'post-4',
      slug: 'nanoplastia-organic-straightening',
      category: 'keratin',
      categoryLabel: 'کراتین و صافی',
      title: 'نانوپلاستیا چیست؟ متد نوین احیا بدون فرمالدئید برای بانوان حساس و باردار',
      excerpt: 'آشنایی با اسیدهای آمینه ارگانیک برزیلی که بدون ایجاد هیچ‌گونه گاز سمی یا اشک چشم، صافی و لطافت ماندگاری ایجاد می‌کنند.',
      body: 'نانوپلاستیا نسل پیشرفته احیا و صافی بر پایه اسیدهای ارگانیک میوه‌ای و پروتئین کلاژن است و به دلیل حذف کامل فرمالدئید گزینه‌ای امن محسوب می‌شود.',
      author: 'مستر پریناز کاظمی',
      date: '۱۴۰۳/۰۷/۱۲',
      readTime: '۶ دقیقه مطالعه',
      views: '۱,۹۴۰',
      featured: false,
      status: 'published',
      metaTitle: 'نانوپلاستیا مو بدون فرمالدئید',
      metaDescription: 'متد نانوپلاستیا برای صافی و احیای ایمن بدون گاز و بو.',
      metaKeywords: 'نانوپلاستیا, صافی بدون گاز, کراتین گیاهی',
      coverImage: ''
    },
    {
      id: 'post-5',
      slug: 'summer-colored-hair-protection',
      category: 'color',
      categoryLabel: 'انتخاب رنگ و لایت',
      title: 'پروتکل هوم‌کر تابستانه: محافظت از موهای رنگ‌شده در برابر کلر استخر و آفتاب',
      excerpt: 'چرا موهای بلوند و بالیاژ در استخر به زردی یا سبزی می‌روند و چطور با سرم‌های آنتی‌اکسیدان و ضدزردی از پیگمنت محافظت کنیم.',
      body: 'ترکیب کلر استخر و اشعه UV باعث اکسیداسیون پیگمنت رنگ و تغییر تناژ بلوند می‌شود. پیش از شنا ساقه را کاملاً با سرم محافظ بپوشانید و هفته‌ای یک‌بار از ماسک ضدزردی استفاده کنید.',
      author: 'مستر سوگند احمدی',
      date: '۱۴۰۳/۰۶/۲۵',
      readTime: '۵ دقیقه مطالعه',
      views: '۲,۳۵۰',
      featured: false,
      status: 'published',
      metaTitle: 'محافظت از رنگ مو و بالیاژ در تابستان',
      metaDescription: 'جلوگیری از زردی و تغییر رنگ موهای دکلره در برابر آفتاب و کلر.',
      metaKeywords: 'بالیاژ, رنگ مو, شامپو ضدزردی',
      coverImage: ''
    },
    {
      id: 'post-6',
      slug: 'become-professional-hair-therapist-roadmap',
      category: 'academy',
      categoryLabel: 'آموزش و آکادمی',
      title: 'چگونه یک هیرتراپیست حرفه‌ای شویم؟ نقشه راه ورود به بازار کار سالن‌های VIP',
      excerpt: 'بررسی مهارت‌های تشخیص تریکولوژی، سرمایه اولیه تجهیزات، اخذ مدرک بین‌المللی QAL انگلستان و راز جذب کلاینت‌های وفادار.',
      body: 'موفقیت در لاین احیا و کراتین مستلزم درک عمیق ساختار کورتکس و کوتیکول، تسلط بر تست کشسانی و تنظیم دقیق دمای اتو متناسب با جنس مو است.',
      author: 'مدیریت آکادمی سوگند',
      date: '۱۴۰۳/۰۶/۱۰',
      readTime: '۸ دقیقه مطالعه',
      views: '۳,۶۸۰',
      featured: false,
      status: 'published',
      metaTitle: 'نقشه راه ورود به بازار کار هیرتراپی و کراتین',
      metaDescription: 'راهنمای جامع آموزش تخصصی احیای مو و دریافت مدرک QAL.',
      metaKeywords: 'آموزش کراتین, مدرک QAL, آکادمی سوگند',
      coverImage: ''
    }
  ],
  galleryItems: [
    {
      id: 1,
      category: 'collagen',
      badge: 'نانو کلاژن',
      duration: '۳ ساعت و نیم',
      title: 'احیا موی به شدت سوخته با نانو کلاژن برزیلی',
      desc: 'ترمیم تار موی آسیب‌دیده با بوتاکس سرد و کراتین کلاژن‌ساز تحت اوزون‌تراپی.',
      artist: 'سوگند احمدی',
      beforeLabel: 'دکلره سوخته',
      beforeSub: 'کشسانی ۱۰۰٪',
      beforeIcon: 'broken_image',
      afterLabel: 'احیا ابریشمی',
      afterSub: 'شاین آینه‌ای ۱۰۰٪',
      afterIcon: 'auto_awesome',
      beforeImage: '',
      afterImage: '',
      damage: 'آسیب شدید (پایه ۹ دکلره و کشسانی ۱۰۰٪ در حالت خیس)',
      product: '۵۰ گرم نانو کلاژن خالص برزیلی + ۱۰ میل پلکس خاویار و ابریشم',
      warranty: '۱۴ ماه ماندگاری تضمینی با شستشوی فری‌سولفات',
      notes: 'تحت دمای ملایم ۱۹۰ درجه به همراه مایکرومیست سرد اوزون در ۸ مرحله پالس انجام گردید. تار مو به طور کامل بسته شده و خاصیت شکنندگی متوقف شد.'
    },
    {
      id: 2,
      category: 'collagen',
      badge: 'کراتین صافی',
      duration: '۴ ساعت',
      title: 'صافی شلاق شیشه‌ای بدون آسیب برای موهای با بافت ضخیم',
      desc: 'فرمولاسیون ضد زردی بدون گاز با شاین و نرمی ابریشمی ماندگار.',
      artist: 'پریناز کاظمی',
      beforeLabel: 'فر ریز آفریقایی',
      beforeSub: 'تراکم بالا و وز',
      beforeIcon: 'cyclone',
      afterLabel: 'صافی شیشه‌ای',
      afterSub: 'ماندگاری ۱۲ ماه',
      afterIcon: 'straighten',
      beforeImage: '',
      afterImage: '',
      damage: 'وز شدید، تار ضخیم، مقاوم و فر ریز ریشه تا ساقه',
      product: 'نانوکراتین گیاهی بدون فرمالدئید نسل جدید (Rich Silk Plus)',
      warranty: '۱۲ الی ۱۵ ماه با ضمانت‌نامه کتبی سالن',
      notes: 'بدون ذره‌ای گاز یا سوزش چشم؛ پس از ۴۵ دقیقه مکث مواد، در ۱۲ ضرب اتوکشی ۲۱۰ درجه صافی کامل آینه‌ای حاصل گردید.'
    },
    {
      id: '3',
      category: 'botox',
      badge: 'بوتاکس سرد',
      duration: '۲ ساعت',
      title: 'درمان هیدراتاسیون و پروتئین سرد بدون تغییر حالت طبیعی مو',
      desc: 'بازگرداندن رطوبت و لطافت به موهای کدر با اوزون‌تراپی سرد بدون حرارت بالا.',
      artist: 'مهسا نوری',
      beforeLabel: 'خشک و کدر',
      beforeSub: 'شکننده و بی‌آب',
      beforeIcon: 'dry_cleaning',
      afterLabel: 'هیدراته عمیق',
      afterSub: 'انعطاف و لطافت',
      afterIcon: 'water_drop',
      beforeImage: '',
      afterImage: '',
      damage: 'خشکی شدید ناشی از رنگ و اتوی زیاد و فقدان چربی طبیعی',
      product: 'سرم بوتاکس سرد کلاژن + آمپول اسید هیالورونیک خالص',
      warranty: '۴ تا ۶ ماه آبرسانی و تغذیه فعال ساقه',
      notes: 'بدون نیاز به حرارت مستقیم؛ حالت موج و فر طبیعی مو کاملاً حفظ شده و درخشش بسیار طبیعی پدید آمد.'
    },
    {
      id: 4,
      category: 'caviar',
      badge: 'اسپا و خاویار',
      duration: '۱ ساعت و نیم',
      title: 'خاویارتراپی لوکس و مایکرومیست اوزون برای تقویت ریشه و ساقه',
      desc: 'تغذیه عمیق نوک موهای دارای موخوره و بستن کوتیکول با پروتکل اسپا.',
      artist: 'مریم سعادتی',
      beforeLabel: 'موخوره سه‌شاخه',
      beforeSub: 'نوک‌های تکه‌تکه',
      beforeIcon: 'grain',
      afterLabel: 'پک خاویار سلطنتی',
      afterSub: 'کوتیکول بسته و براق',
      afterIcon: 'diamond',
      beforeImage: '',
      afterImage: '',
      damage: 'موخوره پیشرفته و شکنندگی در ۱۰ سانت پایانی ساقه',
      product: 'عصاره خاویار دریایی K-Pro + کپسول ویتامین E و B5',
      warranty: '۵ ماه حفاظت از دو شاخه شدن مجدد',
      notes: 'پس از موخوره‌گیری با تکنیک دست بدون کوتاهی، تراپی با بخار نانو یونیزه انجام شد تا جذب پروتئین به ۹۹٪ برسد.'
    },
    {
      id: 5,
      category: 'color',
      badge: 'رنگ و لایت',
      duration: '۵ ساعت',
      title: 'تکنیک بالیاژ روسی کانتورینگ چهره و پلاتینه مرواریدی',
      desc: 'فید یکدست لایت از ریشه تا ساقه به همراه پلکس‌درمانی کامل در کاسه مواد.',
      artist: 'سوگند احمدی',
      beforeLabel: 'پایه زرد و خردلی',
      beforeSub: 'رنگ تیره ناهمگون',
      beforeIcon: 'format_color_fill',
      afterLabel: 'بالیاژ روسی شنی',
      afterSub: 'بدون رفله نارنجی',
      afterIcon: 'palette',
      beforeImage: '',
      afterImage: '',
      damage: 'وجود پیگمنت زرد، نارنجی و ناهماهنگی خط رنگ‌های قبلی',
      product: 'پودر بدون غبار بلوند بلژیکی + اولاپلکس ۱ و ۲ داخل مواد',
      warranty: 'ثبات تناژ مرواریدی بدون قرمزی و زردی',
      notes: 'تمام مراحل لایت با پوشش محافظ ریشه و پلکس همزمان اجرا شد تا سلامت ساقه روی پایه ۱۰ حفظ شود.'
    },
    {
      id: 6,
      category: 'extension',
      badge: 'اکستنشن لیزری',
      duration: '۳ ساعت',
      title: 'اکستنشن مایکرو بیوتی با موی ۱۰۰٪ طبیعی سرچیده ازبکستان',
      desc: 'افزایش قد و تراکم بدون گره و آسیب با اتصالات میلی‌متری هم‌رنگ مو.',
      artist: 'پریناز کاظمی',
      beforeLabel: 'کم‌پشت و کوتاه',
      beforeSub: 'حجم ناکافی',
      beforeIcon: 'content_cut',
      afterLabel: '۲۰۰ شاخه لیزری',
      afterSub: '۱۰۰٪ موی طبیعی',
      afterIcon: 'face_3',
      beforeImage: '',
      afterImage: '',
      damage: 'کم‌پشتی شدید و قد کوتاه تا روی سرشانه',
      product: '۲۰۰ شاخه موی طبیعی ازبکستان ۶۰ سانتی با کراتین میکرو نامرئی',
      warranty: '۱۰۰٪ قابل رنگ، اتو، سشوار و ترمیم چندباره',
      notes: 'اتصالات میلی‌متری بسیار سبک کار شد تا هیچ کششی به ریشه وارد نشود و کاملاً نامرئی زیر مو پنهان بماند.'
    },
    {
      id: 7,
      category: 'color',
      badge: 'ریموو رنگ تیره',
      duration: '۴ ساعت و نیم',
      title: 'پاک‌کردن رنگ شرابی و حنا بدون آسیب و رسیدن به بلوند اروپایی',
      desc: 'ریموو تخصصی پیگمنت‌های مقاوم قرمز و حنا در محیط کاملاً کنترل‌شده.',
      artist: 'سوگند احمدی',
      beforeLabel: 'رنگ شرابی تیره',
      beforeSub: 'پیگمنت قرمز ماندگار',
      beforeIcon: 'opacity',
      afterLabel: 'بلوند کرمی بژ',
      afterSub: 'بدون یک تار سوختگی',
      afterIcon: 'wb_sunny',
      beforeImage: '',
      afterImage: '',
      damage: 'سابقه ۴ ساله رنگ مشکی پرکلاغی، شرابی و حنا',
      product: 'ریمور اسیدی ملایم گیاهی + اولاپلکس بازسازی پیوندهای کورتکس',
      warranty: 'سلامت کامل تار مو بعد از ۳ بار ریموو بدون خشکی',
      notes: 'بدون استفاده از دکلره سنگین یکباره؛ با کنترل پی‌اچ مو و ترمیم‌کننده‌های پیوند، رنگ‌های سرسخت با سلامت خارج شدند.'
    },
    {
      id: 8,
      category: 'botox',
      badge: 'فست‌ریپیر فوری',
      duration: '۲ ساعت',
      title: 'پلکس‌تراپی و احیای اورژانسی برای موهای در آستانه قطع شدن',
      desc: 'بازسازی فوری پیوندهای دی‌سولفیدی برای موهایی که در اثر رنگ خانگی آسیب دیده‌اند.',
      artist: 'مهسا نوری',
      beforeLabel: 'مات و دهیدراته',
      beforeSub: 'تخلخل بحرانی',
      beforeIcon: 'texture',
      afterLabel: 'فست‌ریپیر پیوند',
      afterSub: 'تراکم فیبر مو',
      afterIcon: 'bolt',
      beforeImage: '',
      afterImage: '',
      damage: 'آسیب فوری ناشی از رنگ و مش خانگی بدون محافظت',
      product: 'باند ری‌بیلدینگ اولاپلکس ۱ و ۲ + آمپول ماکسیموم ریپیر Braé',
      warranty: 'بازیابی استحکام در همان جلسه اول',
      notes: 'توصیه شده به مراجعین قبل از تصمیم به کوتاهی اجباری مو؛ در ۱ جلسه قدرت کشسانی و ساختار مو احیا گردید.'
    }
  ],
  reviews: [
    {
      id: 'rev-pending-1',
      name: 'سارا رادمنش',
      tag: 'کلاینت شعبه فرشته',
      rating: 5,
      date: 'امروز - ساعت ۱۲:۳۰',
      text: 'موهای من بعد از دکلره کاملاً کشسان شده بود و امیدی نداشتم. کار مستر سوگند واقعاً معجزه کرد. شاین موهام تا به حال اینقدر براق نبوده.',
      compliments: ['شاین و براقی فوق‌العاده مو'],
      status: 'pending'
    },
    {
      id: 'rev-pending-2',
      name: 'فرشته مقیمی',
      tag: 'خریدار پکیج K-Pro',
      rating: 5,
      date: 'دیروز',
      text: 'شامپو و ماسک هوم‌کر دو روزه با تیپاکس دستم رسید. بسته‌بندی عالی بود و بوی بسیار ملایم و مطبوعی داره.',
      compliments: ['مواد بدون بو و سوزش چشم'],
      status: 'pending'
    },
    {
      id: 'rev-pending-3',
      name: 'مهتاب کریمی',
      tag: 'هنرجوی ورکشاپ VIP',
      rating: 5,
      date: '۲ روز پیش',
      text: 'سطح آموزش فرمولاسیون و پشتیبانی مدل زنده در آکادمی الهیه بی‌نظیر بود و بلافاصله بعد از دوره وارد بازار کار شدم.',
      compliments: ['وقت‌شناسی و سرعت اجرای کار'],
      status: 'pending'
    },
    {
      id: 'rev-approved-1',
      name: 'سحر امینی',
      tag: 'مشتری تاییدشده',
      rating: 5,
      date: '۳ روز پیش',
      text: 'من موهام به شدت با دکلره آسیب دیده بود ولی بوتاکس کلاژن مستر سوگند معجزه کرد. حتی ذره‌ای بو و اشک نداشت!',
      compliments: ['شاین و براقی فوق‌العاده مو', 'مواد بدون بو و سوزش چشم'],
      status: 'approved'
    },
    {
      id: 'rev-approved-2',
      name: 'هستی تهرانی',
      tag: 'مشتری تاییدشده',
      rating: 5,
      date: '۱ هفته پیش',
      text: 'بهترین آکادمی و سالن شمال تهران. برخورد پرسنل و آیس لاته صورتی بار پذیرش عالی بود.',
      compliments: ['برخورد گرم و پذیرایی بار صورتی'],
      status: 'approved'
    }
  ]
};

function isPlainObject(val) {
  return Boolean(val) && typeof val === 'object' && !Array.isArray(val);
}

export function deepMerge(base, override) {
  if (!isPlainObject(override)) return structuredCloneSafe(base);
  const result = {};
  const keys = new Set([...Object.keys(base || {}), ...Object.keys(override)]);
  for (const key of keys) {
    const baseVal = base ? base[key] : undefined;
    const overVal = override[key];
    if (Array.isArray(overVal)) {
      result[key] = structuredCloneSafe(overVal);
    } else if (isPlainObject(baseVal) && isPlainObject(overVal)) {
      result[key] = deepMerge(baseVal, overVal);
    } else if (overVal !== undefined) {
      result[key] = structuredCloneSafe(overVal);
    } else {
      result[key] = structuredCloneSafe(baseVal);
    }
  }
  return result;
}

function structuredCloneSafe(val) {
  if (val === undefined) return undefined;
  return JSON.parse(JSON.stringify(val));
}

export function getByPath(obj, pathStr) {
  if (!obj || !pathStr) return undefined;
  return String(pathStr).split('.').reduce((acc, part) => (acc && acc[part] !== undefined ? acc[part] : undefined), obj);
}

export function setByPath(obj, pathStr, value) {
  const parts = String(pathStr).split('.');
  let cur = obj;
  for (let i = 0; i < parts.length - 1; i++) {
    if (!isPlainObject(cur[parts[i]]) && !Array.isArray(cur[parts[i]])) {
      cur[parts[i]] = {};
    }
    cur = cur[parts[i]];
  }
  cur[parts[parts.length - 1]] = value;
  return obj;
}

export const SiteConfigStore = {
  STORAGE_KEY: SITE_CONFIG_STORAGE_KEY,
  _memoryConfig: null,

  get() {
    try {
      if (typeof localStorage === 'undefined') {
        return deepMerge(DEFAULT_SITE_CONFIG, this._memoryConfig || {});
      }
      const raw = localStorage.getItem(this.STORAGE_KEY);
      if (!raw) return structuredCloneSafe(DEFAULT_SITE_CONFIG);
      const parsed = JSON.parse(raw);
      return deepMerge(DEFAULT_SITE_CONFIG, parsed);
    } catch {
      return deepMerge(DEFAULT_SITE_CONFIG, this._memoryConfig || {});
    }
  },

  save(partialOrFull, options = {}) {
    const current = this.get();
    const merged = deepMerge(current, partialOrFull || {});
    this._memoryConfig = merged;
    try {
      if (typeof localStorage !== 'undefined') {
        localStorage.setItem(this.STORAGE_KEY, JSON.stringify(merged));
      }
      if (typeof document !== 'undefined') {
        hydrateSiteContent(merged);
      }
      if (typeof window !== 'undefined' && window.dispatchEvent) {
        window.dispatchEvent(new CustomEvent('sogand_site_config_updated', { detail: merged }));
      }
      if (!options.skipRemoteSync && SogandAPI.isHttpEnvironment() && SogandAPI.getStoredToken('admin')) {
        void this.pushToServer(merged);
      }
    } catch (e) {
      console.error('SiteConfigStore save failed:', e);
    }
    return merged;
  },

  async pushToServer(cfg) {
    const payload = cfg || this.get();
    const res = await SogandAPI.saveCmsConfig({
      brand: payload.brand,
      primaryFooterBranchId: payload.primaryFooterBranchId,
      branches: payload.branches,
      home: payload.home,
      policies: payload.policies,
      faqs: payload.faqs,
      bridal: payload.bridal,
      careers: payload.careers,
      academyMeta: {
        heroBadge: payload.academy?.heroBadge,
        heroTitle: payload.academy?.heroTitle,
        certVerifyBannerTitle: payload.academy?.certVerifyBannerTitle,
        certVerifyBannerDesc: payload.academy?.certVerifyBannerDesc
      }
    });
    return res;
  },

  async syncFromServer() {
    if (!SogandAPI.isHttpEnvironment()) return null;
    const res = await SogandAPI.getCmsConfig();
    if (!res?.ok || !res.data) return null;

    const srv = res.data;
    const normalized = {};
    const copyKeys = ['brand', 'primaryFooterBranchId', 'branches', 'home', 'policies', 'faqs', 'bridal', 'careers'];
    copyKeys.forEach((k) => {
      if (srv[k] !== undefined) normalized[k] = srv[k];
    });

    if (Array.isArray(srv.blogPosts) && srv.blogPosts.length) {
      normalized.blogPosts = srv.blogPosts.map((p) => ({
        id: p.id,
        slug: p.slug,
        category: p.category,
        categoryLabel: p.categoryLabel || p.category,
        title: p.title,
        excerpt: p.excerpt,
        body: p.bodyMarkdown || p.body || '',
        author: p.author,
        date: p.publishedAt ? Security.toPersianDigits(new Date(p.publishedAt).toLocaleDateString('fa-IR')) : (p.date || 'امروز'),
        readTime: p.readTime || '۵ دقیقه مطالعه',
        views: Security.toPersianDigits(p.viewsCount ?? 0),
        featured: p.slug === 'post-keratin-homecare-protocol',
        status: String(p.status || 'PUBLISHED').toLowerCase(),
        metaTitle: p.metaTitle || p.title,
        metaDescription: p.metaDescription || p.excerpt,
        metaKeywords: p.metaKeywords || '',
        coverImage: p.coverUrl || ''
      }));
    }

    if (Array.isArray(srv.galleryItems) && srv.galleryItems.length) {
      normalized.galleryItems = srv.galleryItems.map((g) => ({
        id: g.id,
        category: g.category,
        badge: g.category,
        duration: g.durationLabel || g.duration || '۳ ساعت',
        title: g.title,
        desc: g.technicalNotes || g.beforeDesc || '',
        artist: g.masterName || g.artist || 'سوگند احمدی',
        beforeLabel: g.beforeLabel,
        beforeSub: g.beforeDesc || '',
        afterLabel: g.afterLabel,
        afterSub: g.afterDesc || '',
        beforeImage: g.beforeImageUrl || '',
        afterImage: g.afterImageUrl || '',
        damage: g.damageLevel || '',
        product: g.materialUsed || '',
        warranty: g.warranty || '',
        notes: g.technicalNotes || ''
      }));
    }

    if (Array.isArray(srv.reviews) && srv.reviews.length) {
      normalized.reviews = srv.reviews.map((r) => ({
        id: r.id,
        name: r.clientName || r.name,
        tag: r.clientTag || r.tag || 'مشتری تاییدشده',
        rating: r.rating || 5,
        date: 'تاییدشده',
        text: r.content || r.text,
        compliments: Array.isArray(r.compliments) ? r.compliments : [],
        status: String(r.status || 'APPROVED').toLowerCase()
      }));
    }

    if (srv.academy) {
      const current = this.get().academy || DEFAULT_SITE_CONFIG.academy;
      const mappedCourses = Array.isArray(srv.academy.courses) && srv.academy.courses.length
        ? srv.academy.courses.map((c) => ({
            id: c.id,
            slug: c.slug,
            category: c.category,
            badge: c.category === 'vip' ? 'حضوری VIP' : c.category === 'lms' ? 'آنلاین (LMS)' : 'ورکشاپ ۱ روزه',
            title: c.title,
            instructor: c.instructor,
            duration: c.durationLabel || c.duration,
            certificate: c.certificateLabel || c.certificate,
            tags: Array.isArray(c.tags) ? c.tags : [],
            priceText: Security.formatToman(c.price || 0),
            priceSub: c.paymentNote || '',
            capacityText: c.capacityTotal ? `${Security.toPersianDigits(c.capacityTotal)} / ${Security.toPersianDigits(c.capacityRemaining ?? c.capacityTotal)} صندلی` : 'نامحدود',
            status: c.status === 'ALMOST_FULL' ? 'در آستانه تکمیل' : c.status === 'FULL' ? 'تکمیل ظرفیت' : c.status === 'ACTIVE_LMS' ? 'فعال در پلیر' : 'ثبت‌نام باز است',
            targetUrl: c.targetUrl || 'workshop-booking.html',
            ctaText: c.ctaText || 'مشاهده و ثبت‌نام',
            image: c.imageUrl || ''
          }))
        : current.courses;

      normalized.academy = {
        ...current,
        ...srv.academy,
        courses: mappedCourses
      };
    }

    return this.save(normalized, { skipRemoteSync: true });
  },

  reset() {
    this._memoryConfig = structuredCloneSafe(DEFAULT_SITE_CONFIG);
    try {
      if (typeof localStorage !== 'undefined') {
        localStorage.removeItem(this.STORAGE_KEY);
      }
      if (typeof document !== 'undefined') {
        hydrateSiteContent(DEFAULT_SITE_CONFIG);
      }
      if (typeof window !== 'undefined' && window.dispatchEvent) {
        window.dispatchEvent(new CustomEvent('sogand_site_config_updated', { detail: DEFAULT_SITE_CONFIG }));
      }
    } catch (e) {
      console.error('SiteConfigStore reset failed:', e);
    }
    return structuredCloneSafe(DEFAULT_SITE_CONFIG);
  },

  exportJson() {
    return JSON.stringify(this.get(), null, 2);
  },

  importJson(jsonText) {
    const parsed = JSON.parse(jsonText);
    return this.save(parsed);
  },

  addReview(review) {
    const cfg = this.get();
    const entry = {
      id: review.id || 'rev-' + Date.now(),
      name: Security.sanitizeHTML(review.name || 'کاربر میهمان'),
      tag: review.tag || 'کلاینت ثبت‌شده',
      rating: Math.max(1, Math.min(5, Number(review.rating) || 5)),
      date: review.date || 'هم‌اکنون',
      text: review.text || '',
      compliments: Array.isArray(review.compliments) ? review.compliments : [],
      status: review.status || 'pending'
    };
    cfg.reviews.unshift(entry);
    return this.save({ reviews: cfg.reviews });
  },

  updateReviewStatus(reviewId, status) {
    const cfg = this.get();
    cfg.reviews = cfg.reviews.map(r => (String(r.id) === String(reviewId) ? { ...r, status } : r));
    return this.save({ reviews: cfg.reviews });
  },

  upsertBlogPost(post) {
    const cfg = this.get();
    const idx = cfg.blogPosts.findIndex(p => p.id === post.id);
    if (idx >= 0) {
      cfg.blogPosts[idx] = { ...cfg.blogPosts[idx], ...post };
    } else {
      cfg.blogPosts.unshift({
        id: post.id || 'post-' + Date.now(),
        views: '۰',
        date: 'امروز',
        ...post
      });
    }
    return this.save({ blogPosts: cfg.blogPosts });
  },

  deleteBlogPost(postId) {
    const cfg = this.get();
    cfg.blogPosts = cfg.blogPosts.filter(p => String(p.id) !== String(postId));
    return this.save({ blogPosts: cfg.blogPosts });
  },

  upsertGalleryItem(item) {
    const cfg = this.get();
    const idx = cfg.galleryItems.findIndex(g => String(g.id) === String(item.id));
    if (idx >= 0) {
      cfg.galleryItems[idx] = { ...cfg.galleryItems[idx], ...item };
    } else {
      const numericIds = cfg.galleryItems.map(g => Number(g.id)).filter(n => !isNaN(n));
      const nextId = numericIds.length ? Math.max(...numericIds) + 1 : 1;
      cfg.galleryItems.unshift({ id: item.id || nextId, ...item });
    }
    return this.save({ galleryItems: cfg.galleryItems });
  },

  deleteGalleryItem(itemId) {
    const cfg = this.get();
    cfg.galleryItems = cfg.galleryItems.filter(g => String(g.id) !== String(itemId));
    return this.save({ galleryItems: cfg.galleryItems });
  },

  updateCourse(courseId, updates) {
    const cfg = this.get();
    cfg.academy.courses = cfg.academy.courses.map(c => (c.id === courseId ? { ...c, ...updates } : c));
    return this.save({ academy: cfg.academy });
  }
};

function renderGlobalAnnouncementBar(cfg) {
  if (typeof document === 'undefined') return;
  const isPublicPage = Boolean(document.querySelector('footer.app-footer'));
  let bar = document.getElementById('globalAnnouncementBar');

  if (!isPublicPage) {
    if (bar) bar.remove();
    return;
  }

  let dismissed = false;
  try {
    dismissed = sessionStorage.getItem('sogand_announcement_dismissed') === '1';
  } catch { /* ignore */ }

  if (!cfg.brand?.announcementEnabled || dismissed || !cfg.brand?.announcementText) {
    if (bar) bar.remove();
    return;
  }

  const header = document.querySelector('header.app-header');
  if (!header || !header.parentElement) return;

  if (!bar) {
    bar = document.createElement('div');
    bar.id = 'globalAnnouncementBar';
    bar.className = 'relative z-[51] w-full bg-gradient-to-l from-[#b10e6b] via-[#d23284] to-[#b10e6b] text-white text-xs font-bold px-4 py-2 border-b border-white/15 shadow-xs';
    header.parentElement.insertBefore(bar, header);
  }

  const text = Security.sanitizeHTML(cfg.brand.announcementText);
  const link = Security.sanitizeHTML(cfg.brand.announcementLink || 'booking.html');

  bar.innerHTML = `
    <div class="max-w-7xl mx-auto flex items-center justify-between gap-3">
      <div class="w-6 hidden sm:block"></div>
      <a href="${link}" class="flex-1 text-center hover:underline flex items-center justify-center gap-2 truncate text-white">
        <span class="truncate">${text}</span>
        <span class="material-symbols-outlined text-[15px] shrink-0">arrow_back</span>
      </a>
      <button type="button" id="dismissAnnouncementBtn" aria-label="بستن نوار اعلان" class="w-6 h-6 rounded-full bg-white/15 hover:bg-white/25 text-white flex items-center justify-center transition-colors shrink-0 cursor-pointer">
        <span class="material-symbols-outlined text-[14px]">close</span>
      </button>
    </div>
  `;

  const dismissBtn = bar.querySelector('#dismissAnnouncementBtn');
  if (dismissBtn) {
    dismissBtn.onclick = () => {
      try {
        sessionStorage.setItem('sogand_announcement_dismissed', '1');
      } catch { /* ignore */ }
      bar.remove();
    };
  }
}

function hydrateFooterFromConfig(cfg) {
  if (typeof document === 'undefined') return;
  const footer = document.querySelector('footer.app-footer');
  if (!footer) return;

  const branches = Array.isArray(cfg.branches) ? cfg.branches : DEFAULT_SITE_CONFIG.branches;
  const activeBranch = branches.find(b => b.id === cfg.primaryFooterBranchId) || branches[0];

  const brandNameEl = footer.querySelector('.footer-brand-name, span.text-lg.font-extrabold');
  if (brandNameEl && cfg.brand?.siteName) brandNameEl.textContent = cfg.brand.siteName;

  const certEl = footer.querySelector('.footer-cert-badge');
  if (certEl && cfg.brand?.certificateBadge) certEl.textContent = cfg.brand.certificateBadge;

  const copyEl = footer.querySelector('.footer-copyright');
  if (copyEl && cfg.brand?.copyrightText) copyEl.textContent = cfg.brand.copyrightText;

  if (activeBranch) {
    const hoursEl = footer.querySelector('.footer-branch-hours');
    if (hoursEl) hoursEl.textContent = activeBranch.workingHours;

    const phoneEl = footer.querySelector('.footer-branch-phone');
    if (phoneEl) {
      phoneEl.textContent = activeBranch.phonePrimary;
      if (phoneEl.tagName === 'A') {
        phoneEl.setAttribute('href', 'tel:' + activeBranch.phonePrimary.replace(/[\s-]+/g, ''));
      }
    }

    const addrEl = footer.querySelector('.footer-branch-address');
    if (addrEl) addrEl.textContent = activeBranch.address;
  }
}

export function hydrateSiteContent(providedConfig) {
  if (typeof document === 'undefined') return;
  const cfg = providedConfig || SiteConfigStore.get();

  renderGlobalAnnouncementBar(cfg);

  // Hydrate header siteName / subtitle safely without removing nav items
  const headerBrandTitle = document.querySelector('header.app-header .flex-col .text-base.font-extrabold');
  const headerBrandSub = document.querySelector('header.app-header .flex-col .text-xs');
  if (headerBrandTitle && cfg.brand?.siteName) headerBrandTitle.textContent = cfg.brand.siteName;
  if (headerBrandSub && cfg.brand?.siteSubtitle) headerBrandSub.textContent = cfg.brand.siteSubtitle;

  // Hydrate all [data-cms-key] elements across the page
  document.querySelectorAll('[data-cms-key]').forEach(el => {
    const key = el.getAttribute('data-cms-key');
    const val = getByPath(cfg, key);
    if (val === undefined || val === null) return;
    if (el.hasAttribute('data-cms-attr')) {
      el.setAttribute(el.getAttribute('data-cms-attr'), String(val));
    } else {
      el.textContent = String(val);
    }
  });

  document.querySelectorAll('[data-cms-href]').forEach(el => {
    const key = el.getAttribute('data-cms-href');
    const val = getByPath(cfg, key);
    if (val) el.setAttribute('href', String(val));
  });

  document.querySelectorAll('[data-cms-tel]').forEach(el => {
    const key = el.getAttribute('data-cms-tel');
    const val = getByPath(cfg, key);
    if (val) {
      el.textContent = String(val);
      el.setAttribute('href', 'tel:' + String(val).replace(/[\s-]+/g, ''));
    }
  });

  hydrateFooterFromConfig(cfg);
}

if (typeof window !== 'undefined') {
  window.DEFAULT_SITE_CONFIG = DEFAULT_SITE_CONFIG;
  window.SiteConfigStore = SiteConfigStore;
  window.hydrateSiteContent = hydrateSiteContent;

  window.addEventListener('storage', (e) => {
    if (e.key === SITE_CONFIG_STORAGE_KEY) {
      hydrateSiteContent();
    }
  });
}
