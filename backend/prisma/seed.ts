import 'dotenv/config';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import zlib from 'node:zlib';
import { PrismaClient } from '@prisma/client';
import type { hashSecret as HashSecretType } from '../src/lib/auth.js';
import type { computeArtistNetCommission as ComputeCommissionType } from '../src/lib/finance.js';

// Support both local TS dev execution (src/ present) and production Docker runner (compiled dist/ only).
const useSrc = fs.existsSync(new URL('../src/lib/auth.ts', import.meta.url));
const [{ hashSecret }, { computeArtistNetCommission }] = (await Promise.all([
  import(useSrc ? '../src/lib/auth.js' : '../dist/lib/auth.js'),
  import(useSrc ? '../src/lib/finance.js' : '../dist/lib/finance.js')
])) as [
  { hashSecret: typeof HashSecretType },
  { computeArtistNetCommission: typeof ComputeCommissionType }
];

function createSamplePng(r: number, g: number, b: number): Buffer {
  const sig = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
  const ihdr = Buffer.alloc(13);
  ihdr.writeUInt32BE(16, 0);
  ihdr.writeUInt32BE(16, 4);
  ihdr[8] = 8; ihdr[9] = 2;
  const rows: Buffer[] = [];
  for (let y = 0; y < 16; y++) {
    const row = Buffer.alloc(1 + 16 * 3);
    for (let x = 0; x < 16; x++) {
      row[1 + x * 3 + 0] = r;
      row[1 + x * 3 + 1] = g;
      row[1 + x * 3 + 2] = b;
    }
    rows.push(row);
  }
  const crc32 = (buf: Buffer) => {
    let c = 0xffffffff;
    for (let i = 0; i < buf.length; i++) {
      c ^= buf[i];
      for (let k = 0; k < 8; k++) c = (c >>> 1) ^ (0xedb88320 & -(c & 1));
    }
    return (c ^ 0xffffffff) >>> 0;
  };
  const chunk = (type: string, data: Buffer) => {
    const t = Buffer.from(type, 'ascii');
    const len = Buffer.alloc(4); len.writeUInt32BE(data.length, 0);
    const crc = Buffer.alloc(4); crc.writeUInt32BE(crc32(Buffer.concat([t, data])), 0);
    return Buffer.concat([len, t, data, crc]);
  };
  const idat = zlib.deflateSync(Buffer.concat(rows));
  return Buffer.concat([sig, chunk('IHDR', ihdr), chunk('IDAT', idat), chunk('IEND', Buffer.alloc(0))]);
}

function ensureSampleUploadAssets() {
  const __dir = path.dirname(fileURLToPath(import.meta.url));
  const uploadsDir = path.resolve(__dir, '..', 'uploads');
  fs.mkdirSync(uploadsDir, { recursive: true });
  const beforePath = path.join(uploadsDir, 'sample-before.png');
  const afterPath = path.join(uploadsDir, 'sample-after.png');
  if (!fs.existsSync(beforePath)) fs.writeFileSync(beforePath, createSamplePng(225, 29, 72));
  if (!fs.existsSync(afterPath)) fs.writeFileSync(afterPath, createSamplePng(16, 185, 129));
}

const prisma = new PrismaClient();

