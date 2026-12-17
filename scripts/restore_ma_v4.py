#!/usr/bin/env python3
"""Restore MainActivity.kt from known-compiling commit (mobile UA + YouTube)."""
from pathlib import Path
import urllib.request

# Compiling version with mobile Chrome UA + YouTube stability (pre-broken Ecosia patch)
GOOD_SHA = "1c463b2b9f87"
URL = f"https://raw.githubusercontent.com/G1drohz/lumen-browser/{GOOD_SHA}/android/app/src/main/java/dev/g1drohz/lumen/MainActivity.kt"
out = Path("android/app/src/main/java/dev/g1drohz/lumen/MainActivity.kt")
out.parent.mkdir(parents=True, exist_ok=True)

print("Fetching MainActivity from", GOOD_SHA)
with urllib.request.urlopen(URL, timeout=30) as r:
    data = r.read()
out.write_bytes(data)
text = data.decode()
assert "PLACEHOLDER" not in text, "still PLACEHOLDER"
assert "package dev.g1drohz.lumen" in text
print("MainActivity restored", len(data), "bytes")
