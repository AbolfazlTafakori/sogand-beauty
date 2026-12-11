/**
 * Sogand Luxury Beauty Salon & Academy (Gloss Dream)
 * Unified Admin Core, RBAC Session Engine & Shared Enterprise Data Store
 */

import { Security } from './main.js';
import { SogandAPI, setAdminToken, getStoredToken } from './api-client.js';

export const ADMIN_SESSION_KEY = 'sogand_admin_session';
export const SHARED_DB_KEY = 'sogand_shared_db_v1';

export const ROLE_PRESETS = {
  owner: {
    username: 'director.sogand',
    fullName: 'سوگند احمدی',
    role: 'owner',
    roleTitle: 'مالک سالن (Super Admin)',
    avatarChar: 'س',
    landingPage: 'admin-reception.html',
    permissions: {
      calendar: true,
      pos: true,
      crm: true,
      inventory: true,
      financial: true,
      excel: true,
      pricing: true,
      cms: true,
      roles: true,
      stylistPortal: true,
      shifts: true,
      orders: true,
      reception: true
    }
  },
  reception: {
    username: 'reception.saadati',
    fullName: 'مریم سعادتی',
    role: 'reception',
    roleTitle: 'سرپرست پذیرش و منشی',
    avatarChar: 'م',
    landingPage: 'admin-reception.html',
    permissions: {
      calendar: true,
      pos: true,
      crm: true,
      inventory: true,
      financial: false,
      excel: true,
      pricing: false,
      cms: true,
      roles: false,
      stylistPortal: false,
      shifts: true,
      orders: true,
      reception: true
    }
  },
  branch_manager: {
    username: 'manager.afshar',
    fullName: 'سارا افشار',
    role: 'branch_manager',
    roleTitle: 'مدیر داخلی سالن',
    avatarChar: 'س',
    landingPage: 'admin-reception.html',
    permissions: {
      calendar: true,
      pos: true,
      crm: true,
      inventory: true,
      financial: false,
      excel: true,
      pricing: false,
      cms: true,
      roles: false,
      stylistPortal: false,
      shifts: true,
      orders: true,
      reception: true
    }
  },
  stylist: {
    username: 'master.radfar',
    fullName: 'نگار رادفر',
    role: 'stylist',
    roleTitle: 'مستر تخصصی احیا و رنگ',
    avatarChar: 'ن',
    landingPage: 'staff-portal.html',
    permissions: {
      calendar: true,
      pos: false,
      crm: false,
      inventory: false,
      financial: true,
      excel: false,
      pricing: false,
      cms: false,
      roles: false,
      stylistPortal: true,
      shifts: true,
      orders: false,
      reception: false
    }
  },
  cashier: {
    username: 'mahsa.noori',
    fullName: 'مهسا نوری',
    role: 'cashier',
    roleTitle: 'مسئول صندوق و امور مالی',
    avatarChar: 'م',
    landingPage: 'pos-cashier.html',
    permissions: {
      calendar: false,
      pos: true,
      crm: true,
      inventory: false,
      financial: true,
      excel: true,
      pricing: false,
      cms: false,
      roles: false,
      stylistPortal: false,
      shifts: false,
      orders: true,
      reception: true
    }
  },
  academy_admin: {
    username: 'academy.admin',
    fullName: 'پریا طاهری',
    role: 'academy_admin',
    roleTitle: 'ادمین آکادمی و انبار',
    avatarChar: 'پ',
    landingPage: 'admin-cms.html',
    permissions: {
      calendar: true,
      pos: false,
      crm: false,
      inventory: true,
      financial: false,
      excel: false,
      pricing: false,
      cms: true,
      roles: false,
      stylistPortal: false,
      shifts: true,
      orders: false,
      reception: false
    }
  }
};

const ROUTE_PERMISSION_MAP = {
  'admin-reception.html': (p) => Boolean(p.reception),
  'admin-quick-booking.html': (p) => Boolean(p.reception && p.calendar),
  'admin-calendar.html': (p) => Boolean(p.calendar),
  'admin-services.html': (p) => Boolean(p.pricing),
  'admin-orders.html': (p) => Boolean(p.orders),
  'admin-cms.html': (p) => Boolean(p.cms),
  'pos-cashier.html': (p) => Boolean(p.pos),
  'client-crm.html': (p) => Boolean(p.crm),
  'client-profile.html': (p) => Boolean(p.crm),
  'staff-shifts.html': (p) => Boolean(p.shifts),
  'staff-portal.html': (p) => Boolean(p.stylistPortal || p.reception),
  'staff-commission.html': (p) => Boolean(p.financial),
  'inventory.html': (p) => Boolean(p.inventory),
  'inventory-advanced.html': (p) => Boolean(p.inventory),
  'admin-roles.html': (p) => Boolean(p.roles)
};

export function computeArtistNetCommission(artist) {
  const gross = Number(artist.grossSales) || 0;
  const rate = Number(artist.commissionRate) || 0;
  const deduction = Number(artist.materialDeduction) || 0;
  return Math.round(gross * (rate / 100)) - deduction;
}

export function computeCommissionSummary(artists = []) {
  return artists.reduce(
    (acc, artist) => {
      const gross = Number(artist.grossSales) || 0;
      const net = computeArtistNetCommission(artist);
      acc.totalGross += gross;
      acc.totalNet += net;
      if (artist.status === 'paid') {
        acc.paidCommission += net;
      } else {
        acc.pendingCommission += net;
        acc.pendingCount += 1;
      }
      return acc;
    },
    { totalGross: 0, totalNet: 0, paidCommission: 0, pendingCommission: 0, pendingCount: 0 }
  );
}

