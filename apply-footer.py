#!/usr/bin/env python3
"""Ensure the homepage has Google Search Console verification and every page has one neutral footer."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
verification_meta = '<meta name="google-site-verification" content="000F9phkCh4myuTDqBm6YEXqZl9I0ZGteTvddMAHGUU">'
homepage = root / "index.html"
if not homepage.exists():
    raise SystemExit("Homepage index.html missing")

home_html = homepage.read_text(encoding="utf-8")
verification_count = home_html.count('name="google-site-verification"')
if verification_count == 0:
    if "</head>" not in home_html:
        raise SystemExit("Cannot add Google verification: homepage head end missing")
    home_html = home_html.replace("</head>", f"  {verification_meta}\n</head>", 1)
elif verification_count == 1 and verification_meta in home_html:
    pass
else:
    raise SystemExit("Google verification tag conflict or duplicate found; refusing to overwrite an existing tag")

if home_html.count(verification_meta) != 1:
    raise SystemExit("Google verification tag validation failed")
homepage.write_text(home_html, encoding="utf-8")

old_footer = """<footer class="site-footer"><div class="footer-inner"><div><strong>पवित्र बाइबिल — हिंदी</strong><p>पाठ स्रोत: Wordproject की हिंदी बाइबिल (HHBD / Dharmasastra)। मूल पदों के शब्द और विराम-चिह्नों को जस-का-तस रखा गया है। <a href="https://www.wordproject.org/">Wordproject</a> · <a href="https://wordproject.org/bibles/resources/languages/hindi/1-disclaimer.htm">हिंदी उपयोग शर्तें</a></p></div><div><p>इस वेबसाइट का पाठ और उसकी शुद्धता मूल स्रोत पर निर्भर है। किसी त्रुटि को सुधारने के लिए कृपया <a href="https://www.wordproject.org/contact/new/disclaim.htm">Wordproject से संपर्क</a> करें।</p><p class="footer-small">पढ़ने की प्रगति और बुकमार्क केवल आपके इस ब्राउज़र में सहेजे जाते हैं।</p></div></div></footer>"""
new_footer = """<footer class="site-footer"><div class="footer-inner"><div><strong>पवित्र बाइबिल — हिंदी</strong><p>इस वेबसाइट पर पवित्र बाइबिल का पाठ सरल और सुविधाजनक रूप में उपलब्ध है। मूल पदों के शब्दों और विराम-चिह्नों में कोई संपादकीय बदलाव नहीं किया गया है।</p></div><div><p>यह डिजिटल संस्करण बाइबिल पठन और अध्ययन को सहज बनाने के उद्देश्य से प्रस्तुत किया गया है। किसी पद को उद्धृत या साझा करते समय उसका पूरा संदर्भ अवश्य दें।</p><p class="footer-small">आपकी पढ़ने की प्रगति और बुकमार्क केवल इसी ब्राउज़र में स्थानीय रूप से सहेजे जाते हैं।</p></div></div></footer>"""

pages = sorted(root.rglob("*.html"))
if len(pages) < 1256:
    raise SystemExit(f"Expected at least 1,256 HTML pages; found {len(pages)}")

for page in pages:
    text = page.read_text(encoding="utf-8")
    old_count = text.count(old_footer)
    new_count = text.count(new_footer)
    if old_count == 1 and new_count == 0:
        text = text.replace(old_footer, new_footer, 1)
    elif old_count == 0 and new_count == 1:
        pass
    elif old_count == 0 and new_count == 0:
        if "</body>" not in text:
            raise SystemExit(f"Cannot add footer: body end missing in {page}")
        text = text.replace("</body>", new_footer + "</body>", 1)
    else:
        raise SystemExit(f"Footer consistency check failed: {page}")
    if text.count(new_footer) != 1 or "Wordproject" in text:
        raise SystemExit(f"Footer validation failed: {page}")
    page.write_text(text, encoding="utf-8")

print(f"Google verification tag verified on homepage; neutral footer verified on all {len(pages)} HTML pages.")
