import os, sys
"""Functional test of the local storefront over CDP."""
import json, subprocess, time, sys, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, 'tools'))
from cdp import Chrome

SITE = os.path.join(REPO, 'site')
PORT = 8150
srv = subprocess.Popen(['python3', '-m', 'http.server', str(PORT)], cwd=SITE,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2)
B = 'http://localhost:%d/' % PORT
out = []
c = Chrome()
try:
    c.metrics(1440, 1000, 1)
    # 1. product -> add to cart
    c.goto(B + 'product/amalgam-1.html')
    out.append(('product price', c.ev("document.getElementById('p-price').textContent")))
    c.ev("document.getElementById('p-add').click()")
    time.sleep(0.4)
    out.append(('badge after add', c.ev("document.querySelector('[data-cart-count]').textContent")))
    out.append(('cart ls', c.ev("JSON.parse(localStorage.getItem('eds_cart_v1')).length")))
    # 2. cart page shows the line
    c.goto(B + 'cart.html')
    out.append(('cart rows', c.ev("document.querySelectorAll('#cart-lines .crow').length")))
    out.append(('cart total', c.ev("document.getElementById('sum-total').textContent")))
    # 3. qty + then total
    c.ev("document.querySelector('#cart-lines [data-d=\"1\"]').click()")
    time.sleep(0.3)
    out.append(('after qty+ total', c.ev("document.getElementById('sum-total').textContent")))
    out.append(('badge', c.ev("document.querySelector('[data-cart-count]').textContent")))
    # 4. variant product add
    c.goto(B + 'product/acrestone-acrylic-teeth.html')
    out.append(('variant buttons', c.ev("document.querySelectorAll('[data-variant]').length")))
    c.ev("document.querySelectorAll('[data-variant]')[1].click()")
    out.append(('variant price', c.ev("document.getElementById('p-price').textContent")))
    c.ev("document.getElementById('p-add').click()")
    time.sleep(0.3)
    out.append(('lines now', c.ev("JSON.parse(localStorage.getItem('eds_cart_v1')).length")))
    out.append(('variant label', c.ev("JSON.parse(localStorage.getItem('eds_cart_v1')).slice(-1)[0].variantLabel")))
    # 5. checkout validation: submit empty
    c.goto(B + 'checkout.html')
    c.ev("document.querySelector('#checkout-form button[type=submit]').click()")
    time.sleep(0.4)
    out.append(('bad fields on empty submit', c.ev("document.querySelectorAll('.field.bad').length")))
    # 6. fill and submit
    c.ev("""(function(){
      document.getElementById('f-name').value='أحمد محمود';
      document.getElementById('f-phone').value='01012345678';
      document.getElementById('f-city').value='المنصورة';
      document.getElementById('f-addr').value='شارع الجمهورية 12، الدور الثالث';
      var g=document.getElementById('f-gov'); g.value='الدقهلية'; g.dispatchEvent(new Event('change'));
    })()""")
    time.sleep(0.3)
    out.append(('shipping text', c.ev("document.getElementById('co-ship').textContent")))
    c.ev("document.querySelector('#checkout-form button[type=submit]').click()")
    time.sleep(1.0)
    out.append(('url after submit', c.ev("location.pathname + location.search")))
    out.append(('order id shown', c.ev("document.getElementById('o-id').textContent")))
    out.append(('order total', c.ev("document.getElementById('o-total').textContent")))
    out.append(('cart cleared', c.ev("JSON.parse(localStorage.getItem('eds_cart_v1')).length")))
    # 7. track order
    oid = c.ev("document.getElementById('o-id').textContent")
    c.goto(B + 'track.html')
    c.ev("document.getElementById('track-q').value='%s'" % oid)
    c.ev("document.querySelector('#track-form button[type=submit]').click()")
    time.sleep(0.4)
    out.append(('track results', c.ev("document.querySelectorAll('#track-results .panel').length")))
    # 8. filters and search
    c.goto(B + 'shop.html?cat=burs')
    out.append(('cat=burs count', c.ev("document.getElementById('shop-count').textContent")))
    out.append(('visible cards', c.ev("Array.from(document.querySelectorAll('.card')).filter(c=>!c.hidden).length")))
    out.append(('chips', c.ev("document.querySelectorAll('#chips .chip').length")))
    c.goto(B + 'shop.html?q=' + 'حشو')
    out.append(('search حشو', c.ev("document.getElementById('shop-count').textContent")))
    c.goto(B + 'shop.html?q=woodpecker')
    out.append(('search woodpecker', c.ev("document.getElementById('shop-count').textContent")))
    c.goto(B + 'shop.html?q=zzzz')
    out.append(('search empty state', c.ev("document.getElementById('shop-empty').hidden === false")))
    c.goto(B + 'shop.html?sort=price_asc')
    out.append(('cheapest first', c.ev("document.querySelector('.card:not([hidden])').getAttribute('data-price')")))
    # 9. load more
    c.goto(B + 'shop.html')
    out.append(('initial visible', c.ev("Array.from(document.querySelectorAll('.card')).filter(c=>!c.hidden).length")))
    c.ev("document.getElementById('loadmore-btn').click()")
    time.sleep(0.4)
    out.append(('after load more', c.ev("Array.from(document.querySelectorAll('.card')).filter(c=>!c.hidden).length")))
    # 10. nav links resolve
    links = c.ev("""Array.from(document.querySelectorAll('a[href]')).map(a=>a.getAttribute('href')).filter(h=>h && !h.startsWith('http') && !h.startsWith('#') && !h.startsWith('mailto')).filter((v,i,s)=>s.indexOf(v)===i)""")
    out.append(('links on shop', len(links or [])))
    # 11. cart persistence across reload
    c.ev("localStorage.setItem('eds_cart_v1', JSON.stringify([{slug:'x',name:'Test',price:10,qty:2,img:''}]))")
    c.goto(B + 'index.html')
    out.append(('badge persists', c.ev("document.querySelector('[data-cart-count]').textContent")))
finally:
    c.close()
    srv.terminate()

for k, v in out:
    print('%-26s %s' % (k, v))