export const DEFAULT_SHARED_DB = {
  appointments: [
    {
      id: 'apt-101',
      time: '۱۰:۰۰ - ۱۳:۰۰',
      clientId: 'sahar',
      clientName: 'سحر رادمنش',
      clientPhone: '09121112233',
      service: 'نانوریباندینگ و فیلرتراپی مو',
      artist: 'نگار رادفر',
      priceText: '۲,۴۰۰,۰۰۰ ت',
      priceNum: 2400000,
      paymentStatus: 'deposit',
      paymentLabel: 'بیعانه پرداخت‌شده (۵۰۰,۰۰۰ ت)'
    },
    {
      id: 'apt-102',
      time: '۱۳:۳۰ - ۱۵:۳۰',
      clientId: 'behnaz',
      clientName: 'دکتر بهناز صبوری',
      clientPhone: '09124445566',
      service: 'بوتاکس سرد کلاژن و اسپا',
      artist: 'مهسا تهرانی',
      priceText: '۱,۸۵۰,۰۰۰ ت',
      priceNum: 1850000,
      paymentStatus: 'paid',
      paymentLabel: 'تسویه کامل پوز'
    },
    {
      id: 'apt-103',
      time: '۱۶:۰۰ - ۲۰:۰۰',
      clientId: 'mona',
      clientName: 'مونا حسینی (عروس VIP)',
      clientPhone: '09127778899',
      service: 'پکیج گلدن پرنسس عروس',
      artist: 'آیدا مقدم',
      priceText: '۱۲,۸۰۰,۰۰۰ ت',
      priceNum: 12800000,
      paymentStatus: 'deposit',
      paymentLabel: 'بیعانه عروس VIP (۲,۵۰۰,۰۰۰ ت)'
    }
  ],
  expenses: [
    {
      id: 'exp-1',
      title: 'خرید پارت اول اولاپلکس No.1',
      amount: '۳,۲۰۰,۰۰۰',
      category: 'مواد مصرفی تخصصی',
      source: 'کارت بانکی سالن',
      date: '۱۴۰۳/۰۲/۲۰'
    }
  ],
  certificates: [
    {
      id: 'cert-1',
      nameFa: 'نگین پارسا',
      nameEn: 'Negin Parsa',
      course: 'مسترکلاس جامع نانوریباندینگ و صافی',
      score: '۹۸ از ۱۰۰',
      serial: 'QAL-UK-884102',
      date: '۱۴۰۳/۰۲/۱۹'
    }
  ],
  services: [
    {
      id: 'SRV-101',
      name: 'کراتین ابریشمی نانو (نانوریباندینگ)',
      category: 'keratin',
      categoryLabel: 'احیا و صافی',
      duration: 210,
      price: 4200000,
      depositPct: 25,
      artists: 'سوگند، نگار',
      online: true
    },
    {
      id: 'SRV-102',
      name: 'بوتاکس سرد کلاژن و پلکس‌تراپی مو',
      category: 'therapy',
      categoryLabel: 'درمانی و پلکس',
      duration: 120,
      price: 2800000,
      depositPct: 25,
      artists: 'نگار، مهسا',
      online: true
    },
    {
      id: 'SRV-103',
      name: 'پروتئین‌تراپی هیدرولیزشده و اسپا اوزون',
      category: 'therapy',
      categoryLabel: 'درمانی و پلکس',
      duration: 90,
      price: 1950000,
      depositPct: 20,
      artists: 'مهسا، سحر',
      online: true
    },
    {
      id: 'SRV-104',
      name: 'بالیاژ روسی و آمبره ژورنالی با اولاپلکس',
      category: 'color',
      categoryLabel: 'رنگ و لایت',
      duration: 240,
      price: 5800000,
      depositPct: 30,
      artists: 'آیدا، مونا',
      online: true
    },
    {
      id: 'SRV-105',
      name: 'فیشیال هیدروپیلینگ و اسکراب تخصصی اسکالپ',
      category: 'therapy',
      categoryLabel: 'اسپا و اسکین',
      duration: 75,
      price: 1600000,
      depositPct: 20,
      artists: 'سحر، نیلوفر',
      online: false
    },
    {
      id: 'SRV-106',
      name: 'کوتاهی ژورنالی و موخوره‌گیری روسی با قیچی حرارتی',
      category: 'haircut',
      categoryLabel: 'کوپ و براشینگ',
      duration: 60,
      price: 650000,
      depositPct: 20,
      artists: 'ساناز، نگار',
      online: true
    },
    {
      id: 'SRV-107',
      name: 'براشینگ سلطنتی و شینیون خطی اروپایی',
      category: 'haircut',
      categoryLabel: 'کوپ و براشینگ',
      duration: 75,
      price: 1100000,
      depositPct: 25,
      artists: 'مونا، آیدا',
      online: true
    }
  ],
  promoCodes: [
    {
      code: 'GLOSS-GIRL',
      discount: 10,
      minInvoice: 0,
      minInvoiceLabel: 'بدون حداقل مبلغ',
      validUntil: '۱۴۰۳/۱۲/۲۹',
      used: 48,
      maxUse: 500,
      active: true
    },
    {
      code: 'AUTUMN1403',
      discount: 15,
      minInvoice: 2000000,
      minInvoiceLabel: '۲,۰۰۰,۰۰۰ تومان',
      validUntil: '۱۴۰۳/۰۹/۳۰',
      used: 18,
      maxUse: 100,
      active: true
    },
    {
      code: 'VIPBRIDE',
      discount: 20,
      minInvoice: 5000000,
      minInvoiceLabel: '۵,۰۰۰,۰۰۰ تومان',
      validUntil: '۱۴۰۳/۱۲/۲۹',
      used: 7,
      maxUse: 30,
      active: true
    },
    {
      code: 'HOMECARE10',
      discount: 10,
      minInvoice: 1000000,
      minInvoiceLabel: '۱,۰۰۰,۰۰۰ تومان',
      validUntil: '۱۴۰۳/۱۱/۳۰',
      used: 34,
      maxUse: 200,
      active: true
    }
  ],
  clients: [
    {
      id: 'sahar',
      name: 'سحر رادمنش',
      code: '#CRM-1042',
      tier: 'رز طلایی',
      tierDiscountPct: 10,
      phone: '09121112233',
      birthdate: 'متولد ۱۵ شهریور ۱۳۷۴',
      avatarLetter: 'س',
      lastService: 'نانوریباندینگ و فیلرتراپی',
      lastVisit: '۱۴۰۳/۰۲/۲۰',
      pointsNum: 1650,
      loyalty: '۱,۶۵۰ شکوفه 🌸',
      ltv: '۱۸,۴۵۰,۰۰۰ تومان',
      totalPaid: '۱۸,۴۵۰,۰۰۰ تومان',
      visits: '۹ نوبت تکمیل‌شده',
      bleachHistory: 'دارد (۴ ماه پیش)',
      allergyNotes: '⚠️ حساسیت به فرمالدهید و گاز شیمیایی: دارد (فقط نانوپروتئین ارگانیک و مواد سرد بدون قرنطینه استفاده شود).',
      porosityVal: 'تخلخل بالا (۷۵٪)',
      porosityBar: '75%',
      porosityDesc: 'کوتیکول باز به دلیل دکلره قبلی، جاذب سریع رطوبت؛ نیازمند کلاژن و فیلر اسیدی.',
      elasticityVal: 'متوسط رو به بهبود',
      elasticityBar: '65%',
      elasticityDesc: 'بهبود ۴۰٪ در تست کشسانی خیس پس از تزریق پلکس خاویار در جلسه اول.',
      scalpVal: 'چرب با پوسته خفیف',
      scalpBar: '55%',
      scalpDesc: 'اسیدیته متعادل pH 5.5؛ پروتئین‌تراپی بدون تماس با ریشه و اسکراب دوره‌ای پیشنهاد شد.',
      thermalVal: 'تار نازک (حداکثر ۱۹۰ درجه)',
      thermalBar: '45%',
      thermalDesc: 'تار موی نازک و شکننده؛ اتوکشی اکیداً زیر ۲۰۰ درجه با اتوی تیتانیوم سرامیک.',
      couponCode: 'VIP-SAHAR-15',
      pointsCashValue: '۱۶۵,۰۰۰ تومان',
      scans: [
        {
          type: 'before',
          badge: 'قبل از تراپی (Before)',
          date: '۱۴۰۳/۰۲/۲۰',
          title: 'اسکن فتوتریکوگرام میکروسکوپی ۵۰۰x',
          sub: 'کوتیکول‌های فلس‌دار کاملاً باز و خردشدگی کورتکس',
          diag: 'تار مو دهیدراته، وز شدید در رطوبت، شکنندگی در انتهای ساقه.'
        },
        {
          type: 'after',
          badge: '۱۰ روز پس از تراپی (After)',
          date: '۱۴۰۳/۰۲/۳۰',
          title: 'اسکن تثبیت کلاژن ۵۰۰x',
          sub: 'بسته شدن کامل کوتیکول و انعکاس آینه‌ای نور',
          diag: 'صافی ۱۰۰٪ شیشه‌ای، بازیابی رطوبت طبیعی و ماندگاری بالا.'
        }
      ],
      homecare: [
        { name: 'شامپو فری‌سولفات K-Pro (۵۰۰ml)', meta: 'خرید: ۱۴۰۳/۰۲/۲۰ • در حال مصرف', status: 'فعال', urgent: false },
        { name: 'ماسک پروتئینه داخل حمام خاویار', meta: 'خرید: ۱۴۰۳/۰۲/۲۰ • در حال مصرف', status: 'فعال', urgent: false },
        { name: 'سرم آرگان ضدحرارت و درخشان‌کننده', meta: 'خرید: ۱۴۰۲/۱۱/۱۰ • حجم رو به اتمام', status: 'نیاز به شارژ', urgent: true }
      ],
      sessions: [
        {
          badge: 'جلسه ۲',
          title: 'نانوریباندینگ و فیلرتراپی مو',
          price: '۳,۸۰۰,۰۰۰ تومان',
          date: '۱۴۰۳/۰۲/۲۰',
          master: 'نگار رحیمی',
          duration: '۳.۵ ساعت',
          formula: '۴۵ گرم نانوپروتئین برزیلی K-Pro + ۱۵ گرم پلکس خاویار + ۵ میل آمپول کلاژن سرد هیدرولیزشده',
          thermal: 'اتوی تیتانیومی دمای ۱۹۰ درجه (۱۲ بار کشش یکنواخت) + ۲۰ دقیقه اشعه آبی کلامازون اولتراسونیک',
          note: 'ساقه مو در قسمت لایت‌های قدیمی کاملاً احیا شد و براقیت شیشه‌ای پیدا کرد. برای ۳ ماه آینده صرفاً بوتاکس سرد پیشنهاد می‌گردد.',
          highlighted: true
        },
        {
          badge: 'جلسه ۱',
          title: 'دکلره و بالیاژ روسی + اولاپلکس‌تراپی',
          price: '۴,۲۰۰,۰۰۰ تومان',
          date: '۱۴۰۲/۱۱/۱۰',
          master: 'الناز شاکردوست',
          duration: '۴ ساعت',
          formula: 'پودر دکلره بدون غبار بلوندیس + اکسیدان ۶٪ (نسبت ۱:۱.۵) + ۳.۷۵ میل اولاپلکس شماره ۱',
          thermal: 'پایه رسیده: ۹.۵ مرواریدی بدون آسیب کورتکس | رنگساژ: بژ نقره‌ای ۱۲.۱ + دودی مرواریدی ۱۰.۲',
          note: 'تست الاستیسیته حین دکلره مکرراً انجام شد و هیچ‌گونه سوختگی رخ نداد.',
          highlighted: false
        }
      ]
    },
    {
      id: 'behnaz',
      name: 'دکتر بهناز صبوری',
      code: '#CRM-1088',
      tier: 'دایموند VIP',
      tierDiscountPct: 15,
      phone: '09124445566',
      birthdate: 'متولد ۲۲ آبان ۱۳۶۲',
      avatarLetter: 'ب',
      lastService: 'بوتاکس سرد کلاژن و اسپا',
      lastVisit: '۱۴۰۳/۰۲/۱۸',
      pointsNum: 2800,
      loyalty: '۲,۸۰۰ شکوفه 🌸',
      ltv: '۲۶,۸۰۰,۰۰۰ تومان',
      totalPaid: '۲۶,۸۰۰,۰۰۰ تومان',
      visits: '۱۴ نوبت تکمیل‌شده',
      bleachHistory: 'ندارد (موهای کاملاً نچرال و طبیعی)',
      allergyNotes: '✅ بدون هیچ‌گونه حساسیت گزارش‌شده، پوست سر کاملاً سالم و مقاوم به مواد پایه ارگانیک.',
      porosityVal: 'تخلخل نرمال (۴۰٪)',
      porosityBar: '40%',
      porosityDesc: 'تخلخل کاملاً نرمال و کورتکس سالم؛ جذب ایده‌آل کلاژن و بوتاکس سرد بدون ریزش.',
      elasticityVal: 'عالی (مقاوم)',
      elasticityBar: '90%',
      elasticityDesc: 'تار مو دارای الاستیسیته طبیعی بالا و مقاومت فوق‌العاده در برابر کشش مکانیکی.',
      scalpVal: 'نرمال و بدون شوره',
      scalpBar: '85%',
      scalpDesc: 'اسکالپ کاملاً بالانس، گردش خون عالی و ریشه‌های تقویت‌شده با مزوتراپی.',
      thermalVal: 'ضخیم (تا ۲۱۰ درجه)',
      thermalBar: '80%',
      thermalDesc: 'تار موی قوی و ضخیم؛ امکان اتوکشی حرفه‌ای در دمای استاندارد ۲۰۰ الی ۲۱۰ درجه.',
      couponCode: 'DIAMOND-BEHNAZ-20',
      pointsCashValue: '۲۸۰,۰۰۰ تومان',
      scans: [
        {
          type: 'before',
          badge: 'پیش از اسپا (Baseline)',
          date: '۱۴۰۳/۰۲/۱۸',
          title: 'اسکن فولیکول و اسکالپ ۵۰۰x',
          sub: 'کوتیکول منظم با کم‌آبی خفیف نوک ساقه',
          diag: 'موهای نچرال مقاوم با نیاز به آبرسانی سرد و براقیت مضاعف.'
        },
        {
          type: 'after',
          badge: 'پس از بوتاکس سرد (After)',
          date: '۱۴۰۳/۰۲/۱۸',
          title: 'اسکن اشباع کلاژن ۵۰۰x',
          sub: 'رطوبت‌رسانی کامل و بسته‌شدن یکدست فلس‌ها',
          diag: 'افزایش ۳۵٪ درخشش و لطافت بدون تغییر در حجم طبیعی مو.'
        }
      ],
      homecare: [
        { name: 'شامپو اکسیر رز کراستاس (۲۵۰ml)', meta: 'خرید: ۱۴۰۳/۰۲/۱۸ • در حال مصرف', status: 'فعال', urgent: false },
        { name: 'سرم دوفاز محافظ حرارت Braé', meta: 'خرید: ۱۴۰۳/۰۲/۱۸ • در حال مصرف', status: 'فعال', urgent: false }
      ],
      sessions: [
        {
          badge: 'جلسه ۱۴',
          title: 'بوتاکس سرد کلاژن و هیدروتراپی اسپا',
          price: '۱,۸۵۰,۰۰۰ تومان',
          date: '۱۴۰۳/۰۲/۱۸',
          master: 'مهسا تهرانی',
          duration: '۲ ساعت',
          formula: '۶۰ گرم بوتاکس کلاژن سرد + ۲۰ گرم سرم هیالورونیک اسید + آمپول تقویتی ریشه',
          thermal: 'میکرومیست بخار سرد ۲۰ دقیقه + سشوار ملایم بدون اتوی حرارتی بالا',
          note: 'پاسخ‌دهی تار مو به کلاژن سرد فوق‌العاده بود. جلسه یادآور ۴ ماه آینده برنامه‌ریزی شد.',
          highlighted: true
        }
      ]
    },
    {
      id: 'mona',
      name: 'مونا حسینی',
      code: '#CRM-1095',
      tier: 'عروس رویال',
      tierDiscountPct: 15,
      phone: '09127778899',
      birthdate: 'متولد ۱۰ خرداد ۱۳۷۸',
      avatarLetter: 'م',
      lastService: 'پکیج گلدن پرنسس عروس',
      lastVisit: '۱۴۰۳/۰۲/۱۵',
      pointsNum: 3500,
      loyalty: '۳,۵۰۰ شکوفه 🌸',
      ltv: '۳۵,۲۰۰,۰۰۰ تومان',
      totalPaid: '۳۵,۲۰۰,۰۰۰ تومان',
      visits: '۶ نوبت (پکیج عروس)',
      bleachHistory: 'دارد (بالیاژ فوق بلوند پایه ۱۰ - ۲ ماه پیش)',
      allergyNotes: '⚠️ پوست سر حساس به اکسیدان‌های قوی؛ استفاده از پروتکتور کف سر قبل از هرگونه لایت الزامی است.',
      porosityVal: 'تخلخل بسیار بالا (۸۵٪)',
      porosityBar: '85%',
      porosityDesc: 'تخلخل بسیار بالا به دلیل پایه بلوند ۱۰؛ نیازمند اولاپلکس مرحله ۱ و ۲ در تمامی مراحل.',
      elasticityVal: 'حساس و شکننده',
      elasticityBar: '50%',
      elasticityDesc: 'نیاز مبرم به پروتئین هیدرولیزشده جهت جلوگیری از شکستگی ساقه در شینیون عروسی.',
      scalpVal: 'حساس و قرمز',
      scalpBar: '40%',
      scalpDesc: 'اسکالپ حساس، نیازمند آمپول آرام‌بخش بابونه و عدم تماس مواد رنگ با ریشه.',
      thermalVal: 'بسیار حساس (حداکثر ۱۸۰°)',
      thermalBar: '35%',
      thermalDesc: 'اکیداً از اتوکشی با حرارت بالای ۱۸۰ درجه خودداری شود؛ از پروتکتور ترمال استفاده شود.',
      couponCode: 'ROYAL-BRIDE-MONA',
      pointsCashValue: '۳۵۰,۰۰۰ تومان',
      scans: [
        {
          type: 'before',
          badge: 'پیش از پلکس عروسی',
          date: '۱۴۰۳/۰۲/۱۰',
          title: 'اسکن بالیاژ پایه ۱۰',
          sub: 'تخلخل بالا در ساقه‌های بلوند پیش از شینیون',
          diag: 'نیاز به استحکام پیوندهای دی‌سولفیدی پیش از روز مراسم.'
        },
        {
          type: 'after',
          badge: 'تست آماده‌سازی عروس',
          date: '۱۴۰۳/۰۲/۱۵',
          title: 'اسکن پس از اولاپلکس ۱ و ۲',
          sub: 'بازسازی ۸۰٪ پیوندها و شاین مرواریدی بلوند',
          diag: 'مو آماده پذیرش شینیون هالیوودی بدون خردشدگی ساقه است.'
        }
      ],
      homecare: [
        { name: 'اولاپلکس No.3 هیر پرفکتور (۱۰۰ml)', meta: 'مصرف هفتگی پیش از مراسم عروسی', status: 'فعال', urgent: false },
        { name: 'ماسک بنفش بلوند ابسولو کراستاس', meta: 'ضدزردی پایه ۱۰ بلوند', status: 'فعال', urgent: false }
      ],
      sessions: [
        {
          badge: 'جلسه ۶',
          title: 'پکیج گلدن پرنسس عروس + پلکس تراپی آماده سازی',
          price: '۱۲,۸۰۰,۰۰۰ تومان',
          date: '۱۴۰۳/۰۲/۱۵',
          master: 'آیدا مقدم',
          duration: '۴.۵ ساعت',
          formula: '۱۵ میل اولاپلکس ۱ + ۲۰ گرم پروتئین هیدرولیزشده + تونر مرواریدی پاستلی',
          thermal: 'آماده‌سازی با حرارت کنترل‌شده زیر ۱۸۰ درجه + اسپری محافظ حرارتی کامل',
          note: 'تست گریم و شینیون عروس با تایید کامل عروس خانم انجام شد.',
          highlighted: true
        }
      ]
    }
  ],
  staffAccounts: [
    {
      id: 'ADMIN-001',
      name: 'سوگند احمدی',
      mobile: '09120001001',
      username: 'director.sogand',
      role: 'owner',
      roleLabel: 'مالک سالن (Super Admin)',
      active: true,
      immutable: true,
      permissions: { calendar: true, pos: true, crm: true, inventory: true, financial: true, excel: true, pricing: true, cms: true, roles: true }
    },
    {
      id: 'REC-002',
      name: 'مریم سعادتی',
      mobile: '09123334455',
      username: 'reception.saadati',
      role: 'receptionist',
      roleLabel: 'پذیرش و منشی',
      active: true,
      immutable: false,
      permissions: { calendar: true, pos: true, crm: true, inventory: false, financial: false, excel: true, pricing: false }
    },
    {
      id: 'REC-003',
      name: 'پریناز کاظمی',
      mobile: '09125556677',
      username: 'parinaz.kazemi',
      role: 'branch_manager',
      roleLabel: 'مدیر شعبه فرشته',
      active: true,
      immutable: false,
      permissions: { calendar: true, pos: true, crm: true, inventory: true, financial: true, excel: true, pricing: true }
    },
    {
      id: 'FIN-001',
      name: 'مهسا نوری',
      mobile: '09128889900',
      username: 'mahsa.noori',
      role: 'cashier',
      roleLabel: 'صندوق‌دار و مالی',
      active: true,
      immutable: false,
      permissions: { calendar: false, pos: true, crm: true, inventory: false, financial: true, excel: true, pricing: false }
    },
    {
      id: 'STY-001',
      name: 'نگار رادفر',
      mobile: '09127771122',
      username: 'negar.radfar',
      role: 'stylist',
      roleLabel: 'مستر تخصصی احیا',
      active: true,
      immutable: false,
      permissions: { calendar: true, pos: false, crm: false, inventory: false, financial: false, excel: false, pricing: false }
    }
  ],
  auditLogs: [
    { time: 'امروز • ساعت ۱۱:۲۰', actor: 'سوگند احمدی (ADMIN-001)', action: 'به‌روزرسانی دسترسی خروجی اکسل برای پریناز کاظمی', level: 'info' },
    { time: 'امروز • ساعت ۰۹:۱۵', actor: 'مریم سعادتی (REC-002)', action: 'ورود موفق به میز پذیرش از ترمینال شعبه فرشته (TLS 1.3)', level: 'success' },
    { time: 'دیروز • ساعت ۱۷:۴۰', actor: 'سوگند احمدی (ADMIN-001)', action: 'تایید دستور پرداخت گروهی پورسانت دوره قبل', level: 'warning' }
  ],
  commissions: [
    {
      id: 'art-1',
      name: 'نگار رادفر',
      line: 'لاین تخصصی احیا و پروتئین',
      appointmentsCount: 32,
      grossSales: 76800000,
      commissionRate: 40,
      materialDeduction: 2400000,
      status: 'paid',
      iban: 'IR820120000000001122334455',
      nationalId: '۰۰۱۲۳۴۵۶۷۸'
    },
    {
      id: 'art-2',
      name: 'مهسا تهرانی',
      line: 'لاین بوتاکس و درمان مو',
      appointmentsCount: 24,
      grossSales: 45000000,
      commissionRate: 40,
      materialDeduction: 1200000,
      status: 'paid',
      iban: 'IR550180000000009988776655',
      nationalId: '۰۴۵۹۸۷۶۵۴۳'
    },
    {
      id: 'art-3',
      name: 'آیدا مقدم',
      line: 'لاین رنگساژ و بالیاژ روسی',
      appointmentsCount: 18,
      grossSales: 57600000,
      commissionRate: 35,
      materialDeduction: 3100000,
      status: 'pending',
      iban: 'IR820120000000001234567890',
      nationalId: '۱۲۷۳۴۵۶۷۸۹'
    },
    {
      id: 'art-4',
      name: 'نیلوفر رستمی',
      line: 'لاین ناخن، پدیکور و اسپا',
      appointmentsCount: 30,
      grossSales: 20000000,
      commissionRate: 30,
      materialDeduction: 1000000,
      status: 'pending',
      iban: 'IR440170000000009876543210',
      nationalId: '۰۰۷۸۹۰۱۲۳۴'
    }
  ],
  inventory: [
    { sku: 'OLX-N3-100', name: 'اولاپلکس No.3 هیر پرفکتور', category: 'هوم‌کر', qty: 18, minAlarm: 5, unitPrice: 1380000 },
    { sku: 'KPRO-COL-500', name: 'ماسک کلاژن K-Pro برزیلی', category: 'مصرف سالنی', qty: 2, minAlarm: 4, unitPrice: 2800000 },
    { sku: 'BRAE-SER-260', name: 'سرم دوفاز محافظ حرارت Braé', category: 'هوم‌کر', qty: 14, minAlarm: 6, unitPrice: 890000 }
  ],
  purchaseOrders: [],
  weighingLogs: [
    {
      id: 'w-1',
      time: '۱۰:۱۵',
      artist: 'نگار رادفر',
      client: 'سحر رادمنش',
      formula: '۷۰g نانوکراتین + ۱۵g پلکس No.1 + ۱۰g بوتاکس',
      netWeight: 95,
      residue: '۲ گرم (عالی)',
      efficiency: '۹۸٪ بهره‌وری'
    },
    {
      id: 'w-2',
      time: '۱۳:۴۰',
      artist: 'مهسا تهرانی',
      client: 'دکتر بهناز صبوری',
      formula: '۶۰g بوتاکس کلاژن + ۲۰g سرم هیالورونیک',
      netWeight: 80,
      residue: '۱ گرم (عالی)',
      efficiency: '۹۹٪ بهره‌وری'
    }
  ],
  shifts: [
    { name: 'نگار رادفر', role: 'مستر احیا', badgeClass: 'bg-pink-100 text-[#d23284]', days: { 'شنبه': '۱۰ - ۱۸', 'یکشنبه': '۱۰ - ۱۸', 'دوشنبه': '۱۰ - ۱۸', 'سه‌شنبه': '۱۰ - ۱۸', 'چهارشنبه': '۱۰ - ۱۸', 'پنج‌شنبه': '۱۰ - ۲۰ (VIP)' } },
    { name: 'مهسا تهرانی', role: 'استاد آکادمی', badgeClass: 'bg-purple-100 text-purple-800', days: { 'شنبه': '۱۲ - ۲۰', 'یکشنبه': '۱۲ - ۲۰', 'دوشنبه': 'آف هفتگی', 'سه‌شنبه': '۱۲ - ۲۰', 'چهارشنبه': '۱۲ - ۲۰', 'پنج‌شنبه': 'ورکشاپ عملی' } },
    { name: 'آیدا مقدم', role: 'رنگ و بالیاژ', badgeClass: 'bg-amber-100 text-amber-800', days: { 'شنبه': '۱۰ - ۱۹', 'یکشنبه': '۱۰ - ۱۹', 'دوشنبه': '۱۰ - ۱۹', 'سه‌شنبه': '۱۰ - ۱۹', 'چهارشنبه': 'آف هفتگی', 'پنج‌شنبه': '۱۰ - ۲۰' } },
    { name: 'پریناز کاظمی', role: 'سرپرست پذیرش', badgeClass: 'bg-blue-100 text-blue-700', days: { 'شنبه': '۱۴ - ۲۱', 'یکشنبه': '۱۴ - ۲۱', 'دوشنبه': '۱۴ - ۲۱', 'سه‌شنبه': '۱۴ - ۲۱', 'چهارشنبه': '۱۴ - ۲۱', 'پنج‌شنبه': 'آف هفتگی' } },
    { name: 'سارا افشار', role: 'مدیر داخلی', badgeClass: 'bg-emerald-100 text-emerald-800', days: { 'شنبه': '۰۹ - ۱۷', 'یکشنبه': '۰۹ - ۱۷', 'دوشنبه': '۰۹ - ۱۷', 'سه‌شنبه': '۰۹ - ۱۷', 'چهارشنبه': '۰۹ - ۱۷', 'پنج‌شنبه': '۰۹ - ۱۵' } }
  ],
  posTransactions: [],
  artistPhotos: {}
};

