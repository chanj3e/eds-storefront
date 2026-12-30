/* EDS storefront — cart, filters, product, checkout */
(function () {
  'use strict';

  var CART_KEY = 'eds_cart_v1';
  var ORDERS_KEY = 'eds_orders_v1';
  var SHIP_NOTE = 'الشحن بيتأكد بالتليفون';

  /* ---------- helpers ---------- */
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function money(n) { return 'EGP ' + Number(n || 0).toLocaleString('en-US'); }
  function norm(s) {
    return String(s || '').toLowerCase()
      .replace(/[\u064B-\u0652\u0670\u0640]/g, '')
      .replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه')
      .replace(/ؤ/g, 'و').replace(/ئ/g, 'ي').replace(/\s+/g, ' ')
      .trim();
  }
  function read(key, fallback) {
    try { var v = JSON.parse(localStorage.getItem(key)); return v == null ? fallback : v; }
    catch (e) { return fallback; }
  }
  function write(key, val) {
    try { localStorage.setItem(key, JSON.stringify(val)); } catch (e) {}
  }

  /* ---------- cart ---------- */
  function getCart() { var c = read(CART_KEY, []); return Array.isArray(c) ? c : []; }
  function setCart(c) { write(CART_KEY, c); paintBadge(); }
  function lineKey(it) { return it.slug + '::' + (it.variantId || ''); }

  function addToCart(item) {
    var cart = getCart();
    var k = lineKey(item);
    var found = null;
    for (var i = 0; i < cart.length; i++) if (lineKey(cart[i]) === k) found = cart[i];
    if (found) found.qty = Math.min(99, (found.qty || 1) + (item.qty || 1));
    else cart.push({
      slug: item.slug, name: item.name, price: item.price, img: item.img || '',
      brand: item.brand || '', variantId: item.variantId || '', variantLabel: item.variantLabel || '',
      qty: item.qty || 1
    });
    setCart(cart);
    toast('تمت الإضافة للسلة', 'السلة');
  }

  function cartCount() { return getCart().reduce(function (a, b) { return a + (b.qty || 0); }, 0); }
  function cartSubtotal() { return getCart().reduce(function (a, b) { return a + (b.price || 0) * (b.qty || 0); }, 0); }

  function paintBadge() {
    var n = cartCount();
    $$('[data-cart-count]').forEach(function (el) {
      el.textContent = n;
      if (n > 0) el.removeAttribute('hidden'); else el.setAttribute('hidden', '');
    });
  }

  var toastTimer;
  function toast(msg, href) {
    var t = $('#toast');
    if (!t) {
      t = document.createElement('div');
      t.id = 'toast'; t.className = 'toast';
      t.innerHTML = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg><span></span><a href="cart.html">عرض السلة</a>';
      document.body.appendChild(t);
    }
    $('span', t).textContent = msg;
    t.classList.add('on');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { t.classList.remove('on'); }, 3200);
  }

  /* ---------- add buttons on grids ---------- */
  function wireAddButtons() {
    $$('[data-add]').forEach(function (btn) {
      btn.addEventListener('click', function (e) {
        e.preventDefault();
        var card = btn.closest('[data-slug]');
        if (!card) return;
        if (card.getAttribute('data-variants') === '1') {
          location.href = card.getAttribute('data-href');
          return;
        }
        addToCart({
          slug: card.getAttribute('data-slug'),
          name: card.getAttribute('data-name-raw'),
          price: Number(card.getAttribute('data-price')),
          img: card.getAttribute('data-img'),
          brand: card.getAttribute('data-brand-raw'),
          qty: 1
        });
      });
    });
  }

  /* ---------- product page ---------- */
  function initProduct() {
    var root = $('[data-pdp]');
    if (!root) return;
    var slug = root.getAttribute('data-pdp');
    var name = root.getAttribute('data-name');
    var brand = root.getAttribute('data-brand') || '';
    var basePrice = Number(root.getAttribute('data-price'));
    var baseCompare = Number(root.getAttribute('data-compare') || 0);
    var baseImg = root.getAttribute('data-img');
    var variants = (window.EDS_VARIANTS && window.EDS_VARIANTS[slug]) || [];
    var chosen = variants.length ? variants[0] : null;
    var qty = 1;

    function paintPrice() {
      var p = chosen ? Number(chosen.price || basePrice) : basePrice;
      var c = chosen ? Number(chosen.compare || 0) : baseCompare;
      var pe = $('#p-price'), we = $('#p-was'), oe = $('#p-off');
      if (pe) pe.textContent = money(p);
      if (we) { if (c > p) { we.textContent = money(c); we.hidden = false; } else { we.hidden = true; } }
      if (oe) { if (c > p) { oe.textContent = '−' + Math.round((1 - p / c) * 100) + '%'; oe.hidden = false; } else { oe.hidden = true; } }
      var img = chosen && chosen.img ? chosen.img : baseImg;
      var main = $('#g-main');
      if (main && img && main.getAttribute('src') !== img) main.src = img;
    }

    $$('[data-variant]').forEach(function (b) {
      b.addEventListener('click', function () {
        var id = b.getAttribute('data-variant');
        chosen = null;
        for (var i = 0; i < variants.length; i++) if (variants[i].id === id) chosen = variants[i];
        $$('[data-variant]').forEach(function (x) { x.classList.toggle('on', x === b); });
        paintPrice();
      });
    });

    var qin = $('#p-qty');
    function setQty(v) {
      qty = Math.max(1, Math.min(99, v));
      if (qin) qin.value = qty;
    }
    $$('[data-qty]').forEach(function (b) {
      b.addEventListener('click', function () {
        setQty(qty + (b.getAttribute('data-qty') === '+' ? 1 : -1));
      });
    });
    if (qin) qin.addEventListener('change', function () { setQty(parseInt(qin.value, 10) || 1); });

    var add = $('#p-add');
    if (add) add.addEventListener('click', function () {
      addToCart({
        slug: slug, name: name, brand: brand,
        price: chosen ? Number(chosen.price || basePrice) : basePrice,
        img: chosen && chosen.img ? chosen.img : baseImg,
        variantId: chosen ? chosen.id : '',
        variantLabel: chosen ? chosen.label : '',
        qty: qty
      });
    });

    var buy = $('#p-buy');
    if (buy) buy.addEventListener('click', function () {
      add.click();
      location.href = 'checkout.html';
    });

    $$('[data-thumb]').forEach(function (b) {
      b.addEventListener('click', function () {
        var src = b.getAttribute('data-thumb');
        var main = $('#g-main');
        if (main) main.src = src;
        $$('[data-thumb]').forEach(function (x) { x.classList.toggle('on', x === b); });
      });
    });

    paintPrice();
  }

  /* ---------- shop listing ---------- */
  function initShop() {
    var grid = $('#pgrid');
    if (!grid) return;
    var cards = $$('.card', grid);
    var params = new URLSearchParams(location.search);
    var state = {
      q: params.get('q') || '',
      cat: (params.get('cat') || '').split(',').filter(Boolean),
      brand: (params.get('brand') || '').split(',').filter(Boolean),
      aud: params.get('aud') || '',
      year: params.get('year') || '',
      spec: params.get('spec') || '',
      stock: params.get('stock') === '1',
      min: params.get('min') || '',
      max: params.get('max') || '',
      sort: params.get('sort') || 'featured',
      offers: params.get('offers') === '1',
      page: 1,
      per: 24
    };

    var qin = $('#shop-q');
    if (qin) qin.value = state.q;

    function matches(card) {
      if (state.q) {
        var hay = card.getAttribute('data-search') || '';
        var words = norm(state.q).split(' ').filter(Boolean);
        for (var i = 0; i < words.length; i++) if (hay.indexOf(words[i]) === -1) return false;
      }
      if (state.cat.length) {
        var cc = (card.getAttribute('data-cat') || '').split(',');
        var hit = false;
        for (var i2 = 0; i2 < state.cat.length; i2++) if (cc.indexOf(state.cat[i2]) !== -1) hit = true;
        if (!hit) return false;
      }
      if (state.brand.length && state.brand.indexOf(card.getAttribute('data-brand')) === -1) return false;
      if (state.aud && card.getAttribute('data-aud') !== state.aud && card.getAttribute('data-aud') !== 'both') return false;
      if (state.year && (card.getAttribute('data-years') || '').indexOf(state.year) === -1) return false;
      if (state.spec && (card.getAttribute('data-specs') || '').indexOf(state.spec) === -1) return false;
      if (state.stock && card.getAttribute('data-stock') !== '1') return false;
      if (state.offers && card.getAttribute('data-off') !== '1') return false;
      var p = Number(card.getAttribute('data-price'));
      if (state.min && p < Number(state.min)) return false;
      if (state.max && p > Number(state.max)) return false;
      return true;
    }

    function sortCards(list) {
      var s = state.sort;
      list.sort(function (a, b) {
        var pa = Number(a.getAttribute('data-price')), pb = Number(b.getAttribute('data-price'));
        if (s === 'price_asc') return pa - pb;
        if (s === 'price_desc') return pb - pa;
        if (s === 'newest') return (b.getAttribute('data-created') || '').localeCompare(a.getAttribute('data-created') || '');
        if (s === 'discount') return Number(b.getAttribute('data-offpct') || 0) - Number(a.getAttribute('data-offpct') || 0);
        if (s === 'best') return Number(b.getAttribute('data-best') || 0) - Number(a.getAttribute('data-best') || 0);
        return Number(a.getAttribute('data-order') || 0) - Number(b.getAttribute('data-order') || 0);
      });
      return list;
    }

    function render() {
      var shown = sortCards(cards.filter(matches));
      var limit = state.page * state.per;
      cards.forEach(function (c) { c.hidden = true; });
      shown.slice(0, limit).forEach(function (c) { c.hidden = false; grid.appendChild(c); });
      var cnt = $('#shop-count');
      if (cnt) cnt.textContent = shown.length === 0 ? 'مفيش نتايج' : (shown.length === 1 ? 'منتج واحد' : shown.length + ' منتج');
      var empty = $('#shop-empty');
      if (empty) empty.hidden = shown.length !== 0;
      var more = $('#loadmore');
      if (more) more.hidden = shown.length <= limit;
      paintChips(shown.length);
      syncUrl();
    }

    function paintChips(n) {
      var box = $('#chips');
      if (!box) return;
      var out = [];
      if (state.q) out.push(['q', 'بحث: ' + state.q]);
      state.cat.forEach(function (c) {
        var el = $('[data-cat-box="' + c + '"]');
        out.push(['cat:' + c, el ? el.getAttribute('data-label') : c]);
      });
      state.brand.forEach(function (b) { out.push(['brand:' + b, b]); });
      if (state.aud) out.push(['aud', state.aud === 'student' ? 'طلبة' : 'أطباء']);
      if (state.year) out.push(['year', ($('[data-year-box="' + state.year + '"]') || {}).getAttribute ? $('[data-year-box="' + state.year + '"]').getAttribute('data-label') : state.year]);
      if (state.spec) out.push(['spec', ($('[data-spec-box="' + state.spec + '"]') || {}).getAttribute ? $('[data-spec-box="' + state.spec + '"]').getAttribute('data-label') : state.spec]);
      if (state.stock) out.push(['stock', 'المتوفر بس']);
      if (state.offers) out.push(['offers', 'عليها خصم']);
      if (state.min) out.push(['min', 'من ' + state.min]);
      if (state.max) out.push(['max', 'لحد ' + state.max]);
      box.innerHTML = '';
      out.forEach(function (pair) {
        var b = document.createElement('button');
        b.className = 'chip';
        b.innerHTML = '<b></b><span aria-hidden="true">×</span>';
        b.querySelector('b').textContent = pair[1];
        b.addEventListener('click', function () { clearOne(pair[0]); });
        box.appendChild(b);
      });
      if (out.length) {
        var cl = document.createElement('button');
        cl.className = 'chip';
        cl.style.background = '#fff';
        cl.textContent = 'مسح الكل';
        cl.addEventListener('click', function () { location.href = 'shop.html'; });
        box.appendChild(cl);
      }
      var total = $('#shop-total');
      if (total) total.textContent = n;
    }

    function clearOne(key) {
      if (key.indexOf('cat:') === 0) state.cat = state.cat.filter(function (x) { return x !== key.slice(4); });
      else if (key.indexOf('brand:') === 0) state.brand = state.brand.filter(function (x) { return x !== key.slice(6); });
      else if (key === 'aud') state.aud = '';
      else if (key === 'year') state.year = '';
      else if (key === 'spec') state.spec = '';
      else if (key === 'stock') state.stock = false;
      else if (key === 'offers') state.offers = false;
      else if (key === 'q') { state.q = ''; if (qin) qin.value = ''; }
      else if (key === 'min') state.min = '';
      else if (key === 'max') state.max = '';
      state.page = 1;
      syncBoxes(); render();
    }

    function syncBoxes() {
      $$('[data-cat-box]').forEach(function (b) { b.checked = state.cat.indexOf(b.getAttribute('data-cat-box')) !== -1; });
      $$('[data-brand-box]').forEach(function (b) { b.checked = state.brand.indexOf(b.getAttribute('data-brand-box')) !== -1; });
      $$('[data-aud-box]').forEach(function (b) { b.checked = state.aud === b.getAttribute('data-aud-box'); });
      $$('[data-year-box]').forEach(function (b) { b.checked = state.year === b.getAttribute('data-year-box'); });
      var st = $('#f-stock'); if (st) st.checked = state.stock;
      var of = $('#f-offers'); if (of) of.checked = state.offers;
      var mn = $('#f-min'); if (mn) mn.value = state.min;
      var mx = $('#f-max'); if (mx) mx.value = state.max;
      var sel = $('#sort'); if (sel) sel.value = state.sort;
    }

    function syncUrl() {
      var p = new URLSearchParams();
      if (state.q) p.set('q', state.q);
      if (state.cat.length) p.set('cat', state.cat.join(','));
      if (state.brand.length) p.set('brand', state.brand.join(','));
      if (state.aud) p.set('aud', state.aud);
      if (state.year) p.set('year', state.year);
      if (state.spec) p.set('spec', state.spec);
      if (state.stock) p.set('stock', '1');
      if (state.offers) p.set('offers', '1');
      if (state.min) p.set('min', state.min);
      if (state.max) p.set('max', state.max);
      if (state.sort && state.sort !== 'featured') p.set('sort', state.sort);
      var qs = p.toString();
      history.replaceState(null, '', qs ? '?' + qs : location.pathname);
    }

    $$('[data-cat-box]').forEach(function (b) {
      b.addEventListener('change', function () {
        var v = b.getAttribute('data-cat-box');
        if (b.checked) state.cat.push(v); else state.cat = state.cat.filter(function (x) { return x !== v; });
        state.page = 1; render();
      });
    });
    $$('[data-brand-box]').forEach(function (b) {
      b.addEventListener('change', function () {
        var v = b.getAttribute('data-brand-box');
        if (b.checked) state.brand.push(v); else state.brand = state.brand.filter(function (x) { return x !== v; });
        state.page = 1; render();
      });
    });
    $$('[data-aud-box]').forEach(function (b) {
      b.addEventListener('change', function () {
        state.aud = b.checked ? b.getAttribute('data-aud-box') : '';
        $$('[data-aud-box]').forEach(function (x) { if (x !== b) x.checked = false; });
        state.page = 1; render();
      });
    });
    $$('[data-year-box]').forEach(function (b) {
      b.addEventListener('change', function () {
        state.year = b.checked ? b.getAttribute('data-year-box') : '';
        $$('[data-year-box]').forEach(function (x) { if (x !== b) x.checked = false; });
        state.page = 1; render();
      });
    });
    var st = $('#f-stock'); if (st) st.addEventListener('change', function () { state.stock = st.checked; state.page = 1; render(); });
    var of = $('#f-offers'); if (of) of.addEventListener('change', function () { state.offers = of.checked; state.page = 1; render(); });
    var apply = $('#f-apply');
    if (apply) apply.addEventListener('click', function () {
      state.min = ($('#f-min') || {}).value || '';
      state.max = ($('#f-max') || {}).value || '';
      state.page = 1; render(); closeFilters();
    });
    var sel = $('#sort'); if (sel) sel.addEventListener('change', function () { state.sort = sel.value; state.page = 1; render(); });
    var more = $('#loadmore-btn'); if (more) more.addEventListener('click', function () { state.page += 1; render(); });

    var fbtn = $('#open-filters');
    if (fbtn) fbtn.addEventListener('click', function () { var f = $('#filters'); if (f) f.classList.add('open'); });
    $$('[data-close-filters]').forEach(function (b) {
      b.addEventListener('click', function () { closeFilters(); });
    });
    function closeFilters() { var f = $('#filters'); if (f) f.classList.remove('open'); }

    if (qin) {
      qin.addEventListener('input', function () {
        state.q = qin.value; state.page = 1; render();
      });
    }

    syncBoxes();
    render();
  }

  /* ---------- cart page ---------- */
  function initCart() {
    var box = $('#cart-lines');
    if (!box) return;
    function paint() {
      var cart = getCart();
      var emptyEl = $('#cart-empty'), bodyEl = $('#cart-body');
      if (!cart.length) {
        if (emptyEl) emptyEl.hidden = false;
        if (bodyEl) bodyEl.hidden = true;
        return;
      }
      if (emptyEl) emptyEl.hidden = true;
      if (bodyEl) bodyEl.hidden = false;
      box.innerHTML = '';
      cart.forEach(function (it, i) {
        var row = document.createElement('div');
        row.className = 'crow';
        row.innerHTML =
          '<div class="im"><img alt="" src="' + (it.img || 'img/site/placeholder.svg') + '"></div>' +
          '<div class="mid"><h3></h3><div class="v"></div><div class="lp">' + money(it.price * it.qty) + '</div><button class="rm">امسح من السلة</button></div>' +
          '<div class="rt"><div class="stepper"><button data-d="-1" aria-label="تقليل">−</button>' +
          '<input value="' + it.qty + '" inputmode="numeric" aria-label="الكمية"><button data-d="1" aria-label="زيادة">+</button></div></div>';
        $('h3', row).textContent = it.name;
        $('.v', row).textContent = it.variantLabel ? ('الاختيار: ' + it.variantLabel) : (it.brand || '');
        $$('[data-d]', row).forEach(function (b) {
          b.addEventListener('click', function () {
            var cart2 = getCart();
            cart2[i].qty = Math.max(1, Math.min(99, cart2[i].qty + Number(b.getAttribute('data-d'))));
            setCart(cart2); paint();
          });
        });
        var inp = $('input', row);
        inp.addEventListener('change', function () {
          var cart2 = getCart();
          cart2[i].qty = Math.max(1, Math.min(99, parseInt(inp.value, 10) || 1));
          setCart(cart2); paint();
        });
        $('.rm', row).addEventListener('click', function () {
          var cart2 = getCart(); cart2.splice(i, 1); setCart(cart2); paint();
        });
        box.appendChild(row);
      });
      var sub = cartSubtotal();
      var subEl = $('#sum-sub'); if (subEl) subEl.textContent = money(sub);
      var totEl = $('#sum-total'); if (totEl) totEl.textContent = money(sub);
      var cntEl = $('#sum-count'); if (cntEl) cntEl.textContent = cartCount();
    }
    paint();
  }

  /* ---------- checkout ---------- */
  function initCheckout() {
    var form = $('#checkout-form');
    if (!form) return;
    var cart = getCart();
    if (!cart.length) {
      var guard = $('#co-guard');
      if (guard) guard.hidden = false;
      form.hidden = true;
      return;
    }
    var lines = $('#co-lines');
    if (lines) {
      lines.innerHTML = '';
      cart.forEach(function (it) {
        var d = document.createElement('div');
        d.className = 'orderline';
        d.innerHTML = '<div class="im"><img alt="" src="' + (it.img || '') + '"></div>' +
          '<div><div class="nm"></div><div class="q"></div></div><div class="pr"></div>';
        $('.nm', d).textContent = it.name;
        $('.q', d).textContent = (it.variantLabel ? it.variantLabel + ' · ' : '') + '× ' + it.qty;
        $('.pr', d).textContent = money(it.price * it.qty);
        lines.appendChild(d);
      });
      var sub = cartSubtotal();
      $('#co-sub').textContent = money(sub);
      $('#co-total').textContent = money(sub);
    }

    var gov = $('#f-gov');
    var shipEl = $('#co-ship');
    function paintShip() {
      if (!shipEl) return;
      var isPickup = (document.querySelector('input[name=delivery]:checked') || {}).value === 'pickup';
      if (isPickup) shipEl.textContent = 'مجاني — استلام من الفرع';
      else if (gov && gov.value) shipEl.textContent = 'يتأكد بالتليفون قبل الشحن';
      else shipEl.textContent = 'اختار المحافظة';
    }
    if (gov) gov.addEventListener('change', paintShip);
    $$('input[name=delivery]').forEach(function (r) { r.addEventListener('change', function () {
      paintShip();
      var pb = $('#pickup-block'); if (pb) pb.hidden = r.value !== 'pickup' || r !== document.querySelector('input[name=delivery]:checked');
    }); });
    paintShip();

    function setErr(id, on, msg) {
      var f = document.getElementById(id);
      if (!f) return;
      var wrap = f.closest('.field');
      if (!wrap) return;
      wrap.classList.toggle('bad', !!on);
      if (msg) { var e = $('.err', wrap); if (e) e.textContent = msg; }
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = $('#f-name').value.trim();
      var phone = $('#f-phone').value.replace(/[\s\-()]/g, '');
      var email = $('#f-email').value.trim();
      var govv = gov ? gov.value : '';
      var city = $('#f-city').value.trim();
      var addr = $('#f-addr').value.trim();
      var notes = $('#f-notes').value.trim();
      var delivery = (document.querySelector('input[name=delivery]:checked') || {}).value || 'delivery';
      var payment = (document.querySelector('input[name=payment]:checked') || {}).value || 'cod';
      var branch = ($('#f-branch') || {}).value || '';
      var ok = true;

      setErr('f-name', false);
      setErr('f-phone', false);
      setErr('f-gov', false);
      setErr('f-city', false);
      setErr('f-addr', false);
      setErr('f-email', false);

      if (name.length < 3) { setErr('f-name', true, 'اكتب اسمك بالكامل'); ok = false; }
      if (!/^01[0125][0-9]{8}$/.test(phone)) { setErr('f-phone', true, 'رقم موبايل مصري لازم يبدأ بـ 010 أو 011 أو 012 أو 015 و١١ رقم'); ok = false; }
      if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { setErr('f-email', true, 'الإيميل مش مظبوط'); ok = false; }
      if (delivery === 'delivery') {
        if (!govv) { setErr('f-gov', true, 'اختار المحافظة'); ok = false; }
        if (city.length < 2) { setErr('f-city', true, 'اكتب المدينة أو المنطقة'); ok = false; }
        if (addr.length < 6) { setErr('f-addr', true, 'اكتب العنوان بالتفصيل (شارع، مبنى، علامة مميزة)'); ok = false; }
      }
      if (!ok) {
        var bad = $('.field.bad');
        if (bad) bad.scrollIntoView({ behavior: 'smooth', block: 'center' });
        return;
      }

      var id = 'EDS-' + String(Date.now()).slice(-6);
      var order = {
        id: id,
        at: new Date().toISOString(),
        items: cart,
        subtotal: cartSubtotal(),
        shipping: delivery === 'pickup' ? 0 : null,
        total: cartSubtotal(),
        customer: { name: name, phone: phone, email: email },
        delivery: delivery,
        governorate: delivery === 'delivery' ? (gov.options[gov.selectedIndex] ? gov.options[gov.selectedIndex].text : '') : '',
        branch: delivery === 'pickup' ? branch : '',
        city: city, address: addr, notes: notes, payment: payment
      };
      var orders = read(ORDERS_KEY, []);
      orders.unshift(order);
      write(ORDERS_KEY, orders);
      write(CART_KEY, []);
      location.href = 'order.html?id=' + encodeURIComponent(id);
    });
  }

  /* ---------- order confirmation ---------- */
  function initOrder() {
    var root = $('#order-root');
    if (!root) return;
    var id = new URLSearchParams(location.search).get('id');
    var orders = read(ORDERS_KEY, []);
    var order = null;
    for (var i = 0; i < orders.length; i++) if (orders[i].id === id) order = orders[i];
    if (!order) {
      $('#order-missing').hidden = false;
      $('#order-card').hidden = true;
      return;
    }
    $('#o-id').textContent = order.id;
    $('#o-total').textContent = money(order.total);
    $('#o-name').textContent = order.customer.name;
    $('#o-phone').textContent = order.customer.phone;
    $('#o-pay').textContent = order.payment === 'cod' ? 'كاش عند الاستلام' : 'تحويل (إنستاباي / محفظة)';
    $('#o-when').textContent = new Date(order.at).toLocaleString('ar-EG', { dateStyle: 'medium', timeStyle: 'short' });
    $('#o-deliv').textContent = order.delivery === 'pickup'
      ? ('استلام من فرع ' + (order.branch || ''))
      : ('توصيل — ' + order.governorate + '، ' + order.city);
    var list = $('#o-lines');
    list.innerHTML = '';
    order.items.forEach(function (it) {
      var d = document.createElement('div');
      d.className = 'orderline';
      d.innerHTML = '<div class="im"><img alt="" src="' + (it.img || '') + '"></div><div><div class="nm"></div><div class="q"></div></div><div class="pr"></div>';
      $('.nm', d).textContent = it.name;
      $('.q', d).textContent = (it.variantLabel ? it.variantLabel + ' · ' : '') + '× ' + it.qty;
      $('.pr', d).textContent = money(it.price * it.qty);
      list.appendChild(d);
    });
    $('#o-sub').textContent = money(order.subtotal);
    $('#o-ship').textContent = order.shipping === 0 ? 'مجاني (استلام من الفرع)' : 'يتأكد بالتليفون';
    var copy = $('#o-copy');
    if (copy) copy.addEventListener('click', function () {
      var txt = 'أوردر ' + order.id + '\n' + order.items.map(function (i) {
        return '- ' + i.name + (i.variantLabel ? ' (' + i.variantLabel + ')' : '') + ' × ' + i.qty;
      }).join('\n') + '\nالإجمالي: ' + money(order.total) + '\nالاسم: ' + order.customer.name + '\nالموبايل: ' + order.customer.phone;
      navigator.clipboard && navigator.clipboard.writeText(txt);
      toast('تم نسخ تفاصيل الأوردر');
    });
  }

  /* ---------- track ---------- */
  function initTrack() {
    var form = $('#track-form');
    if (!form) return;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var q = $('#track-q').value.trim().toLowerCase();
      var orders = read(ORDERS_KEY, []);
      var hits = orders.filter(function (o) {
        return o.id.toLowerCase().indexOf(q) !== -1 || (o.customer.phone || '').indexOf(q.replace(/\s/g, '')) !== -1;
      });
      var box = $('#track-results');
      box.innerHTML = '';
      $('#track-empty').hidden = hits.length !== 0;
      hits.forEach(function (o) {
        var d = document.createElement('div');
        d.className = 'panel';
        d.innerHTML = '<h2 style="margin-bottom:8px">أوردر <span class="ltr"></span></h2>' +
          '<p class="small muted"></p><p class="small" style="margin-top:6px"></p>' +
          '<a class="btn ghost sm" style="margin-top:12px" href="order.html?id=' + encodeURIComponent(o.id) + '">تفاصيل الأوردر</a>';
        $('span', d).textContent = o.id;
        $('p', d).textContent = new Date(o.at).toLocaleString('ar-EG', { dateStyle: 'medium', timeStyle: 'short' }) + ' · ' + money(o.total);
        $$('p', d)[1].textContent = o.items.length + ' صنف · ' + (o.delivery === 'pickup' ? 'استلام من الفرع' : 'توصيل ' + o.governorate);
        box.appendChild(d);
      });
    });
  }


  /* ---------- whatsapp (one config number) ---------- */
  function waLink(text) {
    var cfg = window.EDS_CONFIG || {};
    var n = (cfg.wa || '').replace(/[^0-9]/g, '');
    if (!n) return '';
    return 'https://wa.me/' + n + '?text=' + encodeURIComponent(text);
  }

  function initWhatsApp() {
    var cfg = window.EDS_CONFIG || {};
    var num = (cfg.wa || '').replace(/[^0-9]/g, '');
    if (!num) return;
    var wa = document.getElementById('o-wa');
    if (wa) {
      var orders = read(ORDERS_KEY, []);
      var id = new URLSearchParams(location.search).get('id');
      var order = null;
      for (var i = 0; i < orders.length; i++) if (orders[i].id === id) order = orders[i];
      if (order) {
        var lines = order.items.map(function (it) {
          return '• ' + it.name + (it.variantLabel ? ' (' + it.variantLabel + ')' : '') + ' × ' + it.qty + ' — ' + money(it.price * it.qty);
        }).join('\n');
        var txt = 'أوردر جديد من الموقع\n' +
          'رقم الأوردر: ' + order.id + '\n\n' + lines + '\n\n' +
          'الإجمالي قبل الشحن: ' + money(order.subtotal) + '\n' +
          'الشحن: ' + (order.shipping === 0 ? 'استلام من الفرع' : 'يتأكد بالتليفون') + '\n' +
          'الاسم: ' + order.customer.name + '\n' +
          'الموبايل: ' + order.customer.phone + '\n' +
          'التوصيل: ' + (order.delivery === 'pickup' ? ('استلام من ' + order.branch) : (order.governorate + ' — ' + order.city + ' — ' + order.address)) +
          (order.notes ? ('\nملاحظات: ' + order.notes) : '');
        wa.href = waLink(txt);
        wa.hidden = false;
        var note = document.querySelector('.demo-note');
        if (note) note.innerHTML = '<b>ابعت الأوردر:</b> اضغط الزرار الأخضر فوق وهيفتح واتساب المتجر برسالة فيها كل تفاصيل الأوردر — كده الطلب يوصل على طول. الأوردر كمان محفوظ على جهازك برقمه، وتقدر ترجعله من «تتبّع أوردر».';
      }
    }
    var pwa = document.getElementById('p-wa');
    if (pwa) {
      var nm = pwa.getAttribute('data-name') || document.title;
      pwa.href = waLink('مساء الخير، عايز أستفسر عن: ' + nm + '\n' + location.href);
      pwa.hidden = false;
    }
    var card = document.getElementById('wa-card');
    var link = document.getElementById('wa-link');
    if (card && link) {
      link.href = waLink('مساء الخير، عايز أستفسر عن مستلزمات من الموقع');
      card.hidden = false;
      var numEl = document.getElementById('wa-num');
      if (numEl) numEl.textContent = '+' + num;
    }
  }

  /* ---------- chrome ---------- */
  function initChrome() {
    paintBadge();
    var burger = $('#burger'), drawer = $('#drawer');
    if (burger && drawer) {
      burger.addEventListener('click', function () { drawer.classList.add('on'); });
      $$('[data-close-drawer]', drawer).forEach(function (b) {
        b.addEventListener('click', function () { drawer.classList.remove('on'); });
      });
      drawer.addEventListener('click', function (e) { if (e.target === drawer) drawer.classList.remove('on'); });
    }
    $$('form[data-search]').forEach(function (f) {
      f.addEventListener('submit', function (e) {
        e.preventDefault();
        var v = $('input', f).value.trim();
        location.href = 'shop.html' + (v ? '?q=' + encodeURIComponent(v) : '');
      });
    });
    var y = $('#yr'); if (y) y.textContent = new Date().getFullYear();
  }

  document.addEventListener('DOMContentLoaded', function () {
    initChrome(); wireAddButtons(); initProduct(); initShop(); initCart();
    initCheckout(); initOrder(); initTrack(); initWhatsApp();
  });
})();
