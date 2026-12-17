#!/usr/bin/env python3
"""Restore MainActivity.kt from compiling commit and fix Kotlin regex escape."""
from pathlib import Path
import urllib.request
import re

GOOD_SHA = "1c463b2b9f87"
URL = f"https://raw.githubusercontent.com/G1drohz/lumen-browser/{GOOD_SHA}/android/app/src/main/java/dev/g1drohz/lumen/MainActivity.kt"
out = Path("android/app/src/main/java/dev/g1drohz/lumen/MainActivity.kt")
out.parent.mkdir(parents=True, exist_ok=True)

print("Fetching MainActivity from", GOOD_SHA)
with urllib.request.urlopen(URL, timeout=30) as r:
    text = r.read().decode()
# Fix: Chrome/([\d.]+) -> Chrome/([\\d.]+)  (illegal single-backslash in Kotlin string)
text2, n = re.subn(r'Regex\("Chrome/\(\[\\d\.\]\+\)"\)', r'Regex("Chrome/([\\d.]+)")', text, count=1)
if n:
    print("fixed Chrome regex escape via re")
    text = text2
else:
    # fallback byte-level: replace the exact bad sequence
    text = text.replace("Chrome/([\d.]+)", "Chrome/([\\d.]+)", 1)
    print("fixed Chrome regex escape via replace")
assert "PLACEHOLDER" not in text
assert "package dev.g1drohz.lumen" in text
out.write_text(text)
print("MainActivity restored", len(text), "bytes")
