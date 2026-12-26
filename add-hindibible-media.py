#!/usr/bin/env python3
"""Add an original Hindi Bible multimedia hub with links to official partner resources."""
from pathlib import Path
from html import escape
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
site = "https://hindi-bible.pages.dev"
style = """
:root{color-scheme:light;--ink:#18212f;--muted:#556273;--line:#e0e6ee;--paper:#fff;--soft:#f5f8fc;--accent:#174ea6}
*{box-sizing:border-box}body{margin:0;background:#f7f9fc;color:var(--ink);font:16px/1.75 system-ui,-apple-system,'Noto Sans Devanagari',sans-serif}
.wrap{width:min(100% - 28px,1040px);margin:0 auto;padding:26px 0 44px}
.crumb{font-size:.92rem;color:var(--muted);margin:0 0 16px}.crumb a{color:var(--accent)}
.hero{background:linear-gradient(135deg,#eef5ff,#fff);border:1px solid var(--line);border-radius:22px;padding:26px;margin-bottom:22px}
h1{font-size:clamp(1.8rem,5vw,2.55rem);line-height:1.25;margin:.25rem 0 .8rem}h2{font-size:1.35rem;line-height:1.4;margin:0 0 .65rem}h3{font-size:1.08rem;margin:.1rem 0 .4rem}
p{margin:.4rem 0 .8rem}.muted{color:var(--muted)}.eyebrow{font-size:.82rem;font-weight:700;letter-spacing:.04em;color:#174ea6}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:14px;margin:16px 0 24px}
.card{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:18px;box-shadow:0 4px 18px rgba(20,40,70,.045)}
.card p:last-child{margin-bottom:0}.actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}
a.link{display:inline-flex;align-items:center;gap:6px;color:var(--accent);font-weight:650;text-decoration:none;border:1px solid #c8d8f1;border-radius:10px;padding:8px 12px;background:#f7faff}
a.link:hover{text-decoration:underline;background:#edf4ff}
.note{border-left:4px solid #8aa6d4;background:#f1f6fd;padding:13px 16px;border-radius:8px;margin:18px 0}
.list{padding-left:1.25rem}.list li{margin:.45rem 0}.tag{display:inline-block;background:#edf2fa;color:#33435c;border-radius:999px;padding:3px 9px;font-size:.8rem;margin:0 5px 6px 0}
details{background:white;border:1px solid var(--line);border-radius:12px;padding:12px 15px;margin:10px 0}summary{cursor:pointer;font-weight:650}
.site-footer{margin-top:32px;border-top:1px solid var(--line);padding:20px 0;color:var(--muted)}
@media(max-width:520px){.hero{padding:19px}.wrap{padding-top:16px}.card{padding:15px}}
"""
base_head = lambda title,desc,path,ld: f'''<!doctype html>
<html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc, quote=True)}">
<link rel="canonical" href="{site}{path}"><meta property="og:type" content="website">
<meta property="og:site_name" content="पवित्र बाइबिल — हिंदी"><meta property="og:title" content="{escape(title, quote=True)}">
<meta property="og:description" content="{escape(desc, quote=True)}"><meta property="og:url" content="{site}{path}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><meta name="language" content="hi">
<script type="application/ld+json">{ld}</script><style>{style}</style></head><body>'''
internal = lambda href,label: f'<a class="link" href="{href}">{label}</a>'
external = lambda href,label: f'<a class="link" href="{href}" target="_blank" rel="noopener noreferrer">{label} ↗</a>'

hub_path = root/"media"/"index.html"
audio_path = root/"media"/"audio"/"index.html"
video_path = root/"media"/"video"/"index.html"
for path in (hub_path,audio_path,video_path):
    path.parent.mkdir(parents=True,exist_ok=True)

