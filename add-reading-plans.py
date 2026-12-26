#!/usr/bin/env python3
"""Add original Hindi Bible reading plans without modifying source scripture."""
from pathlib import Path
import re, sys
root=Path(sys.argv[1] if len(sys.argv)>1 else "dist")
plans=[
("7-दिन प्रार्थना योजना","प्रार्थना के अलग-अलग पहलुओं पर सात दिन का पठन।",[
("दिन 1 — प्रभु की प्रार्थना","मत्ती","6","प्रार्थना का नमूना और प्राथमिकताएँ"),
("दिन 2 — विश्वास से माँगना","मरकुस","11","विश्वास और प्रार्थना"),
("दिन 3 — धन्यवाद","फिलिप्पियों","4","चिंता के स्थान पर प्रार्थना और धन्यवाद"),
("दिन 4 — एकांत में प्रार्थना","मत्ती","6","दिखावे के बजाय सच्ची प्रार्थना"),
("दिन 5 — बुद्धि माँगना","याकूब","1","परमेश्वर से बुद्धि माँगना"),
("दिन 6 — दूसरों के लिए प्रार्थना","1 तीमुथियुस","2","सब लोगों के लिए विनती"),
("दिन 7 — प्रार्थना में बने रहना","लूका","18","निरंतर प्रार्थना का महत्व")]),
("7-दिन यीशु के जीवन पर मनन","यीशु की शिक्षा, करुणा और पुनरुत्थान पर केंद्रित पठन।",[
("दिन 1 — यीशु का जन्म","लूका","2","यीशु के जन्म का वृत्तांत"),
("दिन 2 — बपतिस्मा","मत्ती","3","यीशु की सार्वजनिक सेवकाई का आरंभ"),
("दिन 3 — पहाड़ी उपदेश","मत्ती","5","यीशु की शिक्षा"),
("दिन 4 — करुणा और चंगाई","मरकुस","2","यीशु की करुणा"),
("दिन 5 — दृष्टांत","लूका","15","खोए हुओं के लिए परमेश्वर का प्रेम"),
("दिन 6 — क्रूस","यूहन्ना","19","यीशु का बलिदान"),
("दिन 7 — पुनरुत्थान","यूहन्ना","20","यीशु का पुनरुत्थान")]),
("7-दिन शांति और आशा","कठिन समय में सांत्वना और आशा के लिए पठन।",[
("दिन 1 — भय के समय भरोसा","भजन संहिता","23","परमेश्वर की देखभाल"),
("दिन 2 — चिंता में शांति","फिलिप्पियों","4","परमेश्वर की शांति"),
("दिन 3 — थके हुओं को विश्राम","मत्ती","11","यीशु का निमंत्रण"),
("दिन 4 — संकट में सहायता","भजन संहिता","46","परमेश्वर हमारा शरणस्थान"),
("दिन 5 — नई आशा","विलापगीत","3","परमेश्वर की करुणा"),
("दिन 6 — साहस","यहोशू","1","हियाव और भरोसा"),
("दिन 7 — भविष्य की आशा","रोमियो","8","परमेश्वर के प्रेम में दृढ़ता")])]
books={"उत्पत्ति":"01","निर्गमन":"02","भजन संहिता":"19","मत्ती":"40","मरकुस":"41","लूका":"42","यूहन्ना":"43","प्रेरितों के काम":"44","रोमियो":"45","1 कुरिन्थियों":"46","फिलिप्पियों":"50","कुलुस्सियों":"51","1 तीमुथियुस":"54","याकूब":"59","यहोशू":"06","विलापगीत":"25"}
def slug(s):
    return {"7-दिन प्रार्थना योजना":"prarthana","7-दिन यीशु के जीवन पर मनन":"yeshu-ka-jeevan","7-दिन शांति और आशा":"shanti-asha"}[s]
def link(book,ch):
    code=books[book]
    return f"/bible/{code}/{int(ch)}.html"
