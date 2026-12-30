import os, sys, json, time
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, 'tools'))
from cdp import Chrome

B = 'https://alesraa-dental.surge.sh'
PAGES = ['/', '/shop.html', '/category/burs.html', '/product/woodpecker-iled-max-light-cure.html',
         '/students.html', '/dentists.html', '/offers.html', '/about.html', '/faq.html',
         '/contact.html', '/branches.html', '/cart.html', '/checkout.html']

CHECK = """(function(){
  var vw = window.innerWidth, out = [];
  document.querySelectorAll('body *').forEach(function(el){
    var r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) return;
    if (r.right > vw + 1.5 || r.left < -1.5) {
      var cs = getComputedStyle(el);
      if (cs.position === 'fixed' && r.width < 40) return;
      out.push((el.tagName.toLowerCase()) + '.' + (el.className && el.className.toString ? el.className.toString().split(' ').slice(0,2).join('.') : '') + ' L' + Math.round(r.left) + ' R' + Math.round(r.right) + ' W' + Math.round(r.width));
    }
  });
  var small = [];
  document.querySelectorAll('a,button,input,select').forEach(function(el){
    var r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return;
    if (r.height < 38 || r.width < 30) small.push(el.tagName.toLowerCase() + '.' + (el.className||'').toString().split(' ')[0] + ' ' + Math.round(r.width) + 'x' + Math.round(r.height));
  });
  return {sw: document.documentElement.scrollWidth, vw: vw, over: out.slice(0,10), small: small.slice(0,6)};
})()"""

c = Chrome()
try:
    for w in (360, 390, 414):
        c.metrics(w, 780, 1)
        print('=== width', w)
        for p in PAGES:
            c.goto(B + p, wait=1.3)
            r = c.ev(CHECK)
            flag = 'OVERFLOW' if r['sw'] > r['vw'] + 1 else 'ok'
            print('%-46s sw=%s %s' % (p, r['sw'], flag))
            if r['sw'] > r['vw'] + 1:
                for o in r['over'][:6]:
                    print('     ', o)
            if r['small']:
                print('      small taps:', ', '.join(r['small'][:4]))
finally:
    c.close()
