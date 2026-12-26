#!/usr/bin/env python3
"""Prepare Hindi Bible for an internal-only experience and AdSense review."""
from pathlib import Path
from urllib.parse import urlparse
from html import escape
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
BASE = "https://hindi-bible.pages.dev"
TODAY = "2026-12-26"

def build_page(path, title, description, body, schema_type="WebPage"):
    url = BASE + path
    schema = {
        "@context": "https://schema.org",
        "@type": schema_type,
        "name": title,
        "description": description,
        "inLanguage": "hi",
        "url": url,
        "isAccessibleForFree": True,
        "dateModified": TODAY,
    }
    return f"""<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description, quote=True)}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/site.css" as="style">
<link rel="stylesheet" href="/assets/site.css">
<meta property="og:type" content="website">
<meta property="og:site_name" content="पवित्र बाइबिल — हिंदी">
<meta property="og:title" content="{escape(title, quote=True)}">
<meta property="og:description" content="{escape(description, quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/hindi-bible-social.svg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}/assets/hindi-bible-social.svg">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip-link" href="#main">मुख्य सामग्री पर जाएँ</a>
<header class="site-header"><div class="header-inner">
<a class="brand" href="/"><span class="brand-mark" aria-hidden="true">✝</span><span><span class="brand-name">पवित्र बाइबिल</span><br><span class="brand-sub">संपूर्ण हिंदी बाइबिल</span></span></a>
<nav class="main-nav" aria-label="मुख्य नेविगेशन">
<a href="/">मुखपृष्ठ</a><a href="/books/">पुस्तकें</a><a href="/search/">खोज</a><a href="/reader/">Quick Reader</a><a href="/study/">अध्ययन</a>
</nav></div></header>
<main id="main" class="page-shell">
<p class="breadcrumb"><a href="/">मुखपृष्ठ</a> / {escape(title)}</p>
{body}
</main>
<footer class="site-footer"><div class="footer-inner">
<div><strong>पवित्र बाइबिल — हिंदी</strong><p>हिंदी बाइबिल पढ़ने, खोजने और अध्ययन करने के लिए स्वतंत्र डिजिटल संसाधन।</p></div>
<div><p>आपकी पढ़ने की प्रगति, बुकमार्क, पसंदीदा पुस्तकें और निजी नोट्स इसी ब्राउज़र में सहेजे जाते हैं।</p></div>
</div></footer>
<script src="/assets/internal-only.js" defer></script>
</body></html>"""

