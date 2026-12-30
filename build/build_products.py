# -*- coding: utf-8 -*-
"""Product detail pages."""
import json
from build_lib import *

def related(p, n=4):
    pool = [x for x in PRODUCTS if x['slug'] != p['slug']]
    same = [x for x in pool if p['cat'] and x['cat'] == p['cat']]
    same.sort(key=lambda x: (0 if x['in_stock'] else 1, x['idx']))
    if len(same) < n and p['brand']:
        extra = [x for x in pool if x['brand'] == p['brand'] and x not in same]
        extra.sort(key=lambda x: (0 if x['in_stock'] else 1, x['idx']))
        same += extra
    return same[:n]

def clean_desc(desc, name):
    d = (desc or '').strip()
    for pre in ('✦ الوصف التفصيلي:', 'الوصف التفصيلي:', '✦', 'Description:', 'Description'):
        if d.startswith(pre):
            d = d[len(pre):].strip(' :\u200f')
    low = d.lower()
    nm = (name or '').lower().strip()
    # drop leading sentences that only repeat the product/brand name
    brand = (name or '').split()[0].lower() if name else ''
    for _ in range(3):
        head, sep, rest = d.partition('. ')
        hl = head.lower()
        if sep and len(head) < 130 and (nm in hl or (brand and brand in hl and hl.count(brand) >= 2)):
            d = rest.strip()
            low = d.lower()
        else:
            break
    if nm and nm in low[:260]:
        last = low.rfind(nm, 0, 300)
        if last != -1:
            d = d[last + len(nm):].lstrip(' -–—:.,،')
    return d.strip()

def has_ar(s):
    return any('\u0600' <= ch <= '\u06ff' for ch in (s or ''))

