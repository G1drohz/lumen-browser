#!/usr/bin/env python3
"""Restore MainActivity.kt from compiling commit and fix Kotlin regex escape."""
from pathlib import Path
import urllib.request

GOOD_SHA = "1c463b2b9f87"
URL = f"https://raw.githubusercontent.com/G1drohz/lumen-browser/{GOOD_SHA}/android/app/src/main/java/dev/g1drohz/lumen/MainActivity.kt"
out = Path("android/app/src/main/java/dev/g1drohz/lumen/MainActivity.kt")
out.parent.mkdir(parents=True, exist_ok=True)

print("Fetching MainActivity from", GOOD_SHA)
with urllib.request.urlopen(URL, timeout=30) as r:
    data = r.read()
text = data.decode()
# Fix illegal single-backslash \d in raw string for Kotlin
bad = 'Regex("Chrome/([\\d.]+)")'  # matches file content with one \
# Actually file has one backslash: Chrome/([\d.]+)
bad = 'Regex("Chrome/([\d.]+)")'
good = 'Regex("Chrome/([\\d.]+)")'
if bad in text:
    text = text.replace(bad, good, 1)
    print("fixed Chrome regex escape")
assert "PLACEHOLDER" not in text
assert "package dev.g1drohz.lumen" in text
out.write_text(text)
print("MainActivity restored", len(text), "bytes")
