# Almita Atık Yönetimi

Static website for the waste-management brand of **Almita Danışmanlık** (Almita Consulting), Istanbul. The brand is owned by **Mürsel Alkan**. There is no build step. GitHub Pages serves this repository from the root.

The public site origin used in canonical URLs, Open Graph and the sitemap is:

```text
https://data885.github.io/almita-atik-site
```

Search the repository for that string when the domain changes. Navigation uses relative links, so the same files work on a project URL and, later, on a custom domain.

## Enable GitHub Pages

1. Settings → Pages → Build and deployment → Deploy from a branch.
2. Branch `main`, folder `/ (root)`.
3. Save. The site is then at `https://data885.github.io/almita-atik-site/`.

`.nojekyll` is present so Pages does not run Jekyll. Do not add a `CNAME` file until the domain is ready.

## Custom domain later

1. Add a `CNAME` file containing only the hostname (for example `atik.example.com`).
2. Point DNS at GitHub Pages, and put Cloudflare in front if you use it on the other Almita sites.
3. Replace `https://data885.github.io/almita-atik-site` in `index.html`, the language folders, `sitemap.xml`, `robots.txt` and this README.
4. The 404 page already switches between the project path (`/almita-atik-site/`) and `/` when the host is not `github.io`.

## Languages

Turkish is the default and lives at the site root. English, Arabic and Russian are folders.

| | Turkish | English | Arabic | Russian |
| --- | --- | --- | --- | --- |
| Home | `/` | `/en/` | `/ar/` | `/ru/` |
| Specifications | `/sartname/` | `/en/specifications/` | `/ar/specifications/` | `/ru/specifications/` |
| Consultancy | `/danismanlik/` | `/en/consultancy/` | `/ar/consultancy/` | `/ru/consultancy/` |
| Delivery | `/uygulama/` | `/en/implementation/` | `/ar/implementation/` | `/ru/implementation/` |
| ERP module | `/erp/` | `/en/erp/` | `/ar/erp/` | `/ru/erp/` |
| Sectors | `/sektorler/` | `/en/sectors/` | `/ar/sectors/` | `/ru/sectors/` |
| ESG data | `/esg/` | `/en/esg/` | `/ar/esg/` | `/ru/esg/` |
| Guides | `/rehber/` | `/en/guides/` | `/ar/guides/` | `/ru/guides/` |
| FAQ | `/sss/` | `/en/faq/` | `/ar/faq/` | `/ru/faq/` |
| Obligation check | `/araclar/on-kontrol/` | `/en/tools/obligation-check/` | `/ar/tools/obligation-check/` | `/ru/tools/obligation-check/` |
| Calendar | `/araclar/takvim/` | `/en/tools/calendar/` | `/ar/tools/calendar/` | `/ru/tools/calendar/` |
| Checklists | `/kontrol-listeleri/` | `/en/checklists/` | `/ar/checklists/` | `/ru/checklists/` |
| Trust | `/guven/` | `/en/trust/` | `/ar/trust/` | `/ru/trust/` |
| About | `/hakkimizda/` | `/en/about/` | `/ar/about/` | `/ru/about/` |
| Contact | `/iletisim/` | `/en/contact/` | `/ar/contact/` | `/ru/contact/` |
| Assessment | `/on-degerlendirme/` | `/en/assessment/` | `/ar/assessment/` | `/ru/assessment/` |

Arabic pages set `dir="rtl"`. The language switcher stays left-to-right so TR / EN / AR / RU keep a stable order. Every page has `hreflang` for `tr`, `en`, `ar`, `ru` and `x-default` (Turkish).

Preview locally:

```bash
python3 -m http.server 8765
```

Optional regeneration (not required to deploy):

```bash
python3 _gen/build.py
```

## What the site says

Four services are one line: specification, consultancy, on-site delivery, digital tracking in Almita ERP (`https://crmalmita.com`). The ERP page follows the November 2026 module specification and separates the core from a later phase. It does not claim the product files declarations into the Ministry system.

Regulatory sentences that name a period or a threshold cite the Waste Management Regulation (Articles 9 and 13, text on mevzuat.gov.tr) or the Zero Waste Regulation (12 July 2019 and the 9 October 2021 amendment in the Official Gazette). The full Ek-4 waste-code list is not copied here. The obligation checker is informational and says so.

## Placeholders the owner must fill

All of these are marked `TODO` in the page or in `assets/js/site.js`. Nothing was invented in their place.

1. `CONTACT_EMAIL` in `assets/js/site.js` — inbox for the mailto fallback.
2. `FORMSPREE_ID` in `assets/js/site.js` — Formspree form id, if you prefer that to mailto. The endpoint shape is `https://formspree.io/f/FORMSPREE_ID`.
3. `WHATSAPP_E164` in `assets/js/site.js` — digits only, country code, no plus sign.
4. Public email, phone and street address in the footer and on the contact page (city is Istanbul; the street is `TODO`).
5. Wording of **Ücretsiz ön değerlendirme** and its fields. An HTML comment on the assessment form asks for confirmation. No response time is promised; do not add one unless you mean it.
6. PDF files for the two checklists. The lists work on the page. Suggested names: `gecici-depolama-kontrol.pdf`, `sartname-dikkat.pdf`.
7. Three case-study slots on the trust page: sector, scope, and a measured outcome only. No client name until you approve it.
8. Certificate or membership logos — none until a document is verified.
9. Three product screenshots on the ERP page (storage countdown, licence scope, declaration draft).
10. The site origin string above, plus a `CNAME` file, when the domain is bought.

## Fonts

Inter (Latin, Latin-ext subset, Cyrillic) and IBM Plex Sans Arabic are self-hosted. Inter is under the SIL Open Font License. IBM Plex Sans Arabic is copyright IBM, SIL Open Font License, with Reserved Font Name “IBM Plex”. Arabic text falls back to Noto Naskh Arabic, Noto Sans Arabic, Geeza Pro or Tahoma if the webfont is not used.

Photographs are from Unsplash (free to use under the [Unsplash License](https://unsplash.com/license)). Credit by photo id:

- `1532996122724-e3c354a0b15b` sorting bins
- `1528323273322-d81458248d40` baled cardboard
- `1611284446314-60a58ac0deb9` recovery facility
- `1581091226825-a6a2a5aee158` production line
- `1504328345606-18bbc8c9d7d1` industrial work
- `1541888946425-d81bb19240f5` construction
- `1519494026892-80bbd2d6fd0d` hospital
- `1566073771259-6a8506099945` hotel
- `1562774053-701939374585` campus
- `1545324418-cc1a3fa10c00` housing
- `1486406146926-c627a92ad1ab` offices
- `1480714378408-67cf0d13bc1b` city
