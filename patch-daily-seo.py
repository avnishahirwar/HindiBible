#!/usr/bin/env python3
"""Provide crawlable first-render content for the dynamic daily study page."""
from pathlib import Path
import re
import sys
from urllib.parse import urljoin, urlunparse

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


# People-first SEO improvements: clearer site definition, original book study guides,
# Markdown discovery links, and canonical internal routes.
home = root / "index.html"
home_text = home.read_text(encoding="utf-8")
home_intro = ("यह वेबसाइट पवित्र बाइबिल का निःशुल्क हिंदी ऑनलाइन रीडर है। "
              "यहाँ आप पुराने और नए नियम की 66 पुस्तकों के 1,189 अध्याय और 31,102 पद पढ़ सकते हैं, "
              "पद खोज सकते हैं और मोबाइल या कंप्यूटर पर पढ़ने के साधन उपयोग कर सकते हैं।")
hero_match = re.search(r'(<h1[^>]*>.*?</h1>\s*<p[^>]*>)(.*?)(</p>)', home_text, flags=re.I | re.S)
if hero_match:
    old_intro = re.sub(r'<[^>]+>', '', hero_match.group(2)).strip()
    if home_intro not in old_intro:
        home_text = home_text[:hero_match.start(2)] + home_intro + home_text[hero_match.end(2):]
elif home_intro not in home_text:
    raise SystemExit("Homepage hero description marker missing; refusing to append SEO copy in an unrelated location.")
home.write_text(home_text, encoding="utf-8")