function cloneSafe(val) {
  return JSON.parse(JSON.stringify(val));
}

export const SogandDB = {
  _memory: null,

  get() {
    try {
      if (typeof localStorage === 'undefined') {
        return this._memory ? cloneSafe(this._memory) : cloneSafe(DEFAULT_SHARED_DB);
      }
      const raw = localStorage.getItem(SHARED_DB_KEY);
      if (!raw) return cloneSafe(DEFAULT_SHARED_DB);
      const parsed = JSON.parse(raw);
      return { ...cloneSafe(DEFAULT_SHARED_DB), ...parsed };
    } catch {
      return cloneSafe(DEFAULT_SHARED_DB);
    }
  },

  save(partial) {
    const next = { ...this.get(), ...partial };
    this._memory = cloneSafe(next);
    try {
      if (typeof localStorage !== 'undefined') {
        localStorage.setItem(SHARED_DB_KEY, JSON.stringify(next));
      }
      if (typeof window !== 'undefined' && window.dispatchEvent) {
        window.dispatchEvent(new CustomEvent('sogand_db_updated', { detail: next }));
      }
    } catch (e) {
      console.error('SogandDB save failed:', e);
    }
    return next;
  },

  addAppointment(apt) {
    const db = this.get();
    db.appointments.unshift({ id: 'apt-' + Date.now(), ...apt });
    return this.save({ appointments: db.appointments });
  },

  addAuditLog(action, actor, level = 'info') {
    const db = this.get();
    const now = new Date();
    const time = `امروز • ساعت ${Security.toPersianDigits(String(now.getHours()).padStart(2, '0'))}:${Security.toPersianDigits(String(now.getMinutes()).padStart(2, '0'))}`;
    db.auditLogs.unshift({ time, actor, action, level });
    if (db.auditLogs.length > 25) db.auditLogs.length = 25;
    return this.save({ auditLogs: db.auditLogs });
  }
};