hub_desc = "हिंदी बाइबिल पढ़ें, आधिकारिक Bible.is ऑडियो सुनें, हिंदी रेडियो और सुसमाचार वीडियो देखें। विभिन्न हिंदी Bible versions के ऑनलाइन और ऐप लिंक।"
hub_ld = '{"@context":"https://schema.org","@type":"CollectionPage","name":"हिंदी बाइबिल मीडिया और संस्करण","inLanguage":"hi","isAccessibleForFree":true,"url":"https://hindi-bible.pages.dev/media/"}'
hub = base_head("हिंदी बाइबिल — पढ़ें, सुनें और देखें",hub_desc,"/media/",hub_ld)+f'''
<main class="wrap">
<p class="crumb"><a href="/">मुख्य पृष्ठ</a> / हिंदी मीडिया और संसाधन</p>
<section class="hero">
<p class="eyebrow">READ · LISTEN · WATCH</p>
<h1>हिंदी बाइबिल — पढ़ें, सुनें और देखें</h1>
<p>इस वेबसाइट पर आप हिंदी बाइबिल का पाठ, दैनिक मनन, विषयवार अध्ययन और खोज उपयोग कर सकते हैं। रिकॉर्डेड ऑडियो, रेडियो, वीडियो और अन्य Bible versions के लिए नीचे मूल प्रकाशकों और आधिकारिक सहयोगी सेवाओं के संसाधन दिए गए हैं।</p>
<div class="actions">{internal("/","हिंदी बाइबिल पढ़ें")} {internal("/search/","पद खोजें")} {internal("/daily/","आज का वचन")}</div>
</section>
<h2>हिंदी बाइबिल के संस्करण</h2>
<p class="muted">अलग-अलग हिंदी अनुवाद और पाठ Bible.is तथा Bible.com जैसे मूल मंचों पर उपलब्ध हैं। हर संस्करण का अपना अनुवाद और उपयोग लाइसेंस है।</p>
<div class="grid">
<article class="card"><span class="tag">IRV</span><h3>इंडियन रिवाइज्ड वर्जन</h3><p>मत्ती से Bible.is पर हिंदी Indian Revised Version पढ़ें और उपलब्ध ऑडियो नियंत्रण इस्तेमाल करें।</p><div class="actions">{external("https://live.bible.is/bible/HINDPI/MAT/1","Bible.is पर खोलें")} {external("https://play.google.com/store/apps/details?id=org.ips.hinbible.hindi","Android ऐप")}</div></article>
<article class="card"><span class="tag">ERV</span><h3>Easy-to-Read Version</h3><p>सरल हिंदी में Easy-to-Read Version को Bible.is पर खोलें।</p><div class="actions">{external("https://live.bible.is/bible/HINWTC/MAT/1","Bible.is पर खोलें")} {external("https://play.google.com/store/apps/details?id=org.fcbh.hndwtc.hindibible.erv","Android ऐप")}</div></article>
<article class="card"><span class="tag">Sab Ki</span><h3>हिंदी सब की संस्करण</h3><p>Hindi Sab Ki संस्करण का ऑनलाइन पाठ और उपलब्ध सुनने के विकल्प देखें।</p><div class="actions">{external("https://live.bible.is/bible/HNDSKV/MAT/1","Bible.is पर खोलें")} {external("https://play.google.com/store/apps/details?id=org.ds.sabkibible.hindi","Android ऐप")}</div></article>
<article class="card"><span class="tag">HCV</span><h3>हिंदी समकालीन संस्करण</h3><p>समकालीन हिंदी पाठ के लिए Bible.com का संस्करण पेज और आधिकारिक ऐप लिंक।</p><div class="actions">{external("https://www.bible.com/hi/versions/1628","Bible.com पर पढ़ें")} {external("https://play.google.com/store/apps/details?id=org.fcbh.hinbib.hindibible.biblica.hcv","Android ऐप")}</div></article>
</div>
<h2>ऑडियो, रेडियो और वीडियो</h2>
<div class="grid">
<article class="card"><h3>🎧 हिंदी ऑडियो बाइबिल</h3><p>विभिन्न हिंदी versions की recorded audio Bible सुनने के लिए आधिकारिक ऑडियो संसाधन खोलें।</p><div class="actions">{internal("/media/audio/","ऑडियो संसाधन")} {external("https://www.hindibible.app/hi/resources/audios","रिकॉर्डेड ऑडियो सुनें")}</div></article>
<article class="card"><h3>📻 हिंदी बाइबिल रेडियो</h3><p>India Bible Radio का हिंदी स्टेशन 24×7 बाइबिल प्रसारण उपलब्ध कराता है। प्लेयर और stream मूल स्टेशन पर खुलेंगे।</p><div class="actions">{external("https://indiabible.radio/hindi/","हिंदी रेडियो खोलें")}</div></article>
<article class="card"><h3>🎬 हिंदी Gospel और Jesus Films</h3><p>सुसमाचार फिल्मों, यीशु की फिल्मों, अन्य क्लिप्स और बच्चों के लिए कहानियों के मूल वीडियो संसाधन देखें।</p><div class="actions">{internal("/media/video/","वीडियो संसाधन")} {external("https://www.hindibible.app/hi/resources/videos","वीडियो लाइब्रेरी")}</div></article>
</div>
<div class="note"><strong>ध्यान दें:</strong> इस वेबसाइट का अपना हिंदी Bible पाठ और browser text-to-speech उपलब्ध है। बाहरी recorded audio, radio और videos उनके मूल प्रदाताओं के player पर खुलते हैं; उनकी शर्तें और कॉपीराइट लागू रहते हैं। हमने किसी third-party media file को कॉपी या re-host नहीं किया है।</div>
<h2>Bible.is और साझा प्लेलिस्ट</h2>
<p>Bible.is ऐप में हिंदी Bible पढ़ने-सुनने और Gospel सामग्री खोजने के विकल्प मिलते हैं। ऐप की उपलब्धता और उपयोग की शर्तें Google Play पर देखें। Bible verses साझा करने के लिए इस वेबसाइट के हर अध्याय में उपलब्ध copy/share विकल्पों का उपयोग करें।</p>
<div class="actions">{external("https://play.google.com/store/apps/details?id=org.fcbh.hinbib.hindibible.biblica.hcv","Bible.is / Hindi Bible ऐप देखें")} {external("https://www.faithcomesbyhearing.com/audio-bible-resources/bible-is","Bible.is के बारे में")}</div>
<p class="muted">अंतिम लिंक जांच: 26 दिसम्बर 2026। बाहरी वेबसाइटों पर सामग्री, उपलब्धता और शर्तें उनके संचालक बदल सकते हैं।</p>
</main></body></html>'''
hub_path.write_text(hub,encoding="utf-8")

