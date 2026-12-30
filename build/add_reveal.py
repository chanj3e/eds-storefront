# -*- coding: utf-8 -*-
"""Add the scroll-reveal attribute to the blocks that should fade in.

Runs as the last step of build.py. It only adds data-rv where it is not already
there, so running it twice cannot leave a duplicate attribute behind.
"""
import os
import re

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/site'

SELECTORS = [
    'article class="card"',
    'a class="cat"',
    'div class="tile"',
    'div class="branch"',
    'a class="door"',
    'div class="sec-head"',
    'div class="page-head"',
    'div class="panel"',
    'div class="summary"',
    'div class="cartlist"',
    'div class="done-card"',
    'div class="empty"',
    'div class="prose"'
]

PATTERNS = [(re.compile(r'<(' + sel + r')(?! data-rv)', re.S), r'<\1 data-rv') for sel in SELECTORS]


def apply():
    touched = 0
    for directory, _, files in os.walk(SITE):
        for name in files:
            if not name.endswith('.html') or name.startswith('_'):
                continue
            path = os.path.join(directory, name)
            text = open(path, encoding='utf-8').read()
            before = text
            for pattern, replacement in PATTERNS:
                text = pattern.sub(replacement, text)
            if text != before:
                open(path, 'w', encoding='utf-8').write(text)
                touched += 1
    return touched


if __name__ == '__main__':
    print('pages touched', apply())
