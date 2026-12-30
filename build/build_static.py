# -*- coding: utf-8 -*-
"""Cart, checkout, order, track and the content pages."""
from build_lib import *

def build_cart():
    root = ''
    body = f"""{header('', root)}
<div class="wrap">
  <div class="page-head"><h1>السلة</h1><p>راجع اللي مختاره قبل ما تكمل.</p></div>
  <div id="cart-empty" class="empty" hidden>
    <h3>السلة فاضية</h3>
    <p>ابدأ من قسم أو من قائمة فرقتك، وأي حاجة تضيفها هتلاقيها هنا حتى لو قفلت الصفحة.</p>
    <a class="btn" href="{root}shop.html">اتفرج على المتجر</a>
  </div>
  <div class="cartgrid" id="cart-body">
    <div>
      <div class="cartlist" id="cart-lines"></div>
      <a class="btn ghost sm" href="{root}shop.html" style="margin-top:14px">كمّل تسوق</a>
    </div>
    <aside class="summary">
      <h2>ملخص الأوردر</h2>
      <dl>
        <div><dt>عدد القطع</dt><dd id="sum-count">0</dd></div>
        <div><dt>الإجمالي قبل الشحن</dt><dd id="sum-sub">EGP 0</dd></div>
        <div><dt>الشحن</dt><dd class="small muted" style="font-weight:500">يتأكد بالتليفون</dd></div>
        <div class="tot"><dt>الإجمالي</dt><dd id="sum-total">EGP 0</dd></div>
      </dl>
      <a class="btn block" href="{root}checkout.html">إتمام الشراء</a>
      <p class="note">الشحن بيتحدد حسب المحافظة، وبنأكده معاك بالتليفون قبل ما الأوردر يتحرك. الاستلام من فرع دمياط أو كفر الشيخ من غير شحن.</p>
    </aside>
  </div>
</div>
{footer(root)}"""
    write('cart.html', head('السلة — EDS', 'سلة المشتريات في الإسراء EDS.', root) + body)