audio_desc = "हिंदी में रिकॉर्डेड ऑडियो बाइबिल, चार हिंदी संस्करणों के ऑडियो संसाधन, 24×7 हिंदी बाइबिल रेडियो और ब्राउज़र की हिंदी आवाज़ से पढ़ने की सुविधा।"
audio_ld = '{"@context":"https://schema.org","@type":"WebPage","name":"हिंदी ऑडियो बाइबिल और रेडियो","inLanguage":"hi","isAccessibleForFree":true,"url":"https://hindi-bible.pages.dev/media/audio/"}'
audio = base_head("हिंदी ऑडियो बाइबिल और रेडियो | हिंदी बाइबिल",audio_desc,"/media/audio/",audio_ld)+f'''
<main class="wrap">
<p class="crumb"><a href="/">मुख्य पृष्ठ</a> / <a href="/media/">मीडिया संसाधन</a> / ऑडियो</p>
<section class="hero"><p class="eyebrow">LISTEN IN HINDI</p><h1>हिंदी ऑडियो बाइबिल और रेडियो</h1>
<p>बाइबिल पढ़ने के साथ सुनना चाहें तो browser की उपलब्ध हिंदी आवाज़ या मूल audio providers के recorded Bible और radio संसाधन उपयोग करें।</p>
<div class="actions">{internal("/audio/","इस वेबसाइट पर पढ़कर सुनें")} {external("https://www.hindibible.app/hi/resources/audios","आधिकारिक रिकॉर्डेड ऑडियो खोलें")}</div></section>
<div class="grid">
<article class="card"><h2>रिकॉर्डेड हिंदी Audio Bible</h2><p>HindiBible.app पर हिंदी समकालीन, Easy-to-Read, Sab Ki और Indian Revised संस्करणों के ऑडियो संसाधन सूचीबद्ध हैं। रिकॉर्डिंग और playback मूल सेवा पर उपलब्ध हैं।</p><div class="actions">{external("https://www.hindibible.app/hi/resources/audios","Audio Bible सुनें")} {external("https://live.bible.is/bible/HINDPI/MAT/1","IRV audio/text खोलें")}</div></article>
<article class="card"><h2>24×7 हिंदी बाइबिल रेडियो</h2><p>India Bible Radio का हिंदी स्टेशन Indian Revised Version का प्रसारण प्रस्तुत करता है। आधिकारिक पेज पर player, stream controls और copyrights की जानकारी देखें।</p><div class="actions">{external("https://indiabible.radio/hindi/","Radio player खोलें")}</div></article>
<article class="card"><h2>भारतीय हिंदी में अध्याय सुनें</h2><p>अध्याय पेज पर वाचन की भाषा भारतीय हिंदी (hi-IN) रखी जाती है। उपलब्ध Hindi (India) आवाज़ों में से स्वतः आवाज़ चुनी जाती है; चाहें तो आवाज़ चुनकर इस ब्राउज़र में सहेज सकते हैं। आवाज़ की उपलब्धता आपके मोबाइल/ब्राउज़र पर निर्भर करती है।</p><div class="actions">{internal("/audio/","ब्राउज़र ऑडियो पेज")} {internal("/bible/19/23.html","उदाहरण: भजन संहिता 23")}</div></article>
</div>
<h2>ऑडियो सुनने में मदद</h2>
<details><summary>क्या इस वेबसाइट पर MP3 फाइलें होस्ट की गई हैं?</summary><p>नहीं। Recorded audio और live radio मूल प्रदाता के player पर खुलते हैं। इससे सामग्री का मूल attribution, copyright और संचालन उनके पास रहता है।</p></details>
<details><summary>क्या इंटरनेट के बिना रिकॉर्डेड ऑडियो सुन सकते हैं?</summary><p>Offline playback की सुविधा संबंधित आधिकारिक app या service पर निर्भर है। इस वेबसाइट का offline ZIP बाइबिल पाठ और study pages के लिए है; उसमें partner audio शामिल नहीं है।</p></details>
<details><summary>भारतीय हिंदी (hi-IN) आवाज़ कैसे मिलेगी?</summary><p>अध्याय पेज पर “भारतीय हिंदी आवाज़” सूची में Hindi (India) या hi-IN आवाज़ चुनें। “आवाज़ जाँचें” दबाकर नमूना सुनें। यदि सूची में भारतीय आवाज़ न मिले, तो फोन की Settings में Text-to-speech / Speech Services खोलकर Hindi (India) आवाज़ डाउनलोड या सक्रिय करें। सेटिंग का नाम फोन के मॉडल के अनुसार अलग हो सकता है।</p></details><details><summary>ब्राउज़र की आवाज़ क्यों नहीं चल रही?</summary><p>डिवाइस में Hindi voice उपलब्ध होना चाहिए। मोबाइल/ब्राउज़र की Speech settings जांचें और media volume चालू रखें।</p></details>
<div class="note">ऑडियो अधिकार और उपयोग शर्तें मूल प्रदाता की हैं। इस साइट पर partner audio files डाउनलोड, कॉपी या re-host नहीं की जातीं।</div>
</main></body></html>'''
audio_path.write_text(audio,encoding="utf-8")