LEGAL_PAGES = {
"about": (
"हमारे बारे में | पवित्र बाइबिल — हिंदी",
"पवित्र बाइबिल — हिंदी वेबसाइट का उद्देश्य, उपलब्ध पठन सुविधाएँ और डिजिटल अध्ययन संसाधन।",
"""<section class="hero"><p class="eyebrow">हमारा उद्देश्य</p><h1>हमारे बारे में</h1><p>पवित्र बाइबिल — हिंदी एक स्वतंत्र, मोबाइल-अनुकूल डिजिटल पठन और अध्ययन वेबसाइट है। इसका उद्देश्य पाठकों को हिंदी बाइबिल के अध्याय पढ़ने, खोजने, समझने और निजी अध्ययन में सहायता देना है।</p></section>
<section class="section"><h2>इस वेबसाइट पर क्या उपलब्ध है?</h2><ul class="list">
<li>पुराने और नए नियम की 66 पुस्तकें, 1,189 अध्याय और उपलब्ध हिंदी पाठ के 31,102 पद।</li>
<li>पूरी बाइबिल, पुस्तक या अध्याय के अनुसार शब्द और वाक्यांश खोज।</li>
<li>फ़ॉन्ट, पढ़ने की चौड़ाई, पंक्ति-अंतर और रंग-थीम जैसी reader settings।</li>
<li>ब्राउज़र की उपलब्ध हिंदी आवाज़ से अध्याय सुनना; यह बाहरी MP3 stream नहीं है।</li>
<li>बुकमार्क, पसंदीदा पुस्तकें, verse highlights और निजी notes, जो इस browser में स्थानीय रूप से रखे जाते हैं।</li>
<li>पठन योजनाएँ, विषयवार पद, पुस्तक परिचय, अध्ययन लेख, worksheets और offline reading pack।</li>
</ul></section>
<section class="section"><h2>स्वतंत्र वेबसाइट</h2><p>यह किसी Bible app store, video platform या अन्य ऑनलाइन Bible सेवा का आधिकारिक पृष्ठ नहीं है। पठन, खोज और अध्ययन की मुख्य सुविधाएँ इसी वेबसाइट पर उपलब्ध हैं।</p><p>विभिन्न बाइबिल अनुवादों और पाठ-स्रोतों के अधिकार अलग हो सकते हैं। जहाँ किसी पाठ का पुनर्वितरण अधिकार स्पष्ट न हो, उसे नया संस्करण बताकर नहीं जोड़ा जाता।</p></section>
<section class="note"><strong>पढ़ना शुरू करें:</strong> <a href="/books/">66 पुस्तकें देखें</a>, <a href="/search/">बाइबिल खोजें</a> या <a href="/study/">अध्ययन केंद्र खोलें</a>।</section>"""
),
"contact": (
"संपर्क और त्रुटि रिपोर्ट | पवित्र बाइबिल — हिंदी",
"बाइबिल पाठ, अध्याय लिंक या वेबसाइट की तकनीकी समस्या की रिपोर्ट करने के लिए उपयोगी जानकारी।",
"""<section class="hero"><p class="eyebrow">सहायता</p><h1>संपर्क और त्रुटि रिपोर्ट</h1><p>इस वेबसाइट के पाठ या किसी सुविधा में गलती दिखे तो सही विवरण के साथ रिपोर्ट तैयार करें। इससे समस्या की जाँच करना आसान होगा।</p></section>
<section class="section"><h2>त्रुटि रिपोर्ट में यह जानकारी दें</h2><ol class="list"><li>पुस्तक का नाम और अध्याय।</li><li>पद संख्या, यदि समस्या किसी पद में है।</li><li>समस्या का छोटा और स्पष्ट विवरण।</li><li>आपका browser और device, यदि समस्या तकनीकी है।</li></ol></section>
<section class="panel"><h2>संपर्क माध्यम</h2><p>साइट संचालक का सार्वजनिक सहायता ईमेल अभी प्रकाशित नहीं किया गया है। निजी ईमेल या कोई अनुमानित पता प्रकाशित करने के बजाय इस पेज पर सही सार्वजनिक संपर्क पता जोड़ने के बाद ही संपर्क सुविधा सक्रिय की जाएगी।</p><p>अभी व्यक्तिगत, वित्तीय या संवेदनशील जानकारी वेबसाइट पर दर्ज न करें। सामान्य पठन सहायता के लिए <a href="/study/faq/">अक्सर पूछे जाने वाले प्रश्न</a> देखें।</p></section>
<section class="note">यह पेज मौजूद है, लेकिन वास्तविक संदेश प्राप्त करने वाला server-side contact form अभी सक्रिय नहीं है।</section>"""
),
"privacy": (
"गोपनीयता नीति | पवित्र बाइबिल — हिंदी",
"पवित्र बाइबिल — हिंदी की गोपनीयता नीति: browser-local bookmarks, notes, offline cache, hosting logs और भविष्य के advertising disclosures।",
"""<section class="hero"><p class="eyebrow">गोपनीयता</p><h1>गोपनीयता नीति</h1><p><strong>अंतिम संशोधन: 26 दिसंबर 2026</strong></p><p>हम वेबसाइट को सरल रखते हैं और जहाँ संभव हो आपकी पठन जानकारी आपके अपने browser/device पर ही रखते हैं। इस नीति में बताया गया है कि कौन-सी जानकारी स्थानीय रूप से सहेजी जा सकती है और भविष्य में विज्ञापन सक्रिय होने पर क्या बदलेगा।</p></section>
<section class="section"><h2>1. खाता और व्यक्तिगत प्रोफ़ाइल</h2><p>इस वेबसाइट पर अभी उपयोगकर्ता खाता, password, सदस्यता या server-side personal profile बनाने की सुविधा नहीं है। हम आपके Bible bookmarks, reading progress या निजी notes का cloud account नहीं बनाते।</p></section>
<section class="section"><h2>2. Browser में स्थानीय रूप से रखी जानकारी</h2><p>पठन को सुविधाजनक बनाने के लिए browser localStorage या service-worker cache में ये चीजें रखी जा सकती हैं: अंतिम पढ़ा अध्याय, bookmarks, पसंदीदा पुस्तकें, reader theme और font settings, verse highlights, निजी verse notes, prayer/reflection drafts और आपकी offline reading files। यह जानकारी सामान्य रूप से उसी browser/device तक सीमित रहती है। इसे किसी दूसरे device पर ले जाने के लिए उपलब्ध backup/export सुविधा स्वयं इस्तेमाल करनी होती है।</p><p>Browser की site data या storage साफ करने पर यह स्थानीय जानकारी मिट सकती है। हम इसे server से वापस प्राप्त नहीं कर सकते।</p></section>
<section class="section"><h2>3. तकनीकी hosting जानकारी</h2><p>वेबसाइट Cloudflare Pages पर प्रकाशित है। वेबसाइट उपलब्ध कराने, सुरक्षा, abuse रोकने और तकनीकी समस्या पहचानने के लिए hosting infrastructure IP address, request time, browser/device जानकारी और requested URL जैसे connection logs process कर सकता है। यह hosting सेवा की तकनीकी प्रक्रिया है; हम इससे व्यक्तिगत पठन-प्रोफ़ाइल बनाने का दावा नहीं करते।</p></section>
<section class="section"><h2>4. Analytics और third-party services</h2><p>इस release में हमने बाहरी video, radio, audio-player और Bible-reader promotional links हटा दिए हैं। वेबसाइट का browser-native text-to-speech आपके device/browser की उपलब्ध आवाज़ पर निर्भर करता है। इस वेबसाइट पर अभी Google Analytics या कोई user account analytics feature सक्रिय नहीं है।</p></section>
<section class="section"><h2>5. Google AdSense और विज्ञापन</h2><p>26 दिसंबर 2026 को इस वेबसाइट पर AdSense ad code सक्रिय नहीं है। AdSense स्वीकृति और publisher configuration के बाद, Google तथा उसके advertising partners cookies, IP address, browser identifiers या अन्य तकनीकों का उपयोग विज्ञापन दिखाने, सीमित करने, मापने और धोखाधड़ी रोकने के लिए कर सकते हैं। सक्रिय करने से पहले इस नीति को वास्तविक implementation के अनुसार अपडेट किया जाएगा।</p><p>EEA, UK और Switzerland में personalized ads दिखाने से पहले Google-certified consent management platform और लागू consent requirements को सही तरह configure करना आवश्यक होगा। ऐसा consent setup पूरा होने से पहले personalized advertising सक्षम नहीं की जाएगी।</p></section>
<section class="section"><h2>6. बच्चों और व्यक्तिगत जानकारी</h2><p>वेबसाइट पर निजी पहचान, भुगतान या स्वास्थ्य जानकारी दर्ज करने का अनुरोध नहीं किया जाता। बच्चे या अभिभावक निजी जानकारी सार्वजनिक संदेशों या verse notes में न लिखें; notes स्थानीय browser में रह सकती हैं।</p></section>
<section class="section"><h2>7. नीति में बदलाव</h2><p>यदि login, analytics, contact form, ads या किसी अन्य data-processing feature को जोड़ा जाता है, तो इस नीति को उस बदलाव के अनुसार संशोधित किया जाएगा।</p></section>
<section class="note"><strong>नियंत्रण:</strong> अपने browser की Site settings में जाकर इस वेबसाइट का local storage और cache साफ किया जा सकता है।</section>"""
),
"terms": (
"उपयोग की शर्तें | पवित्र बाइबिल — हिंदी",
"पवित्र बाइबिल — हिंदी वेबसाइट के reader, search, offline tools और अध्ययन संसाधनों के उपयोग की शर्तें।",
"""<section class="hero"><p class="eyebrow">वेबसाइट नियम</p><h1>उपयोग की शर्तें</h1><p><strong>प्रभावी तिथि: 26 दिसंबर 2026</strong></p><p>इस वेबसाइट को पढ़ने और उपयोग करने से आप नीचे दिए गए सामान्य नियमों को स्वीकार करते हैं। यदि आप इन नियमों से सहमत नहीं हैं, तो वेबसाइट का उपयोग बंद कर दें।</p></section>
<section class="section"><h2>1. वेबसाइट का उद्देश्य</h2><p>यह वेबसाइट हिंदी बाइबिल पठन, खोज, निजी अध्ययन और संबंधित शैक्षिक सुविधाएँ देती है। यह किसी व्यक्तिगत धार्मिक सलाहकार, धार्मिक संस्था या चर्च का विकल्प नहीं है।</p></section>
<section class="section"><h2>2. स्वीकार्य उपयोग</h2><ul class="list"><li>वेबसाइट को सामान्य व्यक्तिगत पठन और अध्ययन के लिए उपयोग करें।</li><li>स्वचालित अनुरोधों से सेवा बाधित न करें और सुरक्षा नियंत्रणों को bypass न करें।</li><li>किसी अन्य व्यक्ति की निजी जानकारी उसके अधिकार के बिना दर्ज या साझा न करें।</li><li>किसी भी Bible text, image या media को अलग से redistribute करने से पहले उसके लागू license और copyright की जाँच करें।</li></ul></section>
<section class="section"><h2>3. पाठ और अध्ययन सामग्री</h2><p>इस वेबसाइट में Bible text, original study notes, reading plans और browser tools शामिल हैं। इन सभी के अधिकार एक जैसे नहीं माने जाने चाहिए। Bible translations पर लागू source/license notice इस वेबसाइट के सामान्य software या study copy से अलग हो सकता है। किसी passage के पुनर्प्रकाशन से पहले उसकी अनुमति की जाँच उपयोगकर्ता की जिम्मेदारी है।</p></section>
<section class="section"><h2>4. सेवा उपलब्धता</h2><p>हम वेबसाइट को उपयोगी और उपलब्ध रखने का प्रयास करते हैं, लेकिन हर device, browser, network या voice engine पर समान व्यवहार की गारंटी नहीं देते। Offline features की उपलब्धता browser cache और device storage पर निर्भर करती है।</p></section>
<section class="section"><h2>5. विज्ञापन</h2><p>भविष्य में विज्ञापन सक्रिय किए जाने पर वे स्पष्ट रूप से विज्ञापन के रूप में पहचाने जाएँगे। किसी विज्ञापन पर click करना आवश्यक नहीं है; वेबसाइट के उपयोग या किसी feature के लिए विज्ञापन पर click करने की शर्त नहीं होगी।</p></section>
<section class="section"><h2>6. बदलाव</h2><p>वेबसाइट के feature और इन शर्तों में बदलाव हो सकते हैं। महत्वपूर्ण बदलाव होने पर इस पेज की संशोधित तिथि अपडेट की जाएगी।</p></section>"""
),
"disclaimer": (
"अस्वीकरण | पवित्र बाइबिल — हिंदी",
"हिंदी बाइबिल पाठ, अनुवाद, अध्याय संदर्भ, text-to-speech और अध्ययन सामग्री से जुड़ा अस्वीकरण।",
"""<section class="hero"><p class="eyebrow">महत्वपूर्ण जानकारी</p><h1>अस्वीकरण</h1><p>यह वेबसाइट बाइबिल पढ़ने और अध्ययन में सहायता देने के उद्देश्य से बनाई गई है। उपलब्ध अनुवाद, शब्दावली और विराम-चिह्न किसी अन्य बाइबिल संस्करण से अलग हो सकते हैं।</p></section>
<section class="section"><h2>अनुवाद और पाठ</h2><p>हिंदी बाइबिल के अलग-अलग संस्करणों में शब्द, वाक्य रचना, पुस्तक नाम और पद संख्या में अंतर हो सकता है। किसी धार्मिक अध्ययन, उद्धरण या सार्वजनिक उपयोग के लिए पूरा संदर्भ पढ़ें और अपने समुदाय में मान्य संस्करण से तुलना करें।</p></section>
<section class="section"><h2>अध्ययन सामग्री</h2><p>इस वेबसाइट के मौलिक अध्ययन लेख, सारांश, प्रश्नोत्तर और devotional prompts अध्ययन की शुरुआत के लिए हैं। उन्हें किसी धार्मिक समुदाय की आधिकारिक व्याख्या या scholarly consensus के रूप में न मानें। कठिन प्रश्नों पर मूल पाठ और विश्वसनीय विद्वत स्रोतों से जाँच करें।</p></section>
<section class="section"><h2>Text-to-speech और offline</h2><p>पढ़कर सुनने की सुविधा आपके browser या device में उपलब्ध Hindi voice पर निर्भर है। आवाज़ का उच्चारण, गति और उपलब्धता device के अनुसार बदल सकती है। Offline सुविधा browser cache और device storage की सीमा में काम करती है।</p></section>
<section class="section"><h2>विज्ञापन और बाहरी media</h2><p>इस release में बाहरी audio, video और radio embeds नहीं चलाए जाते। AdSense अभी सक्रिय नहीं है। यदि भविष्य में विज्ञापन सक्रिय किए जाते हैं, तो वे विज्ञापन के रूप में स्पष्ट रूप से चिह्नित होंगे और गोपनीयता नीति अपडेट की जाएगी।</p></section>"""
),
"copyright": (
"पाठ स्रोत और कॉपीराइट | पवित्र बाइबिल — हिंदी",
"हिंदी बाइबिल पाठ, अध्ययन लेख, software और media के अलग-अलग source तथा copyright boundaries।",
"""<section class="hero"><p class="eyebrow">अधिकार और श्रेय</p><h1>पाठ स्रोत और कॉपीराइट</h1><p>इस वेबसाइट पर मौजूद Bible text, original study material, website code और media के अधिकार अलग-अलग हो सकते हैं। किसी एक भाग का license पूरे website पर लागू मानना सही नहीं है।</p></section>
<section class="section"><h2>मुख्य हिंदी बाइबिल पाठ</h2><p>परियोजना के मौजूदा source records में मुख्य हिंदी corpus को <strong>HHBD / Dharmasastra</strong> के रूप में पहचाना गया है। WordProject की प्रकाशित शर्तें कहती हैं कि केवल उस Bible content का वितरण किया जा सकता है जो public domain में हो; text को distribute करने के लिए उनकी अलग शर्तें भी लागू होती हैं। उस शर्त में audio के लिए गैर-लाभकारी उपयोग और अलग अनुमति का उल्लेख है।</p><p>इस वेबसाइट ने किसी third-party Bible audio file को host या hotlink नहीं किया है। वर्तमान HHBD/Dharmasastra corpus की पूरी 66-पुस्तक commercial redistribution स्थिति का स्वतंत्र प्रमाण इस release में उपलब्ध नहीं है। इसलिए उस स्थिति की पुष्टि के बिना इस corpus वाले पेजों पर विज्ञापन सक्षम नहीं किए जाएँगे।</p></section>
<section class="section"><h2>मौलिक अध्ययन सामग्री</h2><p>इस वेबसाइट के स्वयं लिखे study guides, summaries, reading prompts, worksheets, UI code और browser tools परियोजना की अपनी सामग्री हैं, जब तक किसी पेज पर अलग source notice न दिया गया हो।</p></section>
<section class="section"><h2>ऑडियो और वीडियो</h2><p>इस release में बाहरी MP3, radio stream या video player re-host नहीं किया जाता। Device-native Hindi speech synthesis मूल पाठ को उसी device/browser में पढ़कर सुनाती है; यह रिकॉर्डेड Bible audio नहीं है।</p></section>
<section class="note"><strong>Rights check:</strong> यदि किसी पाठ का commercial use या redistribution license स्पष्ट नहीं है, तो उसे AdSense monetization के लिए eligible नहीं माना जाएगा जब तक owner permission या public-domain प्रमाण सत्यापित न हो।</section>"""
),
"editorial-policy": (
"संपादकीय और अनुवाद नीति | पवित्र बाइबिल — हिंदी",
"हिंदी बाइबिल वेबसाइट पर text source, editorial corrections, original study guides और update process की जानकारी।",
"""<section class="hero"><p class="eyebrow">संपादकीय मानक</p><h1>संपादकीय और अनुवाद नीति</h1><p>हमारा उद्देश्य Bible text को पढ़ने में सहज बनाना है, बिना किसी translation को दूसरे से मिलाकर एक नया संस्करण दिखाए।</p></section>
<section class="section"><h2>मूल पाठ और संपादन</h2><p>मुख्य Bible corpus को अलग-अलग पुस्तक, अध्याय और पदों में व्यवस्थित किया गया है। Reader settings, search, bookmark, highlights और navigation जैसे feature text से अलग कार्य करते हैं। किसी मौजूदा passage के शब्द बदलने से पहले उसका source और license सत्यापित करना आवश्यक है।</p></section>
<section class="section"><h2>अध्ययन लेख</h2><p>Study guides और summaries को original explanatory content के रूप में लिखा जाता है। जहाँ पात्र, घटनाएँ या अध्याय का सार दिया जाता है, वहाँ संबंधित पुस्तक और अध्याय का आंतरिक reference दिया जाता है। Devotional prompts को शब्दशः Bible quotation के रूप में प्रस्तुत नहीं किया जाता।</p></section>
<section class="section"><h2>त्रुटि सुधार</h2><p>किसी संभावित typographical error की रिपोर्ट में पुस्तक, अध्याय, पद और दिखाई दे रहे शब्द दर्ज किए जाने चाहिए। बिना source verification के मौजूदा Bible text को चुपचाप rewrite नहीं किया जाएगा।</p></section>
<section class="section"><h2>अपडेट</h2><p>महत्वपूर्ण पाठ-स्रोत, feature और policy बदलाव के साथ संबंधित page की संशोधित तिथि और build record अपडेट किया जाता है।</p></section>"""
),
"cookies": (
"Cookies और Local Storage नीति | पवित्र बाइबिल — हिंदी",
"Cookies, browser localStorage, offline cache और भविष्य में विज्ञापन cookies के उपयोग की जानकारी।",
"""<section class="hero"><p class="eyebrow">Browser data</p><h1>Cookies और Local Storage नीति</h1><p>यह वेबसाइट पढ़ने की सुविधा के लिए मुख्य रूप से browser-local storage और offline cache का उपयोग करती है।</p></section>
<section class="section"><h2>Browser localStorage</h2><p>Bookmarks, last-read chapter, favorite books, reader preferences, verse notes, highlights और private prayer/reflection drafts आपके device के browser में रखे जा सकते हैं। यह data अपने आप हमारे server पर sync नहीं होता।</p></section>
<section class="section"><h2>Service-worker cache</h2><p>Offline reading के लिए browser कुछ site pages और assets अपने cache में रख सकता है। Browser की site storage साफ करने से offline copy हट सकती है।</p></section>
<section class="section"><h2>वर्तमान cookies</h2><p>इस release में website के अपने login/session cookies नहीं हैं और AdSense ad code सक्रिय नहीं है। Hosting provider आवश्यक technical logs या security mechanisms process कर सकता है।</p></section>
<section class="section"><h2>भविष्य के विज्ञापन</h2><p>AdSense सक्रिय होने पर Google और उसके partners विज्ञापन मापन, frequency control और ad personalisation के लिए cookies या समान technologies इस्तेमाल कर सकते हैं। लागू क्षेत्रों में consent requirements और certified CMP की व्यवस्था पूरी होने के बाद ही personalized ads सक्षम किए जाएँगे।</p></section>"""
),
"advertising-policy": (
"विज्ञापन नीति | पवित्र बाइबिल — हिंदी",
"AdSense और भविष्य के विज्ञापनों के लिए स्पष्ट labeling, placement, user choice और copyright safeguards।",
"""<section class="hero"><p class="eyebrow">विज्ञापन मानक</p><h1>विज्ञापन नीति</h1><p>इस वेबसाइट का मुख्य उद्देश्य हिंदी बाइबिल पठन और अध्ययन है। विज्ञापन कभी भी पढ़ने, खोजने या किसी सुविधा का उपयोग करने की शर्त नहीं होंगे।</p></section>
<section class="section"><h2>वर्तमान स्थिति</h2><p>26 दिसंबर 2026 को इस वेबसाइट पर Google AdSense script, publisher ID या ad unit सक्रिय नहीं है। कोई ad click या ad impression उत्पन्न नहीं किया जाता।</p></section>
<section class="section"><h2>विज्ञापन सक्रिय होने के बाद</h2><ul class="list"><li>विज्ञापन को स्पष्ट रूप से “विज्ञापन” के रूप में चिह्नित किया जाएगा।</li><li>किसी उपयोगकर्ता से विज्ञापन पर click करने का अनुरोध नहीं किया जाएगा।</li><li>विज्ञापन को menu, chapter navigation, download या reader controls जैसा नहीं दिखाया जाएगा।</li><li>विज्ञापन निजी notes/journal, contact और policy pages जैसे non-content areas में नहीं रखे जाएँगे।</li><li>केवल उन content pages पर विज्ञापन सक्षम होंगे जिनके text और media rights की पुष्टि हो।</li><li>AdSense policy और लागू privacy/consent requirements का पालन किया जाएगा।</li></ul></section>
<section class="note">AdSense approval Google का स्वतंत्र निर्णय है। Publisher ID, site verification, account review और लागू content rights की पुष्टि के बिना ad code चालू नहीं किया जाएगा।</section>"""
),
}

