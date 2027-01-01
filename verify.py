from pathlib import Path
import hashlib, json
root = Path(__file__).resolve().parent
entries = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
listed = set()
for item in entries:
    if item['license'] != ('MIT' if item['category'] in ('vital','effects') or item['id'] in {'cammed-v8-startup','cammed-v8-idle','cammed-v8-rev'} else 'CC0-1.0') or set(item['files']) != {'wav','flac','mp3'}:
        raise SystemExit('Review ' + item['id'])
    listed.update(item['files'].values())
actual = {p.relative_to(root).as_posix() for p in root.rglob('*')
          if p.is_file() and '.git' not in p.parts}
actual -= {'.gitignore', '.gitattributes', '.nojekyll'}
if actual != listed | {'index.html','catalog.json','README.md','LICENSE','verify.py','SHA256SUMS','logo.svg','CREDITS.md'}:
    raise SystemExit('Unexpected or missing files. Review before release.')
checked = set()
for line in (root / 'SHA256SUMS').read_text().splitlines():
    digest, name = line.split('  ', 1)
    if name not in listed or hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
        raise SystemExit('Check failed for ' + name)
    checked.add(name)
if listed != checked:
    raise SystemExit('Incomplete checksums')
print('Verified',len(checked),'audio files across',len(entries),'tracks.')