BOOK_STUDY_GUIDES = {
"03": {
 "section":"लैव्यव्यवस्था को कैसे पढ़ें",
 "paragraphs":[
  "लैव्यव्यवस्था निर्गमन के बाद इस्राएल की उपासना और सामुदायिक जीवन से जुड़े निर्देशों को विस्तार देती है। इसमें बलिदान, याजकों की जिम्मेदारी, शुद्धता, प्रायश्चित, पर्वों और पड़ोसी के प्रति व्यवहार के विषय आते हैं। आधुनिक पाठक के लिए उपयोगी तरीका यह है कि हर निर्देश को उसके मूल समुदाय, उद्देश्य और आसपास के अध्यायों के संदर्भ में पढ़ें।",
  "पुस्तक में आराधना और नैतिक जीवन अलग-अलग विषय नहीं हैं। पवित्रता के निर्देशों के साथ न्याय, ईमानदारी, गरीबों के प्रति जिम्मेदारी और समुदाय की सुरक्षा पर भी ध्यान दें। किसी एक नियम को अलग करके आज के जीवन पर सीधे लागू करने से पहले उसका साहित्यिक और ऐतिहासिक संदर्भ समझें।"
 ],
 "outline":"अध्याय 1–7 में बलिदानों के प्रकार; 8–10 में याजकीय सेवा की शुरुआत; 11–15 में शुद्धता से जुड़े निर्देश; 16 में प्रायश्चित का विशेष दिन; 17–22 में पवित्रता और समुदाय का आचरण; 23–25 में पर्व और विश्राम के वर्ष; 26–27 में आज्ञाकारिता, प्रतिज्ञा और समर्पण के विषय आते हैं।",
 "questions":["बलिदान और उपासना के निर्देश किस उद्देश्य से दिए गए हैं?","पवित्रता का संबंध केवल धार्मिक अनुष्ठान से है या पड़ोसी के प्रति व्यवहार से भी?","किसी निर्देश को समझने के लिए उसके आसपास के अध्याय क्या बताते हैं?"],
 "related":[("निर्गमन","/bible/02/"),("गिनती","/bible/04/")]
},
"06": {
 "section":"यहोशू को कैसे पढ़ें",
 "paragraphs":[
  "यहोशू की पुस्तक मूसा के बाद नेतृत्व, यरदन पार करने, देश के विभिन्न क्षेत्रों और वाचा के प्रति जिम्मेदारी की कथा प्रस्तुत करती है। इसे पढ़ते समय यह ध्यान रखें कि पुस्तक केवल युद्ध-वर्णन नहीं है; इसमें नेतृत्व, स्मरण, समुदाय की पहचान और प्रतिज्ञा के प्रति उत्तरदायित्व भी महत्वपूर्ण हैं।",
  "पुस्तक के अंतिम अध्यायों में यहोशू लोगों को उनके चुनाव और वाचा की याद दिलाते हैं। इसलिए आरंभिक घटनाओं को अंतिम अध्यायों की इस पुकार के साथ पढ़ना उपयोगी है: समुदाय किस बात को याद रखता है और अपने विश्वास को व्यवहार में कैसे दिखाता है?"
 ],
 "outline":"अध्याय 1–5 में नेतृत्व, यरदन पार करना और आरंभिक तैयारी; 6–12 में देश में प्रवेश से जुड़ी प्रमुख घटनाएँ; 13–21 में क्षेत्रों का विभाजन; 22–24 में समुदाय की एकता, स्मरण और वाचा के प्रति निष्ठा पर अंतिम संबोधन है।",
 "questions":["मूसा के बाद नेतृत्व की जिम्मेदारी यहोशू के सामने कैसे आती है?","देश के विभाजन में समुदाय और परिवारों की जिम्मेदारी कैसे दिखाई देती है?","अंतिम अध्यायों में स्मरण और चुनाव पर इतना जोर क्यों है?"],
 "related":[("व्यवस्थाविवरण","/bible/05/"),("न्यायियों","/bible/07/")]
},
"07": {
 "section":"न्यायियों को कैसे पढ़ें",
 "paragraphs":[
  "न्यायियों की पुस्तक इस्राएल के इतिहास के ऐसे दौर को दिखाती है जिसमें समुदाय बार-बार संकट, भटकाव और सहायता के अनुभवों से गुजरता है। पुस्तक में अलग-अलग न्यायियों की कथाएँ हैं; हर कथा में नेतृत्व की सीमाएँ, लोगों की प्रतिक्रिया और उस समय की सामाजिक स्थिति पर ध्यान देना उपयोगी है।",
  "आखिरी अध्यायों में पुस्तक का स्वर पहले की व्यक्तिगत वीरता-कथाओं से अधिक सामाजिक अव्यवस्था की ओर जाता है। इसे पढ़ते समय किसी पात्र को बिना संदर्भ आदर्श न मानें। घटनाओं के परिणाम, समुदाय पर उनका प्रभाव और पुस्तक की समग्र आलोचनात्मक दृष्टि को साथ पढ़ें।"
 ],
 "outline":"अध्याय 1–2 में भूमि, पीढ़ियों और पुस्तक की भूमिका; 3–16 में विभिन्न न्यायियों और संकटों की कथाएँ; 17–21 में धार्मिक और सामाजिक अव्यवस्था के प्रसंग हैं। यह रूपरेखा अध्यायों का संक्षिप्त मार्गदर्शन है, पूरे पाठ का विकल्प नहीं।",
 "questions":["कथाओं में बार-बार लौटने वाला संकट और सहायता का क्रम क्या दिखाता है?","अलग-अलग न्यायियों के नेतृत्व में कौन-सी खूबियाँ और सीमाएँ दिखाई देती हैं?","अंतिम अध्याय पुस्तक के पहले हिस्से को किस दृष्टि से देखने में मदद करते हैं?"],
 "related":[("यहोशू","/bible/06/"),("रूत","/bible/08/")]
},
"08": {
 "section":"रूत को कैसे पढ़ें",
 "paragraphs":[
  "रूत की चार अध्यायों वाली कथा परिवार में आई हानि, प्रवास, निष्ठा, रोज़मर्रा के श्रम और समुदाय की जिम्मेदारी को सामने लाती है। नाओमी और रूत के संवादों को ध्यान से पढ़ें: कठिन परिस्थिति में उनके निर्णय, एक-दूसरे के प्रति वफादारी और भविष्य के प्रति आशा कथा को आगे बढ़ाते हैं।",
  "खेत में बची हुई बालियाँ बटोरने का प्रसंग उस समय की सामाजिक व्यवस्था और जरूरतमंद व्यक्ति की सुरक्षा से जुड़ा है। बोअज का व्यवहार पढ़ते समय दया के साथ न्याय और जिम्मेदारी पर भी विचार करें। पुस्तक का अंत वंशावली से जुड़ता है, जो छोटी पारिवारिक कथा को इस्राएल के व्यापक इतिहास से जोड़ता है।"
 ],
 "outline":"अध्याय 1 में नाओमी और रूत का बेतलेहेम लौटना; अध्याय 2 में खेत में बालियाँ बटोरना और बोअज से परिचय; अध्याय 3 में भविष्य और सुरक्षा के लिए रूत की पहल; अध्याय 4 में परिवार की जिम्मेदारी, विवाह और वंशावली का वर्णन है।",
 "questions":["नाओमी और रूत के निर्णयों में निष्ठा कैसे प्रकट होती है?","खेत में बालियाँ बटोरने की व्यवस्था जरूरतमंद लोगों के लिए क्या महत्व रखती है?","पुस्तक का अंतिम वंश-वृत्तांत कथा को बड़े इतिहास से कैसे जोड़ता है?"],
 "related":[("न्यायियों","/bible/07/"),("1 शमूएल","/bible/09/")]
},
"10": {
 "section":"2 शमूएल को कैसे पढ़ें",
 "paragraphs":[
  "दूसरा शमूएल दाऊद के शासन, यरूशलेम के महत्व, उसके परिवार और उसके निर्णयों के परिणामों का वर्णन करता है। पुस्तक में राज्य के विस्तार और राजनीतिक घटनाओं के साथ व्यक्तिगत कमजोरियाँ, परिवार में संघर्ष और नेतृत्व की जवाबदेही भी सामने आती है। इसलिए दाऊद के जीवन को केवल विजय-कथा की तरह पढ़ना अधूरा होगा।",
  "11–12 अध्यायों की घटनाएँ विशेष रूप से दिखाती हैं कि सत्ता का दुरुपयोग दूसरों को नुकसान पहुँचाता है और नबी का सामना शासक को जवाबदेह बनाता है। आगे के पारिवारिक संघर्षों को पढ़ते समय निर्णयों के दीर्घकालिक प्रभाव और समुदाय की पीड़ा को समझें।"
 ],
 "outline":"अध्याय 1–5 में दाऊद के शासन का सुदृढ़ होना; 6–7 में वाचा के संदर्भ और यरूशलेम में पवित्र सन्दूक; 8–10 में राज्य और पड़ोसी संबंध; 11–12 में दाऊद के गंभीर अपराध और नातान की चेतावनी; 13–20 में परिवार और राज्य के संघर्ष; 21–24 में शासन के अंतिम प्रसंग हैं।",
 "questions":["नेतृत्व की सफलता और व्यक्तिगत जवाबदेही के बीच पुस्तक क्या संबंध दिखाती है?","नातान की चेतावनी दाऊद के निर्णयों को किस तरह सामने लाती है?","परिवार और राज्य के संघर्षों का सामान्य लोगों पर क्या प्रभाव पड़ता है?"],
 "related":[("1 शमूएल","/bible/09/"),("1 इतिहास","/bible/13/")]
},
"11": {
 "section":"1 राजा को कैसे पढ़ें",
 "paragraphs":[
  "पहला राजा सुलैमान के शासन, मंदिर के निर्माण और बाद में राज्य के विभाजन तक की घटनाओं को प्रस्तुत करता है। पुस्तक में बुद्धि, प्रशासन, उपासना और निर्माण के वर्णन के साथ सत्ता, धन, निष्ठा और निर्णयों के परिणामों पर भी विचार है। सुलैमान के आरंभिक और बाद के शासन को साथ पढ़ना महत्वपूर्ण है।",
  "राज्य विभाजन के बाद इस्राएल और यहूदा के शासकों का वर्णन आता है। एलिय्याह की सेवकाई के प्रसंगों में नबी और सत्ता के बीच टकराव तथा उपासना की निष्ठा का प्रश्न प्रमुख है। अलग-अलग राजाओं का मूल्यांकन करते समय पुस्तक में दिए गए कारणों और परिणामों को मूल अध्यायों से पढ़ें।"
 ],
 "outline":"अध्याय 1–2 में उत्तराधिकार; 3–4 में सुलैमान की बुद्धि और शासन; 5–8 में मंदिर की तैयारी और समर्पण; 9–11 में सुलैमान के शासन के बाद के प्रसंग; 12–16 में राज्य का विभाजन और राजाओं का इतिहास; 17–22 में एलिय्याह, अहाब और नबियों से जुड़े प्रसंग हैं।",
 "questions":["सुलैमान की बुद्धि और उसके बाद के निर्णयों में क्या अंतर दिखाई देता है?","मंदिर का निर्माण पुस्तक की उपासना-विषयक दृष्टि में क्या स्थान रखता है?","एलिय्याह की कथाएँ सत्ता और निष्ठा पर कौन-से प्रश्न उठाती हैं?"],
 "related":[("2 शमूएल","/bible/10/"),("2 राजा","/bible/12/")]
},
"12": {
 "section":"2 राजा को कैसे पढ़ें",
 "paragraphs":[
  "दूसरा राजा इस्राएल और यहूदा के राजाओं, एलिशा की सेवकाई, राजनीतिक संकट और अंततः निर्वासन तक की घटनाओं को दर्ज करता है। इसे पढ़ते समय केवल राजाओं की सूची पर न रुकें; नबियों की चेतावनी, लोगों की प्रतिक्रिया और निर्णयों के सामाजिक तथा राष्ट्रीय परिणामों पर ध्यान दें।",
  "हिजकिय्याह और योशिय्याह के प्रसंगों में सुधार और भरोसे के प्रयास आते हैं, जबकि बाद के अध्याय यहूदा के पतन और निर्वासन का वर्णन करते हैं। पुस्तक का अंत इतिहास के टूटने के बीच भी आशा की छोटी संभावना को खुला छोड़ता है। हर प्रसंग को उसके अध्याय और आसपास की घटनाओं के साथ पढ़ना उपयोगी है।"
 ],
 "outline":"अध्याय 1–8 में एलिशा और उत्तरी-दक्षिणी राज्यों की घटनाएँ; 9–17 में राजवंशों का परिवर्तन और सामरिया का पतन; 18–20 में हिजकिय्याह का शासन; 21–23 में मनश्शे और योशिय्याह के समय की घटनाएँ; 24–25 में यरूशलेम का पतन और निर्वासन का आरंभ है।",
 "questions":["नबियों की चेतावनी और राजाओं के निर्णयों का क्या संबंध है?","हिजकिय्याह और योशिय्याह के सुधारों में कौन-सी समानताएँ और भिन्नताएँ हैं?","निर्वासन का वर्णन पढ़ते समय कौन-से ऐतिहासिक और धार्मिक प्रश्न सामने आते हैं?"],
 "related":[("1 राजा","/bible/11/"),("यिर्मयाह","/bible/24/")]
}
}