def build_checkout():
    root = ''
    govs = ''.join(f'<option value="{e(g)}">{e(g)}</option>' for g in GOVS)
    branches = ''.join(f'<option value="{e(b[0])}">{e(b[0])} — {e(b[1])}</option>' for b in BRANCHES)
    body = f"""{header('', root)}
<div class="wrap">
  <div class="page-head"><h1>إتمام الشراء</h1><p>املأ بياناتك، وهنكلمك على الرقم اللي تكتبه لتأكيد الأوردر والشحن.</p></div>
  <div id="co-guard" class="empty" hidden>
    <h3>السلة فاضية</h3><p>مش هينفع تكمل من غير منتجات. اختار اللي محتاجه الأول.</p>
    <a class="btn" href="{root}shop.html">روح للمتجر</a>
  </div>
  <form class="cogrid" id="checkout-form" novalidate>
    <div>
      <div class="panel">
        <h2><span>١</span> بياناتك</h2>
        <div class="frow">
          <div class="field" id="w-name"><label for="f-name">الاسم بالكامل <i>*</i></label>
            <input id="f-name" name="name" autocomplete="name" placeholder="مثال: أحمد محمود">
            <div class="err">اكتب اسمك بالكامل</div></div>
          <div class="field" id="w-phone"><label for="f-phone">رقم الموبايل <i>*</i></label>
            <input id="f-phone" name="phone" type="tel" inputmode="numeric" autocomplete="tel" maxlength="11" placeholder="01xxxxxxxxx" dir="ltr">
            <div class="hint">١١ رقم — يبدأ بـ 010 أو 011 أو 012 أو 015.</div>
            <div class="err">الرقم مش مظبوط</div></div>
        </div>
        <div class="field" id="w-email"><label for="f-email">الإيميل (اختياري)</label>
          <input id="f-email" name="email" type="email" autocomplete="email" placeholder="name@example.com" dir="ltr">
          <div class="err">الإيميل مش مظبوط</div></div>
      </div>

      <div class="panel">
        <h2><span>٢</span> التوصيل</h2>
        <label class="radio"><input type="radio" name="delivery" value="delivery" checked>
          <span><b>توصيل للعنوان</b><span>بنشحن لكل ٢٧ محافظة، والشحن بيتأكد معاك بالتليفون.</span></span></label>
        <label class="radio"><input type="radio" name="delivery" value="pickup">
          <span><b>استلام من الفرع</b><span>من غير شحن — من فرع دمياط أو كفر الشيخ.</span></span></label>
        <div id="pickup-block" hidden style="margin-bottom:14px">
          <div class="field"><label for="f-branch">الفرع</label><select id="f-branch">{branches}</select></div>
        </div>
        <div class="frow">
          <div class="field" id="w-gov"><label for="f-gov">المحافظة <i>*</i></label>
            <select id="f-gov" name="governorate"><option value="">اختار المحافظة</option>{govs}</select>
            <div class="err">اختار المحافظة</div></div>
          <div class="field" id="w-city"><label for="f-city">المدينة / المنطقة <i>*</i></label>
            <input id="f-city" name="city" placeholder="مثال: المنصورة — طلخا">
            <div class="err">اكتب المدينة أو المنطقة</div></div>
        </div>
        <div class="field" id="w-addr"><label for="f-addr">العنوان بالتفصيل <i>*</i></label>
          <input id="f-addr" name="address" placeholder="شارع، رقم العمارة، الدور، علامة مميزة">
          <div class="err">اكتب العنوان بالتفصيل</div></div>
        <div class="field"><label for="f-notes">ملاحظات (اختياري)</label>
          <textarea id="f-notes" name="notes" placeholder="أي حاجة تخص الأوردر أو التوصيل"></textarea></div>
      </div>

      <div class="panel">
        <h2><span>٣</span> الدفع</h2>
        <label class="radio"><input type="radio" name="payment" value="cod" checked>
          <span><b>كاش عند الاستلام</b><span>بتدفع لما الأوردر يوصلك أو تستلمه من الفرع.</span></span></label>
        <label class="radio"><input type="radio" name="payment" value="transfer">
          <span><b>تحويل (إنستاباي / محفظة)</b><span>بنبعتلك تفاصيل التحويل على واتساب بعد ما نأكد الأوردر.</span></span></label>
        <p class="small muted" style="margin-top:6px">مفيش دفع بالكارت على الموقع، ومفيش بيانات كارت بتتسجل هنا.</p>
      </div>
    </div>

    <aside class="summary">
      <h2>ملخص الأوردر</h2>
      <div id="co-lines"></div>
      <dl style="margin-top:14px">
        <div><dt>الإجمالي قبل الشحن</dt><dd id="co-sub">EGP 0</dd></div>
        <div><dt>الشحن</dt><dd id="co-ship">اختار المحافظة</dd></div>
        <div class="tot"><dt>الإجمالي</dt><dd id="co-total">EGP 0</dd></div>
      </dl>
      <button class="btn block" type="submit">تأكيد الأوردر</button>
      <p class="note">بعد التأكيد هيظهرلك رقم الأوردر وتفاصيله، وتقدر تبعته للمتجر أو ترجعله في أي وقت من «تتبّع أوردر».</p>
    </aside>
  </form>
</div>
{footer(root)}"""
    write('checkout.html', head('إتمام الشراء — EDS', 'أكمل أوردرك في الإسراء EDS: توصيل لكل المحافظات أو استلام من الفرع.', root) + body)

