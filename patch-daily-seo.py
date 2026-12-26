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
# Improve chapter and topic page titles after all content generators have run.
for chapter_path in (root / "bible").glob("[0-9][0-9]/*.html"):
    if not re.fullmatch(r"\d+\.html", chapter_path.name):
        continue
    chapter_text = chapter_path.read_text(encoding="utf-8")
    title_match = re.search(r"<title>(.*?)</title>", chapter_text, re.I | re.S)
    if title_match and title_match.group(1).endswith(" — हिंदी बाइबिल"):
        base_title = title_match.group(1)[:-len(" — हिंदी बाइबिल")]
        new_title = base_title + " अध्याय — हिंदी बाइबिल ऑनलाइन"
        chapter_text = chapter_text[:title_match.start(1)] + new_title + chapter_text[title_match.end(1):]
        chapter_path.write_text(chapter_text, encoding="utf-8")

topics_page = root / "topics" / "index.html"
if topics_page.exists():
    topics_text = topics_page.read_text(encoding="utf-8")
    topics_text = topics_text.replace(
        "<title>विषयवार बाइबिल पद — हिंदी</title>",
        "<title>हिंदी बाइबिल के विषयवार पद — पढ़ें और खोजें</title>"
    )
    topics_text = topics_text.replace(
        "प्रार्थना, प्रेम, विश्वास, शांति, आशा और जीवन के अन्य विषयों पर हिंदी बाइबिल के चुने हुए पद।",
        "हिंदी बाइबिल के विषयवार पद पढ़ें: प्रेम, विश्वास, प्रार्थना, शांति, आशा और क्षमा पर चुने हुए पद और संदर्भ।"
    )
    topics_page.write_text(topics_text, encoding="utf-8")

audio_page = root / "audio" / "index.html"
if audio_page.exists():
    audio_text = audio_page.read_text(encoding="utf-8")
    audio_text = audio_text.replace(
        "अपने डिवाइस की हिंदी आवाज़ से हिंदी बाइबिल के अध्याय सुनें।",
        "हिंदी ऑडियो बाइबिल सुनें: अध्याय चुनें और अपने ब्राउज़र की टेक्स्ट-टू-स्पीच आवाज़ से हिंदी बाइबिल सुनें।"
    )
    if 'id="audio-guide"' not in audio_text and "</main>" in audio_text:
        audio_guide = """<section id="audio-guide" class="section"><h2>हिंदी बाइबिल कैसे सुनें?</h2><p>पहले पुस्तक और अध्याय चुनें, फिर सुनना शुरू करें। उपलब्ध नियंत्रणों से पढ़ना रोकें, दोबारा शुरू करें और अपनी सुविधा के अनुसार आवाज़ की गति बदलें। आप स्क्रीन पर पदों को पढ़ते हुए उसी अध्याय को सुन सकते हैं।</p><h2>आवाज़ कैसे काम करती है?</h2><p>यह पेज आपके ब्राउज़र और डिवाइस की टेक्स्ट-टू-स्पीच सुविधा का उपयोग करता है; यह पहले से रिकॉर्ड की गई ऑडियो फ़ाइल नहीं है। हिंदी आवाज़ों की उपलब्धता आपके ऑपरेटिंग सिस्टम, ब्राउज़र और इंस्टॉल की गई भाषा सुविधाओं पर निर्भर करती है। कुछ डिवाइस आवाज़ डाउनलोड करने की माँग कर सकते हैं।</p><h2>आवाज़ न सुनाई दे तो क्या करें?</h2><p>डिवाइस का वॉल्यूम जाँचें, ब्राउज़र को नवीनतम संस्करण में खोलें और सिस्टम की Speech या Text-to-Speech सेटिंग में हिंदी आवाज़ उपलब्ध होने की पुष्टि करें। यदि कोई हिंदी आवाज़ उपलब्ध नहीं है, तो आप सामान्य बाइबिल रीडर में अध्याय पढ़ सकते हैं।</p><h2>क्या ऑडियो सुनना मुफ़्त है?</h2><p>वेबसाइट का रीडर और ब्राउज़र-आधारित सुनने का नियंत्रण निःशुल्क है। आवाज़ आपके डिवाइस या ब्राउज़र से आती है; इसकी गुणवत्ता और उपलब्धता डिवाइस के अनुसार अलग हो सकती है।</p></section>"""
        audio_text = audio_text.replace("</main>", audio_guide + "</main>", 1)
    audio_page.write_text(audio_text, encoding="utf-8")

llms = root / "llms.txt"
llms.write_text("""# पवित्र बाइबिल — हिंदी

> निःशुल्क हिंदी बाइबिल रीडर: पुराने और नए नियम की 66 पुस्तकें, 1,189 अध्याय और 31,102 पद।

## मुख्य पृष्ठ
- https://hindi-bible.pages.dev/ — हिंदी बाइबिल ऑनलाइन पढ़ें
- https://hindi-bible.pages.dev/books/ — सभी बाइबिल पुस्तकें
- https://hindi-bible.pages.dev/reader/ — बाइबिल रीडर
- https://hindi-bible.pages.dev/search/ — पूरी बाइबिल में खोज
- https://hindi-bible.pages.dev/topics/ — विषयवार बाइबिल पद
- https://hindi-bible.pages.dev/audio/ — ब्राउज़र टेक्स्ट-टू-स्पीच से सुनें
- https://hindi-bible.pages.dev/study/ — बाइबिल अध्ययन संसाधन
- https://hindi-bible.pages.dev/apps/ — ऐप और ऑफलाइन डाउनलोड
- https://hindi-bible.pages.dev/sitemap.xml — XML sitemap

## वेबसाइट की विशेषताएँ
- 66 पुस्तकें: 39 पुराने नियम में और 27 नए नियम में।
- 1,189 अध्याय और 31,102 पद।
- खोज, बुकमार्क, पढ़ने की योजना, विषयवार पद और ब्राउज़र-आधारित टेक्स्ट-टू-स्पीच।
- मोबाइल-अनुकूल रीडर और उपलब्ध ऑफलाइन उपयोग विकल्प।

## स्रोत और उपयोग
- वेबसाइट पर प्रकाशित हिंदी बाइबिल पाठ का स्रोत-श्रेय और लाइसेंस विवरण वेबसाइट के संबंधित पृष्ठों पर देखें।
- किसी भी पद का उद्धरण करते समय पुस्तक, अध्याय और पद का संदर्भ दें।
- यह साइट धार्मिक अध्ययन और व्यक्तिगत पठन के लिए है; किसी अनुवाद के अधिकार और उपयोग-शर्तें उसके स्रोत के अनुसार लागू होती हैं।
""", encoding="utf-8")
asset = root / "assets" / "hindi-bible-social.svg"
if not asset.exists() or asset.stat().st_size < 300:
    raise SystemExit("Site-owned Open Graph image missing or too small.")
print("SEO hygiene verified: " + str(html_count) + " HTML pages checked; " + str(homepage_links_fixed) + " pages had homepage links normalized; " + str(og_images_added) + " missing Open Graph images added; Twitter large-image metadata and canonical homepage links normalized.")
