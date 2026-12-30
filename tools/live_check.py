import os, sys, subprocess, time, json, os, urllib.request
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, 'tools'))
from cdp import Chrome

B = 'https://alesraa-dental.surge.sh'
OUT = os.path.join(REPO, 'shots', 'live')
os.makedirs(OUT, exist_ok=True)

# 1. crawl every page in the sitemap
sm = urllib.request.urlopen(B + '/sitemap.xml', timeout=30).read().decode()
paths = [p.split('<loc>')[1].split('</loc>')[0].replace(B, '') or '/'
         for p in sm.split('<url>')[1:]]
print('sitemap pages', len(paths))

def code(path):
    try:
        r = urllib.request.urlopen(B + path, timeout=25)
        return r.getcode()
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:
        return 'ERR'

from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(max_workers=8) as ex:
    codes = list(ex.map(code, paths))
bad = [(p, c) for p, c in zip(paths, codes) if c != 200]
print('checked', len(codes), 'not 200:', len(bad), bad[:5])

# 2. live interaction + screenshots
c = Chrome()
try:
    c.goto(B + '/product/woodpecker-iled-max-light-cure.html', wait=2.0)
    print('live price:', c.ev("document.getElementById('p-price').textContent"))
    c.ev("document.getElementById('p-add').click()")
    time.sleep(0.5)
    print('badge:', c.ev("document.querySelector('[data-cart-count]').textContent"))
    c.goto(B + '/cart.html', wait=1.5)
    print('cart rows:', c.ev("document.querySelectorAll('#cart-lines .crow').length"))
    print('cart total:', c.ev("document.getElementById('sum-total').textContent"))
    c.goto(B + '/checkout.html', wait=1.5)
    c.ev("""(function(){
      document.getElementById('f-name').value='أحمد محمود';
      document.getElementById('f-phone').value='01012345678';
      document.getElementById('f-city').value='المنصورة';
      document.getElementById('f-addr').value='شارع الجمهورية 12، الدور الثالث';
      var g=document.getElementById('f-gov'); g.value='الدقهلية'; g.dispatchEvent(new Event('change'));
    })()""")
    c.ev("document.querySelector('#checkout-form button[type=submit]').click()")
    time.sleep(1.2)
    print('order url:', c.ev("location.pathname + location.search"))
    print('order id:', c.ev("document.getElementById('o-id').textContent"))
    print('search:', c.ev("fetch('shop.html').then(()=>1)"))

    shots = [('01-home', '/'), ('02-listing', '/shop.html'),
             ('03-product', '/product/woodpecker-iled-max-light-cure.html'),
             ('04-cart', '/cart.html'), ('05-checkout', '/checkout.html')]
    # put a couple of items in the cart for the cart/checkout shots
    c.goto(B + '/product/amalgam-1.html', wait=1.5)
    c.ev("document.getElementById('p-add').click()")
    c.goto(B + '/product/sealmate-sealer-tubes-5gm.html', wait=1.5)
    c.ev("document.querySelectorAll('[data-variant]')[1].click()")
    c.ev("document.getElementById('p-add').click()")
    for name, path in shots:
        for w, scale, tag in ((1440, 1, '1440'), (390, 2, '390')):
            c.goto(B + path, wait=1.6)
            p, h = c.shot('%s/%s-%s.png' % (OUT, name, tag), width=w, scale=scale)
            print(name, tag, h, os.path.getsize(p))
finally:
    c.close()