def build_order():
    root = ''
    body = f"""{header('', root)}
<div class="wrap"><div class="confirm" id="order-root">
  <div id="order-missing" class="empty" hidden>
    <h3>مفيش أوردر بالرقم ده على الجهاز</h3>
    <p>أرقام الأوردرات بتتحفظ على نفس الجهاز اللي اتعمل عليه الأوردر. تقدر تدوّر برقم الأوردر أو الموبايل من صفحة التتبّع.</p>
    <a class="btn" href="{root}track.html">تتبّع أوردر</a>
  </div>
  <div class="done-card" id="order-card">
    <div class="tick"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg></div>
    <h1>استلمنا أوردرك</h1>
    <div class="num">رقم الأوردر <b class="ltr" id="o-id">—</b></div>
    <div class="done-body">
      <div id="o-lines"></div>
      <dl style="margin-top:14px">
        <div><dt>الاسم</dt><dd id="o-name">—</dd></div>
        <div><dt>الموبايل</dt><dd class="ltr" id="o-phone">—</dd></div>
        <div><dt>التوصيل</dt><dd id="o-deliv">—</dd></div>
        <div><dt>الدفع</dt><dd id="o-pay">—</dd></div>
        <div><dt>التاريخ</dt><dd id="o-when">—</dd></div>
        <div><dt>الإجمالي قبل الشحن</dt><dd id="o-sub">—</dd></div>
        <div><dt>الشحن</dt><dd id="o-ship">—</dd></div>
        <div class="tot" style="display:flex;justify-content:space-between;border-top:1px solid var(--line);padding-top:10px;margin-top:4px"><dt style="font-weight:700">الإجمالي</dt><dd id="o-total" style="font-weight:700">—</dd></div>
      </dl>
      <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:18px">
        <a class="btn teal" id="o-wa" hidden target="_blank" rel="noopener">ابعت الأوردر على واتساب</a>
        <button class="btn" id="o-copy" type="button">انسخ تفاصيل الأوردر</button>
        <a class="btn ghost" href="{root}shop.html">كمّل تسوق</a>
      </div>
      <div class="demo-note">
        <b>ملاحظة مهمة:</b> ده موقع عرض (نسخة استعراضية) — الأوردر بيتحفظ على جهازك وبيظهرلك برقمه، لكن مفيش سيرفر بيوصل الطلبات للمتجر لسه. عشان الأوردر يوصل فعلاً، ابعت التفاصيل للمتجر أو استخدم رقم الفرع.
      </div>
    </div>
  </div>
</div></div>
{footer(root)}"""
    write('order.html', head('تم استلام الأوردر — EDS', 'تفاصيل أوردرك في الإسراء EDS.', root) + body)

def build_track():
    root = ''
    body = f"""{header('', root)}
<div class="wrap">
  <div class="page-head"><h1>تتبّع أوردر</h1><p>اكتب رقم الأوردر (زي EDS-123456) أو رقم الموبايل اللي طلبت بيه.</p></div>
  <section style="padding-block:20px 60px;max-width:720px">
    <form class="panel" id="track-form">
      <div class="field"><label for="track-q">رقم الأوردر أو الموبايل</label>
        <input id="track-q" placeholder="EDS-123456 أو 01xxxxxxxxx" dir="ltr">
        <div class="hint">الأوردرات بتتحفظ على الجهاز اللي اتعملت عليه.</div></div>
      <button class="btn" type="submit">دوّر</button>
    </form>
    <div id="track-results" style="margin-top:18px"></div>
    <div id="track-empty" class="empty" hidden>
      <h3>مفيش أوردر بالرقم ده</h3>
      <p>راجع الرقم، أو ابدأ أوردر جديد من المتجر.</p>
      <a class="btn ghost" href="{root}shop.html">المتجر</a>
    </div>
  </section>
</div>
{footer(root)}"""
    write('track.html', head('تتبّع أوردر — EDS', 'تابع حالة أوردرك في الإسراء EDS.', root) + body)

