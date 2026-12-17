#!/usr/bin/env python3
from pathlib import Path
import base64
parts = sorted(Path('scripts').glob('main_b64_*.txt'))
assert parts, 'no parts'
b64 = ''.join(p.read_text().strip() for p in parts)
data = base64.b64decode(b64)
out = Path('desktop/main.js')
out.write_bytes(data)
t = data.decode()
assert 'loadInstalledExtensions' in t and 'Google Chrome' in t
print('main.js restored', len(data))
