#!/usr/bin/env python3
"""Generate a crawlable, searchable Hindi Bible book-and-chapter directory."""
from pathlib import Path
import html
import json
import re
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
site = "https://hindi-bible.pages.dev"
target = root / "books" / "index.html"
target.parent.mkdir(parents=True, exist_ok=True)

books = [
("01","उत्पत्ति",50,"old"),("02","निर्गमन",40,"old"),("03","लैव्यव्यवस्था",27,"old"),("04","गिनती",36,"old"),("05","व्यवस्थाविवरण",34,"old"),
("06","यहोशू",24,"old"),("07","न्यायियों",21,"old"),("08","रूत",4,"old"),("09","1 शमूएल",31,"old"),("10","2 शमूएल",24,"old"),
("11","1 राजा",22,"old"),("12","2 राजा",25,"old"),("13","1 इतिहास",29,"old"),("14","2 इतिहास",36,"old"),("15","एज्रा",10,"old"),
("16","नहेमायाह",13,"old"),("17","एस्तेर",10,"old"),("18","अय्यूब",42,"old"),("19","भजन संहिता",150,"old"),("20","नीतिवचन",31,"old"),
("21","सभोपदेशक",12,"old"),("22","श्रेष्ठगीत",8,"old"),("23","यशायाह",66,"old"),("24","यिर्मयाह",52,"old"),("25","विलापगीत",5,"old"),
("26","यहेजकेल",48,"old"),("27","दानिय्येल",12,"old"),("28","होशे",14,"old"),("29","योएल",3,"old"),("30","आमोस",9,"old"),
("31","ओबद्दाह",1,"old"),("32","योना",4,"old"),("33","मीका",7,"old"),("34","नहूम",3,"old"),("35","हबक्कूक",3,"old"),
("36","सपन्याह",3,"old"),("37","हाग्गै",2,"old"),("38","जकर्याह",14,"old"),("39","मलाकी",4,"old"),
("40","मत्ती",28,"new"),("41","मरकुस",16,"new"),("42","लूका",24,"new"),("43","यूहन्ना",21,"new"),("44","प्रेरितों के काम",28,"new"),
("45","रोमियो",16,"new"),("46","1 कुरिन्थियों",16,"new"),("47","2 कुरिन्थियों",13,"new"),("48","गलातियों",6,"new"),("49","इफिसियों",6,"new"),
("50","फिलिप्पियों",4,"new"),("51","कुलुस्सियों",4,"new"),("52","1 थिस्सलुनीकियों",5,"new"),("53","2 थिस्सलुनीकियों",3,"new"),
("54","1 तीमुथियुस",6,"new"),("55","2 तीमुथियुस",4,"new"),("56","तीतुस",3,"new"),("57","फिलेमोन",1,"new"),
("58","इब्रानियों",13,"new"),("59","याकूब",5,"new"),("60","1 पतरस",5,"new"),("61","2 पतरस",3,"new"),("62","1 यूहन्ना",5,"new"),
("63","2 यूहन्ना",1,"new"),("64","3 यूहन्ना",1,"new"),("65","यहूदा",1,"new"),("66","प्रकाशित वाक्य",22,"new")
]
if len(books) != 66 or sum(x[2] for x in books) != 1189:
    raise SystemExit("Book directory data validation failed: expected 66 books and 1,189 chapters.")

cards = []
for code, name, total, testament in books:
    links = " ".join(
        f'<a class="chapter" href="/bible/{code}/{n}.html" aria-label="{html.escape(name)} अध्याय {n}">{n}</a>'
        for n in range(1, total + 1)
    )
    cards.append(
        f'<article class="book" data-testament="{testament}" data-search="{html.escape(name.lower(), quote=True)}">'
        f'<div class="book-heading"><h2>{html.escape(name)}</h2><span>{total} अध्याय</span></div>'
        f'<nav class="chapters" aria-label="{html.escape(name)} के अध्याय">{links}</nav></article>'
    )