def build_about():
    root = ''
    body = f"""{header('about', root)}
<div class="wrap">
  <div class="page-head"><h1>عن EDS</h1>
  <p>الإسراء — Al Esraa Dental Store. مستلزمات وأجهزة طب الأسنان للطلبة والأطباء، من فرعين في دمياط وكفر الشيخ.</p></div>
  <section style="padding-block:20px 40px;max-width:860px">
    <div class="prose">
      <p>بنشتغل مع طلبة كليات طب الأسنان والأطباء في العيادات. الفكرة بسيطة: كل حاجة تحتاجها تكون موجودة، بسعر واضح، ومتاحة توصل لأي محافظة في مصر.</p>
      <h2>أربع وعود بنلتزم بيها</h2>
      <h3>٠١ — الدقة أولًا</h3>
      <p>بنختار أدوات بحافة وتحمل — نفس اللي تختاره لإيدك، مش أي حاجة بتمشي.</p>
      <h3>٠٢ — مرتّب حسب طريقة دراستك</h3>
      <p>كل فرقة دراسية ليها قائمتها. الطالب بيشتري اللي البراكتيكال بيطلبه بالظبط، مش أكتر.</p>
      <h3>٠٣ — مخزون وأسعار حقيقية</h3>
      <p>اللي بتشوفه على الموقع هو اللي على الرف، وبنفس السعر أونلاين وفي الفرع.</p>
      <h3>٠٤ — توصيل لكل مصر</h3>
      <p>من القاهرة لأسوان — الأوردرات بتتغلف بعناية وبتتشحن لكل المحافظات، والشحن بيتأكد معاك بالتليفون.</p>
    </div>
  </section>
  <section style="padding-block:0 60px">
    <div class="tiles">
      <div class="tile"><div class="n">مسار ٠١</div><b>طلبة</b><p>{N_CATS} قسم على ٥ فرق دراسية — قوائم جاهزة سنة بسنة.</p><a class="more" style="margin-top:10px;display:inline-block" href="{root}students.html">شوف قوائم الطلبة ←</a></div>
      <div class="tile"><div class="n">مسار ٠٢</div><b>أطباء وعيادات</b><p>مستلزمات احترافية مرتبة حسب الشغل: حشو، إندو، تركيبات، تعقيم وأشعة.</p><a class="more" style="margin-top:10px;display:inline-block" href="{root}dentists.html">شوف مستلزمات الأطباء ←</a></div>
    </div>
  </section>
</div>
{footer(root)}"""
    write('about.html', head('عن EDS — الإسراء لمستلزمات الأسنان', 'الإسراء EDS: مستلزمات وأجهزة طب الأسنان للطلبة والأطباء في مصر.', root) + body)

def build_branches():
    root = ''
    cards = ''
    for name, city, coords in BRANCHES:
        lat, lon = coords.split(',')
        cards += f"""<div class="branch">
      <div class="top"><h3>{e(name)}</h3><span>{e(city)}</span></div>
      <div class="bt">
        <p>استلام من الفرع من غير شحن. لو محتاج تشوف منتج قبل الشراء، تقدر تيجي الفرع.</p>
        <a class="btn ghost sm" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&amp;query={lat},{lon}">الاتجاهات على الخريطة</a>
      </div></div>"""
    body = f"""{header('', root)}
<div class="wrap">
  <div class="page-head"><h1>الفروع</h1><p>فرعين — دمياط وكفر الشيخ. الاستلام من الفرع من غير شحن.</p></div>
  <section style="padding-block:20px 60px">
    <div class="branches">{cards}</div>
    <div class="panel" style="margin-top:22px">
      <h2>الاستلام من الفرع إزاي؟</h2>
      <p class="small" style="color:#2b4358;line-height:1.9">في صفحة الدفع اختار «استلام من الفرع» واختار الفرع. مش هيتحسب شحن، وهنكلمك على رقمك لما الأوردر يبقى جاهز للاستلام.</p>
      <a class="btn ghost sm" style="margin-top:12px" href="{root}checkout.html">كمل على الدفع</a>
    </div>
  </section>
</div>
{footer(root)}"""
    write('branches.html', head('الفروع — EDS', 'فروع الإسراء EDS في دمياط وكفر الشيخ.', root) + body)

