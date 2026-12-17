#!/usr/bin/env python3
from pathlib import Path
import base64, zlib
parts = sorted(Path("scripts").glob("mzs*.txt"), key=lambda p: int(p.stem[3:]))
assert parts, "no mzs parts"
b64 = "".join(p.read_text().strip() for p in parts)
data = zlib.decompress(base64.b64decode(b64))
out = Path("android/app/src/main/java/dev/g1drohz/lumen/MainActivity.kt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(data)
text = data.decode()
assert "pillBg" in text and "PLACEHOLDER" not in text
print("MainActivity restored", len(data))