for code, guide in BOOK_STUDY_GUIDES.items():
    book_page = root / "bible" / code / "index.html"
    if not book_page.exists():
        raise SystemExit("Expected book index page missing: " + str(book_page))
    source = book_page.read_text(encoding="utf-8")
    marker = 'id="book-study-guide-' + code + '"'
    if marker in source:
        continue
    paragraphs = "".join("<p>" + item + "</p>" for item in guide["paragraphs"])
    questions = "".join("<li>" + item + "</li>" for item in guide["questions"])
    related = " · ".join('<a href="' + url + '">' + name + "</a>" for name, url in guide["related"])
    block = (
      '<section id="book-study-guide-' + code + '" aria-labelledby="book-study-title-' + code + '">'
      '<h2 id="book-study-title-' + code + '">' + guide["section"] + "</h2>"
      + paragraphs +
      "<h3>अध्यायों की रूपरेखा</h3><p>" + guide["outline"] + "</p>"
      "<h3>पढ़ते समय विचार करें</h3><ul>" + questions + "</ul>"
      "<h3>संबंधित पुस्तकें</h3><p>" + related + "</p>"
      "</section>"
    )
    if "</main>" not in source:
        raise SystemExit("Book index insertion point missing: " + str(book_page))
    source = source.replace("</main>", block + "</main>", 1)
    book_page.write_text(source, encoding="utf-8")

