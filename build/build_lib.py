# -*- coding: utf-8 -*-
"""Shared data + layout for the EDS storefront build."""
import json, os, re, html

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = ROOT + '/site'

PRODUCTS = json.load(open(ROOT + '/data/products_norm.json', encoding='utf-8'))

CATS = [
    ("operative-instruments", "Operative Instruments", "أدوات الحشو"),
    ("endodontic-supplies", "Endodontic Supplies", "علاج الجذور"),
    ("fixed-prosthodontics", "Fixed Prosthodontics", "التركيبات الثابتة"),
    ("hand-instruments", "Hand Instruments", "الأدوات اليدوية"),
    ("burs", "Burs", "البنك (Burs)"),
    ("handpieces", "Handpieces & Rotary", "الهاندبيس والروتاري"),
    ("composites", "Composites", "الكومبوزيت"),
    ("polishing", "Finishing & Polishing", "التلميع والتشطيب"),
    ("matrices", "Matrices & Contouring", "الماتريكس والكونتور"),
    ("isolation", "Isolation", "العزل (الرابر دام)"),
    ("disposables", "Disposables", "المستهلكات"),
    ("equipment", "Equipment & Devices", "الأجهزة والمعدات"),
    ("radiology", "X-Ray & Developing", "الأشعة والتحميض"),
    ("casts-teeth", "Casts & Acrylic Teeth", "الجبس والأسنان الأكريليك"),
    ("orthodontic-instruments", "Orthodontic Instruments", "أدوات التقويم"),
    ("boxes-organizers", "Boxes & Organizers", "العلب والتنظيم"),
    ("dental-units", "Units", "كراسي الأسنان"),
    ("autoclaves", "Autoclaves", "أجهزة التعقيم"),
    ("x-ray-machines", "X-ray machines", "أجهزة الأشعة"),
    ("loupes", "Loupes", "المكبرات"),
    ("ultrasonic", "Ultrasonic", "الألتراسونيك"),
    ("apex-rotary", "Apex and Rotary", "الأبيكس والروتاري"),
]
CAT_AR = {c[0]: c[2] for c in CATS}
CAT_EN = {c[0]: c[1] for c in CATS}

YEARS = [("first-year", "First Year", "الفرقة الأولى"),
         ("second-year", "Second Year", "الفرقة الثانية"),
         ("third-year", "Third Year", "الفرقة الثالثة"),
         ("fourth-year", "Fourth Year", "الفرقة الرابعة"),
         ("fifth-year", "Fifth Year", "الفرقة الخامسة")]
YEAR_AR = {y[0]: y[2] for y in YEARS}

SPECS = [("restorative", "Restorative Dentistry", "حشو وتجميل"),
         ("endodontics", "Endodontics", "علاج الجذور"),
         ("orthodontics", "Orthodontics", "تقويم الأسنان"),
         ("prosthodontics", "Prosthodontics", "التركيبات"),
         ("periodontics", "Periodontics", "اللثة"),
         ("oral-surgery", "Oral Surgery", "جراحة الفم"),
         ("implantology", "Implantology", "الزرع"),
         ("general", "General Dentistry", "طب أسنان عام")]
SPEC_AR = {s[0]: s[2] for s in SPECS}

GOVS = ["القاهرة", "الجيزة", "الإسكندرية", "الدقهلية", "البحر الأحمر", "البحيرة", "الفيوم",
        "الغربية", "الإسماعيلية", "المنوفية", "المنيا", "القليوبية", "الوادي الجديد", "السويس",
        "أسوان", "أسيوط", "بني سويف", "بورسعيد", "دمياط", "الشرقية", "جنوب سيناء",
        "كفر الشيخ", "مطروح", "الأقصر", "قنا", "شمال سيناء", "سوهاج"]

BRANCHES = [
    ("فرع دمياط", "دمياط", "31.4165,31.8133"),
    ("فرع كفر الشيخ", "كفر الشيخ", "31.1107,30.9388"),
]

BRANDS = {}
for p in PRODUCTS:
    if p['brand']:
        BRANDS[p['brand']] = BRANDS.get(p['brand'], 0) + 1

CAT_COUNT = {}
for p in PRODUCTS:
    for c in p['cats']:
        CAT_COUNT[c] = CAT_COUNT.get(c, 0) + 1

N_PRODUCTS = len(PRODUCTS)
N_BRANDS = len(BRANDS)
N_CATS = len([c for c in CATS if CAT_COUNT.get(c[0])])
N_INSTOCK = len([p for p in PRODUCTS if p['in_stock']])
PRICE_MAX = max(p['price'] for p in PRODUCTS)

