#!/usr/bin/env python3
"""Generate a quick book/chapter reader launcher with local resume support."""
from pathlib import Path
import json
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
site = "https://hindi-bible.pages.dev"
target = root / "reader" / "index.html"
target.parent.mkdir(parents=True, exist_ok=True)

books = [
("01","उत्पत्ति",50,"पुराना नियम"),("02","निर्गमन",40,"पुराना नियम"),("03","लैव्यव्यवस्था",27,"पुराना नियम"),("04","गिनती",36,"पुराना नियम"),("05","व्यवस्थाविवरण",34,"पुराना नियम"),
("06","यहोशू",24,"पुराना नियम"),("07","न्यायियों",21,"पुराना नियम"),("08","रूत",4,"पुराना नियम"),("09","1 शमूएल",31,"पुराना नियम"),("10","2 शमूएल",24,"पुराना नियम"),
("11","1 राजा",22,"पुराना नियम"),("12","2 राजा",25,"पुराना नियम"),("13","1 इतिहास",29,"पुराना नियम"),("14","2 इतिहास",36,"पुराना नियम"),("15","एज्रा",10,"पुराना नियम"),
("16","नहेमायाह",13,"पुराना नियम"),("17","एस्तेर",10,"पुराना नियम"),("18","अय्यूब",42,"पुराना नियम"),("19","भजन संहिता",150,"पुराना नियम"),("20","नीतिवचन",31,"पुराना नियम"),
("21","सभोपदेशक",12,"पुराना नियम"),("22","श्रेष्ठगीत",8,"पुराना नियम"),("23","यशायाह",66,"पुराना नियम"),("24","यिर्मयाह",52,"पुराना नियम"),("25","विलापगीत",5,"पुराना नियम"),
("26","यहेजकेल",48,"पुराना नियम"),("27","दानिय्येल",12,"पुराना नियम"),("28","होशे",14,"पुराना नियम"),("29","योएल",3,"पुराना नियम"),("30","आमोस",9,"पुराना नियम"),
("31","ओबद्दाह",1,"पुराना नियम"),("32","योना",4,"पुराना नियम"),("33","मीका",7,"पुराना नियम"),("34","नहूम",3,"पुराना नियम"),("35","हबक्कूक",3,"पुराना नियम"),
("36","सपन्याह",3,"पुराना नियम"),("37","हाग्गै",2,"पुराना नियम"),("38","जकर्याह",14,"पुराना नियम"),("39","मलाकी",4,"पुराना नियम"),
("40","मत्ती",28,"नया नियम"),("41","मरकुस",16,"नया नियम"),("42","लूका",24,"नया नियम"),("43","यूहन्ना",21,"नया नियम"),("44","प्रेरितों के काम",28,"नया नियम"),
("45","रोमियो",16,"नया नियम"),("46","1 कुरिन्थियों",16,"नया नियम"),("47","2 कुरिन्थियों",13,"नया नियम"),("48","गलातियों",6,"नया नियम"),("49","इफिसियों",6,"नया नियम"),
("50","फिलिप्पियों",4,"नया नियम"),("51","कुलुस्सियों",4,"नया नियम"),("52","1 थिस्सलुनीकियों",5,"नया नियम"),("53","2 थिस्सलुनीकियों",3,"नया नियम"),
("54","1 तीमुथियुस",6,"नया नियम"),("55","2 तीमुथियुस",4,"नया नियम"),("56","तीतुस",3,"नया नियम"),("57","फिलेमोन",1,"नया नियम"),
("58","इब्रानियों",13,"नया नियम"),("59","याकूब",5,"नया नियम"),("60","1 पतरस",5,"नया नियम"),("61","2 पतरस",3,"नया नियम"),("62","1 यूहन्ना",5,"नया नियम"),
("63","2 यूहन्ना",1,"नया नियम"),("64","3 यूहन्ना",1,"नया नियम"),("65","यहूदा",1,"नया नियम"),("66","प्रकाशित वाक्य",22,"नया नियम")
]
if len(books) != 66 or sum(b[2] for b in books) != 1189:
    raise SystemExit("Quick reader's book/chapter data validation failed.")

