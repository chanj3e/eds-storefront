/* EDS motion — IntersectionObserver reveals, counters, header, cart fly, gallery, buy bar */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  window.__edsMotion = true;
  var html = document.documentElement;
  if (!('IntersectionObserver' in window) || reduce) {
    html.classList.add('motion-off');
    return;
  }

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }

  /* ---------- scroll reveal ---------- */
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) {
        e.target.classList.add('in');
        io.unobserve(e.target);
      }
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });

  function observeAll() {
    $$('[data-rv]').forEach(function (el) {
      if (el.classList.contains('in')) return;
      var r = el.getBoundingClientRect();
      if (r.top < window.innerHeight * 0.92 && r.bottom > 0) { el.classList.add('in'); return; }
      io.observe(el);
    });
  }

  /* ---------- counters ---------- */
  function countUp(el) {
    var target = parseInt(el.getAttribute('data-count'), 10);
    if (isNaN(target)) return;
    var start = performance.now(), dur = 1100;
    function step(t) {
      var p = Math.min(1, (t - start) / dur);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = String(Math.round(target * eased));
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  function initCounters() {
    var nums = $$('.hero .stats b');
    if (!nums.length) return;
    nums.forEach(function (b) {
      var v = parseInt(b.textContent.replace(/[^\d]/g, ''), 10);
      if (!isNaN(v)) { b.setAttribute('data-count', v); b.textContent = '0'; }
    });
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { countUp(e.target); co.unobserve(e.target); }
      });
    }, { threshold: 0.6 });
    nums.forEach(function (b) { co.observe(b); });
  }

  /* ---------- header + progress ---------- */
  var bar = document.createElement('div');
  bar.className = 'scrollbar';
  bar.innerHTML = '<i></i>';
  document.body.appendChild(bar);
  var barFill = $('i', bar);
  var head = $('.head');
  var overHero = !!$('.hero');
  if (head && overHero) head.classList.add('over-hero');
  var ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      var y = window.scrollY || document.documentElement.scrollTop;
      if (head) {
        head.classList.toggle('scrolled', y > 12);
        if (overHero) head.classList.toggle('over-hero', y < 40);
      }
      var h = document.documentElement.scrollHeight - window.innerHeight;
      if (barFill) barFill.style.width = (h > 0 ? Math.min(100, (y / h) * 100) : 0) + '%';
      ticking = false;
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---------- cart fly + badge pop ---------- */
  function badgePop() {
    $$('[data-cart-count]').forEach(function (b) {
      b.classList.remove('pop');
      void b.offsetWidth;
      b.classList.add('pop');
    });
  }
  function flyToCart(from) {
    var badge = $('[data-cart-count]');
    if (!badge || !from) return;
    var a = from.getBoundingClientRect(), b = badge.getBoundingClientRect();
    var dot = document.createElement('span');
    dot.className = 'fly';
    dot.style.left = (a.left + a.width / 2) + 'px';
    dot.style.top = (a.top + a.height / 2) + 'px';
    dot.style.transition = 'transform .62s cubic-bezier(.35,.6,.3,1), opacity .62s ease';
    document.body.appendChild(dot);
    var dx = (b.left + b.width / 2) - (a.left + a.width / 2);
    var dy = (b.top + b.height / 2) - (a.top + a.height / 2);
    requestAnimationFrame(function () {
      dot.style.transform = 'translate3d(' + dx + 'px,' + dy + 'px,0) scale(.4)';
      dot.style.opacity = '.2';
    });
    setTimeout(function () { dot.remove(); badgePop(); }, 640);
  }
  document.addEventListener('click', function (e) {
    var btn = e.target.closest ? e.target.closest('[data-add], #p-add') : null;
    if (btn && !btn.disabled) flyToCart(btn);
  }, true);

  /* ---------- gallery cross-fade ---------- */
  var main = $('#g-main');
  if (main) {
    $$('[data-thumb]').forEach(function (b) {
      b.addEventListener('click', function () {
        var src = b.getAttribute('data-thumb');
        if (!src || main.getAttribute('src') === src) return;
        main.classList.add('fading');
        setTimeout(function () {
          main.src = src;
          main.onload = function () { main.classList.remove('fading'); };
          setTimeout(function () { main.classList.remove('fading'); }, 320);
        }, 170);
      });
    });
  }

  /* ---------- product buy bar ---------- */
  var addBtn = $('#p-add');
  if (addBtn && !reduce) {
    var barEl = document.createElement('div');
    barEl.className = 'buybar';
    var priceEl = $('#p-price');
    barEl.innerHTML = '<div><span class="p"></span><span class="n">سعر المنتج</span></div>' +
      '<button class="btn" type="button">أضف للسلة</button>';
    $('.p', barEl).textContent = priceEl ? priceEl.textContent : '';
    document.body.appendChild(barEl);
    var syncPrice = function () {
      var pe = $('#p-price');
      if (pe) $('.p', barEl).textContent = pe.textContent;
    };
    var bo = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        barEl.classList.toggle('on', !e.isIntersecting && e.boundingClientRect.top < 0);
        syncPrice();
      });
    }, { threshold: 0 });
    bo.observe(addBtn);
    $('button', barEl).addEventListener('click', function () {
      addBtn.click();
      flyToCart($('button', barEl));
    });
    document.addEventListener('click', function (e) {
      if (e.target.closest && e.target.closest('[data-variant]')) setTimeout(syncPrice, 30);
    });
  }

  /* ---------- listing: busy state + re-reveal ---------- */
  var grid = $('#pgrid');
  if (grid) {
    var last = 0;
    var mo = new MutationObserver(function () {
      var now = Date.now();
      if (now - last < 120) return;
      last = now;
      $$('[data-rv]', grid).forEach(function (c) {
        if (c.hidden) return;
        c.classList.remove('in');
        void c.offsetWidth;
        c.classList.add('in');
      });
    });
    mo.observe(grid, { childList: true, attributes: true, attributeFilter: ['hidden'] });
  }

  /* ---------- brands marquee ---------- */
  $$('.marquee .track').forEach(function (t) {
    var kids = Array.prototype.slice.call(t.children);
    kids.forEach(function (k) {
      var c = k.cloneNode(true);
      c.setAttribute('aria-hidden', 'true');
      t.appendChild(c);
    });
  });

  /* ---------- page transitions ---------- */
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href');
    if (!href || href.charAt(0) === '#' || a.target === '_blank' || a.hasAttribute('download')) return;
    if (/^(https?:|mailto:|tel:|javascript:)/.test(href)) return;
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
    if (href.indexOf('cart.html') !== -1 || href.indexOf('checkout.html') !== -1) return;
    e.preventDefault();
    document.body.classList.add('leaving');
    setTimeout(function () { location.href = href; }, 170);
  }, false);

  window.addEventListener('pageshow', function () { document.body.classList.remove('leaving'); });

  /* ---------- boot ---------- */
  function boot() { observeAll(); initCounters(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
  window.addEventListener('load', function () { setTimeout(observeAll, 120); });
})();