def write_legal_pages():
    for folder, (title, desc, body) in LEGAL_PAGES.items():
        path = "/" + folder + "/"
        target = ROOT / folder / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(build_page(path, title, desc, body), encoding="utf-8")

def update_meta(document, title, description, canonical):
    document = re.sub(r"<title>[\s\S]*?</title>", "<title>" + escape(title) + "</title>", document, count=1, flags=re.I)
    description_tag = '<meta name="description" content="' + escape(description, quote=True) + '">'
    if re.search(r'<meta\s+name=["\']description["\']', document, re.I):
        document = re.sub(r'<meta\s+name=["\']description["\'][^>]*>', description_tag, document, count=1, flags=re.I)
    else:
        document = document.replace("</head>", description_tag + "</head>", 1)
    canonical_tag = '<link rel="canonical" href="' + canonical + '">'
    if re.search(r'<link\s+rel=["\']canonical["\']', document, re.I):
        document = re.sub(r'<link\s+rel=["\']canonical["\'][^>]*>', canonical_tag, document, count=1, flags=re.I)
    else:
        document = document.replace("</head>", canonical_tag + "</head>", 1)
    for prop, value in (("og:title", title), ("og:description", description), ("og:url", canonical)):
        tag = '<meta property="' + prop + '" content="' + escape(value, quote=True) + '">'
        pattern = r'<meta\s+property=["\']' + re.escape(prop) + r'["\'][^>]*>'
        if re.search(pattern, document, re.I):
            document = re.sub(pattern, tag, document, count=1, flags=re.I)
        else:
            document = document.replace("</head>", tag + "</head>", 1)
    return document

