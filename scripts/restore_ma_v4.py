#!/usr/bin/env python3
"""Restore MainActivity.kt from zlib+base64 chunks scripts/maz*.txt"""
from pathlib import Path
import base64, zlib

parts = sorted(Path("scripts").glob("maz*.txt"), key=lambda p: p.name)
assert parts, "no maz*.txt parts"
b64 = "".join(p.read_text().strip() for p in parts)
data = zlib.decompress(base64.b64decode(b64))
out = Path("android/app/src/main/java/dev/g1drohz/lumen/MainActivity.kt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(data)
text = data.decode()
assert "pillBg" in text and "PLACEHOLDER" not in text
assert text.count("{") == text.count("}")
print("MainActivity restored", len(data), "bytes")
