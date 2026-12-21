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

Social and shop links live near the top of `_src/build.py` (`LINKS`). An empty one shows "(link needed)".

Nothing right now. Studio email: hello@embodiedreclamationstudio.com (footer and Contact page).

## Forms

- **Contact form** (`/contact/`) sends each message to Alynne's Zoho CRM as a new Lead, using the same Web-to-Lead form as alynnedavis.com. Each one is marked "[Embodied Reclamation Studio website]".
- **Sign-up boxes** send people to the Substack subscribe page with their email filled in.
- **Ten Minutes That Are Only Yours** links to the existing page on alynnedavis.com for now.

## Foundations assessment

- `/foundations/` is the client workbook for Embodied Self Discovery Foundations. It is a standalone page (not built by `build.py`), marked noindex, and not linked from the menu or sitemap: share the link with clients directly.
- Answers save in the client's own browser only. The "Print or save as PDF" button lets her keep or share a copy. Sending answers to Alynne online is not connected yet (hook: `window.ERS_SEND`).
