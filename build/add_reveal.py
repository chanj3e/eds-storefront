import os, re
SITE='site'
pats=[('<article class="card"','<article class="card" data-rv'),
      ('<a class="cat"','<a class="cat" data-rv'),
      ('<div class="tile"','<div class="tile" data-rv'),
      ('<div class="branch"','<div class="branch" data-rv'),
      ('<a class="door"','<a class="door" data-rv'),
      ('<div class="sec-head"','<div class="sec-head" data-rv'),
      ('<div class="page-head"','<div class="page-head" data-rv'),
      ('<div class="panel"','<div class="panel" data-rv'),
      ('<div class="summary"','<div class="summary" data-rv'),
      ('<div class="cartlist"','<div class="cartlist" data-rv'),
      ('<div class="done-card"','<div class="done-card" data-rv'),
      ('<div class="empty"','<div class="empty" data-rv'),
      ('<div class="prose"','<div class="prose" data-rv')]
n=0
for dp,_,fs in os.walk(SITE):
    for f in fs:
        if not f.endswith('.html') or f.startswith('_'): continue
        p=os.path.join(dp,f)
        s=open(p,encoding='utf-8').read(); o=s
        for a,b in pats: s=s.replace(a,b)
        if s!=o:
            open(p,'w',encoding='utf-8').write(s); n+=1
print('pages touched',n)