LOCAL_RESOURCE_PAGES = {
"media/index.html": (
"हिंदी बाइबिल — सभी स्थानीय सुविधाएँ",
"पढ़ें, खोजें, सुनें और अध्ययन करें — हिंदी बाइबिल की सभी सुविधाएँ इसी वेबसाइट पर।",
"""<section class="hero"><p class="eyebrow">एक ही वेबसाइट पर</p><h1>हिंदी बाइबिल संसाधन</h1><p>पढ़ने, खोजने, सुनने और अध्ययन के लिए यहाँ उपलब्ध स्थानीय सुविधाएँ इस्तेमाल करें। किसी बाहरी video, radio या Bible app पर जाने की आवश्यकता नहीं है।</p></section>
<div class="feature-grid"><a class="feature-card" href="/reader/"><strong>Quick Reader</strong><span>पुस्तक और अध्याय चुनें, पिछला पढ़ना जारी रखें।</span></a><a class="feature-card" href="/search/"><strong>बाइबिल खोज</strong><span>पूरे पाठ, पुस्तक या अध्याय में खोज करें।</span></a><a class="feature-card" href="/audio/"><strong>पढ़कर सुनें</strong><span>डिवाइस की हिंदी आवाज़ से स्थानीय text-to-speech।</span></a><a class="feature-card" href="/books/"><strong>66 पुस्तकें</strong><span>सभी 1,189 अध्यायों की सूची।</span></a><a class="feature-card" href="/study/"><strong>अध्ययन केंद्र</strong><span>मौलिक लेख, प्रश्नोत्तर और worksheets।</span></a><a class="feature-card" href="/downloads/"><strong>ऑफलाइन</strong><span>इस वेबसाइट की offline प्रति डाउनलोड करें।</span></a></div>"""
),
"media/audio/index.html": (
"स्थानीय हिंदी बाइबिल ऑडियो | पवित्र बाइबिल",
"हिंदी बाइबिल के अध्यायों को browser की स्थानीय आवाज़ से सुनें; कोई बाहरी audio stream नहीं।",
"""<section class="hero"><p class="eyebrow">स्थानीय text-to-speech</p><h1>हिंदी बाइबिल सुनें</h1><p>किसी अध्याय को खोलकर “सुनें” दबाएँ। आपका browser/device उपलब्ध हिंदी आवाज़ से पाठ पढ़ेगा। रिकॉर्डेड MP3, बाहरी radio stream या third-party player इस पेज पर नहीं चलाया जाता।</p><div class="actions"><a class="btn" href="/audio/">स्थानीय ऑडियो रीडर खोलें</a><a class="btn secondary" href="/reader/">Quick Reader</a></div></section>
<section class="section"><h2>सुनने के चरण</h2><ol class="list"><li>पुस्तक और अध्याय चुनें।</li><li>अध्याय में “सुनें” बटन दबाएँ।</li><li>आवश्यकतानुसार रोकें या फिर से शुरू करें।</li><li>हिंदी voice न मिले तो अपने device की भाषा और speech settings देखें।</li></ol></section>
<section class="note">Text-to-speech की आवाज़ और उच्चारण device तथा browser के अनुसार बदलते हैं। यह रिकॉर्डेड narration नहीं है और audio files डाउनलोड नहीं करता।</section>"""
),
"media/video/index.html": (
"हिंदी बाइबिल अध्ययन और पढ़ने के साधन",
"बाइबिल कहानियाँ, sermon outlines, अध्ययन लेख और प्रश्नोत्तर — सभी स्थानीय हिंदी संसाधन।",
"""<section class="hero"><h1>बाइबिल अध्ययन के साधन</h1><p>यहाँ बाहरी वीडियो embed या promotional channel links नहीं हैं। इसके बजाय आप मूल बाइबिल पाठ के साथ स्थानीय अध्ययन सामग्री पढ़ सकते हैं।</p></section>
<div class="feature-grid"><a class="feature-card" href="/study/stories/"><strong>बाइबिल कहानियाँ</strong><span>कहानी-सार, अध्याय संदर्भ और चर्चा प्रश्न।</span></a><a class="feature-card" href="/study/sermons/"><strong>Sermon Outlines</strong><span>मौलिक हिंदी संदेश रूपरेखाएँ।</span></a><a class="feature-card" href="/study/articles/"><strong>अध्ययन लेख</strong><span>संदर्भ के साथ पढ़ने और समझने की विधि।</span></a><a class="feature-card" href="/study/questions/"><strong>प्रश्नोत्तर</strong><span>बाइबिल के सामान्य सवालों के उत्तर।</span></a></div>"""
),
"languages/index.html": (
"हिंदी बाइबिल — स्थानीय पाठ और भाषा सहायता",
"इस वेबसाइट पर उपलब्ध हिंदी पाठ, Roman Hindi transliteration और स्थानीय खोज सुविधाएँ।",
"""<section class="hero"><h1>हिंदी बाइबिल और भाषा सहायता</h1><p>इस वेबसाइट का वर्तमान स्थानीय Bible corpus हिंदी में है। पाठकों को Roman Hindi transliteration, पुस्तक/अध्याय खोज और हिंदी text-to-speech की सुविधा इसी वेबसाइट पर मिलती है।</p></section>
<div class="feature-grid"><a class="feature-card" href="/transliteration/"><strong>Roman Hindi</strong><span>देवनागरी पाठ को अनुमानित Roman Hindi में देखें।</span></a><a class="feature-card" href="/reader/"><strong>पुस्तक और अध्याय</strong><span>स्थानीय हिंदी पाठ में सीधे जाएँ।</span></a><a class="feature-card" href="/search/"><strong>हिंदी शब्द खोज</strong><span>पूरे हिंदी पाठ में शब्द या वाक्यांश खोजें।</span></a></div>
<section class="note">अलग भाषा या अनुवाद का पाठ तभी जोड़ा जाएगा जब उसके पुनर्वितरण और commercial-use अधिकार स्पष्ट रूप से सत्यापित हों।</section>"""
),
"study/audio-sermons/index.html": (
"हिंदी में पढ़कर सुनाएँ — बाइबिल अध्ययन",
"स्थानीय हिंदी text-to-speech और मौलिक sermon outlines के साथ बाइबिल अध्ययन करें।",
"""<section class="hero"><h1>हिंदी बाइबिल संदेश और सुनने की सुविधा</h1><p>इस वेबसाइट पर बाहरी podcast या audio file नहीं जोड़ी गई है। आप अपने चुने हुए अध्याय को device की हिंदी आवाज़ से सुन सकते हैं और मौलिक sermon outlines पढ़ सकते हैं।</p><div class="actions"><a class="btn" href="/audio/">अध्याय सुनें</a><a class="btn secondary" href="/study/sermons/">Sermon Outlines</a></div></section>
<section class="section"><h2>अध्ययन के लिए</h2><p>संदेश तैयार करते समय मूल अध्याय पढ़ें, मुख्य विचार लिखें, संदर्भ जाँचें और व्यावहारिक अनुप्रयोग चुनें। निजी outline लिखने के लिए <a href="/study/sermons/create/">Sermon Builder</a> खोलें।</p></section>"""
),
"study/radio/index.html": (
"हिंदी बाइबिल सुनने का स्थानीय तरीका",
"बिना बाहरी radio stream के, अपनी हिंदी बाइबिल को browser की आवाज़ से सुनें।",
"""<section class="hero"><h1>स्थानीय हिंदी पठन और सुनना</h1><p>यह पेज बाहरी radio stations या third-party streams का प्रचार नहीं करता। यदि आप सुनकर पढ़ना चाहते हैं, तो स्थानीय chapter reader में हिंदी text-to-speech उपयोग करें।</p><div class="actions"><a class="btn" href="/audio/">स्थानीय ऑडियो रीडर</a><a class="btn secondary" href="/reader/">Quick Reader</a></div></section>
<section class="section"><h2>ऑफलाइन पढ़ना</h2><p>पाठ को offline पढ़ने के लिए इस वेबसाइट का offline pack डाउनलोड करें। Recorded radio stream offline pack में शामिल नहीं है।</p><a class="btn" href="/downloads/">ऑफलाइन pack</a></section>"""
),
"study/youtube/index.html": (
"स्थानीय हिंदी बाइबिल अध्ययन संसाधन",
"बाहरी YouTube links के बिना स्थानीय हिंदी Bible study guides, कहानियाँ, प्रश्नोत्तर और reading tools।",
"""<section class="hero"><h1>हिंदी बाइबिल अध्ययन</h1><p>इस वेबसाइट पर बाहरी video channels या video links नहीं दिखाए जाते। अध्ययन के लिए मूल पाठ और स्थानीय रूप से उपलब्ध मौलिक सामग्री का उपयोग करें।</p></section>
<div class="feature-grid"><a class="feature-card" href="/study/stories/"><strong>कहानियाँ</strong><span>संबंधित अध्याय और चर्चा प्रश्न।</span></a><a class="feature-card" href="/study/characters/"><strong>बाइबिल पात्र</strong><span>पात्रों के जीवन का संदर्भ-आधारित परिचय।</span></a><a class="feature-card" href="/study/articles/"><strong>अध्ययन लेख</strong><span>बाइबिल पढ़ने और समझने के तरीके।</span></a><a class="feature-card" href="/study/worksheets/"><strong>Worksheets</strong><span>प्रश्न, अवलोकन और मनन नोट्स।</span></a></div>"""
),
"study/videos/index.html": (
"हिंदी बाइबिल अध्ययन — स्थानीय पठन सामग्री",
"स्थानीय बाइबिल कहानियाँ, अध्ययन लेख, sermon outlines और worksheets।",
"""<section class="hero"><h1>देखने के बजाय साथ पढ़ें और अध्ययन करें</h1><p>बाहरी video embeds इस वेबसाइट पर उपलब्ध नहीं हैं। हर अध्ययन सामग्री संबंधित बाइबिल अध्यायों के आंतरिक links के साथ इसी साइट पर पढ़ी जा सकती है।</p></section>
<div class="feature-grid"><a class="feature-card" href="/study/sermons/"><strong>संदेश रूपरेखाएँ</strong><span>6 मौलिक हिंदी outlines।</span></a><a class="feature-card" href="/study/stories/"><strong>कहानियाँ</strong><span>12 अध्याय-आधारित सारांश।</span></a><a class="feature-card" href="/study/questions/"><strong>प्रश्नोत्तर</strong><span>18 सामान्य प्रश्नों के उत्तर।</span></a></div>"""
),
"study/bibleproject/index.html": (
"हिंदी बाइबिल अध्ययन केंद्र — स्थानीय संसाधन",
"स्थानीय हिंदी Bible study articles, reading plans, notes और worksheets।",
"""<section class="hero"><h1>स्थानीय हिंदी बाइबिल अध्ययन केंद्र</h1><p>इस पेज पर बाहरी video-platform links या embedded players नहीं रखे जाते। नीचे सभी स्थानीय reading और study सुविधाएँ हैं।</p></section>
<div class="feature-grid"><a class="feature-card" href="/study/"><strong>अध्ययन केंद्र</strong><span>मौलिक लेख और विषयवार अध्ययन।</span></a><a class="feature-card" href="/study/daily-bread/"><strong>दैनिक मनन</strong><span>सात दिन का स्थानीय devotional plan।</span></a><a class="feature-card" href="/study/worksheets/"><strong>कार्यपत्र</strong><span>अवलोकन और मनन के प्रश्न।</span></a><a class="feature-card" href="/study/prayer-journal/"><strong>निजी Journal</strong><span>नोट्स इसी browser में रखें।</span></a></div>"""
),
"study/bibleproject/reading-plans/index.html": (
"हिंदी बाइबिल की स्थानीय पठन योजनाएँ",
"स्थानीय 7-दिवसीय और 365-दिवसीय हिंदी बाइबिल पठन योजनाएँ।",
"""<section class="hero"><h1>हिंदी बाइबिल पठन योजनाएँ</h1><p>पुस्तकों और अध्यायों को क्रम से पढ़ने के लिए इस वेबसाइट पर उपलब्ध स्थानीय योजनाओं का उपयोग करें।</p></section>
<div class="feature-grid"><a class="feature-card" href="/study/daily-bread/"><strong>7 दिन का मनन</strong><span>एक सप्ताह की स्थानीय devotional योजना।</span></a><a class="feature-card" href="/reader/"><strong>Quick Reader</strong><span>हर दिन पुस्तक और अध्याय चुनें।</span></a><a class="feature-card" href="/books/"><strong>पूरी पुस्तक सूची</strong><span>66 पुस्तकें और 1,189 अध्याय।</span></a></div>"""
),
"study/bibleproject/notes/index.html": (
"हिंदी बाइबिल अध्ययन नोट्स",
"बाइबिल पाठ के साथ निजी अध्ययन, प्रार्थना और reflection notes के स्थानीय साधन।",
"""<section class="hero"><h1>मेरे बाइबिल अध्ययन नोट्स</h1><p>अध्याय पढ़ने के बाद अपने विचार, प्रश्न और सीख निजी browser-local notes में लिखें। ये नोट्स किसी बाहरी video या account से नहीं जुड़ते।</p></section>
<div class="feature-grid"><a class="feature-card" href="/study/reflection/"><strong>Reflection</strong><span>मनन और सीख के नोट्स।</span></a><a class="feature-card" href="/study/prayer-journal/"><strong>Prayer Journal</strong><span>निजी प्रार्थना नोट्स।</span></a><a class="feature-card" href="/study/worksheets/"><strong>Worksheets</strong><span>अध्ययन कार्यपत्र।</span></a></div>"""
),
}

def replace_resource_pages():
    for relative, (title, description, body) in LOCAL_RESOURCE_PAGES.items():
        target = ROOT / relative
        if not target.exists():
            raise SystemExit("Expected resource page missing: " + relative)
        document = target.read_text(encoding="utf-8")
        m = re.search(r"<main\b[^>]*>[\s\S]*?</main>", document, flags=re.I)
        if not m:
            raise SystemExit("Main content region missing: " + relative)
        new_main = '<main id="main" class="page-shell"><p class="breadcrumb"><a href="/">मुखपृष्ठ</a> / ' + escape(title) + '</p>' + body + '</main>'
        document = document[:m.start()] + new_main + document[m.end():]
        document = update_meta(document, title, description, BASE + "/" + relative.rsplit("/", 1)[0] + "/")
        # Remove source-player scripts from pages whose main content is now local.
        document = re.sub(
            r"<script\b([^>]*)>[\s\S]*?</script\s*>",
            lambda sm: "" if re.search(r"youtube\.com|youtu\.be|ipsapps\.org|hubhopper\.com|biblevani\.com|indiabible\.radio|faithcomesbyhearing\.com", sm.group(1) + sm.group(0), re.I) else sm.group(0),
            document, flags=re.I
        )
        target.write_text(document, encoding="utf-8")

