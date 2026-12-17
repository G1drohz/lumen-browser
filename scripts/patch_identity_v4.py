#!/usr/bin/env python3
"""Restore main.js from git history blob is done by caller; this only patches identity."""
from pathlib import Path
import re

main = Path("desktop/main.js")
text = main.read_text(encoding="utf-8")

NEW = r'''  function setupBrowserIdentity(ses) {
    const chromeFull = String(process.versions.chrome || '131.0.0.0');
    const major = (chromeFull.split('.')[0] || '131');
    const platform =
      process.platform === 'darwin'
        ? 'Macintosh; Intel Mac OS X 10_15_7'
        : process.platform === 'linux'
          ? 'X11; Linux x86_64'
          : 'Windows NT 10.0; Win64; x64';
    const platformCh =
      process.platform === 'darwin' ? '"macOS"' :
      process.platform === 'linux' ? '"Linux"' : '"Windows"';
    const chromeUA =
      'Mozilla/5.0 (' + platform + ') AppleWebKit/537.36 (KHTML, like Gecko) Chrome/' + chromeFull + ' Safari/537.36';
    const secChUa = '"Google Chrome";v="' + major + '", "Chromium";v="' + major + '", "Not_A Brand";v="24"';
    try { app.userAgentFallback = chromeUA; } catch (_) {}
    ses.setUserAgent(chromeUA);
    try {
      ses.webRequest.onBeforeSendHeaders((details, callback) => {
        const h = Object.assign({}, details.requestHeaders || {});
        h['User-Agent'] = chromeUA;
        h['sec-ch-ua'] = secChUa;
        h['sec-ch-ua-mobile'] = '?0';
        h['sec-ch-ua-platform'] = platformCh;
        delete h['X-Electron'];
        callback({ cancel: false, requestHeaders: h });
      });
    } catch (_) {}
  }

  function extensionsDir() {
    return path.join(app.getPath('userData'), 'extensions');
  }
  async function loadInstalledExtensions(ses) {
    try {
      const dir = extensionsDir();
      if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
      for (const name of fs.readdirSync(dir)) {
        const full = path.join(dir, name);
        try {
          if (fs.statSync(full).isDirectory() && fs.existsSync(path.join(full, 'manifest.json'))) {
            const ext = await ses.loadExtension(full, { allowFileAccess: true });
            console.log('[ext] loaded', ext.name || name, ext.id);
          }
        } catch (e) {
          console.warn('[ext] fail', name, String(e && e.message || e));
        }
      }
    } catch (e) {
      console.warn('[ext]', String(e && e.message || e));
    }
  }
'''

pat = re.compile(r"  function setupBrowserIdentity\(ses\) \{.*?\n  \}\n", re.DOTALL)
if not pat.search(text):
    raise SystemExit("setupBrowserIdentity not found")
text = pat.sub(NEW + "\n", text, count=1)

old = "    setupBrowserIdentity(ses);\n    setupPermissions(ses);"
new = "    setupBrowserIdentity(ses);\n    loadInstalledExtensions(ses).catch(() => {});\n    setupPermissions(ses);"
if old not in text:
    if "loadInstalledExtensions" not in text:
        raise SystemExit("call site missing")
else:
    text = text.replace(old, new, 1)

main.write_text(text, encoding="utf-8")
assert "Google Chrome" in text and "loadInstalledExtensions" in text
print("patched ok", len(text))