# Make llms.txt links explicit Markdown links to canonical site entry points.
llms = root / "llms.txt"
if llms.exists():
    llms_text = llms.read_text(encoding="utf-8")
    llms_replacements = {
      "- https://hindi-bible.pages.dev/ — हिंदी बाइबिल ऑनलाइन पढ़ें": "- [हिंदी बाइबिल ऑनलाइन पढ़ें](https://hindi-bible.pages.dev/) — मुख्य पृष्ठ",
      "- https://hindi-bible.pages.dev/books/ — सभी बाइबिल पुस्तकें": "- [सभी बाइबिल पुस्तकें और अध्याय](https://hindi-bible.pages.dev/books/)",
      "- https://hindi-bible.pages.dev/reader/ — बाइबिल रीडर": "- [Quick Reader](https://hindi-bible.pages.dev/reader/) — पुस्तक और अध्याय चुनें",
      "- https://hindi-bible.pages.dev/search/ — पूरी बाइबिल में खोज": "- [पूरी बाइबिल में खोज](https://hindi-bible.pages.dev/search/)",
      "- https://hindi-bible.pages.dev/topics/ — विषयवार बाइबिल पद": "- [विषयवार बाइबिल पद](https://hindi-bible.pages.dev/topics/)",
      "- https://hindi-bible.pages.dev/audio/ — ब्राउज़र टेक्स्ट-टू-स्पीच से सुनें": "- [हिंदी बाइबिल सुनें](https://hindi-bible.pages.dev/audio/) — डिवाइस Text-to-Speech",
      "- https://hindi-bible.pages.dev/study/ — बाइबिल अध्ययन संसाधन": "- [बाइबिल अध्ययन केंद्र](https://hindi-bible.pages.dev/study/) — लेख और प्रश्न-जवाब",
      "- https://hindi-bible.pages.dev/apps/ — ऐप और ऑफलाइन डाउनलोड": "- [ऐप और ऑफलाइन डाउनलोड](https://hindi-bible.pages.dev/apps/)",
      "- https://hindi-bible.pages.dev/sitemap.xml — XML sitemap": "- [XML Sitemap](https://hindi-bible.pages.dev/sitemap.xml)"
    }
    for old_line, new_line in llms_replacements.items():
        llms_text = llms_text.replace(old_line, new_line)
    llms.write_text(llms_text, encoding="utf-8")