data = json.dumps(
    [{"code": c, "name": n, "chapters": ch, "testament": t} for c,n,ch,t in books],
    ensure_ascii=False
)
options = "".join(
    f'<option value="{code}">{name} — {testament}</option>'
    for code,name,count,testament in books
)
description = "हिंदी बाइबिल में पुस्तक और अध्याय चुनकर सीधे पढ़ें। पिछला पढ़ा अध्याय इसी ब्राउज़र में सहेजें और एक क्लिक में पढ़ना जारी रखें।"
page = f'''<!doctype html>
<html lang="hi"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>हिंदी बाइबिल Quick Reader — पुस्तक और अध्याय चुनें</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{site}/reader/">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="पवित्र बाइबिल — हिंदी">
<meta property="og:title" content="हिंदी बाइबिल Quick Reader">
<meta property="og:description" content="{description}"><meta property="og:url" content="{site}/reader/">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"WebApplication","name":"हिंदी बाइबिल Quick Reader","description":description,"applicationCategory":"EducationalApplication","operatingSystem":"Any","isAccessibleForFree":True,"inLanguage":"hi","url":site+"/reader/"},ensure_ascii=False)}</script>
<style>
:root{{--ink:#192638;--muted:#596879;--line:#dce4ee;--blue:#174ea6;--soft:#f4f7fb;--green:#176b45}}
*{{box-sizing:border-box}}body{{margin:0;background:#f5f7fb;color:var(--ink);font:16px/1.7 system-ui,-apple-system,"Noto Sans Devanagari",sans-serif}}
main{{width:min(100% - 28px,900px);margin:auto;padding:22px 0 46px}}
a{{color:var(--blue)}}.crumb{{color:var(--muted);font-size:.93rem}}
.hero,.panel{{background:white;border:1px solid var(--line);border-radius:18px;padding:21px;margin:15px 0}}
.hero{{background:linear-gradient(130deg,#edf4ff,#fff)}}h1{{font-size:clamp(1.8rem,5vw,2.5rem);line-height:1.25;margin:.15rem 0 .6rem}}h2{{font-size:1.25rem;margin:.1rem 0 .7rem}}
p{{margin:.4rem 0 .8rem}}.muted{{color:var(--muted)}}label{{display:block;font-weight:650;margin:9px 0 4px}}
select,button{{font:inherit}}select{{width:100%;min-height:48px;padding:10px 12px;border:1px solid #cbd6e3;border-radius:10px;background:white;color:var(--ink)}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}.actions{{display:flex;flex-wrap:wrap;gap:9px;margin-top:15px}}
button,.btn{{display:inline-flex;justify-content:center;align-items:center;min-height:44px;border:0;border-radius:10px;padding:9px 15px;background:var(--blue);color:white;text-decoration:none;font-weight:650;cursor:pointer}}
button.secondary,.btn.secondary{{background:#edf2fa;color:#1d365c;border:1px solid #d5dfec}}
button:disabled{{opacity:.45;cursor:not-allowed}}
.status{{min-height:1.6em;color:var(--green);font-weight:600}}.resume{{border-left:4px solid #79a0d4;background:#f0f5fc;padding:13px 15px;border-radius:9px;margin:12px 0}}
.help{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}.help article{{background:var(--soft);border:1px solid var(--line);border-radius:12px;padding:12px}}
.site-footer{{border-top:1px solid var(--line);margin-top:28px;padding-top:18px;color:var(--muted)}}
@media(max-width:620px){{.grid,.help{{grid-template-columns:1fr}}.hero,.panel{{padding:17px}}}}
@media print{{.actions,button{{display:none!important}}body{{background:white}}.hero,.panel{{box-shadow:none}}}}
</style></head><body><main>
<p class="crumb"><a href="/">मुख्य पृष्ठ</a> / <a href="/books/">पुस्तक सूची</a> / Quick Reader</p>
<header class="hero">
<p class="muted">66 पुस्तकें • 1,189 अध्याय • सरल नेविगेशन</p>
<h1>हिंदी बाइबिल Quick Reader</h1>
<p>पुस्तक चुनें, अध्याय चुनें और सीधे पढ़ना शुरू करें। पिछली बार जहाँ पढ़ना छोड़ा था, वहाँ से इसी ब्राउज़र में फिर शुरू कर सकते हैं।</p>
</header>
<section class="panel" aria-labelledby="select-title">
<h2 id="select-title">पुस्तक और अध्याय चुनें</h2>
<div class="grid">
<div><label for="book">बाइबिल की पुस्तक</label><select id="book">{options}</select></div>
<div><label for="chapter">अध्याय</label><select id="chapter" aria-label="अध्याय चुनें"></select></div>
</div>
<div class="actions">
<button type="button" id="open">अध्याय पढ़ें →</button>
<button type="button" class="secondary" id="previous">← पिछला अध्याय</button>
<button type="button" class="secondary" id="next">अगला अध्याय →</button>
</div>
<p id="status" class="status" role="status" aria-live="polite"></p>
</section>
<section class="panel">
<h2>पढ़ना जारी रखें</h2>
<div id="resume" class="resume" hidden></div>
<p id="noResume" class="muted">इस ब्राउज़र में अभी कोई पिछला अध्याय सहेजा नहीं गया है। पहला अध्याय चुनकर पढ़ना शुरू करें।</p>
</section>
<section class="panel">
<h2>अन्य अध्ययन सुविधाएँ</h2>
<div class="help">
<article><strong>वचन खोजें</strong><p class="muted">शब्द, वाक्यांश या विषय के अनुसार खोजें।</p><a href="/search/">उन्नत खोज खोलें →</a></article>
<article><strong>पठन योजना</strong><p class="muted">साल भर की योजना या छोटी पठन योजनाएँ।</p><a href="/plans/">पठन योजनाएँ देखें →</a></article>
<article><strong>वचन सुनें</strong><p class="muted">अध्याय पेज पर उपलब्ध डिवाइस की हिंदी आवाज़ का उपयोग करें।</p><a href="/media/audio/">ऑडियो सहायता →</a></article>
</div>
</section>
<section class="panel">
<h2>Quick Reader कैसे काम करता है?</h2>
<p>यह पेज मौजूदा हिंदी बाइबिल के 66 पुस्तक-क्रम और 1,189 अध्यायों का उपयोग करता है। अध्याय खुलने पर पिछला स्थान आपके ब्राउज़र में सहेजा जाता है; इसके लिए लॉगिन या सर्वर अकाउंट की जरूरत नहीं है। अलग डिवाइस या निजी ब्राउज़िंग विंडो में पढ़ने की प्रगति अपने आप सिंक नहीं होती।</p>
<p class="muted">पूरी सूची देखने के लिए <a href="/books/">सभी पुस्तकें और अध्याय</a> खोलें। ऑफलाइन उपयोग के लिए <a href="/downloads/">पूरी वेबसाइट डाउनलोड करें</a>।</p>
</section>
</main>
<script>
(() => {{
 const books={data};
 const bookSelect=document.getElementById("book");
 const chapterSelect=document.getElementById("chapter");
 const status=document.getElementById("status");
 const resume=document.getElementById("resume");
 const noResume=document.getElementById("noResume");
 const key="hindiBibleQuickReaderLastChapterV1";
 const indexByCode=Object.fromEntries(books.map((b,i)=>[b.code,i]));
 const valid=(code,ch)=>indexByCode[code]!==undefined && Number.isInteger(ch) && ch>=1 && ch<=books[indexByCode[code]].chapters;
 const chapterUrl=(code,ch)=>"/bible/"+code+"/"+ch+".html";
 const chosen=()=>({{code:bookSelect.value,chapter:Number(chapterSelect.value)}});
 const setSelection=(code,ch)=>{{
   if(!valid(code,ch))return false;
   bookSelect.value=code;
   chapterSelect.innerHTML="";
   const total=books[indexByCode[code]].chapters;
   for(let n=1;n<=total;n++){{
     const option=document.createElement("option");
     option.value=String(n);option.textContent="अध्याय "+n;chapterSelect.append(option);
   }}
   chapterSelect.value=String(ch);
   return true;
 }};
 const renderResume=()=>{{
   let value=null;
   try{{value=JSON.parse(localStorage.getItem(key)||"null");}}catch(_e){{value=null;}}
   if(value&&valid(value.code,value.chapter)){{
     const book=books[indexByCode[value.code]];
     const a=document.createElement("a");
     a.href=chapterUrl(value.code,value.chapter);
     a.textContent=book.name+" अध्याय "+value.chapter+" पढ़ें";
     resume.replaceChildren(document.createTextNode("आपने पिछली बार यहाँ पढ़ा था: "),a);
     resume.hidden=false;noResume.hidden=true;
   }}else{{resume.hidden=true;noResume.hidden=false;}}
 }};
 const destination=()=>{{const p=chosen();return chapterUrl(p.code,p.chapter);}};
 const open=()=>{{
   const p=chosen();
   if(!valid(p.code,p.chapter)){{status.textContent="कृपया पुस्तक और अध्याय चुनें।";return;}}
   try{{localStorage.setItem(key,JSON.stringify(p));}}catch(_e){{}}
   location.href=destination();
 }};
 const move=(delta)=>{{
   const p=chosen();
   let i=indexByCode[p.code],n=p.chapter+delta;
   if(n<1){{if(i===0){{status.textContent="यह पहली पुस्तक का पहला अध्याय है।";return;}}i--;n=books[i].chapters;}}
   else if(n>books[i].chapters){{if(i===books.length-1){{status.textContent="यह पूरी बाइबिल का अंतिम अध्याय है।";return;}}i++;n=1;}}
   const b=books[i];setSelection(b.code,n);status.textContent=b.name+" अध्याय "+n+" चुना गया है।";
 }};
 const params=new URLSearchParams(location.search);
 const initialCode=params.get("book")||books[0].code;
 const initialChapter=Number(params.get("chapter")||1);
 setSelection(valid(initialCode,initialChapter)?initialCode:books[0].code,valid(initialCode,initialChapter)?initialChapter:1);
 bookSelect.addEventListener("change",()=>{{setSelection(bookSelect.value,1);status.textContent="नई पुस्तक का पहला अध्याय चुना गया है।";}});
 document.getElementById("open").addEventListener("click",open);
 document.getElementById("previous").addEventListener("click",()=>move(-1));
 document.getElementById("next").addEventListener("click",()=>move(1));
 renderResume();
}})();
</script>
</body></html>'''
target.write_text(page, encoding="utf-8")

