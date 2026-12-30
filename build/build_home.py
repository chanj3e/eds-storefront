# -*- coding: utf-8 -*-
"""Home, students and dentists pages."""
from build_lib import *
from build_shop import sort_featured

def img_of(p):
    return p['imgs'][0] if p['imgs'] else 'img/site/placeholder.svg'

def build_home():
    root = ''
    pool = [p for p in PRODUCTS if p['in_stock'] and p['imgs'] and p['cat'] and (p['brand'] or p['price'] > 300)]
    feat = sorted(pool, key=lambda p: (-(p['price'] if p['price'] < 6000 else 0), p['idx']))[:4]
    offs = sorted([p for p in PRODUCTS if disc(p) and p['in_stock'] and p['imgs'] and p['cat'] and p['price'] > 150], key=lambda p: (-disc(p), p['idx']))
    offer = offs[0] if offs else feat[0]
    hero_p = next((p for p in PRODUCTS if p['slug'] == 'e-connect-pro-epex-pro-eighteeth' and p['imgs']), None)
    if not hero_p:
        hero_p = next((p for p in PRODUCTS if p['imgs'] and p['price'] > 3000), feat[0])
    cats = [(c[0], CAT_EN[c[0]], CAT_AR[c[0]], CAT_COUNT.get(c[0], 0)) for c in CATS if CAT_COUNT.get(c[0])]
    strip = []
    for slug, en, ar, n in cats[:8]:
        first = next((p for p in PRODUCTS if slug in p['cats'] and p['imgs']), None)
        strip.append((slug, ar, n, img_of(first) if first else 'img/site/placeholder.svg'))
    strip_cards = ''.join(
        f'<a class="ccard" href="{root}category/{s}.html" data-rv><div class="im"><img loading="lazy" src="{root}{im}" alt=""></div>'
        f'<div class="tx">{e(ar)}<span>←</span></div></a>' for s, ar, n, im in strip)

    trust = [("منتجات أصلية", '<path d="M12 3 4 6v6c0 5 3.4 8 8 9 4.6-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>'),
             ("أسعار تنافسية", '<circle cx="12" cy="12" r="8"/><path d="M12 8v8M9.5 10h5M9.5 14h5"/>'),
             ("دعم من متخصصين", '<path d="M4 12a8 8 0 1 1 16 0v4a3 3 0 0 1-3 3h-2"/><rect x="2" y="11" width="4" height="6" rx="2"/><rect x="18" y="11" width="4" height="6" rx="2"/>'),
             ("فرعان في مصر", '<path d="M12 21s7-5.6 7-11a7 7 0 1 0-14 0c0 5.4 7 11 7 11Z"/><circle cx="12" cy="10" r="2.4"/>')]
    trust_html = ''.join(
        f'<div class="it"><span class="ic"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{svg}</svg></span>{e(label)}</div>'
        for label, svg in trust)

    body = f"""{header('home', root)}
<section class="hero-lite"><div class="wrap">
  <div class="grid2">
    <div>
      <span class="badge-pill"><i></i>شريكك الموثوق في مستلزمات الأسنان</span>
      <h1>الدقة تبدأ<br><em>من هنا.</em></h1>
      <p class="sub">مستلزمات وأجهزة طب الأسنان للطلبة والأطباء والعيادات — بأسعار وكميات من المخزون الفعلي، وتوصيل لكل محافظات مصر.</p>
      <div class="cta">
        <a class="btn" href="{root}shop.html">اتفرج على المتجر ←</a>
        <a class="btn soft" href="{root}students.html"><span class="play"><svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg></span>شوف قوائم الطلبة</a>
      </div>
    </div>
    <div class="hero-art">
      <span class="blob"></span>
      <span class="spark"></span>
      <img src="{root}{img_of(hero_p)}" alt="{e(hero_p['name'])}">
    </div>
  </div>
  <div class="count"><span dir="ltr"><b>01</b> / 04</span></div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head" data-rv>
    <div><div class="kick">اختار مسارك</div><h2>تجربة مصممة لكل احتياج</h2></div>
    <a class="more" href="{root}shop.html">كل المتجر ←</a>
  </div>
  <div class="journey">
    <a class="jcard" href="{root}students.html" data-rv>
      <div class="ph"><img loading="lazy" src="{root}img/site/door-students.webp" alt=""></div>
      <div class="tx"><div><h3>للطلبة</h3><p>قوائم الفرقة سنة بسنة</p></div>
        <span class="arrow"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M19 12H5M11 6l-6 6 6 6"/></svg></span></div>
    </a>
    <a class="jcard" href="{root}dentists.html" data-rv>
      <div class="ph"><img loading="lazy" src="{root}img/site/door-dentists.webp" alt=""></div>
      <div class="tx"><div><h3>للأطباء</h3><p>أدوات وأجهزة العيادة</p></div>
        <span class="arrow"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M19 12H5M11 6l-6 6 6 6"/></svg></span></div>
    </a>
    <a class="jcard" href="{root}shop.html?cat=equipment" data-rv>
      <div class="ph"><img loading="lazy" src="{root}img/site/door-clinic.webp" alt=""></div>
      <div class="tx"><div><h3>تجهيز عيادة</h3><p>من الكرسي للمستهلكات</p></div>
        <span class="arrow"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M19 12H5M11 6l-6 6 6 6"/></svg></span></div>
    </a>
  </div>
</div></section>

<section class="sec" style="padding-top:8px"><div class="wrap">
  <div class="sec-head" data-rv>
    <div><div class="kick">تسوق بالقسم</div><h2>كل اللي محتاجه في مكان واحد</h2></div>
    <a class="more" href="{root}shop.html">كل الأقسام ←</a>
  </div>
  <div class="catstrip">{strip_cards}</div>
</div></section>

<section class="sec" style="padding-block:20px 50px"><div class="wrap">
  <div class="offer-band" data-rv>
    <div>
      <span class="k">عروض خاصة</span>
      <h2>خصومات لحد {max([disc(p) for p in offs] or [0])}% على منتجات مختارة</h2>
      <p>{e(offer['name'])} — {money(offer['price'])} بدل {money(offer['compare'])}.</p>
      <a class="btn" href="{root}offers.html">شوف العروض ←</a>
    </div>
    <div class="art"><img loading="lazy" src="{root}{img_of(offer)}" alt="{e(offer['name'])}"></div>
    <div class="dots"><i></i><i></i><i></i></div>
  </div>
</div></section>

<section class="sec" style="padding-top:10px"><div class="wrap">
  <div class="sec-head" data-rv>
    <div><div class="kick">الأكثر طلبًا</div><h2>منتجات بيشتريها الكل</h2></div>
    <a class="more" href="{root}shop.html?sort=best">شوف الكل ←</a>
  </div>
  {grid(feat, root)}
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
  <div class="trust-strip" data-rv>
    <div><h2>ليه EDS؟</h2><p class="small muted" style="margin-top:6px">أكتر من متجر — شريك بتثق فيه.</p></div>
    <div class="items">{trust_html}</div>
  </div>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
  <div class="sec-head" data-rv><div><div class="kick">الفروع</div><h2>تعالى استلم من الفرع</h2>
  <p>فرعين — دمياط وكفر الشيخ. الاستلام من الفرع من غير شحن.</p></div>
  <a class="more" href="{root}branches.html">تفاصيل الفروع ←</a></div>
  <div class="branches">
    <div class="branch" data-rv><div class="top"><h3>فرع دمياط</h3><span>دمياط</span></div>
      <div class="bt"><p>تقدر تستلم أوردرك من الفرع بدل الشحن، وتتفرج على الأدوات بنفسك.</p>
      <a class="btn ghost sm" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&amp;query=31.4165,31.8133">افتح الموقع على الخريطة</a></div></div>
    <div class="branch" data-rv><div class="top"><h3>فرع كفر الشيخ</h3><span>كفر الشيخ</span></div>
      <div class="bt"><p>الفرع التاني — استلام من الفرع، ومساعدة في اختيار القائمة.</p>
      <a class="btn ghost sm" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&amp;query=31.1107,30.9388">افتح الموقع على الخريطة</a></div></div>
  </div>
</div></section>
{footer(root)}"""
    write('index.html', head('EDS — الإسراء لمستلزمات وأجهزة طب الأسنان',
                            'مستلزمات وأجهزة طب الأسنان للطلبة والأطباء: %d منتج من %d براند، توصيل لكل ٢٧ محافظة، فرعين في دمياط وكفر الشيخ.' % (N_PRODUCTS, N_BRANDS), root) + body)