BOOK_INTROS = {
"01":"उत्पत्ति सृष्टि, मानव परिवारों और इस्राएल के पूर्वजों की कथाओं से शुरू होती है। आदम और हव्वा, नूह, अब्राहम, इसहाक, याकूब और यूसुफ की घटनाएँ इस पुस्तक में आती हैं। पढ़ते समय वाचा, परिवार, विश्वास और परमेश्वर की प्रतिज्ञा के सूत्र पहचानें।",
"02":"निर्गमन मिस्र की दासता से इस्राएल की मुक्ति, मूसा की अगुवाई, सीनै की वाचा और आराधना-स्थान के निर्माण का वर्णन करती है। इसमें स्वतंत्रता, आज्ञाकारिता, समुदाय और परमेश्वर की उपस्थिति के विषय बार-बार आते हैं।",
"03":"लैव्यव्यवस्था आराधना, बलिदान, शुद्धता, पवित्रता और समुदाय के जीवन से जुड़े नियमों पर केंद्रित है। इसे पढ़ते समय देखें कि पाठ में पवित्रता, न्याय, पड़ोसी के प्रति जिम्मेदारी और सामूहिक उपासना कैसे जुड़े हैं।",
"04":"गिनती में सीनै से प्रतिज्ञात देश की ओर इस्राएल की जंगल-यात्रा, जनगणना, नेतृत्व और समुदाय की परीक्षाएँ दर्ज हैं। यह पुस्तक विश्वास, अधीरता, अनुशासन और पीढ़ियों के बीच जिम्मेदारी पर विचार करने का अवसर देती है।",
"05":"व्यवस्थाविवरण मूसा के उन अंतिम उपदेशों को प्रस्तुत करता है जो इस्राएल को देश में प्रवेश से पहले दिए गए। इसमें व्यवस्था, स्मरण, प्रेम, निष्ठा और दैनिक जीवन में विश्वास के महत्व पर जोर है।",
"06":"यहोशू में इस्राएल के देश में प्रवेश, विभिन्न क्षेत्रों का विभाजन और वाचा के प्रति निष्ठा की पुकार मिलती है। पुस्तक को पढ़ते समय नेतृत्व, साहस, प्रतिज्ञा और समुदाय की सामूहिक जिम्मेदारी पर ध्यान दें।",
"07":"न्यायियों में इस्राएल के इतिहास का वह दौर दिखता है जब समुदाय बार-बार भटकता है और संकट में न्यायियों के माध्यम से सहायता पाता है। पुस्तक नेतृत्व, निष्ठा, सामाजिक अव्यवस्था और सही दिशा की आवश्यकता पर प्रश्न उठाती है।",
"08":"रूत की छोटी कथा परिवार, निष्ठा, दया और कठिन समय में जिम्मेदारी निभाने की कहानी है। नाओमी, रूत और बोअज के संबंधों को पढ़ते समय देखें कि छोटे निर्णय किस तरह आशा और नए भविष्य का मार्ग खोलते हैं।",
"09":"पहला शमूएल शमूएल के नेतृत्व, शाऊल के राज्यारोहण और दाऊद के उभरने का वर्णन करता है। इसमें राजसत्ता, आज्ञाकारिता, चरित्र और बाहरी रूप के बजाय हृदय को देखने जैसे विषय प्रमुख हैं।",
"10":"दूसरा शमूएल दाऊद के शासन, यरूशलेम के महत्व, उसके परिवार और उसके निर्णयों के परिणामों को प्रस्तुत करता है। पुस्तक नेतृत्व की सफलता के साथ उसकी कमजोरियों, पश्चाताप और परमेश्वर की प्रतिज्ञा पर भी विचार कराती है।",
"11":"पहला राजा सुलैमान के शासन, मंदिर के निर्माण और बाद में राज्य के विभाजन का वर्णन करता है। राजाओं के निर्णयों के साथ नबियों की चेतावनी और उपासना की निष्ठा पर ध्यान दें।",
"12":"दूसरा राजा इस्राएल और यहूदा के राजाओं, नबियों की सेवकाई और अंततः निर्वासन तक की घटनाओं को दर्ज करता है। यह पुस्तक सत्ता, न्याय, मूर्तिपूजा और चेतावनी को अनदेखा करने के परिणामों पर विचार कराती है।",
"13":"पहला इतिहास वंशावलियों के माध्यम से समुदाय की स्मृति को जोड़ता है और विशेष रूप से दाऊद के शासन तथा आराधना की व्यवस्था पर ध्यान देता है। इसे पढ़ते समय पहचानें कि इतिहास और उपासना किस तरह जुड़े हुए हैं।",
"14":"दूसरा इतिहास सुलैमान, मंदिर और यहूदा के राजाओं की कहानी को प्रस्तुत करता है। इसमें आराधना, नेतृत्व, सुधार, पश्चाताप और निर्वासन के बाद लौटने की आशा के विषय विशेष रूप से उभरते हैं।",
"15":"एज्रा निर्वासन के बाद लौटे समुदाय, मंदिर के पुनर्निर्माण और व्यवस्था के अध्ययन का वर्णन करता है। यह पुस्तक पुनर्स्थापन, सामुदायिक पहचान और विश्वास को नए सिरे से व्यवस्थित करने पर ध्यान देती है।",
"16":"नहेमायाह यरूशलेम की दीवारों के पुनर्निर्माण और समुदाय के आध्यात्मिक नवीनीकरण की कहानी है। इसमें योजना, प्रार्थना, नेतृत्व, विरोध का सामना और मिलकर काम करने के उदाहरण मिलते हैं।",
"17":"एस्तेर फारस के राजदरबार में यहूदी समुदाय के संकट और एस्तेर के साहस की कथा है। पुस्तक में पहचान, जोखिम, जिम्मेदारी और कठिन परिस्थिति में विवेकपूर्ण कार्य करने के विषय दिखाई देते हैं।",
"18":"अय्यूब निर्दोष व्यक्ति के दुख, मित्रों के तर्क और परमेश्वर के सामने उठने वाले कठिन प्रश्नों पर विचार करती है। इसे पढ़ते समय दुख को सरल उत्तरों में सीमित न करें; संवाद, मौन और विनम्रता पर ध्यान दें।",
"19":"भजन संहिता स्तुति, धन्यवाद, विलाप, प्रार्थना और भरोसे के काव्यात्मक गीतों का संग्रह है। अलग-अलग भजन अलग भावनाएँ व्यक्त करते हैं; हर भजन को उसके अपने स्वर और संदर्भ में पढ़ें।",
"20":"नीतिवचन ज्ञान, वाणी, काम, परिवार, मित्रता, न्याय और दैनिक निर्णयों के बारे में छोटे-छोटे शिक्षापरक कथन प्रस्तुत करता है। इसे धीरे-धीरे पढ़ें और देखें कि बुद्धि व्यवहार में कैसी दिखाई देती है।",
"21":"सभोपदेशक जीवन, परिश्रम, आनंद, समय, मृत्यु और ज्ञान की सीमाओं पर गंभीर विचार करता है। पुस्तक के प्रश्नों को उनके साहित्यिक संदर्भ में पढ़ें और अंत में प्रस्तुत जिम्मेदारी के संदेश पर ध्यान दें।",
"22":"श्रेष्ठगीत प्रेम और मानवीय संबंधों की काव्यात्मक अभिव्यक्ति है। इसके रूपकों और संवादों को कविता की शैली में पढ़ें; प्रेम, सम्मान, आकर्षण और पारस्परिक आदर के स्वर पहचानें।",
"23":"यशायाह में न्याय की चेतावनी, आशा, पुनर्स्थापन और भविष्य की प्रतिज्ञाओं से जुड़े संदेश हैं। पुस्तक को पढ़ते समय ऐतिहासिक परिस्थिति, काव्यात्मक भाषा और आशा के व्यापक विषयों को साथ रखें।",
"24":"यिर्मयाह यहूदा के संकट, यरूशलेम के पतन से पहले की चेतावनियों और नई वाचा की आशा को प्रस्तुत करता है। इसमें नबी का दुख, साहस और कठिन समय में सत्य बोलने की जिम्मेदारी दिखाई देती है।",
"25":"विलापगीत यरूशलेम के विनाश के बाद शोक और पीड़ा की काव्यात्मक अभिव्यक्ति है। यह पुस्तक दुख को ईमानदारी से व्यक्त करती है और कठिन परिस्थिति में दया तथा आशा की संभावना पर ठहरती है।",
"26":"यहेजकेल में निर्वासन के समय की दर्शनात्मक कथाएँ, प्रतीकात्मक कार्य और पुनर्स्थापन की प्रतिज्ञाएँ हैं। इसमें जिम्मेदारी, न्याय, नई आत्मा और समुदाय के भविष्य के विषय सामने आते हैं।",
"27":"दानिय्येल में परदेशी सत्ता के बीच विश्वासयोग्यता की कथाएँ और भविष्य से संबंधित दर्शन हैं। पुस्तक में साहस, बुद्धि, प्रार्थना और विपरीत परिस्थितियों में स्थिर रहने की प्रेरणा मिलती है।",
"28":"होशे के संदेश में इस्राएल की बेवफाई और परमेश्वर के प्रेम का रूपकात्मक चित्रण है। इसे पढ़ते समय वाचा, पश्चाताप, दया और टूटे संबंधों की पुनर्स्थापना के विषय पहचानें।",
"29":"योएल टिड्डियों की विपत्ति, पश्चाताप और प्रभु के दिन की भाषा के माध्यम से समुदाय को आत्मचिंतन के लिए बुलाता है। पुस्तक न्याय के साथ दया और आत्मा के उंडेले जाने की आशा भी प्रस्तुत करती है।",
"30":"आमोस सामाजिक अन्याय, दिखावटी उपासना और गरीबों के शोषण के विरुद्ध स्पष्ट संदेश देता है। इसे पढ़ते समय न्याय, ईमानदारी और धार्मिक आचरण के बीच संबंध पर विशेष ध्यान दें।",
"31":"ओबद्याह एदोम के अभिमान और यरूशलेम के संकट के संदर्भ में न्याय का संदेश देता है। यह छोटी पुस्तक घमंड, हिंसा और दूसरों के दुख में गलत लाभ उठाने के परिणामों पर विचार कराती है।",
"32":"योना नीनवे के प्रति भेजे गए नबी की कथा है, जिसमें आज्ञा, भागना, दया और पश्चाताप के विषय आते हैं। पुस्तक पाठक से पूछती है कि परमेश्वर की करुणा को हम कितनी व्यापकता से स्वीकार करते हैं।",
"33":"मीका में अन्याय और भ्रष्ट नेतृत्व की आलोचना के साथ न्याय, दया और नम्रता का आह्वान है। पुस्तक में बेथलेहम से जुड़े भविष्यवाणी-संदर्भ और पुनर्स्थापन की आशा भी मिलती है।",
"34":"नहूम नीनवे के पतन और हिंसक सत्ता के अंत की घोषणा करता है। इसे ऐतिहासिक संदर्भ में पढ़ें और समझें कि अत्याचार के विरुद्ध न्याय की आशा इस संदेश का महत्वपूर्ण भाग है।",
"35":"हबक्कूक अन्याय और हिंसा के सामने नबी के कठिन प्रश्नों तथा परमेश्वर पर भरोसा रखने की प्रक्रिया को दिखाता है। संवाद के क्रम को पढ़ें और देखें कि प्रश्न से विश्वास की ओर यात्रा कैसे होती है।",
"36":"सपन्याह प्रभु के दिन, न्याय और समुदाय के नवीनीकरण का संदेश देता है। इसमें चेतावनी के साथ विनम्रता, खोज, आशा और परमेश्वर के लोगों के बीच आनंद की प्रतिज्ञा भी है।",
"37":"हाग्गै निर्वासन के बाद मंदिर के पुनर्निर्माण के लिए समुदाय को प्रेरित करता है। पुस्तक प्राथमिकताओं, सामूहिक श्रम और आराधना के स्थान को फिर से स्थापित करने के महत्व पर ध्यान देती है।",
"38":"जकर्याह दर्शन, प्रतीक और भविष्य की आशा के माध्यम से लौटे समुदाय को प्रोत्साहित करता है। पुस्तक में यरूशलेम, नेतृत्व, शुद्धता और आने वाले राजा से जुड़े विषय मिलते हैं।",
"39":"मलाकी उपासना, वाचा, न्याय और समुदाय की आध्यात्मिक उदासीनता पर प्रश्न उठाता है। पुस्तक को पढ़ते समय बाहरी धार्मिक व्यवहार और सच्ची निष्ठा के बीच अंतर पर विचार करें।",
"40":"मत्ती यीशु के जीवन और शिक्षाओं को इस्राएल के शास्त्रीय संदर्भों के साथ प्रस्तुत करता है। इसमें राज्य, शिष्यत्व, पर्वत पर उपदेश, दृष्टान्त और पुनरुत्थान के संदेश प्रमुख हैं।",
"41":"मरकुस यीशु की सेवकाई को गति और स्पष्टता से प्रस्तुत करता है। चंगाई, सेवा, शिष्यत्व और क्रूस की ओर बढ़ते घटनाक्रम को पढ़ते हुए समझें कि शक्ति और सेवा का संबंध कैसे दिखाया गया है।",
"42":"लूका यीशु की करुणा, प्रार्थना, गरीबों और हाशिये पर खड़े लोगों के प्रति ध्यान तथा परमेश्वर के राज्य पर जोर देता है। कथा को उसके क्रम में पढ़ें और पात्रों की प्रतिक्रियाएँ देखें।",
"43":"यूहन्ना यीशु की पहचान, संकेतों, संवादों और विश्वास के विषय को विशेष रूप से सामने रखता है। जीवन, प्रकाश, प्रेम और सत्य जैसे शब्द पुस्तक में बार-बार आते हैं।",
"44":"प्रेरितों के काम पवित्र आत्मा की सामर्थ्य में आरंभिक कलीसिया के विस्तार और सुसमाचार के विभिन्न क्षेत्रों तक पहुँचने का वर्णन करता है। पतरस और पौलुस की सेवकाई तथा समुदायों के बीच संबंध पर ध्यान दें।",
"45":"रोमियों पाप, अनुग्रह, विश्वास, धार्मिकता और नए जीवन के विषयों पर पौलुस की विस्तृत शिक्षा प्रस्तुत करता है। तर्क के क्रम को पढ़ना उपयोगी है; एक पद को उसके अनुच्छेद से अलग न करें।",
"46":"पहला कुरिन्थियों कलीसिया की एकता, नैतिकता, आत्मिक वरदान, प्रेम और पुनरुत्थान पर चर्चा करता है। पुस्तक समुदाय में व्यवहार और विश्वास के व्यावहारिक परिणामों को जोड़ती है।",
"47":"दूसरा कुरिन्थियों पौलुस की सेवकाई, कमजोरी, सांत्वना, उदारता और मेल-मिलाप के विषयों को प्रस्तुत करता है। इसमें कठिन परिस्थितियों में धैर्य और सच्चाई से सेवा करने की प्रेरणा मिलती है।",
"48":"गलातियों मसीही स्वतंत्रता, विश्वास, अनुग्रह और आत्मा के अनुसार जीवन जीने पर जोर देता है। पुस्तक में स्वतंत्रता को स्वार्थ नहीं, बल्कि प्रेम और जिम्मेदारी के साथ समझने का संदेश मिलता है।",
"49":"इफिसियों अनुग्रह, नई पहचान, समुदाय की एकता और नए जीवन के व्यवहारिक पक्षों पर विचार करता है। इसमें परिवार, संबंध और आध्यात्मिक स्थिरता से जुड़े निर्देश भी आते हैं।",
"50":"फिलिप्पियों आनंद, विनम्रता, दृढ़ता और मसीह के उदाहरण को केंद्र में रखता है। पौलुस की परिस्थिति के संदर्भ में पढ़ने से आशा और संतोष का संदेश और स्पष्ट होता है।",
"51":"कुलुस्सियों मसीह की सर्वोच्चता और विश्वासियों के नए जीवन पर केंद्रित है। इसमें विचार, व्यवहार, संबंध और कृतज्ञता को एक साथ समझाने वाले निर्देश मिलते हैं।",
"52":"पहला थिस्सलुनीकियों विश्वास, प्रेम, आशा और प्रभु के आगमन की प्रतीक्षा पर चर्चा करता है। पुस्तक समुदाय को प्रोत्साहन, पवित्र जीवन और एक-दूसरे की सहायता के लिए प्रेरित करती है।",
"53":"दूसरा थिस्सलुनीकियों कठिनाइयों के बीच धैर्य, प्रभु के दिन के बारे में स्पष्टता और जिम्मेदार जीवन पर जोर देता है। इसे पहले पत्र के संदर्भ में पढ़ें।",
"54":"पहला तीमुथियुस कलीसिया के नेतृत्व, शिक्षा, उपासना और समुदाय की देखभाल के विषयों पर निर्देश देता है। ऐतिहासिक संदर्भ और पत्र के उद्देश्य को समझकर इसके निर्देशों का अध्ययन करें।",
"55":"दूसरा तीमुथियुस विश्वासयोग्यता, धैर्य, शास्त्र और सेवा में दृढ़ रहने का संदेश देता है। यह कठिन समय में जिम्मेदारी निभाने और सीखी हुई शिक्षा पर स्थिर रहने के लिए प्रेरित करता है।",
"56":"तीतुस कलीसिया के नेतृत्व, स्वस्थ शिक्षा और अच्छे कार्यों से जुड़े जीवन पर केंद्रित है। इसमें विश्वास और दैनिक आचरण के बीच संबंध स्पष्ट किया गया है।",
"57":"फिलेमोन मेल-मिलाप, क्षमा और भाईचारे के संबंधों पर केंद्रित संक्षिप्त पत्र है। इसे पढ़ते समय देखें कि विश्वास सामाजिक संबंधों और व्यक्ति के व्यवहार को कैसे बदलने की चुनौती देता है।",
"58":"इब्रानियों यीशु की भूमिका, विश्वास, धैर्य और परमेश्वर की प्रतिज्ञाओं पर विचार करता है। पुराने नियम के अनेक संदर्भों के साथ इसकी दलील को क्रम से पढ़ना विशेष रूप से उपयोगी है।",
"59":"याकूब विश्वास के व्यावहारिक रूप, वाणी, धैर्य, पक्षपात और जरूरतमंदों की सहायता पर जोर देता है। पुस्तक पाठक से पूछती है कि विश्वास का प्रभाव रोज़मर्रा के व्यवहार में कैसे दिखाई देता है।",
"60":"पहला पतरस कठिन परिस्थितियों में आशा, पवित्र जीवन और धैर्य से जुड़े प्रोत्साहन देता है। पत्र का उद्देश्य दुख के बीच समुदाय को स्थिर और आशावान बनाए रखना है।",
"61":"दूसरा पतरस आध्यात्मिक विकास, सत्य, सावधानी और झूठी शिक्षा के प्रति सतर्क रहने की बात करता है। इसे पढ़ते समय ज्ञान और चरित्र के बीच संबंध पहचानें।",
"62":"पहला यूहन्ना प्रेम, सत्य, संगति और विश्वास की पहचान पर केंद्रित है। पुस्तक में बार-बार आने वाले शब्दों और विरोधी विचारों को ध्यान से पढ़ने पर इसका संदेश स्पष्ट होता है।",
"63":"दूसरा यूहन्ना सत्य और प्रेम में बने रहने का छोटा पत्र है। यह आतिथ्य, शिक्षा और विश्वास के प्रति विवेकपूर्ण निष्ठा की बात करता है।",
"64":"तीसरा यूहन्ना आतिथ्य, सहयोग और समुदाय में अच्छे उदाहरण की चर्चा करता है। पत्र यह दिखाता है कि सत्य के साथ चलना व्यवहार और दूसरों के प्रति सम्मान में भी दिखाई देता है।",
"65":"यहूदा समुदाय को भ्रमित करने वाली शिक्षा के विरुद्ध सतर्क रहने और विश्वास में स्थिर रहने का आग्रह करता है। इसकी संक्षिप्त चेतावनी को नए नियम के व्यापक संदर्भ में पढ़ें।",
"66":"प्रकाशितवाक्य दर्शनात्मक भाषा और प्रतीकों के माध्यम से संघर्ष, धैर्य, न्याय और परमेश्वर की अंतिम विजय की आशा प्रस्तुत करता है। इसे पूरे साहित्यिक रूप और मूल पाठकों की परिस्थिति को ध्यान में रखकर पढ़ें।",
}