def money(n):
    return 'EGP ' + format(int(round(n)), ',')

def e(s):
    return html.escape(str(s or ''), quote=True)

def norm(s):
    s = (s or '').lower()
    s = re.sub(r'[\u064B-\u0652\u0670\u0640]', '', s)
    for a, b in [('أ', 'ا'), ('إ', 'ا'), ('آ', 'ا'), ('ٱ', 'ا'), ('ى', 'ي'), ('ة', 'ه')]:
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()

def p_url(p):
    return 'product/%s.html' % p['file']

def p_search(p):
    parts = [p['name'], p['brand'] or '', CAT_EN.get(p['cat'] or '', ''), CAT_AR.get(p['cat'] or '', ''),
             p['slug'].replace('-', ' '), p['name_ar'] or '']
    if p['variants']:
        parts += [v['label'] for v in p['variants'][:6]]
    return norm(' '.join(parts))

def disc(p):
    c = p['compare'] or 0
    if c and c > p['price']:
        return int(round((1 - p['price'] / c) * 100))
    return 0

# ---------------------------------------------------------------- layout
NAV = [("index.html", "الرئيسية", "home"),
       ("shop.html", "المتجر", "shop"),
       ("students.html", "للطلبة", "students"),
       ("dentists.html", "للأطباء", "dentists"),
       ("offers.html", "العروض", "offers"),
       ("about.html", "عننا", "about"),
       ("contact.html", "تواصل", "contact")]

def head(title, desc, root='', css=''):
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#021c38">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/css/style.css?v=15">
<link rel="stylesheet" href="{root}assets/css/motion.css?v=15">
<link rel="stylesheet" href="{root}assets/css/theme.css?v=15">
<script>document.documentElement.classList.add("motion");setTimeout(function(){{if(!window.__edsMotion)document.documentElement.classList.add("motion-off")}},3000);</script>
<script src="{root}assets/js/config.js?v=15"></script>
{css}
</head>
<body>"""

def strip_bar(root=''):
    return f"""<div class="strip"><div class="wrap">
  <div class="r">
    <span><i class="dot"></i>توصيل لكل ٢٧ محافظة</span>
    <span>استلام من فرع دمياط أو كفر الشيخ</span>
  </div>
  <div class="r"><a href="{root}shipping.html">الشحن والاستبدال</a><a href="{root}track.html">تتبّع أوردر</a></div>
</div></div>"""

def header(active='', root=''):
    on = ' class="on"'
    links = ''.join(
        '<a href="%s%s"%s>%s</a>' % (root, href, on if key == active else '', label)
        for href, label, key in NAV)
    return f"""{strip_bar(root)}
<header class="head"><div class="wrap">
  <a class="logo" href="{root}index.html" aria-label="EDS — الإسراء">
    <span class="mark">E<i>D</i>S</span>
    <span><b>الإسراء</b><span>Al Esraa Dental Store</span></span>
  </a>
  <nav class="nav">{links}</nav>
  <div class="spacer"></div>
  <form class="hsearch" data-search role="search">
    <input type="search" name="q" placeholder="دوّر على منتج أو براند…" aria-label="بحث">
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.2-3.2"/></svg>
  </form>
  <a class="iconbtn" href="{root}cart.html" aria-label="السلة">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M6 6h15l-1.5 9h-12z"/><path d="M6 6 5 3H2"/><circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/></svg>
    <span class="badge" data-cart-count hidden>0</span>
  </a>
  <button class="iconbtn burger" id="burger" aria-label="القائمة">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
  </button>
</div></header>
<div class="drawer" id="drawer">
  <nav>
    <button class="x" data-close-drawer aria-label="إغلاق">×</button>
    <form class="searchmini" data-search role="search"><input type="search" name="q" placeholder="دوّر على منتج…" aria-label="بحث"></form>
    {''.join(f'<a href="{root}{href}">{label}</a>' for href, label, key in NAV)}
    <a href="{root}cart.html">السلة</a>
    <a href="{root}track.html">تتبّع أوردر</a>
  </nav>
