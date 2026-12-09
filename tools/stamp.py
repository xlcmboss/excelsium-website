"""Add a content-hash version (?v=xxxxxxxx) to local CSS, JS and image links in the
site's HTML, so browsers fetch a file again whenever it changes.
Run from the repo root after editing CSS or images:  python3 tools/stamp.py"""
import hashlib, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
ref = re.compile(r'((?:href|src)="|srcset="[^"]*?|, )((?:css|img|js)/[^"?\s,]+)(\?v=[0-9a-f]+)?')
def ver(path):
    return hashlib.sha1((root / path).read_bytes()).hexdigest()[:8]
for page in sorted(root.glob('*.html')):
    s = page.read_text()
    t = ref.sub(lambda m: f'{m.group(1)}{m.group(2)}?v={ver(m.group(2))}' if (root / m.group(2)).is_file() else m.group(0), s)
    if t != s:
        page.write_text(t); print('stamped', page.name)