def add_book_introductions():
    added = 0
    missing = []
    for code, summary in BOOK_INTROS.items():
        target = ROOT / "bible" / code / "index.html"
        if not target.exists():
            missing.append(code)
            continue
        document = target.read_text(encoding="utf-8")
        if 'class="book-overview"' in document:
            continue
        marker = '</section><section class="section"><div class="chapter-grid">'
        if marker not in document:
            raise SystemExit("Book directory insertion point missing: " + code)
        addition = '</section><section class="section book-overview"><h2>इस पुस्तक का परिचय</h2><p>' + escape(summary) + '</p><p class="muted">पढ़ते समय अध्याय का पूरा संदर्भ देखें और मुख्य पात्र, बार-बार आने वाले विचार तथा पाठ के उद्देश्य को नोट करें।</p></section><section class="section"><div class="chapter-grid">'
        document = document.replace(marker, addition, 1)
        target.write_text(document, encoding="utf-8")
        added += 1
    if missing or len(BOOK_INTROS) != 66:
        raise SystemExit("Expected 66 book introductions; missing=" + ",".join(missing))
    print("Unique original book introductions added to all 66 book index pages: " + str(added) + ".")

def is_external_url(value):
    value = (value or "").strip()
    if not value or value.startswith(("#", "/", "?", "./", "../")):
        return False
    if value.lower().startswith(("mailto:", "tel:", "javascript:", "data:")):
        return value.lower().startswith(("mailto:", "tel:"))
    if value.startswith("//"):
        value = "https:" + value
    parsed = urlparse(value)
    if parsed.scheme in ("http", "https"):
        return (parsed.hostname or "").lower() not in ("hindi-bible.pages.dev", "www.hindi-bible.pages.dev")
    return False

APP_OUTBOUND_LINKS = {
    "https://play.google.com/store/apps/developer?id=The+Love+Fellowship",
    "https://www.freebiblesindia.in/bibleapps/index.html",
}

def get_href(attrs):
    m = re.search(r'\bhref\s*=\s*(["\'])(.*?)\1', attrs, re.I | re.S)
    return m.group(2) if m else ""

def is_approved_app_link(target, attrs, href):
    return (
        target.relative_to(ROOT).as_posix() == "apps/index.html"
        and bool(re.search(r'\bdata-external-approved\s*=\s*(["\'])true\1', attrs, re.I))
        and href in APP_OUTBOUND_LINKS
    )

