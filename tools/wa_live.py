import os, sys, time, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, 'tools'))
from cdp import Chrome

B = 'https://alesraa-dental.surge.sh'
OUT = os.path.join(REPO, 'shots', 'live')
c = Chrome()
try:
    # place a real order on the live site
    c.goto(B + '/product/woodpecker-iled-max-light-cure.html', wait=2.0)
    c.ev("document.getElementById('p-add').click()")
    time.sleep(0.4)
    c.goto(B + '/product/sealmate-sealer-tubes-5gm.html', wait=1.8)
    c.ev("document.querySelectorAll('[data-variant]')[1].click()")
    c.ev("document.getElementById('p-add').click()")
    time.sleep(0.4)
    c.goto(B + '/checkout.html', wait=1.8)
    c.ev("""(function(){
      document.getElementById('f-name').value='أحمد محمود';
      document.getElementById('f-phone').value='01012345678';
      document.getElementById('f-city').value='المنصورة';
      document.getElementById('f-addr').value='شارع الجمهورية 12، الدور الثالث';
      document.getElementById('f-notes').value='يتغلف كويس';
      var g=document.getElementById('f-gov'); g.value='الدقهلية'; g.dispatchEvent(new Event('change'));
    })()""")
    c.ev("document.querySelector('#checkout-form button[type=submit]').click()")
    time.sleep(1.4)
    print('order:', c.ev("document.getElementById('o-id').textContent"))
    print('wa visible:', c.ev("!document.getElementById('o-wa').hidden"))
    href = c.ev("document.getElementById('o-wa').href")
    print('wa href prefix:', href[:52])
    print('wa number in href:', 'wa.me/201000000000' in href)
    print('wa text:', c.ev("decodeURIComponent(document.getElementById('o-wa').href.split('text=')[1]||'').slice(0,120)"))
    c.shot('%s/06-order-wa-1440.png' % OUT, width=1440, scale=1)
    c.shot('%s/06-order-wa-390.png' % OUT, width=390, scale=2)
    # product page button
    c.goto(B + '/product/amalgam-1.html', wait=1.6)
    print('product wa visible:', c.ev("!document.getElementById('p-wa').hidden"))
    print('product wa href:', c.ev("document.getElementById('p-wa').href.slice(0,60)"))
    c.shot('%s/07-product-wa-1440.png' % OUT, width=1440, scale=1)
    # contact page
    c.goto(B + '/contact.html', wait=1.6)
    print('contact number:', c.ev("(document.getElementById('wa-num')||{}).textContent"))
    print('contact card visible:', c.ev("!document.getElementById('wa-card').hidden"))
    c.shot('%s/08-contact-1440.png' % OUT, width=1440, scale=1)
finally:
    c.close()