video_desc = "हिंदी में Gospel Films, यीशु की फिल्में, बाइबिल क्लिप्स और बच्चों के लिए Jesus stories देखने के आधिकारिक संसाधन।"
video_ld = '{"@context":"https://schema.org","@type":"CollectionPage","name":"हिंदी बाइबिल वीडियो संसाधन","inLanguage":"hi","isAccessibleForFree":true,"url":"https://hindi-bible.pages.dev/media/video/"}'
video = base_head("हिंदी बाइबिल वीडियो और Gospel Films | हिंदी बाइबिल",video_desc,"/media/video/",video_ld)+f'''
<main class="wrap">
<p class="crumb"><a href="/">मुख्य पृष्ठ</a> / <a href="/media/">मीडिया संसाधन</a> / वीडियो</p>
<section class="hero"><p class="eyebrow">WATCH IN HINDI</p><h1>हिंदी बाइबिल वीडियो और Gospel Films</h1>
<p>यीशु के जीवन, शिक्षा, चमत्कार और सुसमाचार की कहानियों पर आधारित वीडियो संसाधनों के लिए नीचे मूल प्रकाशक के हिंदी पेज खोलें।</p>
<div class="actions">{external("https://www.hindibible.app/hi/resources/videos","आधिकारिक वीडियो लाइब्रेरी")} {internal("/media/","सभी मीडिया संसाधन")}</div></section>
<div class="grid">
<article class="card"><h2>सुसमाचार फिल्में — LUMO</h2><p>मत्ती, मरकुस, लूका और यूहन्ना के वृत्तांत पर आधारित हिंदी Gospel Films। मूल प्रदाता इन्हें अपने player के माध्यम से उपलब्ध कराता है।</p><div class="actions">{external("https://www.hindibible.app/hi/resources/videos/gospel-films","Gospel Films देखें")}</div></article>
<article class="card"><h2>यीशु की फिल्में</h2><p>यीशु के जीवन, शिक्षाओं, चमत्कारों और पुनरुत्थान से जुड़ी हिंदी फिल्मों के संसाधन।</p><div class="actions">{external("https://www.hindibible.app/hi/resources/videos/jesus-films","यीशु की फिल्में देखें")}</div></article>
<article class="card"><h2>अन्य सुसमाचार क्लिप्स</h2><p>मत्ती, मरकुस, लूका और यूहन्ना से चुने गए विषयवार छोटे वीडियो क्लिप्स।</p><div class="actions">{external("https://www.hindibible.app/hi/resources/videos/other-clips","क्लिप्स देखें")}</div></article>
<article class="card"><h2>मरियम मगदलीनी की कहानी</h2><p>यीशु और मरियम मगदलीनी से जुड़ी कहानी पर आधारित फिल्म संग्रह।</p><div class="actions">{external("https://www.hindibible.app/hi/resources/videos/story-of-mary-magdalene","कहानी देखें")}</div></article>
<article class="card"><h2>बच्चों के लिए यीशु की कहानी</h2><p>बच्चों और परिवार के साथ देखने के लिए यीशु की कहानी से जुड़े वीडियो संसाधन।</p><div class="actions">{external("https://www.hindibible.app/hi/resources/videos/story-of-jesus-for-children","बच्चों के वीडियो देखें")}</div></article>
</div>
<div class="note"><strong>बाहरी सामग्री:</strong> ये वीडियो Faith Comes By Hearing / LUMO और HindiBible.app के मूल पेजों पर उपलब्ध हैं। वीडियो का स्वामित्व, player, download permissions और copyright मूल प्रकाशक के पास हैं। इस वेबसाइट पर इन वीडियो को डाउनलोड या re-host नहीं किया गया है।</div>
<h2>वीडियो से जुड़ी बाइबिल पढ़ें</h2>
<p>वीडियो देखने के बाद संबंधित अध्याय हमारी हिंदी बाइबिल में खोलें।</p>
<div class="actions">{internal("/bible/40/1.html","मत्ती 1")} {internal("/bible/42/2.html","लूका 2")} {internal("/bible/43/1.html","यूहन्ना 1")} {internal("/topics/","विषयवार अध्ययन")}</div>
</main></body></html>'''
video_path.write_text(video,encoding="utf-8")