def remove_external_promotions():
    anchor_re = re.compile(r"<a\b([^>]*)>([\s\S]*?)</a\s*>", re.I)
    script_re = re.compile(r"<script\b([^>]*)>[\s\S]*?</script\s*>", re.I)
    iframe_re = re.compile(r"<iframe\b([^>]*)>[\s\S]*?</iframe\s*>", re.I)
    resource_re = re.compile(r"<(script|img|source|audio|video|iframe|object|embed)\b([^>]*)>(?:[\s\S]*?</\1\s*>)?", re.I)
    removed_links = 0
    removed_scripts = 0
    removed_embeds = 0
    checked = 0

    for target in sorted(ROOT.rglob("*.html")):
        document = target.read_text(encoding="utf-8")

        def replace_anchor(match):
            nonlocal removed_links
            href = get_href(match.group(1))
            if is_external_url(href) and not is_approved_app_link(target, match.group(1), href):
                removed_links += 1
                return ""
            return match.group(0)

        document = anchor_re.sub(replace_anchor, document)

        def replace_script(match):
            nonlocal removed_scripts
            attrs, entire = match.group(1), match.group(0)
            src_match = re.search(r"""\bsrc\s*=\s*(["'])(.*?)\1""", attrs, re.I | re.S)
            src = src_match.group(2) if src_match else ""
            if is_external_url(src):
                removed_scripts += 1
                return ""
            # Remove dynamically injected provider promotions from inline scripts.
            provider_markers = ("youtube.com", "youtu.be", "ipsapps.org", "hubhopper.com", "biblevani.com", "indiabible.radio", "faithcomesbyhearing.com")
            if any(marker in entire.lower() for marker in provider_markers):
                removed_scripts += 1
                return ""
            return entire

        document = script_re.sub(replace_script, document)

        def replace_iframe(match):
            nonlocal removed_embeds
            attrs = match.group(1)
            src_match = re.search(r'\bsrc\s*=\s*(["\'])(.*?)\1', attrs, re.I | re.S)
            if src_match and is_external_url(src_match.group(2)):
                removed_embeds += 1
                return '<div class="note">इस वेबसाइट पर बाहरी video या audio player नहीं चलाया जाता। संबंधित पाठ और स्थानीय अध्ययन संसाधन इसी पेज पर उपलब्ध हैं।</div>'
            return match.group(0)

        document = iframe_re.sub(replace_iframe, document)

        # Replace off-site images with their meaningful alt text instead of loading a third-party asset.
        def replace_image(match):
            nonlocal removed_embeds
            attrs = match.group(1)
            src_match = re.search(r'\bsrc\s*=\s*(["\'])(.*?)\1', attrs, re.I | re.S)
            if src_match and is_external_url(src_match.group(2)):
                alt = re.search(r'\balt\s*=\s*(["\'])(.*?)\1', attrs, re.I | re.S)
                removed_embeds += 1
                return '<span class="image-description">' + escape(alt.group(2) if alt else "चित्र इस वेबसाइट पर उपलब्ध नहीं है") + '</span>'
            return match.group(0)

        document = re.sub(r"<img\b([^>]*)>", replace_image, document, flags=re.I)

        def strip_external_srcset(match):
            candidates=[]
            for part in match.group(2).split(","):
                pieces=part.strip().split()
                if not pieces:
                    continue
                if not is_external_url(pieces[0]):
                    candidates.append(part.strip())
            if not candidates:
                return ""
            return ' srcset="' + escape(", ".join(candidates), quote=True) + '"'
        document = re.sub(r'\s+srcset\s*=\s*(["\'])(.*?)\1',
            strip_external_srcset, document, flags=re.I | re.S)

        # Remove third-party stylesheets; the site uses its own local CSS and system fonts.
        def replace_external_stylesheet(match):
            nonlocal removed_embeds
            attrs = match.group(1)
            href = get_href(attrs)
            if is_external_url(href):
                removed_embeds += 1
                return ""
            return match.group(0)

        document = re.sub(r"<link\b([^>]*)>", replace_external_stylesheet, document, flags=re.I)

        # Remove media containers whose audio/video/source files are hosted off-site.
        def media_is_external(attrs, inner=""):
            src_match = re.search(r'\b(?:src|data-src)\s*=\s*(["\'])(.*?)\1', attrs, re.I | re.S)
            if src_match and is_external_url(src_match.group(2)):
                return True
            sources = re.findall(r'<source\b[^>]*\b(?:src|data-src)\s*=\s*(["\'])(.*?)\1', inner, re.I | re.S)
            return any(is_external_url(value) for _, value in sources)

        media_tag_re = re.compile(r'<(audio|video|object)\b([^>]*)>[\s\S]*?</\1\s*>', re.I)
        def strip_external_media(match):
            nonlocal removed_embeds
            if media_is_external(match.group(2), match.group(0)):
                removed_embeds += 1
                return '<div class="note">इस वेबसाइट पर बाहरी audio/video player नहीं चलाया जाता। अध्याय सुनने के लिए स्थानीय हिंदी आवाज़ का उपयोग करें।</div>'
            return match.group(0)
        document = media_tag_re.sub(strip_external_media, document)

        def strip_external_source(match):
            nonlocal removed_embeds
            attrs = match.group(1)
            src_match = re.search(r'\b(?:src|data-src)\s*=\s*(["\'])(.*?)\1', attrs, re.I | re.S)
            if src_match and is_external_url(src_match.group(2)):
                removed_embeds += 1
                return ""
            return match.group(0)
        document = re.sub(r'<source\b([^>]*)/?>', strip_external_source, document, flags=re.I)

        # Remove legacy embed tags that could load remote media.
        def strip_external_embed(match):
            nonlocal removed_embeds
            attrs = match.group(1)
            src_match = re.search(r'\b(?:src|data)\s*=\s*(["\'])(.*?)\1', attrs, re.I | re.S)
            if src_match and is_external_url(src_match.group(2)):
                removed_embeds += 1
                return ""
            return match.group(0)
        document = re.sub(r'<embed\b([^>]*)/?>', strip_external_embed, document, flags=re.I)

        # Normalize internal chapter links to the canonical .html URL.
        document = re.sub(
            r'(?P<q>["\'])(?P<path>(?:https://hindi-bible\.pages\.dev)?/bible/\d{2}/\d+)(?P<tail>[?#][^"\']*)?(?P=q)',
            lambda m: m.group("q") + m.group("path") + ".html" + (m.group("tail") or "") + m.group("q"),
            document,
            flags=re.I
        )

        # Add one local safety guard for links inserted dynamically after the HTML was built.
        script_tag = '<script src="/assets/internal-only.js" defer></script>'
        if script_tag not in document:
            document = document.replace("</body>", script_tag + "</body>", 1)

        # Add safe image loading hints to all non-critical images.
        document = re.sub(
            r"<img\b([^>]*?)>",
            lambda m: "<img" + m.group(1) +
                ("" if re.search(r'\bloading\s*=', m.group(1), re.I) else ' loading="lazy"') +
                ("" if re.search(r'\bdecoding\s*=', m.group(1), re.I) else ' decoding="async"') + ">",
            document,
            flags=re.I
        )

        # The site must not leave clickable links to other domains or external mail clients.
        external_count = 0
        for am in anchor_re.finditer(document):
            if is_external_url(get_href(am.group(1))) and not is_approved_app_link(target, am.group(1), get_href(am.group(1))):
                external_count += 1
        if external_count:
            raise SystemExit("External navigation remains in " + str(target) + ": " + str(external_count))
        checked += 1
        target.write_text(document, encoding="utf-8")

    print("Internal-only check: " + str(checked) + " HTML pages checked; " + str(removed_links) + " external links disabled; " + str(removed_scripts) + " third-party scripts removed; " + str(removed_embeds) + " external media/style/image loads removed.")

def add_footer_navigation():
    links = [
        ("/about/", "हमारे बारे में"),
        ("/contact/", "संपर्क"),
        ("/privacy/", "गोपनीयता नीति"),
        ("/terms/", "उपयोग की शर्तें"),
        ("/disclaimer/", "अस्वीकरण"),
        ("/copyright/", "कॉपीराइट"),
        ("/editorial-policy/", "संपादकीय नीति"),
        ("/cookies/", "Cookies नीति"),
        ("/advertising-policy/", "विज्ञापन नीति"),
    ]
    nav = '<nav class="footer-links" aria-label="नीतियाँ और सहायता">' + ''.join(
        '<a href="' + href + '">' + label + '</a>' for href, label in links
    ) + '</nav>'
    inserted = 0
    for target in sorted(ROOT.rglob("*.html")):
        document = target.read_text(encoding="utf-8")
        if 'class="footer-links"' not in document:
            pos = document.rfind("</footer>")
            if pos >= 0:
                document = document[:pos] + nav + document[pos:]
                inserted += 1
        if 'class="internal-only.js"' in document:
            document = document.replace('class="internal-only.js"', 'class="internal-link-guard"')
        document = document.replace("</head>", '<style>.footer-links{display:flex;flex-wrap:wrap;gap:8px 14px;margin-top:14px;padding-top:12px;border-top:1px solid var(--line,#dce4ee);font-size:.92rem}.footer-links a{color:inherit}.image-description{display:inline-block}</style></head>', 1) if ".footer-links{" not in document else document
        target.write_text(document, encoding="utf-8")
    print("First-party policy/navigation footer added to " + str(inserted) + " pages.")

def remove_homepage_brand_promotion():
    target = ROOT / "index.html"
    document = target.read_text(encoding="utf-8")
    # Replace the old externally-branded video section with a wholly local study hub.
    document, count = re.subn(
        r'<section class="study-resource-link">[\s\S]*?</section>',
        '<section class="study-resource-link"><h2>अध्ययन और पठन संसाधन</h2><p><a href="/study/">स्थानीय हिंदी बाइबिल अध्ययन केंद्र खोलें →</a></p></section>',
        document,
        count=1
    )
    if count == 0 and "BibleProject" in document:
        raise SystemExit("Unremoved third-party homepage promotion; refusing to publish.")
    document = document.replace("अतिरिक्त Bible Study Tools", "अतिरिक्त पठन साधन")
    target.write_text(document, encoding="utf-8")

def add_homepage_policy_block():
    target = ROOT / "index.html"
    document = target.read_text(encoding="utf-8")
    if 'class="site-policy-links"' in document:
        return
    block = """<section class="section site-policy-links"><div class="section-head"><div><h2>वेबसाइट जानकारी और नीतियाँ</h2><p class="section-intro">पाठ स्रोत, गोपनीयता, उपयोग और सहायता की जानकारी।</p></div></div><div class="feature-grid"><a class="feature-card" href="/about/"><strong>हमारे बारे में</strong><span>वेबसाइट का उद्देश्य और सुविधाएँ।</span></a><a class="feature-card" href="/privacy/"><strong>गोपनीयता नीति</strong><span>Browser-local data और गोपनीयता।</span></a><a class="feature-card" href="/copyright/"><strong>पाठ स्रोत और अधिकार</strong><span>अनुवाद तथा उपयोग की सीमाएँ।</span></a><a class="feature-card" href="/contact/"><strong>संपर्क</strong><span>त्रुटि रिपोर्ट और सहायता।</span></a></div></section>"""
    if "</main>" not in document:
        raise SystemExit("Homepage main closing tag missing.")
    document = document.replace("</main>", block + "</main>", 1)
    target.write_text(document, encoding="utf-8")

def add_sitemap_entries():
    sitemap = ROOT / "sitemap.xml"
    if not sitemap.exists():
        raise SystemExit("sitemap.xml missing.")
    text = sitemap.read_text(encoding="utf-8")
    additions = []
    for folder in LEGAL_PAGES:
        path = "/" + folder + "/"
        url = BASE + path
        if url not in text:
            additions.append("<url><loc>" + url + "</loc></url>")
    if additions:
        if "</urlset>" not in text:
            raise SystemExit("Unexpected sitemap format.")
        text = text.replace("</urlset>", "".join(additions) + "</urlset>", 1)
        sitemap.write_text(text, encoding="utf-8")

