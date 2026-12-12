# Kvell — Coffee & Little Pleasures

Three identity explorations, each with an equivalent physical application set
and a standalone website preview. Local concept work, not a public launch.

Run `python3 -m http.server 8089 --bind 127.0.0.1` here, then open:

- http://localhost:8089/ — comparison and brief
- /sunshine.html, /sweet.html, /morning.html — full identity presentations
- /sunshine-site.html, /sweet-site.html, /morning-site.html — website concepts

Each presentation includes a print button and an accessible one-color toggle.
Use the browser print dialog to export PDFs. Layouts adapt to narrow screens.

## Design system

`style.css` owns palette variables, typography, mockups, responsive and print
styles. `app.js` only handles monochrome and printing. `directions.json` records
the creative rationale and palette values; HTML is static, with no build step.
Illustrations are original inline SVG. Physical mockups are editable HTML/CSS,
not photographs or production artwork. There are no external asset requests.

Kyroh (Regular, Medium, Bold) is the sole display family, supplied locally.
Arial/system sans supports functional information. Alternate display fonts are out of scope for now.
Font binaries are ignored for source control; retain the appropriate font
license for any public deployment. No fonts are installed globally.

The supplied brief establishes the potential Thatcher's Coffee relationship.
The storefront is a generic design study, not an architectural rendering of
its current premises. Menu items are illustrative; prices, hours, operating
claims, reward terms, and launch details are deliberately unconfirmed.
Pastime appears only as the coffee credit, without sharing Clubhouse branding.

Next production work: choose a direction, commission actual facade measurements,
proof small-format marks and garment embroidery, confirm menus/contact details,
and prepare supplier-specific vector artwork with approved font outlines.

## Generated character artwork

Each direction now uses an original generated raster illustration: a coffee-drinking sun, an expressive croissant, and two café regulars. Transparent masters and prompts are in `assets/`. Typography remains Kyroh. These are conceptual illustrations; one-color print requires production separation.

Original generated cartoon staff illustrate the uniform system on the site and presentation. Artwork and generation prompts are in `assets/`. Garment lettering is a concept illustration, not production-ready font artwork.