def build_students():
    root = ''
    cards = ''
    for slug, en, ar in YEARS:
        items = [p for p in PRODUCTS if slug in p['years']]
        sub = (f'{len(items)} منتج في قائمة السنة دي' if items else 'لسه مفيش منتجات مضافة للسنة دي')
        cards += f"""<a class="cat" href="{root}shop.html?year={slug}" style="min-height:150px" data-rv>
          <b style="font-size:18px">{e(ar)}</b><span>{sub}</span>
          <span class="cnt">اعرض القائمة</span></a>"""
    year4 = sort_featured([p for p in PRODUCTS if 'fourth-year' in p['years']])[:8]
    body = f"""{header('students', root)}
<div class="wrap">
  <div class="page-head"><h1>للطلبة</h1>
  <p>قائمة كل فرقة لوحدها — بتشتري اللي البراكتيكال بيطلبه بالظبط، مش أكتر.</p></div>
  <section style="padding-block:18px 40px"><div class="catgrid" style="grid-template-columns:repeat(auto-fit,minmax(210px,1fr))">{cards}</div></section>
  <section style="padding-block:10px 60px">
    <div class="sec-head"><div><div class="kick">الفرقة الرابعة</div><h2>أكتر حاجات بتتطلب</h2></div>
    <a class="more" href="{root}shop.html?year=fourth-year">كل قائمة رابعة ←</a></div>
    {grid(year4, root)}
  </section>
</div>
{footer(root)}"""
    write('students.html', head('للطلبة — EDS', 'قوائم الأدوات والمستهلكات لكل فرقة دراسية في كلية طب الأسنان.', root) + body)

