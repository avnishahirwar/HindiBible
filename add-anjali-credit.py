#!/usr/bin/env python3
"""Add a neutral, requested name credit to the Hindi Bible home and About pages."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")

targets = [
    (root / "index.html", '<section class="section" id="anjali-ahirwar-credit" aria-labelledby="anjali-ahirwar-title"><h2 id="anjali-ahirwar-title">विशेष उल्लेख</h2><p><strong>Anjali Ahirwar</strong></p></section>'),
    (root / "about" / "index.html", '<section class="section panel" id="anjali-ahirwar-credit" aria-labelledby="anjali-ahirwar-title"><h2 id="anjali-ahirwar-title">विशेष उल्लेख</h2><p><strong>Anjali Ahirwar</strong></p></section>')
]

for page, block in targets:
    if not page.exists():
        raise SystemExit("Required page missing; refusing to add name credit: " + str(page))
    html = page.read_text(encoding="utf-8")
    if 'id="anjali-ahirwar-credit"' not in html:
        if "</main>" not in html:
            raise SystemExit("Main content marker missing; refusing to append credit: " + str(page))
        html = html.replace("</main>", block + "\n</main>", 1)
        page.write_text(html, encoding="utf-8")
    if html.count('id="anjali-ahirwar-credit"') != 1 or "Anjali Ahirwar" not in html:
        raise SystemExit("Name credit validation failed: " + str(page))

print("Anjali Ahirwar name credit verified on homepage and About page.")