export const AdminCore = {
  getToken() {
    return getStoredToken('admin');
  },

  setToken(token) {
    setAdminToken(token);
  },

  clearSession() {
    setAdminToken('');
    try {
      if (typeof localStorage !== 'undefined') localStorage.removeItem(ADMIN_SESSION_KEY);
    } catch { /* ignore */ }
  },

  getSession() {
    try {
      if (typeof localStorage === 'undefined') return cloneSafe(ROLE_PRESETS.owner);
      const raw = localStorage.getItem(ADMIN_SESSION_KEY);
      if (!raw) return cloneSafe(ROLE_PRESETS.owner);
      const parsed = JSON.parse(raw);
      return {
        ...cloneSafe(ROLE_PRESETS[parsed.role] || ROLE_PRESETS.owner),
        ...parsed,
        permissions: {
          ...(ROLE_PRESETS[parsed.role]?.permissions || ROLE_PRESETS.owner.permissions),
          ...(parsed.permissions || {})
        }
      };
    } catch {
      return cloneSafe(ROLE_PRESETS.owner);
    }
  },

  setSession(roleOrObj, extraOverrides) {
    const rawRole = typeof roleOrObj === 'string' ? roleOrObj : roleOrObj?.role;
    const normRole = String(rawRole || 'owner').toLowerCase();
    const presetKey = normRole in ROLE_PRESETS ? normRole : 'owner';
    const basePreset = cloneSafe(ROLE_PRESETS[presetKey]);
    const extra = typeof extraOverrides === 'object' && extraOverrides ? extraOverrides : {};
    const mergedObj = typeof roleOrObj === 'string' ? extra : { ...roleOrObj, ...extra };
    const session = {
      ...basePreset,
      ...mergedObj,
      role: presetKey,
      permissions: { ...basePreset.permissions, ...(mergedObj.permissions || {}) }
    };
    try {
      if (typeof localStorage !== 'undefined') {
        localStorage.setItem(ADMIN_SESSION_KEY, JSON.stringify(session));
      }
    } catch { /* ignore */ }
    this.hydrateAdminShell(session);
    return session;
  },

  async syncFromServer() {
    if (!SogandAPI.isHttpEnvironment() || !this.getToken()) return null;
    const session = this.getSession();
    const perms = session.permissions || {};
    const updates = {};

    const tasks = [
      SogandAPI.getServices().then((r) => {
        if (r?.ok && Array.isArray(r.data)) {
          updates.services = r.data.map((s) => ({
            id: s.code || s.id,
            dbId: s.id,
            name: s.title,
            category: s.category,
            categoryLabel: s.category,
            duration: s.durationMinutes,
            price: s.basePrice,
            depositPct: s.depositPercent,
            artists: Array.isArray(s.allowedArtists) ? s.allowedArtists.join('، ') : '',
            online: Boolean(s.isOnlineBookable)
          }));
        }
      })
    ];

    if (perms.pricing) {
      tasks.push(
        SogandAPI.request('/api/v1/promos', { authMode: 'admin' }).then((r) => {
          if (r?.ok && Array.isArray(r.data)) {
            updates.promoCodes = r.data.map((p) => ({
              id: p.id,
              code: p.code,
              discount: p.discountPercent,
              minInvoice: p.minOrderAmount,
              minInvoiceLabel: p.minOrderAmount ? Security.formatToman(p.minOrderAmount) : 'بدون حداقل مبلغ',
              validUntil: '۱۴۰۳/۱۲/۲۹',
              used: p.usedCount,
              maxUse: p.maxUses || 100,
              active: p.isActive
            }));
          }
        })
      );
    }

    if (perms.calendar) {
      tasks.push(
        SogandAPI.request('/api/v1/appointments', { authMode: 'admin' }).then((r) => {
          if (r?.ok && Array.isArray(r.data)) {
            updates.appointments = r.data.map((a) => ({
              id: a.trackingCode || a.id,
              dbId: a.id,
              time: a.timeSlot,
              clientId: a.clientId,
              clientName: a.clientName,
              clientPhone: a.clientPhone,
              service: a.serviceTitle,
              artist: a.staffName,
              priceText: Security.formatToman(a.totalPrice),
              priceNum: a.totalPrice,
              paymentStatus: a.paymentStatus === 'PAID' ? 'paid' : 'deposit',
              paymentLabel: a.paymentStatus === 'PAID' ? 'تسویه کامل' : `بیعانه (${Security.formatToman(a.depositAmount)})`
            }));
          }
        })
      );
    }

    if (perms.financial) {
      tasks.push(
        SogandAPI.request('/api/v1/staff/commissions', { authMode: 'admin' }).then((r) => {
          if (r?.ok && Array.isArray(r.data?.records)) {
            updates.commissions = r.data.records.map((c) => ({
              id: c.id,
              name: c.staff?.fullName || '',
              line: c.staff?.specialtyLine || '',
              appointmentsCount: c.appointmentsCount,
              grossSales: c.grossSales,
              commissionRate: c.commissionRate,
              materialDeduction: c.materialDeduction,
              status: String(c.status).toLowerCase(),
              iban: c.staff?.iban || '',
              nationalId: c.staff?.nationalId || ''
            }));
          }
        })
      );
    }

    if (perms.inventory) {
      tasks.push(
        SogandAPI.request('/api/v1/inventory/items', { authMode: 'admin' }).then((r) => {
          if (r?.ok && Array.isArray(r.data?.items)) {
            updates.inventory = r.data.items.map((i) => ({
              id: i.id,
              sku: i.sku,
              name: i.title,
              category: i.category,
              qty: i.stockQty,
              minAlarm: i.minAlarmQty,
              unitPrice: i.unitCost || i.price
            }));
          }
        })
      );
    }

    await Promise.allSettled(tasks);
    if (Object.keys(updates).length > 0) {
      return SogandDB.save(updates);
    }
    return null;
  },

  checkRoutePermission(filename, session) {
    const checker = ROUTE_PERMISSION_MAP[filename];
    if (!checker) return true;
    return checker(session.permissions || {});
  },

  // On phones/tablets the admin sidebar was full-width and stacked on top of
  // the page, pushing all content off the first screen. Turn it into an
  // off-canvas drawer with a toggle + backdrop below the lg breakpoint, while
  // leaving the desktop sticky sidebar untouched.
  setupMobileSidebar(aside) {
    if (typeof document === 'undefined' || !aside || aside.dataset.mobileNavReady) return;
    aside.dataset.mobileNavReady = '1';
    aside.classList.add('admin-shell-aside');

    if (!document.getElementById('admin-mobile-nav-style')) {
      const style = document.createElement('style');
      style.id = 'admin-mobile-nav-style';
      style.textContent = `
        #adminMobileNavToggle{position:fixed;top:14px;inset-inline-end:14px;z-index:70;display:none;align-items:center;justify-content:center;gap:6px;height:44px;padding:0 14px;border-radius:14px;background:#d23284;color:#fff;border:none;font-weight:700;font-size:13px;box-shadow:0 6px 16px rgba(15,23,42,.22);cursor:pointer;}
        #adminMobileNavToggle .material-symbols-outlined{font-size:20px;}
        #adminMobileNavBackdrop{position:fixed;inset:0;z-index:55;background:rgba(15,23,42,.45);opacity:0;pointer-events:none;transition:opacity .25s ease;}
        #adminMobileNavBackdrop.is-open{opacity:1;pointer-events:auto;}
        @media (max-width:1023px){
          aside.admin-shell-aside{position:fixed;top:0;inset-inline-end:0;bottom:0;z-index:60;width:86%;max-width:320px;margin:0;border-radius:0;overflow-y:auto;transform:translateX(100%);transition:transform .28s ease;}
          aside.admin-shell-aside.is-open{transform:translateX(0);}
          html[dir="rtl"] aside.admin-shell-aside{transform:translateX(100%);}
          html[dir="rtl"] aside.admin-shell-aside.is-open{transform:translateX(0);}
          #adminMobileNavToggle{display:inline-flex;}
        }
        @media (min-width:1024px){
          #adminMobileNavToggle,#adminMobileNavBackdrop{display:none !important;}
          aside.admin-shell-aside{transform:none !important;}
        }
      `;
      document.head.appendChild(style);
    }

    let backdrop = document.getElementById('adminMobileNavBackdrop');
    if (!backdrop) {
      backdrop = document.createElement('div');
      backdrop.id = 'adminMobileNavBackdrop';
      document.body.appendChild(backdrop);
    }

    let toggle = document.getElementById('adminMobileNavToggle');
    if (!toggle) {
      toggle = document.createElement('button');
      toggle.id = 'adminMobileNavToggle';
      toggle.type = 'button';
      toggle.setAttribute('aria-label', 'باز و بستن منوی مدیریت');
      toggle.innerHTML = '<span class="material-symbols-outlined">menu</span><span>منوی مدیریت</span>';
      document.body.appendChild(toggle);
    }

    const open = () => {
      aside.classList.add('is-open');
      backdrop.classList.add('is-open');
      document.body.style.overflow = 'hidden';
    };
    const close = () => {
      aside.classList.remove('is-open');
      backdrop.classList.remove('is-open');
      document.body.style.overflow = '';
    };

    toggle.addEventListener('click', () => {
      if (aside.classList.contains('is-open')) close();
      else open();
    });
    backdrop.addEventListener('click', close);
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });
    // Tapping a destination link should dismiss the drawer.
    aside.querySelectorAll('nav a[href], a.btn-primary[href]').forEach((link) => {
      link.addEventListener('click', close);
    });
  },

  hydrateAdminShell(providedSession) {
    if (typeof document === 'undefined') return;
    const aside = document.querySelector('aside');
    if (!aside) return;

    // Identify operational admin shell (contains nav to admin-reception.html / admin-roles.html)
    const isAdminAside = Boolean(aside.querySelector('a[href="admin-reception.html"]'));
    if (!isAdminAside) return;

    this.setupMobileSidebar(aside);

    const session = providedSession || this.getSession();

    // 1. Hydrate staff identity box
    const avatarBox = aside.querySelector('.pt-4 .w-8.h-8.rounded-full');
    const nameBox = aside.querySelector('.pt-4 .font-bold.text-slate-800');
    const roleBox = aside.querySelector('.pt-4 .text-\\[10px\\].text-slate-400');

    if (avatarBox) avatarBox.textContent = session.avatarChar || (session.fullName || 'س').charAt(0);
    if (nameBox) nameBox.textContent = session.fullName;
    if (roleBox) roleBox.textContent = session.roleTitle;

    // 2. Enforce RBAC visibility on Primary CTA + all 14 sidebar navigation links
    const quickBookingCta = aside.querySelector('a[href="admin-quick-booking.html"].btn-primary');
    if (quickBookingCta) {
      const canQuickBook = this.checkRoutePermission('admin-quick-booking.html', session);
      quickBookingCta.classList.toggle('hidden', !canQuickBook);
    }

    const navLinks = aside.querySelectorAll('nav a[href]');
    navLinks.forEach((link) => {
      const href = link.getAttribute('href') || '';
      const allowed = this.checkRoutePermission(href, session);
      link.classList.toggle('hidden', !allowed);
    });

    // 3. Ensure subtle demo RBAC role switcher exists cleanly in footer widget for verification
    const footerWidget = aside.querySelector('.pt-4.border-t');
    if (footerWidget && !footerWidget.querySelector('#adminRoleSwitcherSelect')) {
      const switcherWrap = document.createElement('div');
      switcherWrap.className = 'pt-1';
      switcherWrap.innerHTML = `
        <label for="adminRoleSwitcherSelect" class="block text-[10px] font-semibold text-slate-400 mb-1">نقش فعال سیستم (RBAC):</label>
        <select id="adminRoleSwitcherSelect" class="w-full h-8 px-2 rounded-lg bg-slate-50 border border-slate-200 text-[11px] font-semibold text-slate-700 focus:border-[#d23284] focus:outline-none cursor-pointer">
          <option value="owner">مالک سالن (سوگند احمدی)</option>
          <option value="reception">مدیر داخلی / پذیرش (سارا افشار)</option>
          <option value="stylist">مستر تخصصی (نگار رادفر)</option>
          <option value="cashier">صندوق‌دار و مالی (مهسا نوری)</option>
        </select>
      `;
      const identityBox = footerWidget.firstElementChild;
      if (identityBox && identityBox.nextSibling) {
        footerWidget.insertBefore(switcherWrap, identityBox.nextSibling);
      } else {
        footerWidget.appendChild(switcherWrap);
      }

      const selectEl = switcherWrap.querySelector('#adminRoleSwitcherSelect');
      selectEl.value = session.role in ROLE_PRESETS ? session.role : 'owner';
      selectEl.addEventListener('change', (e) => {
        const nextRole = e.target.value;
        const nextSession = this.setSession(nextRole);
        window.showToast?.(`نقش کاربری به «${nextSession.fullName} — ${nextSession.roleTitle}» تغییر یافت`, 'info');
        const currentFile = (window.location.pathname.split('/').pop() || '');
        if (!this.checkRoutePermission(currentFile, nextSession) && nextSession.landingPage) {
          setTimeout(() => {
            window.location.href = nextSession.landingPage;
          }, 400);
        }
      });
    } else {
      const existingSelect = footerWidget?.querySelector('#adminRoleSwitcherSelect');
      if (existingSelect && session.role in ROLE_PRESETS) {
        existingSelect.value = session.role;
      }
    }
  }
};

if (typeof window !== 'undefined') {
  window.AdminCore = AdminCore;
  window.SogandDB = SogandDB;
  window.ROLE_PRESETS = ROLE_PRESETS;
}