def build_dentists():
    root = ''
    spec_cards = ''
    for slug, en, ar in SPECS:
        n = len([p for p in PRODUCTS if slug in p['specialties']])
        if not n:
            continue
        spec_cards += f'<a class="cat" href="{root}shop.html?spec={slug}" data-rv><b>{e(ar)}</b><span>{e(en)}</span><span class="cnt">{n} منتج</span></a>'
    top = sort_featured([p for p in PRODUCTS if p['audience'] != 'student'])[:8]
    body = f"""{header('dentists', root)}
<div class="wrap">
  <div class="page-head"><h1>للأطباء والعيادات</h1>
  <p>مرتّب حسب الشغل اللي بتعمله: هاندبيس وإندو، كومبوزيت وتجميل، تركيبات، تعقيم وأشعة.</p></div>
  <section style="padding-block:18px 40px"><div class="catgrid">{spec_cards}</div></section>
  <section style="padding-block:10px 60px">
    <div class="sec-head"><div><div class="kick">الأجهزة والأدوات</div><h2>مختارين للعيادة</h2></div>
    <a class="more" href="{root}shop.html?aud=dentist">كل مستلزمات الأطباء ←</a></div>
    {grid(top, root)}
  </section>
</div>
{footer(root)}"""
    write('dentists.html', head('للأطباء والعيادات — EDS', 'أدوات وأجهزة ومستهلكات العيادة مرتبة حسب التخصص.', root) + body)