const DEFAULT_SITE_CONFIG = {
  brand: {
    siteName: 'سالن و آکادمی سوگند',
    siteSubtitle: 'مرکز تخصصی مو، ناخن و مژه',
    announcementEnabled: true,
    announcementText: '🌸 جشنواره فصلی احیا و کراتین سوگند: ویزیت رایگان تریکولوژی + تا ۲۰٪ تخفیف پکیج‌های VIP',
    announcementLink: 'booking.html',
    certificateBadge: 'دارای سرتیفیکیت رسمی QAL انگلیس',
    copyrightText: '© ۱۴۰۳ تمامی حقوق مادی و معنوی متعلق به سالن و آکادمی تخصصی سوگند است.',
    logoUrl: 'https://lh3.googleusercontent.com/aida-public/AB6AXuBgThp5O9f6Tn2uDjsALJrL_AWXJFNmkF7Udx2Gm4XoyYzrIo_j9APD9SnVgvgyqtxWZFeCEHGum8NiA7jWDXAs9UaKcuDXoMdbVaHb6E2A0uQejv8ws7J83ACQtx6Dt3KF8nsTsNqvhfha23KzO7t8RAhfayA2HJ30JxgVjUgJBQD7mbXdeLXirNWW4Zgu8fO1jm2K7Udlqjin26ozTm4e-AeSTXodqzh04z6h158LMIdJPdpGAcX9gw'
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
    academySubtitle: 'از صفر تا تبدیل شدن به یک متخصص حرفه‌ای مو در کنار برترین مدرسین خاورمیانه.',
    academyCertTitle: 'سرتیفیکیت بین‌المللی',
    academyCertDesc: 'امکان استعلام آنلاین کد مدرک در سامانه QAL و ورود تضمینی به بازار کار سالنی.',
    vipClubTitle: 'باشگاه وفاداری دختران صورتی',
    vipClubSubtitle: 'با هر بار مراجعه به سالن، معرفی دوستان یا خرید محصولات هوم‌کر، امتیاز شکوفه کسب کنید.',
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
      { title: 'تضمین ۱۰۰٪ اصالت مواد', desc: 'تمامی متریال کراتین و بوتاکس در حضور کلاینت از بسته‌بندی پلمپ و دارای کد رجیستری باز می‌شوند.' },
      { title: 'ضمانت‌نامه کتبی ۱۲ ماهه', desc: 'در صورت رعایت روتین خانگی بدون سولفات، ماندگاری نتیجه صافی و احیا تا ۱ سال به صورت کتبی تضمین می‌شود.' },
      { title: 'تست رایگان الاستیسیته', desc: 'پیش از هر تراپی، تار مو با دستگاه میکروسکوپ تریکولوژی اسکن شده و میزان آسیب به صورت رایگان گزارش می‌شود.' },
      { title: 'حق تغییر یا لغو نوبت', desc: 'امکان جابجایی تاریخ رزرو یا استرداد کامل بیعانه تا ۲۴ ساعت پیش از موعد سانس بدون هیچ‌گونه جریمه وجود دارد.' }
    ],
    bookingCancelPolicy: 'لغو یا جابجایی نوبت تا ۲۴ ساعت قبل از ساعت رزرو رایگان است و بیعانه تماماً عودت داده می‌شود.',
    loyaltyPointValueToman: 10000,
    loyaltySignupBonus: 500
  },
  faqs: {
    serviceDetail: [
      { q: 'ماندگاری کراتین نانوریباندینگ چقدر است؟', a: 'در صورت شستشو با شامپو بدون سولفات، ماندگاری بخش صافی دائمی تا رشد ریشه مو (۹ الی ۱۲ ماه) است.' },
      { q: 'آیا بعد از انجام کراتین قرنطینه وجود دارد؟', a: 'خیر! کلیه مواد درمانی سالن گلس دریم شستشو در همان روز بدون قرنطینه ۳ روزه اجرا می‌شوند.' }
    ],
    shopHomecare: [
      { q: 'چرا پس از کراتین باید از شامپو فری‌سولفات استفاده کنیم؟', a: 'شوینده‌های حاوی سولفات باعث باز شدن کوتیکول و شسته شدن سریع مواد کراتین می‌شوند.' },
      { q: 'چگونه از اصالت محصولات هوم‌کر مطمئن شویم؟', a: 'تمام محصولات دارای هولوگرام واردات رسمی و کد QR رجیستری هستند.' }
    ],
    blogPost: [
      { q: 'آیا می‌توان با موی کراتین شده به استخر رفت؟', a: 'حتماً قبل از رفتن به آب ساقه مو را با سرم محافظ بپوشانید و از کلاه ضدآب استفاده کنید.' },
      { q: 'چند وقت یک‌بار باید موهایم را بشویم؟', a: 'شستشوی ۲ الی ۳ بار در هفته ایده‌آل‌ترین حالت است.' }
    ]
  },
  bridal: {
    heroBadge: 'استودیو رویال عروس گلَس دریم • کالکشن ۲۰۲۵',
    heroTitle: 'درخشش رویایی در به‌یادماندنی‌ترین شب زندگی‌تان 👑✨',
    heroSubtitle: 'تلفیق شکوه هنر آرایش نچرال اروپایی و ماندگاری متریال ضدآب ۴۸ ساعته در سوئیت اختصاصی VIP.',
    packages: [
      { id: 'silver', badge: 'سیلور رویال', level: 'سطح کلاسیک', title: 'پکیج سیلور رویال عروس', desc: 'مناسب برای مراسم‌های عقد و نامزدی.', price: '۸,۵۰۰,۰۰۰', priceNum: 8500000, highlighted: false, features: ['میکاپ حرفه‌ای نچرال اروپایی', 'شینیون یا براشینگ هالیوودی ماندگار', 'نصب تور، تاج و اکسسوری‌های سر', 'کاشت موقت مژه تکی و فرم‌دهی ابرو'] },
      { id: 'golden', badge: 'گلدن پرنسس', level: 'سطح پریمیوم', title: 'پکیج گلدن پرنسس VIP', desc: 'کامل‌ترین انتخاب عروس‌ها با تست گریم و خدمات پوستی و ناخن.', price: '۱۲,۸۰۰,۰۰۰', priceNum: 12800000, highlighted: true, features: ['کلیه خدمات پکیج سیلور با آپگرید متریال لوکس', 'فیشیال تخصصی یک روز قبل مراسم', 'مانیکور و پدیکور روسی عروس', 'جلسه تست کامل میکاپ و هیر استایل', 'سوئیت اختصاصی VIP همراه با پذیرایی بار صورتی'] },
      { id: 'diamond', badge: 'دایموند VIP', level: 'سطح امپریال', title: 'پکیج دایموند امپریال سوپر VIP', desc: 'تجربه‌ای تشریفاتی با همراهی مستر آرتیست تا تالار.', price: '۱۸,۵۰۰,۰۰۰', priceNum: 18500000, highlighted: false, features: ['کلیه خدمات پکیج گلدن پرنسس بدون محدودیت', 'اجرای مستقیم توسط مستر آرتیست بین‌المللی', 'پروتکل کامل اسپا و ماساژ ریلکسی', 'اعزام دستیار اختصاصی تا تالار'] }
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
  academyMeta: {
    heroBadge: 'آکادمی بین‌المللی سوگند — تحت نظارت QAL انگلستان و سازمان فنی و حرفه‌ای',
    heroTitle: 'کاتالوگ جامع دوره‌های تخصصی احیا، تریکولوژی و رنگ مو',
    certVerifyBannerTitle: 'استعلام اصالت مدرک بین‌المللی و آزمون نهایی QAL',
    certVerifyBannerDesc: 'هنرجویان فارغ‌التحصیل و سالن‌های همکار می‌توانند کد ریجستری مدرک را استعلام کنند.'
  }
};

export async function main() {
  console.log('🌱 Seeding Sogand Salon & Academy PostgreSQL database...');
  ensureSampleUploadAssets();

  // 1. SiteConfig (non-destructive if already initialized in production)
  await prisma.siteConfig.upsert({
    where: { id: 'main' },
    update: {},
    create: { id: 'main', config: DEFAULT_SITE_CONFIG }
  });

  // 2. Staff Accounts (deterministic password Sogand@1403)
  const devPasswordHash = hashSecret('Sogand@1403');
  const staffDefs = [
    {
      staffCode: 'ADMIN-001',
      username: 'director.sogand',
      fullName: 'سوگند احمدی',
      mobile: '09120001001',
      role: 'OWNER' as const,
      roleTitle: 'مالک سالن (Super Admin)',
      specialtyLine: 'مدیریت کل و مستر ارشد تریکولوژی',
      commissionRate: 50,
      iban: 'IR110120000000000000000001',
      nationalId: '۰۰۱۰۱۰۱۰۱۰',
      isProtected: true,
      permissions: { calendar: true, pos: true, crm: true, inventory: true, financial: true, excel: true, pricing: true, cms: true, roles: true, stylistPortal: true, shifts: true, orders: true, reception: true }
    },
    {
      staffCode: 'REC-002',
      username: 'reception.saadati',
      fullName: 'مریم سعادتی',
      mobile: '09123334455',
      role: 'RECEPTION' as const,
      roleTitle: 'سرپرست پذیرش و منشی',
      specialtyLine: 'پذیرش شعبه فرشته',
      commissionRate: 0,
      permissions: { calendar: true, pos: true, crm: true, inventory: false, financial: false, excel: true, pricing: false, cms: false, roles: false, stylistPortal: false, shifts: true, orders: true, reception: true }
    },
    {
      staffCode: 'MGR-001',
      username: 'manager.afshar',
      fullName: 'سارا افشار',
      mobile: '09122223344',
      role: 'BRANCH_MANAGER' as const,
      roleTitle: 'مدیر داخلی سالن',
      specialtyLine: 'نظارت اجرایی شعبه VIP',
      commissionRate: 0,
      permissions: { calendar: true, pos: true, crm: true, inventory: true, financial: false, excel: true, pricing: false, cms: true, roles: false, stylistPortal: false, shifts: true, orders: true, reception: true }
    },
    {
      staffCode: 'REC-003',
      username: 'parinaz.kazemi',
      fullName: 'پریناز کاظمی',
      mobile: '09125556677',
      role: 'BRANCH_MANAGER' as const,
      roleTitle: 'مدیر شعبه فرشته',
      specialtyLine: 'مدیریت شیفت عصر',
      commissionRate: 0,
      permissions: { calendar: true, pos: true, crm: true, inventory: true, financial: true, excel: true, pricing: true, cms: true, roles: false, stylistPortal: false, shifts: true, orders: true, reception: true }
    },
    {
      staffCode: 'FIN-001',
      username: 'mahsa.noori',
      fullName: 'مهسا نوری',
      mobile: '09128889900',
      role: 'CASHIER' as const,
      roleTitle: 'صندوق‌دار و امور مالی',
      specialtyLine: 'صندوق مرکزی و مالی',
      commissionRate: 0,
      permissions: { calendar: false, pos: true, crm: true, inventory: false, financial: true, excel: true, pricing: false, cms: false, roles: false, stylistPortal: false, shifts: false, orders: true, reception: true }
    },
    {
      staffCode: 'ACD-001',
      username: 'academy.admin',
      fullName: 'پریا طاهری',
      mobile: '09129990011',
      role: 'ACADEMY_ADMIN' as const,
      roleTitle: 'ادمین آکادمی و انبار',
      specialtyLine: 'آکادمی بین‌المللی و متریال',
      commissionRate: 0,
      permissions: { calendar: true, pos: false, crm: false, inventory: true, financial: false, excel: false, pricing: false, cms: true, roles: false, stylistPortal: false, shifts: true, orders: false, reception: false }
    },
    {
      staffCode: 'STY-001',
      username: 'master.radfar',
      fullName: 'نگار رادفر',
      mobile: '09127771122',
      role: 'STYLIST' as const,
      roleTitle: 'مستر تخصصی احیا',
      specialtyLine: 'لاین تخصصی احیا و پروتئین',
      commissionRate: 40,
      iban: 'IR820120000000001122334455',
      nationalId: '۰۰۱۲۳۴۵۶۷۸',
      permissions: { calendar: true, pos: false, crm: false, inventory: false, financial: true, excel: false, pricing: false, cms: false, roles: false, stylistPortal: true, shifts: true, orders: false, reception: false }
    },
    {
      staffCode: 'STY-002',
      username: 'mahsa.tehrani',
      fullName: 'مهسا تهرانی',
      mobile: '09126661122',
      role: 'STYLIST' as const,
      roleTitle: 'استاد آکادمی و درمان',
      specialtyLine: 'لاین بوتاکس و درمان مو',
      commissionRate: 40,
      iban: 'IR550180000000009988776655',
      nationalId: '۰۴۵۹۸۷۶۵۴۳',
      permissions: { calendar: true, pos: false, crm: false, inventory: false, financial: true, excel: false, pricing: false, cms: false, roles: false, stylistPortal: true, shifts: true, orders: false, reception: false }
    },
    {
      staffCode: 'STY-003',
      username: 'aida.moghaddam',
      fullName: 'آیدا مقدم',
      mobile: '09125551122',
      role: 'STYLIST' as const,
      roleTitle: 'مستر رنگ و بالیاژ',
      specialtyLine: 'لاین رنگساژ و بالیاژ روسی',
      commissionRate: 35,
      iban: 'IR820120000000001234567890',
      nationalId: '۱۲۷۳۴۵۶۷۸۹',
      permissions: { calendar: true, pos: false, crm: false, inventory: false, financial: true, excel: false, pricing: false, cms: false, roles: false, stylistPortal: true, shifts: true, orders: false, reception: false }
    },
    {
      staffCode: 'STY-004',
      username: 'niloufar.rostami',
      fullName: 'نیلوفر رستمی',
      mobile: '09124441122',
      role: 'STYLIST' as const,
      roleTitle: 'متخصص ناخن و اسپا',
      specialtyLine: 'لاین ناخن، پدیکور و اسپا',
      commissionRate: 30,
      iban: 'IR440170000000009876543210',
      nationalId: '۰۰۷۸۹۰۱۲۳۴',
      permissions: { calendar: true, pos: false, crm: false, inventory: false, financial: true, excel: false, pricing: false, cms: false, roles: false, stylistPortal: true, shifts: true, orders: false, reception: false }
    }
  ];

  const staffByCode: Record<string, { id: string; fullName: string }> = {};
  for (const s of staffDefs) {
    const rec = await prisma.staffAccount.upsert({
      where: { staffCode: s.staffCode },
      update: {},
      create: { ...s, passwordHash: devPasswordHash }
    });
    staffByCode[s.staffCode] = { id: rec.id, fullName: rec.fullName };
  }

  // 3. Commission Records (Exact math: Aida Moghaddam = 17,060,000, Total Gross = 199,400,000)
  const commissionSeeds = [
    { staffCode: 'STY-001', appointmentsCount: 32, grossSales: 76800000, commissionRate: 40, materialDeduction: 2400000, status: 'PAID' as const },
    { staffCode: 'STY-002', appointmentsCount: 24, grossSales: 45000000, commissionRate: 40, materialDeduction: 1200000, status: 'PAID' as const },
    { staffCode: 'STY-003', appointmentsCount: 18, grossSales: 57600000, commissionRate: 35, materialDeduction: 3100000, status: 'PENDING' as const },
    { staffCode: 'STY-004', appointmentsCount: 30, grossSales: 20000000, commissionRate: 30, materialDeduction: 1000000, status: 'PENDING' as const }
  ];
  for (const c of commissionSeeds) {
    const st = staffByCode[c.staffCode];
    const netCommission = computeArtistNetCommission(c);
    await prisma.commissionRecord.upsert({
      where: { periodLabel_staffId: { periodLabel: '۱ الی ۲۰ اردیبهشت ۱۴۰۳', staffId: st.id } },
      update: {},
      create: {
        periodLabel: '۱ الی ۲۰ اردیبهشت ۱۴۰۳',
        staffId: st.id,
        appointmentsCount: c.appointmentsCount,
        grossSales: c.grossSales,
        commissionRate: c.commissionRate,
        materialDeduction: c.materialDeduction,
        netCommission,
        status: c.status,
        settledAt: c.status === 'PAID' ? new Date('2024-05-10T10:00:00Z') : null
      }
    });
  }

  // 4. Staff Shifts
  const shiftMatrix = [
    {
      staffCode: 'STY-001',
      days: [
        { day: 'SAT' as const, label: '۱۰ - ۱۸', pattern: '10-18', isLeave: false },
        { day: 'SUN' as const, label: '۱۰ - ۱۸', pattern: '10-18', isLeave: false },
        { day: 'MON' as const, label: '۱۰ - ۱۸', pattern: '10-18', isLeave: false },
        { day: 'TUE' as const, label: '۱۰ - ۱۸', pattern: '10-18', isLeave: false },
        { day: 'WED' as const, label: '۱۰ - ۱۸', pattern: '10-18', isLeave: false },
        { day: 'THU' as const, label: '۱۰ - ۲۰ (VIP)', pattern: 'vip', isLeave: false }
      ]
    },
    {
      staffCode: 'STY-002',
      days: [
        { day: 'SAT' as const, label: '۱۲ - ۲۰', pattern: '12-20', isLeave: false },
        { day: 'SUN' as const, label: '۱۲ - ۲۰', pattern: '12-20', isLeave: false },
        { day: 'MON' as const, label: 'آف هفتگی', pattern: 'off', isLeave: true },
        { day: 'TUE' as const, label: '۱۲ - ۲۰', pattern: '12-20', isLeave: false },
        { day: 'WED' as const, label: '۱۲ - ۲۰', pattern: '12-20', isLeave: false },
        { day: 'THU' as const, label: 'ورکشاپ عملی', pattern: 'workshop', isLeave: true }
      ]
    },
    {
      staffCode: 'STY-003',
      days: [
        { day: 'SAT' as const, label: '۱۰ - ۱۹', pattern: '10-19', isLeave: false },
        { day: 'SUN' as const, label: '۱۰ - ۱۹', pattern: '10-19', isLeave: false },
        { day: 'MON' as const, label: '۱۰ - ۱۹', pattern: '10-19', isLeave: false },
        { day: 'TUE' as const, label: '۱۰ - ۱۹', pattern: '10-19', isLeave: false },
        { day: 'WED' as const, label: 'آف هفتگی', pattern: 'off', isLeave: true },
        { day: 'THU' as const, label: '۱۰ - ۲۰', pattern: '10-20', isLeave: false }
      ]
    },
    {
      staffCode: 'REC-003',
      days: [
        { day: 'SAT' as const, label: '۱۴ - ۲۱', pattern: '14-21', isLeave: false },
        { day: 'SUN' as const, label: '۱۴ - ۲۱', pattern: '14-21', isLeave: false },
        { day: 'MON' as const, label: '۱۴ - ۲۱', pattern: '14-21', isLeave: false },
        { day: 'TUE' as const, label: '۱۴ - ۲۱', pattern: '14-21', isLeave: false },
        { day: 'WED' as const, label: '۱۴ - ۲۱', pattern: '14-21', isLeave: false },
        { day: 'THU' as const, label: 'آف هفتگی', pattern: 'off', isLeave: true }
      ]
    },
    {
      staffCode: 'MGR-001',
      days: [
        { day: 'SAT' as const, label: '۰۹ - ۱۷', pattern: '09-17', isLeave: false },
        { day: 'SUN' as const, label: '۰۹ - ۱۷', pattern: '09-17', isLeave: false },
        { day: 'MON' as const, label: '۰۹ - ۱۷', pattern: '09-17', isLeave: false },
        { day: 'TUE' as const, label: '۰۹ - ۱۷', pattern: '09-17', isLeave: false },
        { day: 'WED' as const, label: '۰۹ - ۱۷', pattern: '09-17', isLeave: false },
        { day: 'THU' as const, label: '۰۹ - ۱۵', pattern: '09-15', isLeave: false }
      ]
    }
  ];

  for (const row of shiftMatrix) {
    const st = staffByCode[row.staffCode];
    for (const d of row.days) {
      await prisma.staffShift.upsert({
        where: { staffId_dayOfWeek: { staffId: st.id, dayOfWeek: d.day } },
        update: {},
        create: {
          staffId: st.id,
          dayOfWeek: d.day,
          shiftLabel: d.label,
          pattern: d.pattern,
          isLeave: d.isLeave,
          blockOnlineBooking: d.isLeave
        }
      });
    }
  }

  // 5. Clients (Users) + Sessions + Scans
  const userSeeds = [
    {
      crmCode: '#CRM-1001',
      fullName: 'سارا محمدی',
      mobile: '09121234567',
      birthdate: 'متولد ۱۰ فروردین ۱۳۷۶',
      loyaltyPoints: 650,
      tier: 'BLOSSOM' as const,
      hairProfile: { porosityVal: 'متعادل (۵۵٪)', porosityBar: '55%', elasticityVal: 'خوب', elasticityBar: '75%', scalpVal: 'نرمال', scalpBar: '80%', thermalVal: 'تا ۲۰۰ درجه', thermalBar: '70%', bleachHistory: 'لایت ملایم ۶ ماه پیش', allergyNotes: 'بدون حساسیت گزارش‌شده', couponCode: 'VIP-SARA-10' },
      homecarePrescription: []
    },
    {
      crmCode: '#CRM-1042',
      fullName: 'سحر رادمنش',
      mobile: '09121112233',
      birthdate: 'متولد ۱۵ شهریور ۱۳۷۴',
      loyaltyPoints: 1650,
      tier: 'GOLD_ROSE' as const,
      hairProfile: {
        porosityVal: 'تخلخل بالا (۷۵٪)', porosityBar: '75%', porosityDesc: 'کوتیکول باز به دلیل دکلره قبلی، نیازمند کلاژن و فیلر اسیدی.',
        elasticityVal: 'متوسط رو به بهبود', elasticityBar: '65%', elasticityDesc: 'بهبود ۴۰٪ در تست کشسانی خیس پس از تزریق پلکس خاویار.',
        scalpVal: 'چرب با پوسته خفیف', scalpBar: '55%', scalpDesc: 'اسیدیته متعادل pH 5.5؛ اسکراب دوره‌ای پیشنهاد شد.',
        thermalVal: 'تار نازک (حداکثر ۱۹۰ درجه)', thermalBar: '45%', thermalDesc: 'اتوکشی اکیداً زیر ۲۰۰ درجه با اتوی تیتانیوم سرامیک.',
        bleachHistory: 'دارد (۴ ماه پیش)',
        allergyNotes: '⚠️ حساسیت به فرمالدهید و گاز شیمیایی: دارد (فقط نانوپروتئین ارگانیک و مواد سرد استفاده شود).',
        couponCode: 'VIP-SAHAR-15'
      },
      homecarePrescription: [
        { name: 'شامپو فری‌سولفات K-Pro (۵۰۰ml)', meta: 'خرید: ۱۴۰۳/۰۲/۲۰ • در حال مصرف', status: 'فعال', urgent: false },
        { name: 'ماسک پروتئینه داخل حمام خاویار', meta: 'خرید: ۱۴۰۳/۰۲/۲۰ • در حال مصرف', status: 'فعال', urgent: false },
        { name: 'سرم آرگان ضدحرارت و درخشان‌کننده', meta: 'خرید: ۱۴۰۲/۱۱/۱۰ • حجم رو به اتمام', status: 'نیاز به شارژ', urgent: true }
      ]
    },
    {
      crmCode: '#CRM-1088',
      fullName: 'دکتر بهناز صبوری',
      mobile: '09124445566',
      birthdate: 'متولد ۲۲ آبان ۱۳۶۲',
      loyaltyPoints: 2800,
      tier: 'DIAMOND_VIP' as const,
      hairProfile: {
        porosityVal: 'تخلخل نرمال (۴۰٪)', porosityBar: '40%', porosityDesc: 'تخلخل کاملاً نرمال و کورتکس سالم.',
        elasticityVal: 'عالی (مقاوم)', elasticityBar: '90%', elasticityDesc: 'استحکام مکانیکی بسیار بالا.',
        scalpVal: 'نرمال و بدون شوره', scalpBar: '85%', scalpDesc: 'اسکالپ کاملاً بالانس.',
        thermalVal: 'ضخیم (تا ۲۱۰ درجه)', thermalBar: '80%', thermalDesc: 'اتوکشی تا ۲۱۰ درجه استاندارد.',
        bleachHistory: 'ندارد (موهای کاملاً نچرال و طبیعی)',
        allergyNotes: '✅ بدون هیچ‌گونه حساسیت گزارش‌شده.',
        couponCode: 'DIAMOND-BEHNAZ-20'
      },
      homecarePrescription: [
        { name: 'شامپو اکسیر رز کراستاس (۲۵۰ml)', meta: 'خرید: ۱۴۰۳/۰۲/۱۸ • در حال مصرف', status: 'فعال', urgent: false },
        { name: 'سرم دوفاز محافظ حرارت Braé', meta: 'خرید: ۱۴۰۳/۰۲/۱۸ • در حال مصرف', status: 'فعال', urgent: false }
      ]
    },
    {
      crmCode: '#CRM-1095',
      fullName: 'مونا حسینی',
      mobile: '09127778899',
      birthdate: 'متولد ۱۰ خرداد ۱۳۷۸',
      loyaltyPoints: 3500,
      tier: 'ROYAL_BRIDE' as const,
      hairProfile: {
        porosityVal: 'تخلخل بسیار بالا (۸۵٪)', porosityBar: '85%', porosityDesc: 'تخلخل بالا به دلیل پایه بلوند ۱۰؛ نیازمند اولاپلکس ۱ و ۲.',
        elasticityVal: 'حساس و شکننده', elasticityBar: '50%', elasticityDesc: 'نیاز مبرم به پروتئین هیدرولیزشده پیش از شینیون عروسی.',
        scalpVal: 'حساس و قرمز', scalpBar: '40%', scalpDesc: 'عدم تماس مواد رنگ با ریشه.',
        thermalVal: 'بسیار حساس (حداکثر ۱۸۰°)', thermalBar: '35%', thermalDesc: 'اکیداً زیر ۱۸۰ درجه اتوکشی شود.',
        bleachHistory: 'دارد (بالیاژ فوق بلوند پایه ۱۰ - ۲ ماه پیش)',
        allergyNotes: '⚠️ پوست سر حساس به اکسیدان‌های قوی.',
        couponCode: 'ROYAL-BRIDE-MONA'
      },
      homecarePrescription: [
        { name: 'اولاپلکس No.3 هیر پرفکتور (۱۰۰ml)', meta: 'مصرف هفتگی پیش از مراسم عروسی', status: 'فعال', urgent: false },
        { name: 'ماسک بنفش بلوند ابسولو کراستاس', meta: 'ضدزردی پایه ۱۰ بلوند', status: 'فعال', urgent: false }
      ]
    }
  ];

  const usersByMobile: Record<string, { id: string; fullName: string }> = {};
  for (const u of userSeeds) {
    const rec = await prisma.user.upsert({
      where: { mobile: u.mobile },
      update: {},
      create: u
    });
    usersByMobile[u.mobile] = { id: rec.id, fullName: rec.fullName };
  }

  // Initial sessions & scans for Sahar if empty
  const saharId = usersByMobile['09121112233'].id;
  if ((await prisma.clientSession.count({ where: { clientId: saharId } })) === 0) {
    await prisma.clientSession.createMany({
      data: [
        { clientId: saharId, treatmentType: 'نانوریباندینگ و فیلرتراپی مو', stylistName: 'نگار رادفر', dateShamsi: '۱۴۰۳/۰۲/۲۰', durationHours: '۳.۵ ساعت', price: 3800000, thermalSetting: '۱۹۰ درجه سانتی‌گراد', formulaText: '۴۵ گرم نانوپروتئین برزیلی K-Pro + ۱۵ گرم پلکس خاویار + ۵ میل کلاژن سرد', notes: 'براقیت شیشه‌ای کامل حاصل شد.' },
        { clientId: saharId, treatmentType: 'دکلره و بالیاژ روسی + اولاپلکس‌تراپی', stylistName: 'الناز شاکردوست', dateShamsi: '۱۴۰۲/۱۱/۱۰', durationHours: '۴ ساعت', price: 4200000, thermalSetting: 'بدون حرارت بالا', formulaText: 'پودر بلوندیس + اکسیدان ۶٪ + ۳.۷۵ میل اولاپلکس شماره ۱', notes: 'بدون سوختگی و حفظ کامل کشسانی.' }
      ]
    });
  }
  if ((await prisma.clientScan.count({ where: { clientId: saharId } })) === 0) {
    await prisma.clientScan.createMany({
      data: [
        { clientId: saharId, label: 'قبل از تراپی (Before)', scanType: 'BEFORE', dateShamsi: '۱۴۰۳/۰۲/۲۰', imageUrl: '/uploads/sample-before.png', notes: 'کوتیکول‌های فلس‌دار باز و دهیدراته (۵۰۰x)' },
        { clientId: saharId, label: '۱۰ روز پس از تراپی (After)', scanType: 'AFTER', dateShamsi: '۱۴۰۳/۰۲/۳۰', imageUrl: '/uploads/sample-after.png', notes: 'بسته شدن کامل کوتیکول و شاین آینه‌ای' }
      ]
    });
  }

  // 6. Services (7 items covering keratin, therapy, color, haircut)
  const servicesSeed = [
    { code: 'SRV-101', slug: 'nanorebonding-keratin', title: 'کراتین ابریشمی نانو (نانوریباندینگ)', category: 'keratin' as const, description: 'صافی ۱۰۰٪ دائمی و احیای تار مو بدون گاز و قرنطینه همراه با کلاژن خالص برزیلی.', durationMinutes: 210, basePrice: 4200000, depositPercent: 25, allowedArtists: ['سوگند احمدی', 'نگار رادفر'], isOnlineBookable: true },
    { code: 'SRV-102', slug: 'cold-collagen-botox', title: 'بوتاکس سرد کلاژن و پلکس‌تراپی مو', category: 'botox' as const, description: 'درمان عمقی تارهای خشک، دکلره شده و وز بدون تغییر حالت فر طبیعی.', durationMinutes: 120, basePrice: 2800000, depositPercent: 25, allowedArtists: ['نگار رادفر', 'مهسا تهرانی'], isOnlineBookable: true },
    { code: 'SRV-103', slug: 'hydrolyzed-protein-spa', title: 'پروتئین‌تراپی هیدرولیزشده و اسپا اوزون', category: 'therapy' as const, description: 'بستن کوتیکول، افزایش ضخامت و توقف کشسانی با مایکرومیست سرد.', durationMinutes: 90, basePrice: 1950000, depositPercent: 20, allowedArtists: ['مهسا تهرانی', 'سحر رادمنش'], isOnlineBookable: true },
    { code: 'SRV-104', slug: 'russian-balayage-olaplex', title: 'بالیاژ روسی و آمبره ژورنالی با اولاپلکس', category: 'color' as const, description: 'لایت بدون آسیب با فید خط ریشه و محافظت پیوندهای دی‌سولفیدی.', durationMinutes: 240, basePrice: 5800000, depositPercent: 30, allowedArtists: ['آیدا مقدم', 'مونا حسینی'], isOnlineBookable: true },
    { code: 'SRV-105', slug: 'scalp-hydro-scrub', title: 'فیشیال هیدروپیلینگ و اسکراب تخصصی اسکالپ', category: 'skincare' as const, description: 'پاکسازی فولیکول، کنترل چربی کف سر و اکسیژن‌رسانی ریشه مو.', durationMinutes: 75, basePrice: 1600000, depositPercent: 20, allowedArtists: ['سحر نوری', 'نیلوفر رستمی'], isOnlineBookable: false },
    { code: 'SRV-106', slug: 'russian-journal-haircut', title: 'کوتاهی ژورنالی و موخوره‌گیری روسی با قیچی حرارتی', category: 'haircut' as const, description: 'فید لایه به لایه و حذف کامل موخوره بدون کوتاه کردن قد مو.', durationMinutes: 60, basePrice: 650000, depositPercent: 20, allowedArtists: ['نگار رادفر', 'مهسا تهرانی'], isOnlineBookable: true },
    { code: 'SRV-107', slug: 'royal-brushing-chignon', title: 'براشینگ سلطنتی و شینیون خطی اروپایی', category: 'haircut' as const, description: 'حجم‌دهی و استایلینگ مجلسی با اسپری محافظ حرارت.', durationMinutes: 75, basePrice: 1100000, depositPercent: 25, allowedArtists: ['آیدا مقدم', 'نیلوفر رستمی'], isOnlineBookable: true }
  ];
  for (const srv of servicesSeed) {
    await prisma.service.upsert({ where: { code: srv.code }, update: {}, create: srv });
  }

  // 7. Promo Codes
  const promosSeed = [
    { code: 'GLOSS-GIRL', discountPercent: 10, minOrderAmount: 0, maxUses: 500, usedCount: 48, expiresAt: new Date('2027-03-20T00:00:00Z'), isActive: true },
    { code: 'AUTUMN1403', discountPercent: 15, minOrderAmount: 2000000, maxUses: 100, usedCount: 18, expiresAt: new Date('2027-03-20T00:00:00Z'), isActive: true },
    { code: 'VIPBRIDE', discountPercent: 20, minOrderAmount: 5000000, maxUses: 30, usedCount: 7, expiresAt: new Date('2027-03-20T00:00:00Z'), isActive: true },
    { code: 'HOMECARE10', discountPercent: 10, minOrderAmount: 1000000, maxUses: 200, usedCount: 34, expiresAt: new Date('2027-03-20T00:00:00Z'), isActive: true }
  ];
  for (const pr of promosSeed) {
    await prisma.promoCode.upsert({ where: { code: pr.code }, update: {}, create: pr });
  }

  // 8. Products & Inventory
  const productsSeed = [
    { sku: 'OLX-N3-100', slug: 'olaplex-no3-100', title: 'کرم پرفکتور ترمیم پیوندهای مو اولاپلکس No.3', brand: 'Olaplex', category: 'هوم‌کر', volumeLabel: '۱۰۰ میلی‌لیتر', description: 'ترمیم‌کننده پیوندهای دی‌سولفیدی موهای دکلره و آسیب‌دیده.', price: 1380000, oldPrice: 1650000, loyaltyReward: 130, stockQty: 18, minAlarmQty: 5, unitCost: 1050000 },
    { sku: 'KPRO-COL-500', slug: 'kpro-collagen-mask-500', title: 'ماسک کلاژن و خاویار K-Pro برزیلی', brand: 'K-Pro', category: 'مصرف سالنی', volumeLabel: '۵۰۰ گرم', description: 'ماسک تغذیه‌کننده داخل حمام تثبیت‌کننده کراتین و پروتئین.', price: 2800000, oldPrice: 3100000, loyaltyReward: 200, stockQty: 2, minAlarmQty: 4, unitCost: 2200000 },
    { sku: 'BRAE-SER-260', slug: 'brae-thermal-serum-260', title: 'سرم دوفاز محافظ حرارت Braé', brand: 'Braé', category: 'هوم‌کر', volumeLabel: '۲۶۰ میلی‌لیتر', description: 'محافظت حرارتی تا ۲۳۰ درجه پیش از سشوار و اتوی مو.', price: 890000, oldPrice: 1050000, loyaltyReward: 80, stockQty: 14, minAlarmQty: 6, unitCost: 680000 },
    { sku: 'KPRO-SH-500', slug: 'kpro-sulfate-free-shampoo', title: 'شامپو فری‌سولفات K-Pro Profissional', brand: 'K-Pro', category: 'هوم‌کر', volumeLabel: '۵۰۰ میلی‌لیتر', description: 'شامپوی تخصصی فاقد سولفات و نمک برای افزایش عمر کراتین.', price: 980000, oldPrice: 1180000, loyaltyReward: 90, stockQty: 22, minAlarmQty: 5, unitCost: 720000 },
    { sku: 'OLX-N7-30', slug: 'olaplex-no7-bonding-oil', title: 'روغن درخشان‌کننده اولاپلکس No.7', brand: 'Olaplex', category: 'هوم‌کر', volumeLabel: '۳۰ میلی‌لیتر', description: 'فوق‌العاده سبک، ضد وز و محافظ حرارتی بالا.', price: 1450000, oldPrice: 1600000, loyaltyReward: 140, stockQty: 11, minAlarmQty: 4, unitCost: 1120000 },
    { sku: 'LOR-ABS-250', slug: 'loreal-absolut-repair-mask', title: 'ماسک بازسازی‌کننده لورآل Absolut Repair Gold', brand: "L'Oréal", category: 'هوم‌کر', volumeLabel: '۲۵۰ میلی‌لیتر', description: 'ترمیم فوری ساقه‌های آسیب‌دیده با عصاره کینوا طلایی.', price: 1290000, oldPrice: 1450000, loyaltyReward: 110, stockQty: 9, minAlarmQty: 4, unitCost: 960000 },
    { sku: 'KER-BLD-250', slug: 'kerastase-blond-absolu', title: 'ماسک بنفش ضدزردی کراستاس Blond Absolu', brand: 'Kérastase', category: 'هوم‌کر', volumeLabel: '۲۰۰ میلی‌لیتر', description: 'خنثی‌سازی رفله زردی و تقویت بلوند پایه بالا.', price: 1980000, oldPrice: 2250000, loyaltyReward: 180, stockQty: 7, minAlarmQty: 3, unitCost: 1550000 },
    { sku: 'ARG-TRV-50', slug: 'moroccan-argan-travel', title: 'پک مسافرتی روغن آرگان خالص مراکشی', brand: 'Moroccanoil', category: 'هوم‌کر', volumeLabel: '۵۰ میلی‌لیتر', description: 'نرم‌کننده فوری ساقه و نوک مو با جذب سریع.', price: 420000, oldPrice: 540000, loyaltyReward: 40, stockQty: 25, minAlarmQty: 6, unitCost: 290000 }
  ];

  const productBySku: Record<string, { id: string; title: string; price: number }> = {};
  for (const p of productsSeed) {
    const rec = await prisma.product.upsert({ where: { sku: p.sku }, update: {}, create: p });
    productBySku[p.sku] = { id: rec.id, title: rec.title, price: rec.price };
  }

  // 9. Exact 42 Orders (6 PENDING + 28 SHIPPED + 5 DELIVERED + 3 RETURNED = 42)
  if ((await prisma.order.count()) === 0) {
    const orderPlan: Array<{ status: 'PENDING' | 'SHIPPED' | 'DELIVERED' | 'RETURNED'; count: number }> = [
      { status: 'PENDING', count: 6 },
      { status: 'SHIPPED', count: 28 },
      { status: 'DELIVERED', count: 5 },
      { status: 'RETURNED', count: 3 }
    ];
    let seq = 8425;
    const customerNames = ['سحر رادمنش', 'مهسا کریمی', 'نازنین زهرابی', 'پریسا راد', 'شیما صادقی', 'نگین فرهادی'];
    for (const grp of orderPlan) {
      for (let i = 0; i < grp.count; i++) {
        seq--;
        const prod = productsSeed[seq % productsSeed.length];
        const prodRec = productBySku[prod.sku];
        const code = `#ORD-${seq}`;
        await prisma.order.create({
          data: {
            orderCode: code,
            userId: saharId,
            customerName: customerNames[seq % customerNames.length],
            customerPhone: `0912${String(1000000 + seq).slice(0, 7)}`,
            shippingAddress: 'تهران، الهیه، خیابان مریم شرقی، پلاک ۱۸، واحد ۴',
            shippingMethod: seq % 3 === 0 ? 'COURIER' : seq % 3 === 1 ? 'TIPAX' : 'POST',
            postalTrackingCode: grp.status === 'PENDING' ? null : `TRK-${seq}991`,
            subtotal: prod.price,
            discountAmount: 0,
            totalAmount: prod.price,
            paymentStatus: grp.status === 'PENDING' ? 'PAID' : 'PAID',
            orderStatus: grp.status,
            items: {
              create: [{
                productId: prodRec.id,
                itemType: 'PRODUCT',
                title: prodRec.title,
                quantity: 1,
                unitPrice: prodRec.price
              }]
            }
          }
        });
      }
    }
  }

  // 10. Appointments & TimeBlocks
  if ((await prisma.appointment.count()) === 0) {
    await prisma.appointment.createMany({
      data: [
        {
          trackingCode: 'SOG-849201',
          clientId: saharId,
          clientName: 'سحر رادمنش',
          clientPhone: '09121112233',
          staffId: staffByCode['STY-001'].id,
          staffName: 'نگار رادفر',
          serviceTitle: 'نانوریباندینگ و فیلرتراپی مو',
          cabin: 'کابین ۱ VIP',
          channel: 'ONLINE',
          dateShamsi: '1403/02/20',
          timeSlot: '10:00',
          durationMinutes: 180,
          totalPrice: 2400000,
          depositAmount: 500000,
          paymentStatus: 'DEPOSIT_PAID',
          status: 'CONFIRMED'
        },
        {
          trackingCode: 'SOG-849202',
          clientId: usersByMobile['09124445566'].id,
          clientName: 'دکتر بهناز صبوری',
          clientPhone: '09124445566',
          staffId: staffByCode['STY-002'].id,
          staffName: 'مهسا تهرانی',
          serviceTitle: 'بوتاکس سرد کلاژن و اسپا',
          cabin: 'کابین ۲ درمانی',
          channel: 'VIP',
          dateShamsi: '1403/02/20',
          timeSlot: '13:30',
          durationMinutes: 120,
          totalPrice: 1850000,
          depositAmount: 1850000,
          paymentStatus: 'PAID',
          status: 'IN_PROGRESS'
        },
        {
          trackingCode: 'SOG-849203',
          clientId: usersByMobile['09127778899'].id,
          clientName: 'مونا حسینی (عروس VIP)',
          clientPhone: '09127778899',
          staffId: staffByCode['STY-003'].id,
          staffName: 'آیدا مقدم',
          serviceTitle: 'پکیج گلدن پرنسس عروس',
          cabin: 'سوئیت اختصاصی عروس',
          channel: 'VIP',
          dateShamsi: '1403/02/20',
          timeSlot: '16:00',
          durationMinutes: 240,
          totalPrice: 12800000,
          depositAmount: 2500000,
          paymentStatus: 'DEPOSIT_PAID',
          status: 'CONFIRMED'
        }
      ]
    });
  }

  // 11. Weighing Logs
  if ((await prisma.weighingLog.count()) === 0) {
    await prisma.weighingLog.createMany({
      data: [
        { timeLabel: '۱۰:۱۵', staffName: 'نگار رادفر', clientName: 'سحر رادمنش', formula: '۷۰g نانوکراتین + ۱۵g پلکس No.1 + ۱۰g بوتاکس', netWeightGrams: 95, residueLabel: '۲ گرم (عالی)', efficiencyPercent: 98 },
        { timeLabel: '۱۳:۴۰', staffName: 'مهسا تهرانی', clientName: 'دکتر بهناز صبوری', formula: '۶۰g بوتاکس کلاژن + ۲۰g سرم هیالورونیک', netWeightGrams: 80, residueLabel: '۱ گرم (عالی)', efficiencyPercent: 99 }
      ]
    });
  }

  // 12. Expenses & Audit Logs
  if ((await prisma.expenseLog.count()) === 0) {
    await prisma.expenseLog.create({
      data: { title: 'خرید پارت اول اولاپلکس No.1', category: 'مواد مصرفی تخصصی', amount: 3200000, paymentSource: 'کارت بانکی سالن', createdBy: 'سارا افشار' }
    });
  }
  if ((await prisma.securityAuditLog.count()) === 0) {
    await prisma.securityAuditLog.createMany({
      data: [
        { actorId: staffByCode['ADMIN-001'].id, actorName: 'سوگند احمدی (ADMIN-001)', action: 'تنظیم اولیه سطوح دسترسی پرسنل و محافظت Super Admin', target: 'RBAC_MATRIX', ipAddress: '127.0.0.1' },
        { actorId: staffByCode['REC-002'].id, actorName: 'مریم سعادتی (REC-002)', action: 'ورود موفق به میز پذیرش شعبه فرشته', target: 'AUTH_PORTAL', ipAddress: '5.120.44.12' }
      ]
    });
  }

  // 13. Blog Posts (7), Gallery Items (8), Reviews (5)
  const blogSeeds = [
    { slug: 'post-keratin-homecare-protocol', category: 'homecare', author: 'مستر سوگند احمدی', readTime: '۶ دقیقه مطالعه', title: 'راهنمای جامع مراقبت‌های خانگی پس از کراتین و بوتاکس: راز ماندگاری ۱۲ ماهه ابریشمی', excerpt: 'بیش از ۷۰٪ دوام نتیجه سالنی به روتین شستشو وابسته است.', bodyMarkdown: '## ۱. چرا ۷۲ ساعت اول سرنوشت‌ساز است؟\nفلس‌های کوتیکول در مرحله تثبیت قرار دارند.\n## ۲. نکات کلیدی\n- استفاده از شامپوی بدون سولفات', status: 'PUBLISHED' as const, viewsCount: 5420 },
    { slug: 'botox-vs-keratin-differences', category: 'trichology', author: 'مستر مهسا نوری', readTime: '۵ دقیقه مطالعه', title: 'تفاوت اصلی بوتاکس مو و کراتین چیست و کدام برای شما مناسب‌تر است؟', excerpt: 'مقایسه علمی ترکیبات آمینواسیدی و درصد صافی.', bodyMarkdown: 'بوتاکس تمرکز بر آبرسانی کورتکس دارد در حالی که کراتین صافی کامل ایجاد می‌کند.', status: 'PUBLISHED' as const, viewsCount: 3210 },
    { slug: 'split-ends-caviar-spa', category: 'trichology', author: 'مستر مریم سعادتی', readTime: '۴ دقیقه مطالعه', title: 'علت خشکی نوک موها بعد از دکلره و درمان با خاویارتراپی', excerpt: 'بازیابی طراوت ابریشمی پس از دکلره.', bodyMarkdown: 'عصاره خاویار و اوزون رطوبت از دست رفته کورتکس را جبران می‌کند.', status: 'PUBLISHED' as const, viewsCount: 2890 },
    { slug: '5-keratin-washing-mistakes', category: 'homecare', author: 'دکتر سوگند احمدی', readTime: '۷ دقیقه مطالعه', title: '۵ اشتباه مرگبار در شستشوی موهای کراتین شده با شامپوهای معمولی', excerpt: 'چگونه یک اشتباه ساده اثر کراتین را از بین می‌برد.', bodyMarkdown: 'آب داغ و شامپوهای حاوی سولفات عمر کراتین را کاهش می‌دهند.', status: 'PUBLISHED' as const, viewsCount: 4120 },
    { slug: 'nanoplastia-organic-straightening', category: 'keratin', author: 'مستر پریناز کاظمی', readTime: '۶ دقیقه مطالعه', title: 'نانوپلاستیا چیست؟ متد نوین احیا بدون فرمالدئید', excerpt: 'آشنایی با اسیدهای آمینه ارگانیک برزیلی بدون گاز.', bodyMarkdown: 'نانوپلاستیا بر پایه اسیدهای ارگانیک میوه‌ای و کلاژن است.', status: 'PUBLISHED' as const, viewsCount: 1940 },
    { slug: 'summer-colored-hair-protection', category: 'color', author: 'مستر سوگند احمدی', readTime: '۵ دقیقه مطالعه', title: 'پروتکل هوم‌کر تابستانه: محافظت از موهای رنگ‌شده در برابر کلر و آفتاب', excerpt: 'جلوگیری از زردی و تغییر تناژ بالیاژ.', bodyMarkdown: 'استفاده از سرم آنتی‌اکسیدان و ماسک بنفش ضروری است.', status: 'PUBLISHED' as const, viewsCount: 2350 },
    { slug: 'become-professional-hair-therapist-roadmap', category: 'academy', author: 'مدیریت آکادمی سوگند', readTime: '۸ دقیقه مطالعه', title: 'چگونه یک هیرتراپیست حرفه‌ای شویم؟ نقشه راه ورود به بازار کار VIP', excerpt: 'اخذ مدرک بین‌المللی QAL و راز جذب کلاینت.', bodyMarkdown: 'درک ساختار کورتکس و تسلط بر تست کشسانی کلید موفقیت است.', status: 'PUBLISHED' as const, viewsCount: 3680 }
  ];
  for (const post of blogSeeds) {
    await prisma.blogPost.upsert({
      where: { slug: post.slug },
      update: {},
      create: { ...post, publishedAt: new Date() }
    });
  }

  if ((await prisma.galleryItem.count()) === 0) {
    await prisma.galleryItem.createMany({
      data: DEFAULT_SITE_CONFIG.branches.length ? [
        { title: 'احیا موی به شدت سوخته با نانو کلاژن برزیلی', category: 'collagen', durationLabel: '۳ ساعت و نیم', masterName: 'سوگند احمدی', beforeLabel: 'دکلره سوخته', beforeDesc: 'کشسانی ۱۰۰٪', afterLabel: 'احیا ابریشمی', afterDesc: 'شاین آینه‌ای ۱۰۰٪', damageLevel: 'آسیب شدید (پایه ۹ دکلره)', materialUsed: '۵۰ گرم نانو کلاژن برزیلی + ۱۰ میل پلکس خاویار', warranty: '۱۴ ماه ماندگاری تضمینی', technicalNotes: 'اتوکشی با دمای ۱۹۰ درجه و مایکرومیست سرد اوزون.' },
        { title: 'صافی شلاق شیشه‌ای برای موهای ضخیم', category: 'collagen', durationLabel: '۴ ساعت', masterName: 'پریناز کاظمی', beforeLabel: 'فر ریز آفریقایی', beforeDesc: 'تراکم بالا و وز', afterLabel: 'صافی شیشه‌ای', afterDesc: 'ماندگاری ۱۲ ماه', damageLevel: 'وز شدید و تار ضخیم', materialUsed: 'نانوکراتین گیاهی بدون فرمالدئید Rich Silk Plus', warranty: '۱۲ الی ۱۵ ماه', technicalNotes: '۱۲ ضرب اتوکشی ۲۱۰ درجه بدون هیچ‌گونه گاز.' },
        { title: 'هیدراتاسیون و پروتئین سرد بدون تغییر فر', category: 'botox', durationLabel: '۲ ساعت', masterName: 'مهسا نوری', beforeLabel: 'خشک و کدر', beforeDesc: 'شکننده و بی‌آب', afterLabel: 'هیدراته عمیق', afterDesc: 'انعطاف و لطافت', damageLevel: 'خشکی شدید و کم‌آبی کورتکس', materialUsed: 'بوتاکس سرد کلاژن + سرم هیالورونیک', warranty: '۴ تا ۶ ماه آبرسانی', technicalNotes: 'حفظ حالت موج طبیعی با بخار سرد.' },
        { title: 'خاویارتراپی لوکس و اوزون برای موخوره', category: 'caviar', durationLabel: '۱.۵ ساعت', masterName: 'مریم سعادتی', beforeLabel: 'موخوره سه‌شاخه', beforeDesc: 'نوک‌های تکه‌تکه', afterLabel: 'پک خاویار سلطنتی', afterDesc: 'کوتیکول بسته', damageLevel: 'موخوره پیشرفته انتهای ساقه', materialUsed: 'عصاره خاویار دریایی K-Pro', warranty: '۵ ماه حفاظت از موخوره', technicalNotes: 'موخوره‌گیری تخصصی با جذب ۹۹٪ پروتئین.' },
        { title: 'بالیاژ روسی کانتورینگ و پلاتینه مرواریدی', category: 'color', durationLabel: '۵ ساعت', masterName: 'سوگند احمدی', beforeLabel: 'پایه زرد و خردلی', beforeDesc: 'رنگ ناهمگون', afterLabel: 'بالیاژ روسی شنی', afterDesc: 'بدون رفله نارنجی', damageLevel: 'ناهماهنگی رنگ و پیگمنت نارنجی', materialUsed: 'پودر بلژیکی + اولاپلکس ۱ و ۲', warranty: 'ثبات تناژ مرواریدی', technicalNotes: 'تضمین سلامت ساقه روی پایه ۱۰.' },
        { title: 'اکستنشن مایکرو لیزری با موی ازبکستان', category: 'extension', durationLabel: '۳ ساعت', masterName: 'پریناز کاظمی', beforeLabel: 'کم‌پشت و کوتاه', beforeDesc: 'حجم ناکافی', afterLabel: '۲۰۰ شاخه لیزری', afterDesc: '۱۰۰٪ طبیعی', damageLevel: 'کم‌پشتی شدید ساقه', materialUsed: '۲۰۰ شاخه موی طبیعی ۶۰ سانتی', warranty: '۱۰۰٪ قابل رنگ و حرارت', technicalNotes: 'اتصالات میلی‌متری بدون کشش به ریشه.' },
        { title: 'ریموو رنگ شرابی و حنا و رسیدن به بلوند بژ', category: 'color', durationLabel: '۴.۵ ساعت', masterName: 'سوگند احمدی', beforeLabel: 'شرابی تیره و حنا', beforeDesc: 'پیگمنت قرمز مقاوم', afterLabel: 'بلوند کرمی بژ', afterDesc: 'بدون سوختگی', damageLevel: 'سابقه ۴ ساله رنگ مشکی و حنا', materialUsed: 'ریمور گیاهی + اولاپلکس کامل', warranty: 'سلامت کامل تار مو', technicalNotes: 'کنترل pH طی ۳ مرحله ریموو.' },
        { title: 'پلکس‌تراپی اورژانسی برای موهای در آستانه قطع', category: 'botox', durationLabel: '۲ ساعت', masterName: 'مهسا نوری', beforeLabel: 'مات و دهیدراته', beforeDesc: 'تخلخل بحرانی', afterLabel: 'فست‌ریپیر پیوند', afterDesc: 'تراکم فیبر مو', damageLevel: 'سوختگی ناشی از رنگ خانگی', materialUsed: 'باند ری‌بیلدینگ اولاپلکس + Braé', warranty: 'بازیابی در جلسه اول', technicalNotes: 'جایگزین ایمن برای جلوگیری از کوتاهی اجباری.' }
      ] : []
    });
  }

  if ((await prisma.review.count()) === 0) {
    await prisma.review.createMany({
      data: [
        { clientName: 'سارا رادمنش', clientTag: 'کلاینت شعبه فرشته', rating: 5, compliments: ['شاین و براقی فوق‌العاده مو'], content: 'موهای من بعد از دکلره کاملاً کشسان شده بود. کار مستر سوگند واقعاً معجزه کرد.', status: 'PENDING' },
        { clientName: 'فرشته مقیمی', clientTag: 'خریدار پکیج K-Pro', rating: 5, compliments: ['مواد بدون بو و سوزش چشم'], content: 'شامپو و ماسک هوم‌کر دو روزه با تیپاکس دستم رسید و بسته‌بندی عالی بود.', status: 'PENDING' },
        { clientName: 'مهتاب کریمی', clientTag: 'هنرجوی ورکشاپ VIP', rating: 5, compliments: ['وقت‌شناسی و سرعت اجرای کار'], content: 'سطح آموزش فرمولاسیون و پشتیبانی مدل زنده بی‌نظیر بود.', status: 'PENDING' },
        { clientName: 'سحر امینی', clientTag: 'مشتری تاییدشده', rating: 5, compliments: ['شاین و براقی فوق‌العاده مو', 'مواد بدون بو و سوزش چشم'], content: 'بوتاکس کلاژن مستر سوگند معجزه کرد. حتی ذره‌ای بو و اشک نداشت!', status: 'APPROVED' },
        { clientName: 'هستی تهرانی', clientTag: 'مشتری تاییدشده', rating: 5, compliments: ['برخورد گرم و پذیرایی بار صورتی'], content: 'بهترین آکادمی و سالن شمال تهران.', status: 'APPROVED' }
      ]
    });
  }

  // 14. Courses, Pre-booked Workshop Seats (A4, B3), and QAL Certificates
  const courseSeeds = [
    { slug: 'vip-keratin-trichology-masterclass', title: 'مسترکلاس جامع صفر تا صد صافی، احیا و تریکولوژی', category: 'vip' as const, instructor: 'استاد سوگند احمدی', durationLabel: '۳ روز کامل (۳۰ ساعت عملی)', certificateLabel: 'مدرک QAL انگلیس + فنی‌حرفه‌ای', price: 14800000, paymentNote: 'پرداخت در ۴ قسط بدون کارمزد', capacityTotal: 12, capacityRemaining: 3, status: 'OPEN' as const, tags: ['تکنیک شاین شیشه‌ای', 'متریال‌شناسی بدون بو', 'مدل زنده اختصاصی'], targetUrl: 'workshop-booking.html', ctaText: 'رزرو صندلی و ثبت‌نام ورکشاپ' },
    { slug: 'lms-chemical-formulation', title: 'دوره جامع ویدیویی فرمولاسیون شیمیایی و متریال‌شناسی', category: 'lms' as const, instructor: 'دکتر بهناز صبوری', durationLabel: '۲۴ اپیزود Full HD (دسترسی دائمی)', certificateLabel: 'گواهینامه دیجیتال آکادمی سوگند', price: 3850000, paymentNote: 'دسترسی فوری پس از خرید', capacityTotal: null, capacityRemaining: null, status: 'ACTIVE_LMS' as const, tags: ['شناخت پیوندها', 'تست الاستیسیته', 'جزوه فرمولاسیون'], targetUrl: 'academy-player.html', ctaText: 'مشاهده سرفصل‌ها و پلیر آنلاین' },
    { slug: 'vip-russian-airtouch-balayage', title: 'مسترکلاس تکنیک‌های روز رنگ و لایت روسی و بالیاژ ایرتاچ', category: 'vip' as const, instructor: 'مستر مونا کاظمی', durationLabel: '۲ روز عملی روی مدل زنده (۱۶ ساعت)', certificateLabel: 'سرتیفیکیت معتبر آکادمی سوگند', price: 11500000, paymentNote: 'امکان پرداخت اقساطی', capacityTotal: 10, capacityRemaining: 1, status: 'ALMOST_FULL' as const, tags: ['تکنیک AirTouch', 'پوشش ۱۰۰٪ سفیدی'], targetUrl: 'workshop-booking.html', ctaText: 'رزرو صندلی و ثبت‌نام ورکشاپ' },
    { slug: 'lms-scalp-ozone-therapy', title: 'دوره تخصصی درمان اسکالپ، اوزون‌تراپی و درمان ریزش مو', category: 'lms' as const, instructor: 'استاد پریا طاهری', durationLabel: '۱۶ جلسه ویدیویی + ۲ وبینار رفع اشکال', certificateLabel: 'مدرک سرتیفیکیت بین‌المللی', price: 4200000, paymentNote: 'پشتیبانی ۶ ماهه تلگرامی', capacityTotal: null, capacityRemaining: null, status: 'ACTIVE_LMS' as const, tags: ['دستگاه میکرومیست', 'درمان شوره'], targetUrl: 'academy-player.html', ctaText: 'مشاهده سرفصل‌ها و پلیر آنلاین' },
    { slug: 'workshop-nano-ironing-speed', title: 'ورکشاپ آپدیت تکنیک‌های اتوکشی نانو و سرعت‌بخشی', category: 'workshop' as const, instructor: 'استاد سوگند احمدی', durationLabel: '۱ روز کامل (۸ ساعت متمرکز)', certificateLabel: 'تاییدیه آپدیت مهارت سالن', price: 4800000, paymentNote: 'ویژه همکاران و آرایشگران شاغل', capacityTotal: 8, capacityRemaining: 2, status: 'OPEN' as const, tags: ['کشش زاویه‌ای', 'کاهش زمان اتوکشی'], targetUrl: 'workshop-booking.html', ctaText: 'رزرو صندلی و ثبت‌نام ورکشاپ' },
    { slug: 'vip-laser-hair-extension', title: 'دوره جامع اکستنشن موی طبیعی با کراتین لیزری و بافت', category: 'vip' as const, instructor: 'مستر شیوا رضایی', durationLabel: '۲ روز (۱۵ ساعت عملی با کیت ابزار)', certificateLabel: 'مدرک QAL انگلستان', price: 9900000, paymentNote: 'همراه با اهدای کیت کامل دستگاه', capacityTotal: 6, capacityRemaining: 2, status: 'OPEN' as const, tags: ['دستگاه لیزری نانو', 'نصب موی طبیعی ۱۰۰٪'], targetUrl: 'workshop-booking.html', ctaText: 'رزرو صندلی و ثبت‌نام ورکشاپ' }
  ];
  const createdCourses: Record<string, string> = {};
  for (const crs of courseSeeds) {
    const rec = await prisma.course.upsert({ where: { slug: crs.slug }, update: {}, create: crs });
    createdCourses[crs.slug] = rec.id;
  }

  const defaultWorkshopId = createdCourses['vip-keratin-trichology-masterclass'];
  for (const seat of [
    { trackingCode: 'WKS-840101', seatCode: 'A4', studentName: 'نیلوفر اکبری', studentPhone: '09120001122', nationalId: '۰۰۱۲۳۴۹۹۸۸', totalPrice: 4800000, paidAmount: 4800000 },
    { trackingCode: 'WKS-840102', seatCode: 'B3', studentName: 'رویا جلالی', studentPhone: '09120002233', nationalId: '۰۰۱۲۳۴۷۷۶۶', totalPrice: 3200000, paidAmount: 1000000 }
  ]) {
    await prisma.workshopBooking.upsert({
      where: { sessionKey_seatCode: { sessionKey: 'default', seatCode: seat.seatCode } },
      update: {},
      create: {
        ...seat,
        courseId: defaultWorkshopId,
        sessionKey: 'default',
        paymentType: seat.paidAmount < seat.totalPrice ? 'DEPOSIT' : 'FULL',
        status: 'PAID'
      }
    });
  }

  for (const cert of [
    { serial: 'QAL-UK-884291', studentNameFa: 'سارا محمدی', studentNameEn: 'Sara Mohammadi', courseTitle: 'مسترکلاس تخصصی احیا و تریکولوژی مو (Gloss Dream)', score: '۹۶ از ۱۰۰' },
    { serial: 'QAL-UK-884102', studentNameFa: 'نگین پارسا', studentNameEn: 'Negin Parsa', courseTitle: 'مسترکلاس جامع نانوریباندینگ و صافی', score: '۹۸ از ۱۰۰' }
  ]) {
    await prisma.academyCertificate.upsert({ where: { serial: cert.serial }, update: {}, create: cert });
  }

  console.log('✅ Seed completed successfully.');
}

main()
  .catch((err) => {
    console.error('❌ Seed failed:', err);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
