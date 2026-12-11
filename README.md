# Thatcher’s — five possible next chapters

Live site: https://ducks.github.io/thatchers-rebrand/

- `clubhouse/` — Coffee & Social Club
- `kvell/` — Coffee & Little Pleasures
- `industry/` — Coffee & Goods
- `ruckus/` — Coffee & Carryings-on
- `the-thatch/` — Coffee & Company

Each concept is a standalone static site with its own identity presentation. Meanwhile remains separate at `~/dev/meanwhile/`.

## Local preview

Run `python3 -m http.server 8093 --bind 127.0.0.1` here, then visit http://localhost:8093/.
Run `python3 scripts/build.py` followed by `python3 scripts/check.py` to assemble and validate `_site/`.

## Deployment and paid webfonts

Pushes to `main` deploy all five sites with GitHub Actions. Only site files are published, not README files or prompts. Relative paths support the GitHub Pages project prefix and each concept subdirectory.

User-supplied SimpleBits WOFF2 files are excluded from Git. `licensed-fonts.tar.gz.enc` contains the encrypted bundle. Actions decrypts it using repository secret `FONT_BUNDLE_KEY`, restores the font paths, then builds the site. No raw key is checked in or logged. AES-256-CBC with PBKDF2, 200,000 iterations. Git tracks the encrypted bundle; GitHub Secrets holds its key.

Webfonts are served publicly by the website so browsers can render them. Encryption keeps the originals out of source control, not inaccessible to website visitors. They remain proprietary, not open-source assets. SimpleBits usage terms: https://simplebits.com/licenses/.

New clones need licensed fonts restored locally or a deployment through the configured repository. To update fonts, recreate the tar.gz using project-relative font paths, encrypt with a new random key, update the GitHub secret, and commit the new encrypted bundle together.

Concept artwork and fictional storytelling are not announcements of operational changes at Thatcher’s Coffee. Generated raster illustrations are design studies, not production separations.
