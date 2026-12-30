# EDS — Al Esraa Dental Store (storefront)

## What it is

A complete, production-style storefront for **Al Esraa Dental Store** (الإسراء), a dental-supplies shop in Damietta and Kafr El Sheikh, Egypt. Arabic-first, right-to-left, built around the shop's real catalogue: 254 products, 36 brands, 22 categories, real prices in EGP.

The site is fully static. There is no backend, no database and no payment gateway: the cart and orders live in the browser's `localStorage`, and an order is handed to the shop as a pre-filled WhatsApp message.

## Stack

- **HTML5 + CSS3 + vanilla JavaScript.** No framework, no bundler, no runtime dependencies.
- **Python 3 (standard library only)** generates the 286 HTML pages from one JSON catalogue.
- CSS custom properties for the design tokens, `clamp()` for fluid type, CSS grid for layout.
- Motion with `IntersectionObserver` and CSS transforms only, and it honours `prefers-reduced-motion`.
- Cart, checkout, order confirmation and order tracking are client-side, persisted in `localStorage`.

## How to run it

No install step. Serve the `site/` folder over HTTP (opening the files directly also mostly works, but relative links and the cart behave better over HTTP):

```bash
cd site
python3 -m http.server 8080
# open http://localhost:8080
```

## Rebuild the site

`site/` is build output and is not in the repository. One command regenerates all of it from
`src/` and `data/`:

```bash
python3 build/build.py        # copies src/ into site/ and writes all 286 pages
```

Nothing else is needed; `build.py` also runs the scroll-reveal pass. To serve what it produced:

```bash
python3 -m http.server 8080 --directory site
```

`build/build_lib.py` holds the shared layout, head, cards and asset links; the other `build_*.py`
files own one page family each.

## File map

```
src/                      hand-written source that the build copies into site/
  assets/css/             style.css (layout), theme.css (visual language + responsive), motion.css, fonts.css
  assets/js/              config.js, app.js (cart, checkout, listing, tracking), motion.js
  img/p/                  product photography
  img/                    category and hero imagery
  fonts/                  self-hosted Arabic webfonts (no third-party font requests)
  robots.txt, sitemap.xml

data/                     the catalogue
  products_norm.json      name, brand, category, price, compare-at price, images, variants, specs
  cats.json               category slugs with English and Arabic names

build/                    Python page generators (standard library only)
  build.py                copies src/ into site/ and runs every generator
  build_lib.py            shared layout, head, cards, CSS/JS links, catalogue loading
  build_home.py           home, students, dentists
  build_shop.py           shop, category, offers, brands
  build_products.py       the 254 product pages
  build_static.py         cart, checkout, order, track, about, branches, contact, faq, shipping, 404
  add_reveal.py           adds the scroll-reveal attribute to the blocks that fade in
  mobile.css              mobile breakpoint source that is appended into theme.css

site/                     output: not committed, produced by build/build.py
  index.html              home: hero, journey cards, category strip, offers band, best sellers, trust strip, branches
  shop.html               product listing: search, category and brand filters, sorting, load-more
  offers.html             discounted products only
  brands.html             all brands
  students.html           student year lists (first to fifth year)
  dentists.html           clinic setup / dentist entry point
  category/<slug>.html    22 category pages
  product/<slug>.html     254 product pages (gallery, variants, specs, WhatsApp enquiry)
  cart.html               cart
  checkout.html           checkout: customer details, delivery vs branch pickup, governorate shipping
  order.html              order confirmation + WhatsApp hand-off
  track.html              order lookup by order id
  about.html  faq.html  shipping.html  branches.html  contact.html  404.html
  assets/, img/, fonts/   copied from src/

tools/                    quality scripts used while building (need Python 3 + a local Chrome)
  linkcheck.py            crawls every page and checks every internal link
  flow_test.py            end-to-end browser test: add to cart, variants, checkout, order, tracking, search, sort, filters
  mobile_audit.py         horizontal-overflow and tap-target audit at 360 / 390 / 414 px
  m390.py                 mobile screenshots
  wa_live.py              places a real order on the live site and reads back the WhatsApp message
  cdp.py                  tiny Chrome DevTools Protocol driver used by the scripts above
  live_check.py           smoke test of the deployed site
```

The scripts expect this repository layout (`src/`, `data/`, `tools/`), a built `site/`, and write screenshots into `shots/`.

## Configuration

`site/assets/js/config.js` — one object:

```js
window.EDS_CONFIG = {
  wa: "201000000000",   // store WhatsApp number, digits only, international format
  storeName: "EDS — الإسراء"
};
```

The number in this repository is a **placeholder**. Set the real store number before deploying; leaving it empty hides every WhatsApp button, which also disables checkout hand-off.

## Data and privacy

- `data/products_norm.json` is the shop's own catalogue, normalised from its public listing: product names, brands, categories, prices, variants and specs. Product photography belongs to the shop.
- There is **no customer data and no order data in this repository.** Orders are created in the visitor's browser and stored in `localStorage` only; the order object is then formatted into a WhatsApp message and handed to the visitor's own WhatsApp.
- No analytics, no tracking scripts, no third-party requests at runtime. Fonts are self-hosted.

## Notes on the build

- Every page is a static file, so the site works on any static host (Surge, GitHub Pages, Netlify, S3).
- The listing page renders 24 cards at a time and appends more on "load more"; filters and sorting run against the card `data-*` attributes, so there is no server round-trip.
- The WhatsApp order message carries the order number, each line with quantity and line total, the subtotal, the shipping line (or branch pickup), the customer's name and phone, and the delivery address as its own line.
