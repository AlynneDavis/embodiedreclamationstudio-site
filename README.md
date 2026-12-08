# Embodied Reclamation Studio website

The site for **www.embodiedreclamationstudio.com**, built from the approved homepage mockup.
Plain HTML and CSS, no framework, hosted on GitHub Pages.

## How it is put together

- `_src/pages/*.html` holds the words for each page. The comment at the top of each file sets the page address, title, Google description and banner heading.
- `_src/build.py` wraps every page in the shared header and footer and writes the finished pages (`index.html`, `about/index.html`, …) plus `sitemap.xml`.
- `assets/css/site.css` is the whole visual system (colours, fonts, layout).
- `assets/img/` holds the logos, emblem, headshot, hero and founder artwork.

To change something: edit the file in `_src/pages/`, then run `python3 _src/build.py` and commit both the source and the rebuilt pages.

## Still needed from Alynne

Fill these in near the top of `_src/build.py` (`LINKS`) and rebuild. Until then the site shows "(link needed)":

- Facebook page address
- Etsy shop address
- Amazon address
- Studio email (once it exists in Zoho), if it should appear on the site

## Forms

- **Contact form** (`/contact/`) sends each message to Alynne's Zoho CRM as a new Lead, using the same Web-to-Lead form as alynnedavis.com. Each one is marked "[Embodied Reclamation Studio website]".
- **Sign-up boxes** send people to the Substack subscribe page with their email filled in.
- **Ten Minutes That Are Only Yours** links to the existing page on alynnedavis.com for now.
