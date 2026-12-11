# Clubhouse — Coffee & Social Club

The Municipal Club: a local, buildless website and printable identity presentation.

## Preview

```sh
cd ~/dev/thatchers-rebrand/clubhouse
python3 -m http.server 8088 --bind 127.0.0.1
```

Website: http://localhost:8088/
Brand presentation: http://localhost:8088/brand.html
Use “Print presentation” to save the identity as a PDF.

## Files

- `index.html`: customer-facing concept website.
- `brand.html`: identity, architecture, palette, type, principles, application mockups.
- `style.css`: shared design system and responsive/print layouts.
- `assets/fonts/`: user-supplied Free Lunch Regular and Rough webfonts.
- `assets/mark.svg`: small geometric C favicon.

All mockups are editable HTML/CSS. No runtime dependencies, third-party requests,
analytics, forms, or invented address, hours, prices, launch date, or founding date.
Packaging wording is concept copy, not a product specification.

Fonts were supplied from `~/dev/fonts/Free-Lunch.zip`. They are not open-source
project assets; keep them out of public source control and confirm web embedding
rights before public deployment. The local preview uses the supplied webfonts.

Before launch: supply location, hours, actual menu, contact details and photography.

The Grounds Crew uniform system is shown on three original generated cartoon staff members. `assets/grounds-crew.png` is the transparent illustration; the prompt is stored alongside it. Garment and patch lettering in the generated image is conceptual, not final production typography.