description = "हिंदी बाइबिल की 66 पुस्तकों और सभी 1,189 अध्यायों की पूरी सूची। पुस्तक खोजें, पुराना या नया नियम चुनें और सीधे अध्याय पढ़ें।"
page = f'''<!doctype html>
<html lang="hi"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>हिंदी बाइबिल की सभी 66 पुस्तकें और अध्याय सूची</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{site}/books/">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="पवित्र बाइबिल — हिंदी">
<meta property="og:title" content="हिंदी बाइबिल की सभी 66 पुस्तकें और अध्याय">
<meta property="og:description" content="{description}"><meta property="og:url" content="{site}/books/">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"CollectionPage","name":"हिंदी बाइबिल की पुस्तकें और अध्याय सूची","description":description,"inLanguage":"hi","url":site+"/books/","isAccessibleForFree":True,"numberOfItems":66},ensure_ascii=False)}</script>
<style>
:root{{--ink:#192638;--muted:#5b6879;--line:#dce4ee;--blue:#174ea6;--bg:#f5f7fb}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,"Noto Sans Devanagari",sans-serif}}
main{{width:min(100% - 28px,1120px);margin:auto;padding:20px 0 45px}}
.crumb{{font-size:.92rem;color:var(--muted)}}a{{color:var(--blue)}}
.hero,.panel,.book{{background:white;border:1px solid var(--line);border-radius:16px}}
.hero{{padding:22px;background:linear-gradient(130deg,#edf4ff,#fff);margin:14px 0}}
h1{{font-size:clamp(1.8rem,5vw,2.5rem);line-height:1.25;margin:.1rem 0 .6rem}}
h2{{font-size:1.12rem;margin:0}}p{{margin:.45rem 0 .75rem}}.muted{{color:var(--muted)}}
.panel{{padding:16px;margin:14px 0}}
.tools{{display:grid;grid-template-columns:minmax(220px,1fr) auto auto;gap:10px;align-items:center}}
input,select,button{{font:inherit}}input,select{{min-height:44px;border:1px solid #cbd6e3;border-radius:10px;padding:9px 12px;background:#fff;color:var(--ink);width:100%}}
button{{border:1px solid #cbd6e3;background:#edf2fa;border-radius:10px;padding:9px 13px;cursor:pointer;color:#1d365c;font-weight:650}}
button[aria-pressed="true"]{{background:#174ea6;color:white;border-color:#174ea6}}
.summary{{display:flex;flex-wrap:wrap;gap:8px 18px;color:var(--muted);font-size:.95rem;margin-top:10px}}
.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
.book{{padding:14px;min-width:0}}.book-heading{{display:flex;justify-content:space-between;gap:8px;align-items:center;margin-bottom:10px}}
.book-heading span{{font-size:.85rem;color:var(--muted);white-space:nowrap}}
.chapters{{display:flex;flex-wrap:wrap;gap:6px}}
.chapter{{width:34px;height:34px;border-radius:8px;background:#f1f5fa;border:1px solid #dbe4ef;display:inline-flex;align-items:center;justify-content:center;text-decoration:none;font-size:.88rem;color:#21436f}}
.chapter:hover,.chapter:focus{{background:#e1edff;outline:2px solid #8eb4ea}}
.note{{border-left:4px solid #7898c7;background:#f0f5fc;padding:12px 15px;border-radius:8px;margin:15px 0}}
.actions{{display:flex;flex-wrap:wrap;gap:10px;margin-top:10px}}
.btn{{display:inline-flex;background:#174ea6;color:white;text-decoration:none;padding:9px 13px;border-radius:9px;font-weight:650}}
[hidden]{{display:none!important}}
@media(max-width:700px){{.grid{{grid-template-columns:1fr}}.tools{{grid-template-columns:1fr 1fr}}.tools input{{grid-column:1/-1}}.hero{{padding:17px}}}}
@media print{{body{{background:white}}.tools,.actions,.crumb{{display:none!important}}.hero,.panel,.book{{break-inside:avoid;box-shadow:none}}.grid{{grid-template-columns:repeat(2,1fr)}}}}
</style></head><body><main>
<p class="crumb"><a href="/">मुख्य पृष्ठ</a> / संपूर्ण पुस्तक सूची</p>
<header class="hero">
<p class="muted">हिंदी बाइबिल • पुस्तक और अध्याय निर्देशिका</p>
<h1>हिंदी बाइबिल की सभी पुस्तकें और अध्याय</h1>
<p>पुराने और नए नियम की पुस्तक चुनें, फिर किसी भी अध्याय पर सीधे जाएँ। यह सूची आपकी मौजूदा हिंदी बाइबिल के सभी 66 पुस्तकों और 1,189 अध्यायों को एक ही पृष्ठ पर व्यवस्थित करती है।</p>
<div class="summary"><span>66 पुस्तकें</span><span>39 पुराना नियम</span><span>27 नया नियम</span><span>1,189 अध्याय</span></div>
</header>
<section class="panel" aria-label="पुस्तक खोज और फ़िल्टर">
<div class="tools">
<input id="bookSearch" type="search" placeholder="पुस्तक का नाम खोजें…" aria-label="पुस्तक का नाम खोजें">
<button type="button" data-filter="all" aria-pressed="true">सभी पुस्तकें</button>
<button type="button" data-filter="old" aria-pressed="false">पुराना नियम</button>
<button type="button" data-filter="new" aria-pressed="false">नया नियम</button>
</div>
<p id="resultCount" class="muted" aria-live="polite">66 पुस्तकें दिखाई जा रही हैं।</p>
</section>
<div class="grid" id="bookGrid">
{''.join(cards)}
</div>
<section class="panel">
<h2>ऑफलाइन पढ़ने और संस्करण के बारे में</h2>
<p>पूरी वेबसाइट की ऑफलाइन प्रति पाने के लिए डाउनलोड पृष्ठ खोलें। ZIP में उपलब्ध साइट पेजों को कंप्यूटर पर extract करके स्थानीय रूप से खोला जा सकता है।</p>
<div class="actions"><a class="btn" href="/downloads/">ऑफलाइन बाइबिल डाउनलोड करें</a><a class="btn" href="/search/">पूरी बाइबिल में खोजें</a><button id="print" type="button">पुस्तक सूची प्रिंट करें</button></div>
<div class="note"><strong>संस्करण संबंधी स्पष्टता:</strong> इस वेबसाइट का स्थानीय पाठ 66-पुस्तक संस्करण है। Jayesu पर उपलब्ध हिंदी कैथोलिक बाइबिल 73 पुस्तक-प्रविष्टियों वाला अलग संस्करण है, जिसमें अतिरिक्त Deuterocanonical ग्रंथ और कुछ अतिरिक्त अंश शामिल हैं। उन ग्रंथों का पाठ यहाँ शामिल नहीं है। कैथोलिक संस्करण पढ़ने के लिए <a href="https://www.jayesu.com/HindiBible/mainpage.htm" target="_blank" rel="noopener noreferrer">Jayesu की मूल हिंदी कैथोलिक बाइबिल</a> देखें। दोनों संस्करणों के पाठ को मिलाकर एक ही संस्करण के रूप में प्रस्तुत नहीं किया गया है।</div>
</section>
</main>
<script>
(() => {{
 const input=document.getElementById("bookSearch");
 const cards=[...document.querySelectorAll(".book")];
 const buttons=[...document.querySelectorAll("[data-filter]")];
 const count=document.getElementById("resultCount");
 let testament="all";
 const update=()=>{{
  const q=input.value.trim().toLocaleLowerCase("hi");
  let visible=0;
  cards.forEach(card=>{{
   const okTestament=testament==="all"||card.dataset.testament===testament;
   const okName=card.dataset.search.toLocaleLowerCase("hi").includes(q);
   const show=okTestament&&okName;
   card.hidden=!show;
   if(show)visible++;
  }});
  count.textContent=visible+" पुस्तकें दिखाई जा रही हैं।";
 }};
 buttons.forEach(button=>button.addEventListener("click",()=>{{
  testament=button.dataset.filter;
  buttons.forEach(b=>b.setAttribute("aria-pressed",String(b===button)));
  update();
 }}));
 input.addEventListener("input",update);
 document.getElementById("print").addEventListener("click",()=>window.print());
 update();
}})();
</script></body></html>'''
target.write_text(page, encoding="utf-8")

