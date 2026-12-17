#!/usr/bin/env python3
"""Restore MainActivity.kt from known-good commit (Ecosia UI + animations)."""
from pathlib import Path
import urllib.request

GOOD_SHA = "223e06088d89"
URL = f"https://raw.githubusercontent.com/G1drohz/lumen-browser/{GOOD_SHA}/android/app/src/main/java/dev/g1drohz/lumen/MainActivity.kt"
out = Path("android/app/src/main/java/dev/g1drohz/lumen/MainActivity.kt")
out.parent.mkdir(parents=True, exist_ok=True)

print("Fetching MainActivity from", GOOD_SHA)
with urllib.request.urlopen(URL, timeout=30) as r:
    data = r.read()
out.write_bytes(data)
text = data.decode()
assert "PLACEHOLDER" not in text, "still PLACEHOLDER"
assert "pillBg" in text, "missing pillBg"
print("MainActivity restored", len(data), "bytes")