def write_speed_headers():
    content = """/*
  Cache-Control: public, max-age=300, stale-while-revalidate=3600
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()

/sitemap.xml
  Content-Type: application/xml; charset=utf-8

/robots.txt
  Content-Type: text/plain; charset=utf-8

/assets/*
  Cache-Control: public, max-age=86400, stale-while-revalidate=604800

/data/*
  Cache-Control: public, max-age=300, stale-while-revalidate=3600

/bible/*
  Cache-Control: public, max-age=300, stale-while-revalidate=3600
"""
    (ROOT / "_headers").write_text(content, encoding="utf-8")
    asset = ROOT / "assets" / "internal-only.js"
    asset.parent.mkdir(parents=True, exist_ok=True)
    asset.write_text(r"""(function(){
  "use strict";
  function internalOnly(anchor){
    if(!anchor || !anchor.getAttribute) return true;
    if(window.location.pathname==="/apps/" && anchor.dataset && anchor.dataset.externalApproved==="true") return true;
    var href=anchor.getAttribute("href")||"";
    if(!href || href.charAt(0)==="#" || href.charAt(0)==="/" || href.charAt(0)==="?") return true;
    if(/^mailto:|^tel:/i.test(href)) return false;
    try {
      var target=new URL(href,window.location.href);
      return target.origin===window.location.origin;
    } catch(e){ return false; }
  }
  document.addEventListener("click",function(event){
    var anchor=event.target && event.target.closest ? event.target.closest("a[href]") : null;
    if(anchor && !internalOnly(anchor)){
      event.preventDefault();
      event.stopImmediatePropagation();
    }
  },true);
  document.addEventListener("DOMContentLoaded",function(){
    document.querySelectorAll("a[href]").forEach(function(anchor){
      if(!internalOnly(anchor)){
        anchor.remove();
      }
    });
  });
})();""", encoding="utf-8")
    print("Performance headers and dynamic internal-link guard generated.")



def ensure_ads_txt():
    """Add the site owner's supplied Google AdSense seller declaration without removing other sellers."""
    ads_path = ROOT / "ads.txt"
    existing = ads_path.read_text(encoding="utf-8").splitlines() if ads_path.exists() else []
    target = "google.com, pub-7201974268016404, DIRECT, f08c47fec0942fa0"
    retained = []
    found = False
    for line in existing:
        if line.strip() == target:
            if not found:
                retained.append(target)
                found = True
            continue
        retained.append(line.rstrip())
    if not found:
        while retained and retained[-1] == "":
            retained.pop()
        retained.append(target)
    ads_path.write_text("\\n".join(retained).rstrip() + "\\n", encoding="utf-8")
    final_lines = ads_path.read_text(encoding="utf-8").splitlines()
    if final_lines.count(target) != 1:
        raise SystemExit("ads.txt must contain exactly one copy of the supplied AdSense seller declaration.")
    print("ads.txt verified: supplied Google AdSense seller declaration appears exactly once; existing seller entries preserved.")

def normalize_sitemap():
    """Rebuild a minimal, standards-compliant XML sitemap from validated absolute URLs."""
    sitemap_path = ROOT / "sitemap.xml"
    if not sitemap_path.exists():
        raise SystemExit("sitemap.xml missing before normalization.")
    try:
        source_root = ET.parse(sitemap_path).getroot()
    except ET.ParseError as exc:
        raise SystemExit("Cannot normalize invalid source sitemap XML: " + str(exc))

    namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
    def local_name(tag):
        return tag.rsplit("}", 1)[-1]

    source_namespace = source_root.tag.split("}", 1)[0][1:] if source_root.tag.startswith("{") else "(none)"
    if local_name(source_root.tag) != "urlset":
        raise SystemExit("Source sitemap must be a urlset, not a sitemap index or another format.")

    url_nodes = [node for node in source_root if local_name(node.tag) == "url"]
    if len(url_nodes) != len(list(source_root)):
        raise SystemExit("Source sitemap contains unexpected top-level elements.")

    urls = []
    optional_tag_counts = {}
    for node in url_nodes:
        loc_nodes = [child for child in node if local_name(child.tag) == "loc"]
        if len(loc_nodes) != 1 or not (loc_nodes[0].text or "").strip():
            raise SystemExit("Each source sitemap URL must have exactly one non-empty loc.")
        urls.append(loc_nodes[0].text.strip())
        for child in node:
            tag = local_name(child.tag)
            if tag != "loc":
                optional_tag_counts[tag] = optional_tag_counts.get(tag, 0) + 1

    if not urls:
        raise SystemExit("Source sitemap contains no URLs.")
    if len(urls) != len(set(urls)):
        raise SystemExit("Source sitemap contains duplicate URLs.")

    print("Source sitemap namespace: " + source_namespace)
    print("Source sitemap optional tags: " + (str(optional_tag_counts) if optional_tag_counts else "none"))

    ET.register_namespace("", namespace)
    clean_root = ET.Element("{" + namespace + "}urlset")
    for url in urls:
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.netloc != "hindi-bible.pages.dev" or parsed.query or parsed.fragment:
            raise SystemExit("Refusing to publish non-canonical sitemap URL: " + url)
        url_node = ET.SubElement(clean_root, "{" + namespace + "}url")
        loc_node = ET.SubElement(url_node, "{" + namespace + "}loc")
        loc_node.text = url

    ET.ElementTree(clean_root).write(
        str(sitemap_path),
        encoding="UTF-8",
        xml_declaration=True,
        short_empty_elements=True
    )

    # Re-open the exact bytes written, rather than trusting the in-memory tree.
    normalized_root = ET.parse(sitemap_path).getroot()
    expected_root = "{" + namespace + "}urlset"
    if normalized_root.tag != expected_root or len(list(normalized_root)) != len(urls):
        raise SystemExit("Normalized sitemap verification failed.")
    for node in normalized_root:
        loc_nodes = [child for child in node if child.tag == "{" + namespace + "}loc"]
        if len(loc_nodes) != 1 or not (loc_nodes[0].text or "").strip():
            raise SystemExit("Normalized sitemap contains an invalid URL entry.")

    print("Normalized sitemap: " + str(len(urls)) + " absolute canonical URLs; official namespace; UTF-8 XML declaration; loc-only entries.")

def validate():
    html_files = list(ROOT.rglob("*.html"))
    expected_urls = {BASE + "/" + folder + "/" for folder in LEGAL_PAGES}
    sitemap_path = ROOT / "sitemap.xml"
    sitemap = sitemap_path.read_text(encoding="utf-8")
    try:
        xml_root = ET.parse(sitemap_path).getroot()
    except ET.ParseError as exc:
        raise SystemExit("sitemap.xml is not valid XML: " + str(exc))
    local_name = lambda tag: tag.rsplit("}", 1)[-1]
    expected_root = "{http://www.sitemaps.org/schemas/sitemap/0.9}urlset"
    if xml_root.tag != expected_root:
        raise SystemExit("sitemap.xml must use the official sitemaps.org namespace on its urlset root.")
    url_nodes = [node for node in xml_root if local_name(node.tag) == "url"]
    sitemap_locs = []
    for node in url_nodes:
        loc_nodes = [child for child in node if local_name(child.tag) == "loc"]
        if len(loc_nodes) != 1 or not (loc_nodes[0].text or "").strip():
            raise SystemExit("Every sitemap url entry must contain exactly one non-empty loc.")
        sitemap_locs.append(loc_nodes[0].text.strip())
    if not sitemap_locs:
        raise SystemExit("sitemap.xml contains no page URLs.")
    if len(sitemap_locs) != len(set(sitemap_locs)):
        raise SystemExit("sitemap.xml contains duplicate page URLs.")
    for url in sitemap_locs:
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.netloc != "hindi-bible.pages.dev" or parsed.query or parsed.fragment:
            raise SystemExit("Invalid or non-canonical URL in sitemap.xml: " + url)
    robots_path = ROOT / "robots.txt"
    if not robots_path.exists():
        raise SystemExit("robots.txt missing.")
    robots_lines = [line.strip() for line in robots_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if "User-agent: *" not in robots_lines:
        raise SystemExit("robots.txt must contain a standalone User-agent: * directive.")
    if "Allow: /" not in robots_lines:
        raise SystemExit("robots.txt must explicitly allow public crawling.")
    if "Sitemap: " + BASE + "/sitemap.xml" not in robots_lines:
        raise SystemExit("robots.txt must list the production sitemap URL.")
    missing = [url for url in expected_urls if url not in sitemap]
    if missing:
        raise SystemExit("Legal pages missing from sitemap: " + ",".join(missing))
    for folder in LEGAL_PAGES:
        target = ROOT / folder / "index.html"
        if not target.exists():
            raise SystemExit("Required policy page missing: " + str(target))
    if len(html_files) < 1393:
        raise SystemExit("Expected at least 1,393 HTML pages after legal pages; found " + str(len(html_files)))
    sitemap_count = len(sitemap_locs)
    if sitemap_count < 1392:
        raise SystemExit("Expected at least 1,392 sitemap URLs; found " + str(sitemap_count))
    no_external = 0
    for target in html_files:
        content = target.read_text(encoding="utf-8")
        for am in re.finditer(r"<a\b([^>]*)>", content, flags=re.I):
            if is_external_url(get_href(am.group(1))) and not is_approved_app_link(target, am.group(1), get_href(am.group(1))):
                no_external += 1
                break
    if no_external:
        raise SystemExit("External clickable links remain in " + str(no_external) + " HTML pages.")
    homepage = (ROOT / "index.html").read_text(encoding="utf-8")
    if "BibleProject" in homepage or "YouTube" in homepage:
        raise SystemExit("Third-party brand/video promotion remains on the homepage.")
    if not (ROOT / "_headers").exists() or not (ROOT / "assets" / "internal-only.js").exists():
        raise SystemExit("Performance headers or link guard missing.")
    ads_path = ROOT / "ads.txt"
    ads_lines = ads_path.read_text(encoding="utf-8").splitlines() if ads_path.exists() else []
    supplied_seller = "google.com, pub-7201974268016404, DIRECT, f08c47fec0942fa0"
    if ads_lines.count(supplied_seller) != 1:
        raise SystemExit("ads.txt must contain the supplied Google AdSense seller declaration exactly once.")
    print("AdSense-readiness validation passed: " + str(len(html_files)) + " HTML pages, " + str(sitemap_count) + " sitemap URLs, 9 policy pages, zero external clickable links.")

def main():
    write_legal_pages()
    replace_resource_pages()
    add_book_introductions()
    add_footer_navigation()
    remove_homepage_brand_promotion()
    add_homepage_policy_block()
    add_sitemap_entries()
    ensure_ads_txt()
    normalize_sitemap()
    write_speed_headers()
    remove_external_promotions()
    validate()

if __name__ == "__main__":
    main()