def build_product(p):
    root = '../'
    off = disc(p)
    imgs = p['imgs'] or ['img/site/placeholder.svg']
    thumbs = ''
    if len(imgs) > 1:
        thumbs = '<div class="gthumbs">' + ''.join(
            f'<button data-thumb="{root}{u}" class="{"on" if i == 0 else ""}" aria-label="صورة {i+1}"><img src="{root}{u}" alt=""></button>'
            for i, u in enumerate(imgs[:4])) + '</div>'

    var_block = ''
    if p['variants']:
        var_block = '<div class="optblock"><span class="lbl">اختار %s</span><div class="optlist">%s</div></div>' % (
            e(p['options'][0] if p['options'] else 'الاختيار'),
            ''.join(f'<button data-variant="{e(v["id"])}" class="{"on" if i == 0 else ""}">{e(v["label"])}</button>'
                    for i, v in enumerate(p['variants'][:14])))
        if len(p['variants']) > 14:
            var_block += '<p class="small muted" style="margin-top:6px">فيه %d اختيار كمان — كلمنا لو محتاج واحد مش موجود.</p>' % (len(p['variants']) - 14)

    price_html = money(p['price'])
    was_html = ('<span class="was" id="p-was">%s</span>' % money(p['compare'])) if (p['compare'] and p['compare'] > p['price']) else '<span class="was" id="p-was" hidden></span>'
    off_html = ('<span class="off" id="p-off" dir="ltr">−%d%%</span>' % off) if off else '<span class="off" id="p-off" hidden></span>'

    stock = ('<span class="stock"><i></i>متوفر</span>' if p['in_stock']
             else '<span class="stock out"><i></i>خلص من المخزن — كلمنا تعرف إمتى يرجع</span>')

    desc = ''
    dtext = clean_desc(p['desc'], p['name'])
    if dtext:
        ddir = '' if has_ar(dtext) else ' dir="ltr" style="text-align:left"'
        desc = f'<div class="desc"><h2>الوصف</h2><p{ddir}>{e(dtext)}</p></div>'
    specs = ''
    if p['specs']:
        rows = ''.join(f'<tr><td>{e(s.get("name") or s.get("key") or "")}</td><td>{e(s.get("value") or "")}</td></tr>'
                       for s in p['specs'] if isinstance(s, dict))
        if rows:
            specs = f'<div class="specs"><table><tbody>{rows}</tbody></table></div>'

    variants_json = json.dumps({p['slug']: p['variants']}, ensure_ascii=False)
    cat_link = (f'<span>›</span><a href="{root}category/{p["cat"]}.html">{e(CAT_AR[p["cat"]])}</a>' if p['cat']
                else '')

    body = f"""{header('', root)}
<div class="wrap">
  <div class="breadcrumbs"><a href="{root}index.html">الرئيسية</a><span>›</span><a href="{root}shop.html">المتجر</a>{cat_link}<span>›</span><span>{e(p['name'])}</span></div>
  <div class="pdp" data-pdp="{e(p['slug'])}" data-name="{e(p['name'])}" data-brand="{e(p['brand'] or '')}"
       data-price="{p['price']}" data-compare="{p['compare'] or 0}" data-img="{root}{imgs[0]}">
    <div class="gallery">
      <div class="gmain"><img id="g-main" src="{root}{imgs[0]}" alt="{e(p['name'])}"></div>
      {thumbs}
    </div>
    <div class="pinfo">
      {f'<span class="brandpill">{e(p["brand"])}</span>' if p['brand'] else ''}
      <h1>{e(p['name'])}</h1>
      <div class="pricebar"><span class="price" id="p-price">{price_html}</span>{was_html}{off_html}</div>
      {stock}
      {var_block}
      <div class="qtyrow">
        <div class="stepper">
          <button data-qty="-1" aria-label="تقليل">−</button>
          <input id="p-qty" value="1" inputmode="numeric" aria-label="الكمية">
          <button data-qty="+" aria-label="زيادة">+</button>
        </div>
        <span class="small muted">الكمية</span>
      </div>
      <div class="buyrow">
        <button class="btn" id="p-add" {'disabled' if not p['in_stock'] else ''}>أضف للسلة</button>
        <button class="btn teal" id="p-buy" {'disabled' if not p['in_stock'] else ''}>اشتري الآن</button>
      </div>
      <a class="btn ghost block" id="p-wa" data-name="{e(p['name'])}" hidden target="_blank" rel="noopener" style="margin-top:10px">اسأل عن المنتج على واتساب</a>
      <div class="trust">
        <div><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 7h11v10H3z"/><path d="M14 10h4l3 3v4h-7z"/><circle cx="7" cy="18" r="1.6"/><circle cx="17" cy="18" r="1.6"/></svg>
          <span><b>توصيل لكل ٢٧ محافظة</b>الشحن بيتأكد معاك بالتليفون قبل ما يتحرك الأوردر.</span></div>
        <div><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3 4 6v6c0 5 3.4 8 8 9 4.6-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/></svg>
          <span><b>أسعار وكميات من المخزون</b>اللي مكتوب على الموقع هو اللي على الرف.</span></div>
        <div><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21s7-5.6 7-11a7 7 0 1 0-14 0c0 5.4 7 11 7 11Z"/><circle cx="12" cy="10" r="2.6"/></svg>
          <span><b>استلام من الفرع</b>دمياط أو كفر الشيخ — من غير شحن.</span></div>
      </div>
    </div>
  </div>
  {desc}
  {specs}
</div>
<section class="sec tight"><div class="wrap">
  <div class="sec-head"><div><div class="kick">من نفس القسم</div><h2>ممكن تحتاج كمان</h2></div>
  <a class="more" href="{root}shop.html">كل المنتجات ←</a></div>
  {grid(related(p), root)}
</div></section>
<script>window.EDS_VARIANTS = {variants_json};</script>
{footer(root)}"""

    write('product/%s.html' % p['file'], head(
        '%s — EDS' % p['name'],
        '%s من %s — %s. متوفر في الإسراء EDS مع توصيل لكل محافظات مصر.' % (p['name'], p['brand'] or 'EDS', CAT_AR.get(p['cat'] or '', 'مستلزمات طب الأسنان')),
        root) + body)

def build_all():
    for p in PRODUCTS:
        build_product(p)
    return len(PRODUCTS)

if __name__ == '__main__':
    print('products built:', build_all())