# Add the media hub to the public homepage without changing existing navigation or content.
home = root/"index.html"
if not home.exists():
    raise SystemExit("Homepage missing")
home_text = home.read_text(encoding="utf-8")
if 'href="/media/"' not in home_text:
    block = '''<section class="container" aria-labelledby="media-resources-heading" style="margin:2rem auto;padding:1.25rem;border:1px solid #dce4ef;border-radius:16px;max-width:1000px"><h2 id="media-resources-heading">हिंदी में पढ़ें, सुनें और देखें</h2><p>हिंदी बाइबिल के ऑनलाइन संस्करण, रिकॉर्डेड ऑडियो, 24×7 रेडियो और Gospel वीडियो के आधिकारिक संसाधन।</p><p><a href="/media/">हिंदी मीडिया और Bible versions के सभी संसाधन खोलें →</a> · <a href="/media/audio/">ऑडियो और रेडियो</a> · <a href="/media/video/">वीडियो संसाधन</a></p></section>'''
    if "</body>" not in home_text:
        raise SystemExit("Homepage body end marker missing")
    home_text = home_text.replace("</body>", block+"</body>", 1)
    home.write_text(home_text,encoding="utf-8")

# Add an internal discovery link to the existing study/resources directory when available.
resources = root/"resources"/"index.html"
if resources.exists():
    s = resources.read_text(encoding="utf-8")
    if 'href="/media/"' not in s and "</body>" in s:
        s = s.replace("</body>", '<p><a href="/media/">हिंदी ऑडियो, रेडियो, वीडियो और बाइबिल संस्करण संसाधन →</a></p></body>', 1)
        resources.write_text(s,encoding="utf-8")

# Add the new indexable URLs to the existing sitemap.
sitemap = root/"sitemap.xml"
if not sitemap.exists():
    raise SystemExit("sitemap.xml missing")
sm = sitemap.read_text(encoding="utf-8")
urls = [site+"/media/", site+"/media/audio/", site+"/media/video/"]
for url in urls:
    if url not in sm:
        if "</urlset>" not in sm:
            raise SystemExit("sitemap urlset closing tag missing")
        sm = sm.replace("</urlset>", f"<url><loc>{url}</loc></url></urlset>", 1)
sitemap.write_text(sm,encoding="utf-8")

expected = [hub_path,audio_path,video_path]
if not all(p.exists() and p.stat().st_size > 2500 for p in expected):
    raise SystemExit("Media page generation validation failed")
print("HindiBible multimedia resources added: 3 original pages, four Bible-version entry points, audio, radio, five video categories and homepage links.")
