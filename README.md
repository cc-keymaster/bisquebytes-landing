# bisquebytes-landing

Website for Bisque & Bytes, served by GitHub Pages at https://bisquebytes.pro.

Static HTML, no cookies, no external fonts. Visitor statistics: Cloudflare Web Analytics (described in `datenschutz.html`).

- `src/build.py` holds all texts (German and English side by side) and writes `index.html`, `kreativstudios.html`, `grosshaendler.html` and `app.html`. Edit it, run `python3 src/build.py`, and commit the generated pages too. Do not edit those four by hand.
- `site.css`, `site.js`: shared design and language switch. Raise `V` in `build.py` when either changes.
- `datenschutz.html`, `impressum.html`, `legal.css`: edited by hand.

Push to `main` and GitHub Pages republishes within a minute or two.

To do: add the legal representative, postcode and phone number to the Impressum.
