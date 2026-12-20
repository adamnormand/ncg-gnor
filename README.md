# ncg-gnor — Le Groupe GESTNORD Inc. (site statique)

Static, dependency-free rebuild of `gestnord.ca`, migrated from the Kinsta-hosted WordPress multisite (main site, blog 1) on 2026-12-20. Same conventions as the other `ncg-*` and `com-*` repos.

Preview: https://adamnormand.github.io/ncg-gnor/ (redirects to `/fr/`)

## Files

| Path | Purpose |
|---|---|
| `index.html` | Redirects to `./fr/` |
| `fr/` | French: Entreprise (home), `divisions/`, `nouvelles/`, `carrieres/`, `contact/`, `assist/`, `politique-de-confidentialite/`, `landing/` |
| `fr/nouveau-site-web/`, `fr/gestnord/` | The two news posts |
| `en/...` | English version of every page above, same paths |
| `entreprise/`, `fr/entreprise/`, `en/entreprise/`, `divisions/`, `contact/`, … | Redirect stubs so old WordPress URLs keep working |
| `404.html` | Bilingual not-found page |
| `assets/site.css`, `assets/site.js` | Shared styles (charcoal/grey palette, self-hosted Manrope) and the mobile menu. No libraries |
| `assets/images/` | Original logos, hero (Fermont aerial), division photos and news images, downloaded locally |
| `assets/fonts/` | Manrope Regular + Bold (woff2) |
| `favicon.ico`, `favicon-*.png`, `apple-touch-icon.png` | Site icon (the GESTNORD "G" mark) |
| `tools/build.py` | Generator: edit the content in it, run `python3 tools/build.py`, commit |
| `.nojekyll` | Serve files as-is |

All internal links and asset paths are relative, so the site works at `https://adamnormand.github.io/ncg-gnor/` and later at `https://gestnord.ca/`.

## Notes

- The live `/en/` pages were still in French (TranslatePress installed but not translated). The `/en/` pages here are English translations of the French copy; the French text is kept verbatim, including its original typos.
- Contact has no form: the original page had none either. Contact is by phone, email (`mailto:info@gestnord.ca`) and social links.
- The Assist page no longer publishes the Zoho Assist unattended-access deployment link that was on the WordPress page; it asks visitors to contact the team instead.
- Not carried over: the WooCommerce demo shop (`/shop/`, theme demo furniture products), theme demo images, Jetpack stats, Zoho PageSense and the empty promo popup.
- The careers page links to the Zoho Recruit portal `https://carrieres.gestnord.ca/jobs/carrieres`.
- Division links go to `ewmc.ca`, `lesagetransport.ca` and `immofer.ca` (multisite subsites 2, 3 and 4).

## Publish on GitHub Pages

1. Push these files to the root of `main`.
2. Settings → Pages → Build and deployment → *Deploy from a branch* → `main` / `(root)`.

## Moving to gestnord.ca later

1. Add a `CNAME` file containing `gestnord.ca` and set the same domain in Settings → Pages.
2. At Cloudflare, point the domain at GitHub Pages:
   ```
   @    A     185.199.108.153
   @    A     185.199.109.153
   @    A     185.199.110.153
   @    A     185.199.111.153
   @    AAAA  2606:50c0:8000::153 / 2606:50c0:8001::153 / 2606:50c0:8002::153 / 2606:50c0:8003::153
   www  CNAME adamnormand.github.io
   ```
   Remove the old A record on `@` (Kinsta, 162.159.134.42) and the `_acme-challenge` Kinsta validation record. Do not touch MX, SPF/TXT or DKIM (Zoho Mail). The division domains `ewmc.ca`, `lesagetransport.ca` and `immofer.ca` are separate subsites on the same Kinsta multisite: give each a destination before retiring WordPress.
3. Tick "Enforce HTTPS" once the certificate is issued.
