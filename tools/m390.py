import os, sys, json, time, os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, 'tools'))
from cdp import Chrome

B = 'https://alesraa-dental.surge.sh'
OUT = os.path.join(REPO, 'shots', 'mobile')
os.makedirs(OUT, exist_ok=True)
P = {p['slug']: p for p in json.load(open(os.path.join(REPO, 'data', 'products_norm.json')))}

c = Chrome()
try:
    c.metrics(390, 844, 2)
    c.goto(B + '/', wait=1.5)
    # seed a cart for the cart/checkout shots
    cart = [
        {'slug': 'woodpecker-iled-max-light-cure', 'name': P['woodpecker-iled-max-light-cure']['name'],
         'price': 4500, 'img': P['woodpecker-iled-max-light-cure']['imgs'][0], 'brand': 'Woodpecker',
         'variantId': '', 'variantLabel': '', 'qty': 1},
        {'slug': 'sealmate-sealer-tubes-5gm', 'name': P['sealmate-sealer-tubes-5gm']['name'],
         'price': 320, 'img': P['sealmate-sealer-tubes-5gm']['imgs'][0], 'brand': '',
         'variantId': '', 'variantLabel': '5g', 'qty': 2},
    ]
    c.ev("localStorage.setItem('eds_cart_v1', %s)" % json.dumps(json.dumps(cart, ensure_ascii=False)))
    shots = [('01-home', '/'), ('02-shop', '/shop.html'),
             ('03-product', '/product/woodpecker-iled-max-light-cure.html'),
             ('04-cart', '/cart.html'), ('05-checkout', '/checkout.html'),
             ('06-students', '/students.html'), ('07-offers', '/offers.html'),
             ('08-contact', '/contact.html'), ('09-category', '/category/burs.html')]
    for name, path in shots:
        c.goto(B + path, wait=1.6)
        p, h = c.shot('%s/%s.png' % (OUT, name), width=390, scale=2)
        print(name, h, os.path.getsize(p))
finally:
    c.close()
