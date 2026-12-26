#!/usr/bin/env python3
"""Add an original, factual Hindi Bible app and offline access directory."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
out = root / "apps" / "index.html"
out.parent.mkdir(parents=True, exist_ok=True)

html = """<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>हिंदी बाइबिल ऐप डाउनलोड और ऑफलाइन पढ़ें | पवित्र बाइबिल</title>
<meta name="description" content="हिंदी बाइबिल मोबाइल पर पढ़ें, होम स्क्रीन पर इंस्टॉल करें या पूरी 66 पुस्तकों वाली वेबसाइट ऑफलाइन डाउनलोड करें। Android ऐप और Windows, macOS, Linux के लिए निर्देश।">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="https://hindi-bible.pages.dev/apps/">
<meta property="og:type" content="website">
<meta property="og:title" content="हिंदी बाइबिल ऐप और ऑफलाइन डाउनलोड">
<meta property="og:description" content="मोबाइल, डेस्कटॉप और बिना इंटरनेट पढ़ने के विकल्प।">
<meta property="og:url" content="https://hindi-bible.pages.dev/apps/">
<meta property="og:image" content="https://hindi-bible.pages.dev/assets/hindi-bible-social.svg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://hindi-bible.pages.dev/assets/hindi-bible-social.svg">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"हिंदी बाइबिल ऐप और ऑफलाइन डाउनलोड","inLanguage":"hi","url":"https://hindi-bible.pages.dev/apps/","description":"हिंदी बाइबिल पढ़ने, इंस्टॉल करने और ऑफलाइन उपयोग करने के विकल्प।","isPartOf":{"@type":"WebSite","name":"पवित्र बाइबिल — हिंदी","url":"https://hindi-bible.pages.dev/"}}</script>
<style>
:root{color-scheme:light;--ink:#172b43;--muted:#52647a;--line:#dbe3ec;--paper:#f5f7fa;--brand:#203a5b}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.7 system-ui,-apple-system,"Noto Sans Devanagari",sans-serif}
header,main,footer{width:min(920px,calc(100% - 32px));margin:auto}header{padding:24px 0}nav a{margin-right:16px;color:var(--brand)}main{padding:12px 0 56px}h1{font-size:clamp(2rem,5vw,3rem);line-height:1.2}h2{margin-top:32px}p{color:var(--muted)}.card{background:white;border:1px solid var(--line);border-radius:16px;padding:22px;margin:18px 0}.cta{display:inline-block;background:var(--brand);color:white;text-decoration:none;padding:10px 16px;border-radius:9px;margin:6px 8px 6px 0}.secondary{color:var(--brand);font-weight:650}.note{border-left:4px solid var(--brand);padding:10px 16px;background:#eaf0f7}footer{border-top:1px solid var(--line);padding:22px 0;color:var(--muted)}
</style>
</head>
<body>
<header><nav aria-label="मुख्य नेविगेशन"><a href="/">होम</a><a href="/books/">सभी पुस्तकें</a><a href="/reader/">बाइबिल रीडर</a><a href="/downloads/">ऑफलाइन पैक</a></nav></header>
<main>
<h1>हिंदी बाइबिल ऐप और डाउनलोड</h1>
<p>अपने मोबाइल या कंप्यूटर पर पवित्र बाइबिल पढ़ने का तरीका चुनें। वेबसाइट में 66 पुस्तकें, 1,189 अध्याय, खोज, बुकमार्क और पढ़ने के साधन उपलब्ध हैं।</p>
<section class="card">
<h2>Android पर Bible App</h2>
<p>Free Bibles India अपने Bible app catalogue में Android ऐप उपलब्ध कराता है। ऐप का प्रकाशक और उपलब्धता Google Play पर स्वयं जाँचें। यह बाहरी ऐप है; इसका स्वामित्व इस वेबसाइट का नहीं है।</p>
<a class="cta" href="https://play.google.com/store/apps/developer?id=The+Love+Fellowship" data-external-approved="true" target="_blank" rel="noopener noreferrer">Google Play पर ऐप देखें ↗</a>
<a class="secondary" href="https://www.freebiblesindia.in/bibleapps/index.html" data-external-approved="true" target="_blank" rel="noopener noreferrer">Free Bibles India का ऐप कैटलॉग ↗</a>
</section>
<section class="card">
<h2>मोबाइल पर इस वेबसाइट को इंस्टॉल करें</h2>
<p>Android या समर्थित मोबाइल ब्राउज़र में वेबसाइट खोलें। ब्राउज़र मेनू से “Add to Home screen” या “Install app” चुनें। यह सुविधा ब्राउज़र और डिवाइस पर निर्भर करती है।</p>
<a class="cta" href="/">हिंदी बाइबिल खोलें</a>
</section>
<section class="card">
<h2>Windows, macOS और Linux पर ऑफलाइन पढ़ें</h2>
<p>पूरी वेबसाइट ZIP पैक में डाउनलोड करें। इसमें Bible पाठ, 66 पुस्तकें, 1,189 अध्याय और ऑफलाइन खोज डेटा शामिल है। ZIP निर्देशों के अनुसार Python 3 के साथ स्थानीय सर्वर से चलाएँ।</p>
<a class="cta" href="/downloads/hindi-bible-offline.zip">ऑफलाइन ZIP डाउनलोड करें</a>
<a class="secondary" href="/downloads/">डाउनलोड निर्देश पढ़ें</a>
</section>
<section class="card">
<h2>इंटरनेट के साथ सीधे पढ़ें</h2>
<p>किसी ऐप को इंस्टॉल किए बिना मोबाइल और डेस्कटॉप ब्राउज़र में पूरी हिंदी बाइबिल पढ़ें।</p>
<a class="cta" href="/reader/">पुस्तक और अध्याय चुनें</a>
<a class="secondary" href="/search/">बाइबिल में खोजें</a>
</section>
<p class="note">iOS के लिए किसी आधिकारिक App Store listing की पुष्टि इस समय नहीं हुई है। गलत या अनधिकृत डाउनलोड लिंक देने के बजाय हम केवल सत्यापित विकल्प दिखाते हैं।</p>
</main>
<footer>© पवित्र बाइबिल — हिंदी · <a href="/about/">हमारे बारे में</a> · <a href="/privacy/">गोपनीयता</a> · <a href="/contact/">संपर्क</a></footer>
</body></html>
"""
out.write_text(html, encoding="utf-8")

homepage = root / "index.html"
if homepage.exists():
    homepage_text = homepage.read_text(encoding="utf-8")
    if 'href="/apps/"' not in homepage_text:
        section = '<section class="section"><h2>ऐप और ऑफलाइन डाउनलोड</h2><p>मोबाइल पर इंस्टॉल करें या कंप्यूटर पर पूरी हिंदी बाइबिल ऑफलाइन पढ़ें।</p><a href="/apps/">ऐप और डाउनलोड विकल्प देखें →</a></section>'
        if "</main>" not in homepage_text:
            raise SystemExit("Homepage main element missing; refusing to add app navigation")
        homepage_text = homepage_text.replace("</main>", section + "</main>", 1)
        homepage.write_text(homepage_text, encoding="utf-8")

sitemap = root / "sitemap.xml"
if not sitemap.exists():
    raise SystemExit("sitemap.xml missing; refusing to create an incomplete sitemap")
sitemap_text = sitemap.read_text(encoding="utf-8")
url = "https://hindi-bible.pages.dev/apps/"
if url not in sitemap_text:
    entry = "<url><loc>" + url + "</loc><lastmod>2026-12-26</lastmod></url>"
    if "</urlset>" not in sitemap_text:
        raise SystemExit("Unexpected sitemap format; refusing to rewrite it")
    sitemap_text = sitemap_text.replace("</urlset>", entry + "</urlset>", 1)
    sitemap.write_text(sitemap_text, encoding="utf-8")
print("Created /apps/ with Android, PWA/home-screen and desktop offline options; sitemap updated.")
