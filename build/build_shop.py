# -*- coding: utf-8 -*-
"""Shop listing, category, offers and brand pages."""
from build_lib import *

def sort_featured(items):
    return sorted(items, key=lambda p: (0 if p['cat'] else 1, 0 if p['in_stock'] else 1, 0 if p['imgs'] else 1, p['idx']))

def filter_sidebar():
    cats = [(c, CAT_AR[c[0]], CAT_COUNT.get(c[0], 0)) for c in CATS if CAT_COUNT.get(c[0])]
    cat_rows = ''.join(
        f'<label><input type="checkbox" data-cat-box="{s}" data-label="{e(ar)}"><span>{e(ar)}</span><span class="n">{n}</span></label>'
        for s, ar, n in cats)
    brands = sorted(BRANDS.items(), key=lambda x: (-x[1], x[0]))
    shown = brands[:10]
    rest = brands[10:]
    brand_rows = ''.join(
        f'<label><input type="checkbox" data-brand-box="{e(b.lower().replace(" ", "-"))}"><span>{e(b)}</span><span class="n">{n}</span></label>'
        for b, n in shown)
    rest_rows = ''.join(
        f'<label><input type="checkbox" data-brand-box="{e(b.lower().replace(" ", "-"))}"><span>{e(b)}</span><span class="n">{n}</span></label>'
        for b, n in rest)
    years = ''.join(
        f'<label><input type="checkbox" data-year-box="{s}" data-label="{e(ar)}"><span>{e(ar)}</span><span class="n">{len([p for p in PRODUCTS if s in p["years"]])}</span></label>'
        for s, en, ar in YEARS)
    return f"""<aside class="filters" id="filters">
  <div class="shopbar" style="margin-bottom:12px"><h4 style="margin:0">الفلاتر</h4>
    <button class="btn ghost sm" data-close-filters>قفل</button></div>
  <div class="fgroup">
    <h4>السنة الدراسية</h4>
    {years}
  </div>
  <div class="fgroup">
    <h4>القسم</h4>
    {cat_rows}
  </div>
  <div class="fgroup">
    <h4>البراند</h4>
    {brand_rows}
    <div class="hidden-items">{rest_rows}</div>
    <button class="more" onclick="this.previousElementSibling.style.display='block';this.remove()">كل البراندات ({len(brands)})</button>
  </div>
  <div class="fgroup">
    <h4>السعر (جنيه)</h4>
    <div class="price-row">
      <input id="f-min" type="number" inputmode="numeric" placeholder="من" aria-label="أقل سعر">
      <input id="f-max" type="number" inputmode="numeric" placeholder="لحد" aria-label="أعلى سعر">
    </div>
    <button class="btn ghost sm block" id="f-apply" style="margin-top:10px">طبّق السعر</button>
  </div>
  <div class="fgroup">
    <h4>متاح</h4>
    <label><input type="checkbox" id="f-stock"><span>المتوفر بس</span></label>
    <label><input type="checkbox" id="f-offers"><span>عليها خصم</span></label>
  </div>
</aside>"""

def toolbar():
    return """<div class="shopbar">
  <div class="count">لقينا <b id="shop-count">—</b> <span class="muted small">(إجمالي <span id="shop-total">0</span>)</span></div>
  <div style="display:flex;gap:10px;align-items:center">
    <button class="btn ghost sm only-mobile" id="open-filters" type="button">الفلاتر</button>
    <label class="small muted" for="sort">ترتيب:</label>
    <select id="sort" aria-label="ترتيب">
      <option value="featured">المميز</option>
      <option value="newest">الأحدث</option>
      <option value="best">الأكثر مبيعًا</option>
      <option value="price_asc">السعر: من الأقل</option>
      <option value="price_desc">السعر: من الأعلى</option>
      <option value="discount">أعلى خصم</option>
    </select>
  </div>
</div>
<div class="chips" id="chips"></div>"""

