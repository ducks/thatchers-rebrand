"""Check all local page, image, stylesheet, script and webfont references."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re
root = Path(__file__).resolve().parent.parent / '_site'
errors = []
class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for key,value in attrs:
            if key in {'href','src'} and value: check(file,value)
def check(source, value):
    u=urlsplit(value)
    if u.scheme or u.netloc or not u.path: return
    if u.path.startswith('/'):
        errors.append(f'{source.relative_to(root)}: root-relative {value}');return
    target=(source.parent/unquote(u.path)).resolve()
    if target.is_dir(): target=target/'index.html'
    if not target.is_file(): errors.append(f'{source.relative_to(root)}: missing {value}')
for file in root.rglob('*'):
    if file.suffix=='.html': Links().feed(file.read_text())
    elif file.suffix=='.css':
        for value in re.findall(r'url\([\"\']?([^\)\"\']+)',file.read_text()): check(file,value)
if errors: raise SystemExit('\n'.join(errors))
print('All local page and asset references resolve.')