cards=[]
for name,desc,days in plans:
    items="".join(f'<li><strong>{day}</strong><p>{note}</p><a href="{link(book,ch)}">{book} {ch} अध्याय पढ़ें →</a></li>' for day,book,ch,note in days)
    page=f'''<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{name} | हिंदी बाइबिल</title><meta name="description" content="{desc} सात दिन की निःशुल्क हिंदी बाइबिल पठन योजना।"><link rel="canonical" href="https://hindi-bible.pages.dev/plans/{slug(name)}/"><meta property="og:title" content="{name}"><meta property="og:description" content="{desc}"><meta property="og:type" content="article"><meta name="robots" content="index,follow"><script type="application/ld+json">{{"@context":"https://schema.org","@type":"LearningResource","name":"{name}","inLanguage":"hi","isAccessibleForFree":true}}</script><link rel="stylesheet" href="/style.css"></head><body><main class="container"><p><a href="/">मुख्य पृष्ठ</a> / <a href="/plans/">पठन योजनाएँ</a></p><h1>{name}</h1><p>{desc}</p><p>हर दिन दिया गया अध्याय पढ़ें और अपनी सीख पर मनन करें। अपनी गति से आगे बढ़ें।</p><ol>{items}</ol><p><a href="/plans/">अन्य पठन योजनाएँ देखें</a></p></main></body></html>'''
    d=root/"plans"/slug(name); d.mkdir(parents=True,exist_ok=True); footer = """<footer class="site-footer"><div class="footer-inner"><div><strong>पवित्र बाइबिल — हिंदी</strong><p>इस वेबसाइट पर पवित्र बाइबिल का पाठ सरल और सुविधाजनक रूप में उपलब्ध है। मूल पदों के शब्दों और विराम-चिह्नों में कोई संपादकीय बदलाव नहीं किया गया है।</p></div><div><p>यह डिजिटल संस्करण बाइबिल पठन और अध्ययन को सहज बनाने के उद्देश्य से प्रस्तुत किया गया है। किसी पद को उद्धृत या साझा करते समय उसका पूरा संदर्भ अवश्य दें।</p><p class="footer-small">आपकी पढ़ने की प्रगति और बुकमार्क केवल इसी ब्राउज़र में स्थानीय रूप से सहेजे जाते हैं।</p></div></div></footer>"""
    page=page.replace("</body>",footer+"</body>")
    (d/"index.html").write_text(page,encoding="utf-8")
    cards.append(f'<article class="feature-card"><h2><a href="/plans/{slug(name)}/">{name}</a></h2><p>{desc}</p></article>')
index=f'''<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>बाइबिल पठन योजनाएँ | हिंदी बाइबिल</title><meta name="description" content="प्रार्थना, यीशु के जीवन, शांति और आशा पर निःशुल्क हिंदी बाइबिल पठन योजनाएँ।"><link rel="canonical" href="https://hindi-bible.pages.dev/plans/"><meta property="og:title" content="बाइबिल पठन योजनाएँ"><meta property="og:description" content="हर दिन बाइबिल पढ़ने के लिए सरल योजनाएँ।"><meta name="robots" content="index,follow"><link rel="stylesheet" href="/style.css"></head><body><main class="container"><p><a href="/">मुख्य पृष्ठ</a></p><h1>बाइबिल पठन योजनाएँ</h1><p>नियमित पठन की आदत बनाने के लिए सरल, निःशुल्क योजनाएँ। हर योजना में अध्याय का सीधा लिंक है।</p>{''.join(cards)}</main></body></html>'''
(root/"plans").mkdir(exist_ok=True); index=index.replace("</body>",footer+"</body>")
(root/"plans"/"index.html").write_text(index,encoding="utf-8")
home=root/"index.html"
if home.exists():
    s=home.read_text(encoding="utf-8")
    if 'href="/plans/"' not in s:
        s=s.replace("</body>",'<section class="container" aria-label="पठन योजनाएँ"><h2>दैनिक बाइबिल पठन योजनाएँ</h2><p><a href="/plans/">प्रार्थना, यीशु के जीवन, शांति और आशा की पठन योजनाएँ देखें →</a></p></section></body>')
        home.write_text(s,encoding="utf-8")
sm=root/"sitemap.xml"
if sm.exists():
    s=sm.read_text(encoding="utf-8")
    for u in ["https://hindi-bible.pages.dev/plans/"]+[f"https://hindi-bible.pages.dev/plans/{slug(n)}/" for n,_,_ in plans]:
        if u not in s: s=s.replace("</urlset>",f"<url><loc>{u}</loc></url></urlset>")
    sm.write_text(s,encoding="utf-8")
print("Reading plans added: 3 plans, 21 daily readings.")