</div>"""

def footer(root=''):
    return f"""<footer class="foot"><div class="watermark">EDS</div><div class="wrap">
  <div class="fgrid">
    <div class="about">
      <a class="logo" href="{root}index.html"><span class="mark">E<i>D</i>S</span><span><b>الإسراء</b><span>Al Esraa Dental Store</span></span></a>
      <p style="margin-top:14px">مستلزمات وأجهزة طب الأسنان للطلبة والأطباء في كل محافظات مصر. أسعار وكميات من المخزون الفعلي، وتوصيل لكل ٢٧ محافظة.</p>
    </div>
    <div><h4>الطلبة</h4><ul>
      {''.join(f'<li><a href="{root}shop.html?year={y[0]}">{y[2]}</a></li>' for y in YEARS)}
    </ul></div>
    <div><h4>المتجر</h4><ul>
      <li><a href="{root}shop.html">كل المنتجات</a></li>
      <li><a href="{root}shop.html?sort=newest">وصل حديثًا</a></li>
      <li><a href="{root}offers.html">العروض</a></li>
      <li><a href="{root}brands.html">البراندات</a></li>
      <li><a href="{root}cart.html">السلة</a></li>
    </ul></div>
    <div><h4>المتجر والفرعين</h4><ul>
      <li><a href="{root}about.html">عن EDS</a></li>
      <li><a href="{root}branches.html">الفروع</a></li>
      <li><a href="{root}contact.html">تواصل معنا</a></li>
      <li><a href="{root}faq.html">أسئلة شائعة</a></li>
      <li><a href="{root}shipping.html">الشحن والاستبدال</a></li>
      <li><a href="{root}track.html">تتبّع أوردر</a></li>
    </ul></div>
  </div>
  <div class="bottom">
    <span>© <span id="yr">2026</span> Al Esraa Dental Store — EDS. كل الحقوق محفوظة.</span>
    <span>فرعين: دمياط · كفر الشيخ</span>
  </div>
</div></footer>
<script src="{root}assets/js/app.js?v=15"></script>
<script src="{root}assets/js/motion.js?v=15"></script>
</body></html>"""

def card(p, root=''):
    off = disc(p)
    tags = ''
    if not p['in_stock']:
        tags = '<span class="tag out">خلص</span>'
    elif off:
        tags = '<span class="tag sale" dir="ltr">−%d%%</span>' % off
    elif p['new']:
        tags = '<span class="tag">جديد</span>'
    img = (root + p['imgs'][0]) if p['imgs'] else (root + 'img/site/placeholder.svg')
    price = ('<span class="from">من</span> ' if p['variants'] else '') + money(p['price'])
    was = ('<span class="was">%s</span>' % money(p['compare'])) if (p['compare'] and p['compare'] > p['price']) else ''
    add = ('<button class="add" data-add>أضف للسلة</button>' if p['in_stock']
           else '<button class="add" disabled>خلص من المخزن</button>')
    if p['variants'] and p['in_stock']:
        add = '<button class="add" data-add>اختار واضف</button>'
    return f"""<article class="card" data-slug="{e(p['slug'])}" data-href="{root}{p_url(p)}"
  data-name-raw="{e(p['name'])}" data-brand-raw="{e(p['brand'])}" data-img="{e(p['imgs'][0] if p['imgs'] else '')}"
  data-price="{p['price']}" data-off="{1 if off else 0}" data-offpct="{off}" data-order="{p['idx']}"
  data-stock="{1 if p['in_stock'] else 0}" data-cat="{e(','.join(p['cats']))}" data-brand="{e(p['brand_slug'] or '')}"
  data-aud="{'student' if p['audience'] == 'student' else ('both' if p['audience'] == 'unassigned' else 'dentist')}"
  data-years="{e(','.join(p['years']))}" data-specs="{e(','.join(p['specialties']))}"
  data-created="{e((p['created'] or '')[:10])}" data-best="{1 if p['best'] else 0}"
  data-variants="{1 if p['variants'] else 0}" data-search="{e(p_search(p))}">
  <div class="thumb"><a href="{root}{p_url(p)}" aria-label="{e(p['name'])}"><img loading="lazy" src="{img}" alt="{e(p['name'])}"></a>{tags}</div>
  <div class="body">
    <span class="brand">{e(p['brand'] or CAT_AR.get(p['cat'] or '', ''))}</span>
    <h3><a href="{root}{p_url(p)}">{e(p['name'])}</a></h3>
    <div class="prices"><span class="price">{price}</span>{was}</div>
    {add}
  </div>
</article>"""

def grid(items, root='', cls='grid'):
    return f'<div class="{cls}">' + ''.join(card(p, root) for p in items) + '</div>'

def write(path, content):
    full = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True) if os.path.dirname(full) else None
    with open(full, 'w', encoding='utf-8') as f:
        f.write(content)
    return full
