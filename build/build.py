# -*- coding: utf-8 -*-
"""Regenerate the whole storefront into site/.

Source lives in src/ (hand-written css, js, fonts and product photos) and data/
(the catalogue). site/ is output: everything in it is written by this build.
"""
import os, shutil
import build_lib as L
from build_lib import write
import build_products, build_shop, build_home, build_static
import add_reveal

SRC = L.ROOT + '/src'


def copy_source_files():
    """Copy the hand-written files into the output folder before the pages are written."""
    for name in ('assets', 'fonts', 'img'):
        target = os.path.join(L.SITE, name)
        if os.path.isdir(target):
            shutil.rmtree(target)
        shutil.copytree(os.path.join(SRC, name), target)
    for name in ('robots.txt', 'sitemap.xml'):
        shutil.copy2(os.path.join(SRC, name), os.path.join(L.SITE, name))


copy_source_files()

# favicon + placeholder
os.makedirs(L.SITE + '/assets', exist_ok=True)
write('assets/favicon.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#021c38"/><text x="32" y="41" font-family="Helvetica,Arial" font-size="20" font-weight="bold" fill="#fff" text-anchor="middle">EDS</text><circle cx="49" cy="17" r="4" fill="#65c2c7"/></svg>''')
write('img/site/placeholder.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400"><rect width="400" height="400" fill="#eef7f7"/><text x="200" y="205" font-family="Helvetica,Arial" font-size="22" fill="#9db6c4" text-anchor="middle">EDS</text></svg>''')

build_home.build_home()
build_home.build_students()
build_home.build_dentists()
build_shop.build_shop()
print('categories', build_shop.build_categories())
build_shop.build_offers()
build_shop.build_brands()
print('products', build_products.build_all())
build_static.build_all()
print('reveal', add_reveal.apply())
print('done')