def build_contact():
    root = ''
    cards = ''
    for name, city, coords in BRANCHES:
        lat, lon = coords.split(',')
        cards += f"""<div class="branch"><div class="top"><h3>{e(name)}</h3><span>{e(city)}</span></div>
      <div class="bt"><a class="btn ghost sm" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&amp;query={lat},{lon}">افتح على الخريطة</a></div></div>"""
    body = f"""{header('contact', root)}
<div class="wrap">
  <div class="page-head"><h1>تواصل معانا</h1><p>عندك سؤال عن منتج، قائمة براكتيكال، أو أوردر؟ إحنا معاك.</p></div>
  <section style="padding-block:20px 60px">
    <div class="tiles">
      <div class="tile"><div class="n">أسرع طريقة</div><b>اطلب من الموقع</b>
        <p>اختار اللي محتاجه وأكمل الأوردر. بتكتب رقم موبايلك، وإحنا بنكلمك عليه لتأكيد الأوردر والشحن.</p>
        <a class="btn sm" style="margin-top:12px" href="{root}shop.html">ابدأ من المتجر</a></div>
      <div class="tile"><div class="n">عندك أوردر</div><b>تابع أو راجع تفاصيله</b>
        <p>برقم الأوردر أو الموبايل تقدر تشوف تفاصيل أوردرك تاني في أي وقت.</p>
        <a class="btn ghost sm" style="margin-top:12px" href="{root}track.html">تتبّع أوردر</a></div>
      <div class="tile"><div class="n">قبل ما تشتري</div><b>اسأل عن منتج</b>
        <p>مش متأكد من مقاس أو نوع؟ راجع صفحة المنتج، ولو لسه محتاج مساعدة اختار «استلام من الفرع» وتعالى نشوفه مع بعض.</p>
        <a class="btn ghost sm" style="margin-top:12px" href="{root}faq.html">الأسئلة الشائعة</a></div>
      <div class="tile" id="wa-card" hidden><div class="n">واتساب</div><b>كلّمنا على واتساب</b>
        <p>ابعتلنا اسم المنتج أو قائمة البراكتيكال وهنرد عليك على نفس الرقم.</p>
        <p class="ltr" id="wa-num" style="font-weight:700;color:var(--navy-950);margin-top:8px;font-size:16px"></p>
        <a class="btn sm" id="wa-link" style="margin-top:12px" target="_blank" rel="noopener">افتح واتساب</a></div>
      <div class="tile"><div class="n">زيارة</div><b>تعالى الفرع</b>
        <p>فرعين في دمياط وكفر الشيخ — تقدر تستلم أوردرك من الفرع من غير شحن.</p>
        <a class="btn ghost sm" style="margin-top:12px" href="{root}branches.html">عناوين الفروع</a></div>
    </div>
    <h2 style="font-size:20px;margin:34px 0 14px;color:var(--navy-950)">الفروع</h2>
    <div class="branches">{cards}</div>
  </section>
</div>
{footer(root)}"""
    write('contact.html', head('تواصل معانا — EDS', 'تواصل مع الإسراء EDS.', root) + body)

def build_faq():
    root = ''
    qa = [
        ("الشحن بيوصل لكل المحافظات؟", "أيوه — بنشحن لكل ٢٧ محافظة في مصر."),
        ("الشحن بكام؟", "الشحن بيتحدد حسب المحافظة، وبنأكده معاك بالتليفون قبل ما الأوردر يتحرك. لو هتستلم من الفرع، مفيش شحن خالص."),
        ("أدفع إزاي؟", "كاش عند الاستلام، أو تحويل (إنستاباي / محفظة) — بنبعتلك تفاصيل التحويل بعد تأكيد الأوردر. مفيش دفع بالكارت على الموقع."),
        ("إمتى بيتم تأكيد الأوردر؟", "بعد ما تبعت الأوردر، بنكلمك على رقم الموبايل اللي كتبته لتأكيد المنتجات والشحن."),
        ("الأسعار والكميات على الموقع حقيقية؟", "أيوه — الأسعار والكميات بتتحدث من المخزون الفعلي، وبنفس السعر أونلاين وفي الفرع."),
        ("عايز أعرف قائمة الفرقة بتاعتي", "ادخل على صفحة «للطلبة» واختار فرقتك، هتلاقي المنتجات المرتبطة بالسنة الدراسية دي."),
        ("ينفع أستلم من الفرع؟", "ينفع. في صفحة الدفع اختار «استلام من الفرع» واختار دمياط أو كفر الشيخ."),
        ("المنتج مش متوفر — أعمل إيه؟", "المنتج اللي مكتوب عليه «خلص من المخزن» مش بيتباع دلوقتي. راجع قسم تاني أو استنى لما يرجع."),
    ]
    items = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in qa)
    body = f"""{header('', root)}
<div class="wrap">
  <div class="page-head"><h1>أسئلة شائعة</h1><p>أكتر حاجات بتتسأل — ولو سؤالك مش هنا، كلمنا من صفحة التواصل.</p></div>
  <section style="padding-block:20px 60px;max-width:820px"><div class="faq">{items}</div></section>
</div>
{footer(root)}"""
    write('faq.html', head('أسئلة شائعة — EDS', 'أسئلة عن الشحن والدفع والاستلام في الإسراء EDS.', root) + body)