EMPTY = """<div class="empty" id="shop-empty" hidden>
  <h3>مفيش منتجات بالفلتر ده</h3>
  <p>جرّب تشيل فلتر أو تدوّر باسم تاني. البحث بيشتغل عربي وإنجليزي على اسم المنتج والبراند والقسم.</p>
  <a class="btn ghost" href="shop.html">امسح الفلاتر</a>
</div>"""

def build_shop():
    root = ''
    items = sort_featured(PRODUCTS)
    cards = ''.join(card(p, root) for p in items)
    body = f"""{header('shop', root)}
<div class="wrap">
  <div class="page-head">
    <h1>المتجر</h1>
    <p>{N_PRODUCTS} منتج · {N_BRANDS} براند · {N_CATS} قسم — كل الأسعار من المخزون الفعلي.</p>
  </div>
  <div class="shop">
    {filter_sidebar()}
    <section>
      {toolbar()}
      {EMPTY}
      <div class="grid" id="pgrid">{cards}</div>
      <div class="center" id="loadmore" style="margin-top:26px" hidden><button class="btn ghost" id="loadmore-btn">عرض المزيد</button></div>
    </section>
  </div>
</div>
{footer(root)}"""
    write('shop.html', head('المتجر — EDS | الإسراء لمستلزمات الأسنان',
                            'كل مستلزمات وأجهزة طب الأسنان: %d منتج من %d براند. فلتر بالقسم أو السنة الدراسية أو البراند.' % (N_PRODUCTS, N_BRANDS), root) + body)

def build_categories():
    n = 0
    for slug, en, ar in CATS:
        items = [p for p in PRODUCTS if slug in p['cats']]
        if not items:
            continue
        items = sort_featured(items)
        root = '../'
        body = f"""{header('', root)}
<div class="wrap">
  <div class="breadcrumbs"><a href="{root}index.html">الرئيسية</a><span>›</span><a href="{root}shop.html">المتجر</a><span>›</span><span>{e(ar)}</span></div>
  <div class="page-head"><h1>{e(ar)}</h1><p>{e(en)} — {len(items)} منتج.</p></div>
  <section style="padding-block:20px 60px">
    <div class="shopbar"><div class="count">{len(items)} منتج</div>
      <a class="btn ghost sm" href="{root}shop.html?cat={slug}">افتحه في المتجر بالفلاتر</a></div>
    {grid(items, root)}
  </section>
</div>
{footer(root)}"""
        write('category/%s.html' % slug, head('%s — EDS' % ar, '%s: %d منتج من الإسراء EDS.' % (ar, len(items)), root) + body)
        n += 1
    return n

def build_offers():
    root = ''
    items = [p for p in PRODUCTS if disc(p)]
    items.sort(key=lambda p: (-disc(p), p['idx']))
    body = f"""{header('offers', root)}
<div class="wrap">
  <div class="page-head"><h1>العروض</h1><p>أسعار مخفّضة على {len(items)} منتج — لحد ما الكمية تخلص.</p></div>
  <section style="padding-block:20px 60px">
    {grid(items, root)}
  </section>
</div>
{footer(root)}"""
    write('offers.html', head('العروض — EDS', 'خصومات على %d منتج من مستلزمات طب الأسنان في الإسراء EDS.' % len(items), root) + body)

def build_brands():
    root = ''
    brands = sorted(BRANDS.items(), key=lambda x: (-x[1], x[0]))
    cards = ''.join(
        f'<a class="cat" href="{root}shop.html?brand={e(b.lower().replace(" ", "-"))}"><b>{e(b)}</b><span>{n} منتج</span><span class="cnt">اعرض المنتجات</span></a>'
        for b, n in brands)
    body = f"""{header('', root)}
<div class="wrap">
  <div class="page-head"><h1>البراندات</h1><p>{N_BRANDS} براند بنشتغل بيهم — من Woodpecker وEighteeth لـ Ivoclar و3M.</p></div>
  <section style="padding-block:20px 60px"><div class="catgrid">{cards}</div></section>
</div>
{footer(root)}"""
    write('brands.html', head('البراندات — EDS', 'البراندات المتوفرة في الإسراء EDS.', root) + body)
