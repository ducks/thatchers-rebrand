"""Assemble only publishable website files, with locally restored webfonts."""
from pathlib import Path
import shutil
root = Path(__file__).resolve().parent.parent
out = root / '_site'
if out.exists(): shutil.rmtree(out)
out.mkdir()
for name in ['index.html', 'index.css']:
    shutil.copy2(root / name, out / name)
for name in ['clubhouse', 'kvell', 'industry', 'ruckus', 'the-thatch', 'shared']:
    for src in (root / name).rglob('*'):
        if src.is_file() and src.suffix.lower() in {'.html', '.css', '.js', '.svg', '.png', '.webp', '.jpg', '.woff2'}:
            target = out / src.relative_to(root)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, target)
(out / '.nojekyll').touch()
print('Built five concepts in _site/')