# Add one discovery link to the homepage without replacing existing sections.
home = root / "index.html"
if not home.exists():
    raise SystemExit("Homepage missing; refusing to publish a disconnected directory.")
home_text = home.read_text(encoding="utf-8")
home_link = '<p class="books-directory-link"><a href="/books/">सभी 66 बाइबिल पुस्तकें और 1,189 अध्याय देखें →</a></p>'
if 'href="/books/"' not in home_text:
    marker = "</main>"
    if marker in home_text:
        home_text = home_text.replace(marker, home_link + marker, 1)
    elif "</body>" in home_text:
        home_text = home_text.replace("</body>", home_link + "</body>", 1)
    else:
        raise SystemExit("Homepage insertion point missing; refusing to rewrite homepage.")
    home.write_text(home_text, encoding="utf-8")

# Add the directory to the media/resource hub, if present.
media = root / "media" / "index.html"
if media.exists():
    media_text = media.read_text(encoding="utf-8")
    if 'href="/books/"' not in media_text and "</main>" in media_text:
        media_text = media_text.replace("</main>", '<p><a href="/books/">सभी पुस्तकें और अध्याय देखें →</a></p></main>', 1)
        media.write_text(media_text, encoding="utf-8")

# Add a unique sitemap entry, keeping the existing sitemap intact.
sitemap = root / "sitemap.xml"
if not sitemap.exists():
    raise SystemExit("sitemap.xml missing; refusing to publish an unindexed directory.")
sm = sitemap.read_text(encoding="utf-8")
canonical = site + "/books/"
if canonical not in sm:
    if "</urlset>" not in sm:
        raise SystemExit("Unexpected sitemap format; refusing to rewrite it.")
    sm = sm.replace("</urlset>", f"<url><loc>{canonical}</loc></url></urlset>", 1)
    sitemap.write_text(sm, encoding="utf-8")

# Validate that all 1,189 chapter targets exist in the source archive.
missing = []
for code, name, total, testament in books:
    for chapter in range(1, total + 1):
        if not (root / "bible" / code / f"{chapter}.html").exists():
            missing.append(f"{code}/{chapter}")
            if len(missing) >= 5:
                break
    if missing:
        break
if missing:
    raise SystemExit("Chapter target validation failed; missing: " + ", ".join(missing))
if canonical not in sm or not target.exists() or target.stat().st_size < 15000:
    raise SystemExit("Book directory output validation failed.")

print("Book directory generated: 66 books, 1,189 chapter links; all chapter targets validated; homepage, media hub and sitemap linked.")