def build_shipping():
    root = ''
    body = f"""{header('', root)}
<div class="wrap">
  <div class="page-head"><h1>الشحن والاستبدال</h1><p>كل حاجة عن التوصيل والاستلام من الفرع.</p></div>
  <section style="padding-block:20px 60px;max-width:820px">
    <div class="prose">
      <h2>الشحن</h2>
      <ul>
        <li>بنشحن لكل محافظات مصر — ٢٧ محافظة.</li>
        <li>تكلفة الشحن بتتحدد حسب المحافظة، وبنأكدها معاك بالتليفون قبل ما الأوردر يتحرك.</li>
        <li>بنكلمك على رقم الموبايل اللي بتكتبه في الأوردر لتأكيد المنتجات والعنوان.</li>
      </ul>
      <h2>الاستلام من الفرع</h2>
      <ul>
        <li>ينفع تستلم من فرع دمياط أو فرع كفر الشيخ — من غير أي شحن.</li>
        <li>اختار «استلام من الفرع» في صفحة الدفع واختار الفرع، وهنكلمك لما الأوردر يبقى جاهز.</li>
      </ul>
      <h2>الدفع</h2>
      <ul>
        <li>كاش عند الاستلام.</li>
        <li>أو تحويل (إنستاباي / محفظة) — بنبعتلك التفاصيل بعد تأكيد الأوردر.</li>
        <li>مفيش دفع بالكارت على الموقع، ومفيش بيانات كارت بتتسجل.</li>
      </ul>
      <h2>الاستبدال</h2>
      <p>لو فيه أي مشكلة في منتج وصلك، كلمنا وقت تأكيد الأوردر أو بعد الاستلام على طول وقبل ما تستخدمه، وهنرتب معاك الاستبدال. المنتجات اللي بتتفتح وبتتستخدم (زي المواد والمستهلكات) مش بترجع بعد فتحها إلا لو فيها عيب.</p>
    </div>
  </section>
</div>
{footer(root)}"""
    write('shipping.html', head('الشحن والاستبدال — EDS', 'سياسة الشحن والاستلام والدفع في الإسراء EDS.', root) + body)

def build_404():
    root = ''
    body = f"""{header('', root)}
<div class="wrap"><div class="empty" style="margin-block:60px">
  <h3 style="font-size:44px;color:var(--navy-950)">٤٠٤</h3>
  <h3>الصفحة مش موجودة</h3>
  <p>يمكن اللينك قديم أو الصفحة اتغيرت. جرّب من المتجر أو من الصفحة الرئيسية.</p>
  <div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap"><a class="btn" href="{root}shop.html">المتجر</a><a class="btn ghost" href="{root}index.html">الرئيسية</a></div>
</div></div>
{footer(root)}"""
    write('404.html', head('الصفحة مش موجودة — EDS', 'الصفحة مش موجودة.', root) + body)

def build_all():
    build_cart(); build_checkout(); build_order(); build_track()
    build_about(); build_branches(); build_contact(); build_faq(); build_shipping(); build_404()
