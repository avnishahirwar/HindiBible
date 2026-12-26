#!/usr/bin/env python3
"""Provide crawlable first-render content for the dynamic daily study page."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
page = root / "daily" / "index.html"
if not page.exists():
    raise SystemExit("daily/index.html missing")
text = page.read_text(encoding="utf-8")
replacements = [
    ('<h2 id="daily-reference">आज का वचन</h2>', '<h2 id="daily-reference">भजन संहिता 23:1</h2>'),
    ('<blockquote id="daily-verse">वचन लोड हो रहा है…</blockquote>', '<blockquote id="daily-verse">यहोवा मेरा चरवाहा है, मुझे कुछ घटी न होगी।</blockquote>'),
    ('<a id="daily-open" href="/">पूरा अध्याय पढ़ें →</a>', '<a id="daily-open" href="/bible/19/23.html#v1">पूरा अध्याय पढ़ें →</a>'),
    ('<p id="daily-reflection"></p>', '<p id="daily-reflection">आज इस पद को धीरे-धीरे पढ़ें। कौन-सा शब्द आपके मन में ठहरता है?</p>'),
    ('<p id="daily-fact"></p>', '<p id="daily-fact">भजन संहिता 150 अध्यायों का संग्रह है।</p>'),
    ('<p id="daily-word"></p>', '<p id="daily-word">अनुग्रह — परमेश्वर की कृपा और उपहार</p>'),
    ('<a id="daily-word-link" href="/dictionary/">शब्दकोश में अर्थ पढ़ें →</a>', '<a id="daily-word-link" href="/dictionary/anugrah/">शब्दकोश में अर्थ पढ़ें →</a>'),
    ('<p id="quiz-question"></p><div id="quiz-options"></div>', '<p id="quiz-question">दस आज्ञाएँ किस पुस्तक में दी गई हैं?</p><div id="quiz-options"><label style="display:block"><input type="radio" name="daily-quiz" value="0"> उत्पत्ति</label><label style="display:block"><input type="radio" name="daily-quiz" value="1"> निर्गमन</label><label style="display:block"><input type="radio" name="daily-quiz" value="2"> भजन संहिता</label><label style="display:block"><input type="radio" name="daily-quiz" value="3"> मत्ती</label></div>')
]
for old, new in replacements:
    if old not in text:
        # A later canonical-URL normalization pass may already have changed only the href.
        if new not in text and not (
            'id="daily-open"' in old
            and re.search(r'<a id="daily-open" href="[^"]*">पूरा अध्याय पढ़ें →</a>', text)
        ):
            raise SystemExit("Daily page template changed; expected marker missing: " + old[:80])
    else:
        text = text.replace(old, new, 1)
if "वचन लोड हो रहा है" in text or '<p id="daily-fact"></p>' in text:
    raise SystemExit("Daily page still contains empty crawler-facing content")
page.write_text(text, encoding="utf-8")
print("Daily page first-render text verified: verse, reflection, fact, word and quiz are present in HTML.")

# This runs once before page generators and once after them; the second pass
# covers every generated static page as well as the original source pages.
# Site-wide crawl and sharing hygiene: use one homepage URL and a site-owned
# social preview image. Preserve existing page-specific OG metadata.
from urllib.parse import urlparse

og_image = "https://hindi-bible.pages.dev/assets/hindi-bible-social.svg"
html_count = 0
homepage_links_fixed = 0
og_images_added = 0
for html_path in sorted(root.rglob("*.html")):
    source = html_path.read_text(encoding="utf-8")
    before = source
    source = source.replace('href="https://hindi-bible.pages.dev/index.html"', 'href="https://hindi-bible.pages.dev/"')
    source = source.replace('href="/index.html"', 'href="/"')
    source = re.sub(
        r'((?:href|content)=["\'])(https://hindi-bible\.pages\.dev)?(/bible/\d{2}/\d+)\.html([?#][^"\']*)?(["\'])',
        r'\1\2\3\4\5',
        source,
        flags=re.I
    )
    source = re.sub(
        r'((?:href|content)=["\'])(https://hindi-bible\.pages\.dev)?(/bible/\d{2})/index\.html(["\'])',
        r'\1\2\3/\4',
        source,
        flags=re.I
    )
    if source != before:
        homepage_links_fixed += 1
    if 'property="og:image"' not in source:
        tag = '<meta property="og:image" content="' + og_image + '">'
        if "</head>" not in source:
            raise SystemExit("HTML page head missing while adding social preview: " + str(html_path))
        source = source.replace("</head>", tag + "</head>", 1)
        og_images_added += 1
    if 'name="twitter:card"' not in source:
        tag = '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="' + og_image + '">'
        source = source.replace("</head>", tag + "</head>", 1)
    if source != before:
        html_path.write_text(source, encoding="utf-8")
    html_count += 1
if html_count < 1300:
    raise SystemExit("Unexpectedly few HTML pages received site-wide SEO hygiene: " + str(html_count))
# Consolidate legacy extensionless chapter aliases and the root index alias.
redirects = root / "_redirects"
redirect_rules = "/index.html / 301\n"
redirects.write_text(redirect_rules, encoding="utf-8")
sitemap = root / "sitemap.xml"
if sitemap.exists():
    sitemap_text = sitemap.read_text(encoding="utf-8")
    sitemap_text = re.sub(
        r'(<loc>https://hindi-bible\.pages\.dev/bible/\d{2}/\d+)\.html(</loc>)',
        r'\1\2',
        sitemap_text
    )
    sitemap.write_text(sitemap_text, encoding="utf-8")
home = root / "index.html"
if home.exists():
    home_text = home.read_text(encoding="utf-8")
    home_text = re.sub(
        r'<meta\s+name=["\']description["\'][^>]*>',
        '<meta name="description" content="हिंदी बाइबिल ऑनलाइन पढ़ें: 66 पुस्तकें, 1,189 अध्याय और 31,102 पद। खोजें, सुनें और मोबाइल या कंप्यूटर पर ऑफलाइन पढ़ें।">',
        home_text,
        count=1,
        flags=re.I
    )
    home_text = home_text.replace(
        '<h1>पवित्र बाइबिल</h1>',
        '<h1>पवित्र बाइबिल — हिंदी बाइबिल ऑनलाइन</h1>'
    )
    home_text = home_text.replace(
        '<p>पुराने और नए नियम की सभी 66 पुस्तकें, अध्याय और पद — एक सरल, साफ़ और मोबाइल-अनुकूल हिंदी पाठक में।</p>',
        '<p>हिंदी बाइबिल ऑनलाइन पढ़ें — पुराने और नए नियम की सभी 66 पुस्तकें, 1,189 अध्याय और 31,102 पद। मोबाइल पर खोजें, सुनें और ऑफलाइन पढ़ने के साधन पाएँ।</p>'
    )
    home.write_text(home_text, encoding="utf-8")
asset = root / "assets" / "hindi-bible-social.svg"
if not asset.exists() or asset.stat().st_size < 300:
    raise SystemExit("Site-owned Open Graph image missing or too small.")
print("SEO hygiene verified: " + str(html_count) + " HTML pages checked; " + str(homepage_links_fixed) + " pages had homepage links normalized; " + str(og_images_added) + " missing Open Graph images added; Twitter large-image metadata and canonical homepage links normalized.")