# Normalize internal destinations relative to each source page.
def normalize_internal_href(match, base_url):
    raw = match.group(2)
    parsed = urlparse(raw)
    if parsed.scheme or parsed.netloc:
        if parsed.netloc.lower() not in ("", "hindi-bible.pages.dev"):
            return match.group(0)
    if not parsed.path:
        return match.group(0)

    resolved = urlparse(urljoin(base_url, raw))
    if resolved.netloc.lower() != "hindi-bible.pages.dev":
        return match.group(0)

    new_path = parsed.path
    if resolved.path.endswith("/index.html"):
        if new_path.endswith("/index.html"):
            new_path = new_path[:-len("index.html")]
        elif new_path == "index.html":
            new_path = "./"
        else:
            return match.group(0)
    elif re.fullmatch(r"/bible/\d{2}/\d+\.html", resolved.path):
        if not new_path.endswith(".html"):
            return match.group(0)
        new_path = new_path[:-5]
    else:
        return match.group(0)

    normalized = urlunparse(parsed._replace(path=new_path))
    return match.group(1) + normalized + match.group(3)

normalized_href_count = 0
for html_path in sorted(root.rglob("*.html")):
    source = html_path.read_text(encoding="utf-8")
    relative_page = html_path.relative_to(root).as_posix()
    page_directory = relative_page.rsplit("/", 1)[0] if "/" in relative_page else ""
    base_url = BASE + "/" + (page_directory + "/" if page_directory else "")
    pattern = re.compile(r"""(href=["'])([^"']+)(["'])""", flags=re.I)
    def replace_href(match):
        nonlocal_count[0] += 0
        return normalize_internal_href(match, base_url)
    nonlocal_count = [0]
    def counted_replace(match):
        result = normalize_internal_href(match, base_url)
        if result != match.group(0):
            nonlocal_count[0] += 1
        return result
    updated_source = pattern.sub(counted_replace, source)
    if updated_source != source:
        html_path.write_text(updated_source, encoding="utf-8")
        normalized_href_count += nonlocal_count[0]

# Fail the build if any internal href still resolves to an index.html alias
# or a chapter URL that redirects from .html to the clean URL.
bad_internal_routes = []
for html_path in sorted(root.rglob("*.html")):
    source = html_path.read_text(encoding="utf-8")
    relative_page = html_path.relative_to(root).as_posix()
    page_directory = relative_page.rsplit("/", 1)[0] if "/" in relative_page else ""
    base_url = BASE + "/" + (page_directory + "/" if page_directory else "")
    for match in re.finditer(r"""href=["']([^"']+)["']""", source, flags=re.I):
        target = urlparse(urljoin(base_url, match.group(1)))
        if target.netloc.lower() == "hindi-bible.pages.dev" and (
            target.path.endswith("/index.html")
            or re.fullmatch(r"/bible/\d{2}/\d+\.html", target.path)
        ):
            bad_internal_routes.append(str(html_path) + " -> " + match.group(1))
            if len(bad_internal_routes) >= 10:
                break
    if len(bad_internal_routes) >= 10:
        break
if bad_internal_routes:
    raise SystemExit("Internal redirect links remain: " + "; ".join(bad_internal_routes))
print("Canonical internal route cleanup verified: " + str(normalized_href_count) + " hrefs normalized; no index.html or .html chapter redirect targets remain.")

for code in BOOK_STUDY_GUIDES:
    page = root / "bible" / code / "index.html"
    content = page.read_text(encoding="utf-8")
    if 'id="book-study-guide-' + code + '"' not in content:
        raise SystemExit("Unique book study guide missing for " + code)
    if "पढ़ते समय विचार करें" not in content:
        raise SystemExit("Book study questions missing for " + code)

print("People-first SEO enrichment verified: homepage definition, 7 unique book study guides, Markdown llms.txt links, and canonical internal routes.")