# Add one homepage discovery link, preserving all other homepage content.
home=root/"index.html"
if not home.exists():
    raise SystemExit("Homepage missing.")
home_text=home.read_text(encoding="utf-8")
if 'href="/reader/"' not in home_text:
    link='<p class="quick-reader-link"><a href="/reader/">पुस्तक और अध्याय चुनकर बाइबिल पढ़ें →</a></p>'
    if "</main>" in home_text:
        home_text=home_text.replace("</main>",link+"</main>",1)
    elif "</body>" in home_text:
        home_text=home_text.replace("</body>",link+"</body>",1)
    else:
        raise SystemExit("Homepage insertion point missing.")
    home.write_text(home_text,encoding="utf-8")

# Link from the book directory as a convenient alternate navigation mode.
book_index=root/"books"/"index.html"
if book_index.exists():
    book_text=book_index.read_text(encoding="utf-8")
    if 'href="/reader/"' not in book_text and "</header>" in book_text:
        book_text=book_text.replace("</header>",'<p><a href="/reader/">पुस्तक और अध्याय dropdown से चुनें →</a></p></header>',1)
        book_index.write_text(book_text,encoding="utf-8")

sitemap=root/"sitemap.xml"
if not sitemap.exists():
    raise SystemExit("Sitemap missing.")
sm=sitemap.read_text(encoding="utf-8")
url=site+"/reader/"
if url not in sm:
    if "</urlset>" not in sm:
        raise SystemExit("Unexpected sitemap format.")
    sm=sm.replace("</urlset>",f"<url><loc>{url}</loc></url></urlset>",1)
    sitemap.write_text(sm,encoding="utf-8")

# Validate all chapter targets before publish.
for code,name,total,testament in books:
    for chapter in range(1,total+1):
        if not (root/"bible"/code/f"{chapter}.html").exists():
            raise SystemExit(f"Missing chapter target {code}/{chapter}")
if not target.exists() or target.stat().st_size < 9000:
    raise SystemExit("Quick reader output validation failed.")
print("Quick reader generated: 66 books, 1,189 chapters, previous/next navigation and browser-local resume.")
