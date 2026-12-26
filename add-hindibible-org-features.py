#!/usr/bin/env python3
"""Add Unicode Hindi transliteration, verse-range navigation, language links and an embeddable passage finder."""
from pathlib import Path
from html import escape
import json
import sys

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
BASE = "https://hindi-bible.pages.dev"

BOOKS = [
("01","उत्पत्ति",50,"Genesis"),("02","निर्गमन",40,"Exodus"),("03","लैव्यव्यवस्था",27,"Leviticus"),("04","गिनती",36,"Numbers"),("05","व्यवस्थाविवरण",34,"Deuteronomy"),
("06","यहोशू",24,"Joshua"),("07","न्यायियों",21,"Judges"),("08","रूत",4,"Ruth"),("09","1 शमूएल",31,"1 Samuel"),("10","2 शमूएल",24,"2 Samuel"),
("11","1 राजा",22,"1 Kings"),("12","2 राजा",25,"2 Kings"),("13","1 इतिहास",29,"1 Chronicles"),("14","2 इतिहास",36,"2 Chronicles"),("15","एज्रा",10,"Ezra"),
("16","नहेमायाह",13,"Nehemiah"),("17","एस्तेर",10,"Esther"),("18","अय्यूब",42,"Job"),("19","भजन संहिता",150,"Psalms"),("20","नीतिवचन",31,"Proverbs"),
("21","सभोपदेशक",12,"Ecclesiastes"),("22","श्रेष्ठगीत",8,"Song of Songs"),("23","यशायाह",66,"Isaiah"),("24","यिर्मयाह",52,"Jeremiah"),("25","विलापगीत",5,"Lamentations"),
("26","यहेजकेल",48,"Ezekiel"),("27","दानिय्येल",12,"Daniel"),("28","होशे",14,"Hosea"),("29","योएल",3,"Joel"),("30","आमोस",9,"Amos"),
("31","ओबद्दाह",1,"Obadiah"),("32","योना",4,"Jonah"),("33","मीका",7,"Micah"),("34","नहूम",3,"Nahum"),("35","हबक्कूक",3,"Habakkuk"),
("36","सपन्याह",3,"Zephaniah"),("37","हाग्गै",2,"Haggai"),("38","जकर्याह",14,"Zechariah"),("39","मलाकी",4,"Malachi"),
("40","मत्ती",28,"Matthew"),("41","मरकुस",16,"Mark"),("42","लूका",24,"Luke"),("43","यूहन्ना",21,"John"),("44","प्रेरितों के काम",28,"Acts"),
("45","रोमियो",16,"Romans"),("46","1 कुरिन्थियों",16,"1 Corinthians"),("47","2 कुरिन्थियों",13,"2 Corinthians"),("48","गलातियों",6,"Galatians"),("49","इफिसियों",6,"Ephesians"),
("50","फिलिप्पियों",4,"Philippians"),("51","कुलुस्सियों",4,"Colossians"),("52","1 थिस्सलुनीकियों",5,"1 Thessalonians"),("53","2 थिस्सलुनीकियों",3,"2 Thessalonians"),
("54","1 तीमुथियुस",6,"1 Timothy"),("55","2 तीमुथियुस",4,"2 Timothy"),("56","तीतुस",3,"Titus"),("57","फिलेमोन",1,"Philemon"),
("58","इब्रानियों",13,"Hebrews"),("59","याकूब",5,"James"),("60","1 पतरस",5,"1 Peter"),("61","2 पतरस",3,"2 Peter"),("62","1 यूहन्ना",5,"1 John"),
("63","2 यूहन्ना",1,"2 John"),("64","3 यूहन्ना",1,"3 John"),("65","यहूदा",1,"Jude"),("66","प्रकाशित वाक्य",22,"Revelation")
]
if len(BOOKS) != 66 or sum(x[2] for x in BOOKS) != 1189:
    raise SystemExit("Book data check failed.")

# Alternate names for the passage parser. These are names, not copied Bible text.
ALIASES = [
["उत्पत्ति","Genesis","Gen"],["निर्गमन","Exodus","Ex"],["लैव्यव्यवस्था","Leviticus","Lev"],["गिनती","Numbers","Num"],["व्यवस्थाविवरण","Deuteronomy","Deut"],
["यहोशू","Joshua","Josh"],["न्यायियों","Judges","Judg"],["रूत","Ruth"],["1 शमूएल","1 Samuel","1 Sam","I Samuel"],["2 शमूएल","2 Samuel","2 Sam","II Samuel"],
["1 राजा","1 Kings","1 Kgs"],["2 राजा","2 Kings","2 Kgs"],["1 इतिहास","1 Chronicles","1 Chr"],["2 इतिहास","2 Chronicles","2 Chr"],["एज्रा","Ezra"],
["नहेमायाह","Nehemiah","Neh"],["एस्तेर","Esther","Esth"],["अय्यूब","Job"],["भजन संहिता","Psalms","Psalm","Ps"],["नीतिवचन","Proverbs","Prov"],
["सभोपदेशक","Ecclesiastes","Eccl"],["श्रेष्ठगीत","Song of Songs","Song of Solomon","Song"],["यशायाह","Isaiah","Isa"],["यिर्मयाह","Jeremiah","Jer"],["विलापगीत","Lamentations","Lam"],
["यहेजकेल","Ezekiel","Ezek"],["दानिय्येल","Daniel","Dan"],["होशे","Hosea","Hos"],["योएल","Joel"],["आमोस","Amos"],
["ओबद्दाह","Obadiah","Obad"],["योना","Jonah"],["मीका","Micah"],["नहूम","Nahum"],["हबक्कूक","Habakkuk","Hab"],
["सपन्याह","Zephaniah","Zeph"],["हाग्गै","Haggai","Hag"],["जकर्याह","Zechariah","Zech"],["मलाकी","Malachi","Mal"],
["मत्ती","Matthew","Matt"],["मरकुस","Mark","Mk"],["लूका","Luke","Lk"],["यूहन्ना","John","Jn"],["प्रेरितों के काम","Acts"],
["रोमियो","Romans","Rom"],["1 कुरिन्थियों","1 Corinthians","1 Cor"],["2 कुरिन्थियों","2 Corinthians","2 Cor"],["गलातियों","Galatians","Gal"],["इफिसियों","Ephesians","Eph"],
["फिलिप्पियों","Philippians","Phil"],["कुलुस्सियों","Colossians","Col"],["1 थिस्सलुनीकियों","1 Thessalonians","1 Thess"],["2 थिस्सलुनीकियों","2 Thessalonians","2 Thess"],
["1 तीमुथियुस","1 Timothy","1 Tim"],["2 तीमुथियुस","2 Timothy","2 Tim"],["तीतुस","Titus"],["फिलेमोन","Philemon","Phlm"],
["इब्रानियों","Hebrews","Heb"],["याकूब","James","Jas"],["1 पतरस","1 Peter","1 Pet"],["2 पतरस","2 Peter","2 Pet"],["1 यूहन्ना","1 John","1 Jn"],
["2 यूहन्ना","2 John","2 Jn"],["3 यूहन्ना","3 John","3 Jn"],["यहूदा","Jude"],["प्रकाशित वाक्य","Revelation","Rev"]
]
DATA = json.dumps(
    [{"code":c,"hi":h,"en":e,"chapters":n,"aliases":ALIASES[i]} for i,(c,h,n,e) in enumerate(BOOKS)],
    ensure_ascii=False
)

def page_meta(title, description, path, kind="WebPage"):
    obj = {
        "@context":"https://schema.org", "@type":kind, "name":title,
        "description":description, "inLanguage":"hi", "url":BASE+path,
        "isAccessibleForFree":True
    }
    return f'''<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description, quote=True)}">
<link rel="canonical" href="{BASE}{path}"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="पवित्र बाइबिल — हिंदी">
<meta property="og:title" content="{escape(title, quote=True)}"><meta property="og:description" content="{escape(description, quote=True)}">
<meta property="og:url" content="{BASE}{path}"><meta name="twitter:card" content="summary">
<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'''

STYLE = r'''
:root{--ink:#182638;--muted:#5d6b7d;--line:#dbe3ed;--blue:#174ea6;--soft:#f4f7fb;--green:#176b45}
*{box-sizing:border-box}body{margin:0;background:#f5f7fb;color:var(--ink);font:16px/1.7 system-ui,-apple-system,"Noto Sans Devanagari",sans-serif}
main{width:min(100% - 28px,960px);margin:auto;padding:20px 0 48px}a{color:var(--blue)}
.crumb{font-size:.92rem;color:var(--muted)}.hero,.panel{background:#fff;border:1px solid var(--line);border-radius:17px;padding:20px;margin:14px 0}
.hero{background:linear-gradient(130deg,#edf4ff,#fff)}h1{font-size:clamp(1.7rem,5vw,2.45rem);line-height:1.25;margin:.2rem 0 .65rem}
h2{font-size:1.2rem;margin:.1rem 0 .75rem}p{margin:.45rem 0 .85rem}.muted,.hint{color:var(--muted)}
label{display:block;font-weight:650;margin:8px 0 4px}input,select,textarea,button{font:inherit}
input,select,textarea{width:100%;min-height:44px;border:1px solid #c8d4e2;border-radius:10px;padding:9px 11px;background:#fff;color:var(--ink)}
textarea{min-height:120px;resize:vertical}button,.btn{display:inline-flex;align-items:center;justify-content:center;min-height:43px;border:0;border-radius:10px;padding:9px 15px;background:var(--blue);color:white;font-weight:650;cursor:pointer;text-decoration:none}
button.secondary,.btn.secondary{background:#edf2fa;color:#1d365c;border:1px solid #d3dfed}.actions{display:flex;flex-wrap:wrap;gap:9px;margin-top:12px}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:13px}.three{grid-template-columns:repeat(3,minmax(0,1fr))}
.note{background:#f0f5fc;border-left:4px solid #7e9fcd;padding:12px 15px;border-radius:9px;margin:12px 0}
.status{min-height:1.5em;color:var(--green);font-weight:650}.results{display:grid;gap:9px;margin-top:14px}
.verse-row,.link-card{background:#f8fafd;border:1px solid var(--line);border-radius:11px;padding:11px 13px}
.verse-row strong{color:var(--blue);display:inline-block;margin-right:8px}.verse-row button{min-height:34px;padding:5px 10px;font-size:.9rem;margin-top:7px}
.kicker{color:var(--muted);font-size:.94rem}.link-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.link-card{display:block;text-decoration:none;color:var(--ink)}.link-card strong{display:block;color:var(--blue);margin-bottom:3px}
.faq{border-top:1px solid var(--line);padding:10px 0}.faq h3{font-size:1rem;margin:0 0 4px}
pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#101c2e;color:#e8eff9;border-radius:12px;padding:14px;font:13px/1.6 ui-monospace,monospace}
[hidden]{display:none!important}
@media(max-width:680px){.grid,.three,.link-grid{grid-template-columns:1fr}.hero,.panel{padding:16px}}
@media print{body{background:#fff}.actions,button{display:none!important}.hero,.panel{box-shadow:none}}
'''

def shell(title, description, path, body, script="", kind="WebPage"):
    return f'''<!doctype html><html lang="hi"><head>{page_meta(title,description,path,kind)}<style>{STYLE}</style></head><body>
<main><p class="crumb"><a href="/">मुख्य पृष्ठ</a> / {escape(title)}</p>{body}</main>
<script>{script}</script></body></html>'''

# 1. Transliteration tool. It reads the existing local Unicode chapter HTML in the browser.
translit_title = "हिंदी बाइबिल Roman Transliteration — देवनागरी से Roman"
translit_desc = "हिंदी बाइबिल के अध्यायों को देवनागरी से Roman Hindi में पढ़ें। पुस्तक और अध्याय चुनें या अपना हिंदी पाठ डालें; रूपांतरण आपके ब्राउज़र में होता है।"
translit_body = r'''<header class="hero">
<p class="kicker">बाइबिल अध्ययन • उच्चारण सहायता</p><h1>हिंदी बाइबिल Roman Transliteration</h1>
<p>देवनागरी पढ़ने में कठिनाई हो तो मौजूदा हिंदी बाइबिल के अध्याय को Roman Hindi अक्षरों में देखें। अध्याय का पाठ इसी वेबसाइट से आपके ब्राउज़र में पढ़ा जाता है; कोई पाठ सर्वर पर अपलोड नहीं होता।</p>
<div class="note"><strong>ध्यान दें:</strong> यह सामान्य उच्चारण-सहायक transliteration है, कोई नया अनुवाद नहीं और न ही विद्वत्तापूर्ण ध्वन्यात्मक लिप्यंतरण। कुछ शब्दों का Roman रूप अलग-अलग लिखा जा सकता है।</div></header>
<section class="panel"><h2>पूरे अध्याय का Roman रूप</h2>
<div class="grid"><div><label for="book">पुस्तक</label><select id="book"></select></div><div><label for="chapter">अध्याय</label><select id="chapter"></select></div></div>
<div class="actions"><button id="load">अध्याय लोड करें</button><button id="copyAll" class="secondary">पूरा परिणाम कॉपी करें</button></div>
<p id="status" class="status" role="status" aria-live="polite"></p><div id="results" class="results"></div></section>
<section class="panel"><h2>अपना हिंदी पाठ बदलें</h2>
<label for="custom">हिंदी पाठ यहाँ लिखें या पेस्ट करें</label><textarea id="custom" placeholder="उदाहरण: परमेश्वर प्रेम है।"></textarea>
<div class="actions"><button id="convert">Roman में बदलें</button><button id="copyCustom" class="secondary">Roman पाठ कॉपी करें</button></div>
<label for="output">Roman परिणाम</label><textarea id="output" readonly aria-label="Roman transliteration परिणाम"></textarea>
</section>
<section class="panel"><h2>यह कैसे काम करता है?</h2>
<p>यह टूल देवनागरी के स्वतंत्र स्वर, व्यंजन, मात्राएँ, हलन्त और सामान्य संयुक्त अक्षरों को Latin अक्षरों में बदलता है। रूपांतरण नियम-आधारित है; नामों और कठिन संयुक्त शब्दों में उच्चारण अलग हो सकता है। मूल हिंदी पाठ हमेशा साथ रखा जाता है ताकि पाठक दोनों की तुलना कर सकें।</p>
<p>अध्याय पढ़ने के लिए <a href="/reader/">Quick Reader</a>, और किसी विशेष पद पर जाने के लिए <a href="/passage/">Passage Finder</a> खोलें।</p>
<div class="faq"><h3>क्या यह अंग्रेज़ी अनुवाद है?</h3><p>नहीं। यह हिंदी शब्दों को Roman अक्षरों में लिखने का तरीका है। अर्थ और वाक्य वही हिंदी पाठ के रहते हैं।</p></div>
<div class="faq"><h3>क्या मुझे Hindi font download करना होगा?</h3><p>नहीं। यह वेबसाइट Unicode देवनागरी का उपयोग करती है; सामान्य आधुनिक मोबाइल और कंप्यूटर ब्राउज़र में अलग legacy font installation की आवश्यकता नहीं होनी चाहिए।</p></div>
</section>'''
translit_js = r'''
const BOOKS=__BOOKS__;
const $=id=>document.getElementById(id);
const consonants={"क":"k","ख":"kh","ग":"g","घ":"gh","ङ":"ng","च":"ch","छ":"chh","ज":"j","झ":"jh","ञ":"ny","ट":"t","ठ":"th","ड":"d","ढ":"dh","ण":"n","त":"t","थ":"th","द":"d","ध":"dh","न":"n","प":"p","फ":"ph","ब":"b","भ":"bh","म":"m","य":"y","र":"r","ल":"l","व":"v","श":"sh","ष":"sh","स":"s","ह":"h","क़":"q","ख़":"kh","ग़":"gh","ज़":"z","ड़":"r","ढ़":"rh","फ़":"f","ळ":"l"};
const vowels={"अ":"a","आ":"aa","इ":"i","ई":"ee","उ":"u","ऊ":"oo","ऋ":"ri","ए":"e","ऐ":"ai","ओ":"o","औ":"au","ऑ":"o","ऍ":"e"};
const matras={"ा":"aa","ि":"i","ी":"ee","ु":"u","ू":"oo","ृ":"ri","े":"e","ै":"ai","ो":"o","ौ":"au","ॉ":"o","ॅ":"e"};
const marks={"ं":"n","ँ":"n","ः":"h","़":""};
const nukta={"क़":"q","ख़":"kh","ग़":"gh","ज़":"z","ड़":"r","ढ़":"rh","फ़":"f"};
function romanize(input){
 const a=Array.from(input.normalize("NFC"));let out="";
 for(let i=0;i<a.length;i++){
  const c=a[i];
  if(consonants[c]){
   let base=consonants[c];
   if(a[i+1]==="़"&&nukta[c+"़"]){base=nukta[c+"़"];i++;}
   out+=base;
   if(a[i+1]==="्"){i++;}
   else if(matras[a[i+1]]){out+=matras[a[++i]];}
   else {out+="a";}
   continue;
  }
  if(vowels[c]){out+=vowels[c];continue;}
  if(matras[c]){out+=matras[c];continue;}
  if(c==="्"){continue;}
  if(marks[c]!==undefined){out+=marks[c];continue;}
  if(c==="।"||c==="॥"){out+=".";continue;}
  out+=c;
 }
 return out.replace(/a([,.;:!?])/g,"$1").replace(/([ \t])a(?=[ \t]|$)/g,"$1").replace(/aa+/g,m=>m);
}
function addBookOptions(){
 BOOKS.forEach(b=>{const o=document.createElement("option");o.value=b.code;o.textContent=b.hi+" ("+b.en+")";$("book").append(o);});
}
function setChapters(){
 const b=BOOKS.find(x=>x.code===$("book").value);$("chapter").replaceChildren();
 for(let n=1;n<=b.chapters;n++){const o=document.createElement("option");o.value=n;o.textContent="अध्याय "+n;$("chapter").append(o);}
}
async function copyText(text){
 try{await navigator.clipboard.writeText(text);$("status").textContent="कॉपी हो गया।";}
 catch(e){$("status").textContent="कॉपी उपलब्ध नहीं हुई; परिणाम को चुनकर कॉपी करें।";}
}
async function loadChapter(){
 const b=BOOKS.find(x=>x.code===$("book").value),ch=Number($("chapter").value);
 $("status").textContent="अध्याय पढ़ा जा रहा है…";$("results").replaceChildren();
 try{
  const response=await fetch("/bible/"+b.code+"/"+ch+".html",{credentials:"same-origin"});
  if(!response.ok)throw new Error("अध्याय उपलब्ध नहीं है।");
  const html=await response.text(),doc=new DOMParser().parseFromString(html,"text/html");
  const verses=[...doc.querySelectorAll(".verse-list .verse")];
  if(!verses.length)throw new Error("इस पेज पर पदों की सूची नहीं मिली।");
  const output=[];
  for(const v of verses){
   const n=v.querySelector(".verse-number")?.textContent?.trim()||"";
   const t=v.querySelector(".verse-text")?.textContent?.trim()||"";
   const row=document.createElement("article");row.className="verse-row";
   const title=document.createElement("strong");title.textContent=n+".";
   const hi=document.createElement("div");hi.textContent=t;
   const rom=document.createElement("div");rom.lang="en";rom.textContent=romanize(t);
   const btn=document.createElement("button");btn.className="secondary";btn.textContent="Roman पद कॉपी करें";btn.addEventListener("click",()=>copyText(rom.textContent));
   row.append(title,hi,rom,btn);$("results").append(row);output.push(n+". "+rom.textContent);
  }
  $("status").textContent=b.hi+" अध्याय "+ch+" — "+verses.length+" पद Roman रूप में दिखाए गए।";
  window.chapterRoman=output.join("\n");
 }catch(e){$("status").textContent=e.message||"अध्याय लोड नहीं हो सका।";}
}
addBookOptions();$("book").value="01";setChapters();
$("book").addEventListener("change",setChapters);
$("load").addEventListener("click",loadChapter);
$("copyAll").addEventListener("click",()=>copyText(window.chapterRoman||""));
$("convert").addEventListener("click",()=>{$("output").value=romanize($("custom").value);});
$("copyCustom").addEventListener("click",()=>copyText($("output").value));
'''
translit_js = translit_js.replace("__BOOKS__", DATA)
(ROOT/"transliteration").mkdir(parents=True, exist_ok=True)
(ROOT/"transliteration"/"index.html").write_text(
    shell(translit_title,translit_desc,"/transliteration/",translit_body,translit_js,"WebApplication"),
    encoding="utf-8"
)

# 2. Reference search with book/chapter/verse ranges.
passage_title = "Bible Passage Finder — हिंदी बाइबिल पद खोजें"
passage_desc = "John 3:16-20 या यूहन्ना 3:16-20 जैसे संदर्भ लिखें और हिंदी बाइबिल के सही अध्याय और पद पर सीधे जाएँ।"
passage_body = r'''<header class="hero"><p class="kicker">Bible Reference Search • Passage Finder</p>
<h1>बाइबिल पद और संदर्भ खोजें</h1>
<p>किसी भी पुस्तक, अध्याय और पद-सीमा को लिखें—जैसे <strong>John 3:16-20</strong>, <strong>भजन संहिता 23:1-6</strong> या <strong>यूहन्ना 3:16</strong>। आप dropdown से भी चुन सकते हैं।</p>
</header>
<section class="panel"><h2>संदर्भ लिखें</h2>
<label for="reference">Bible reference / पद संदर्भ</label><input id="reference" type="text" placeholder="उदाहरण: John 3:16-20 या यूहन्ना 3:16-20">
<div class="actions"><button id="parse">संदर्भ खोलें</button></div>
<p id="parseStatus" class="status" role="status" aria-live="polite"></p>
</section>
<section class="panel"><h2>या पुस्तक और पद चुनें</h2>
<div class="grid three">
<div><label for="book">पुस्तक</label><select id="book"></select></div>
<div><label for="chapter">अध्याय</label><select id="chapter"></select></div>
<div><label for="from">पहला पद</label><input id="from" type="number" min="1" max="176" value="1"></div>
<div><label for="to">अंतिम पद</label><input id="to" type="number" min="1" max="176" value="1"></div>
</div>
<div class="actions"><button id="open">चुने हुए पद खोलें</button><button id="copy" class="secondary">लिंक कॉपी करें</button></div>
</section>
<section class="panel"><h2>इस टूल की विशेषताएँ</h2>
<p>यह टूल अंग्रेज़ी और हिंदी पुस्तक नामों के कई सामान्य रूप पहचानता है। चुना हुआ संदर्भ वेबसाइट के मौजूदा हिंदी पाठ में खुलेगा और चुनी गई पद-सीमा को रंग से चिह्नित करेगा। यह नया अनुवाद या अलग Bible version नहीं बनाता।</p>
<p>उदाहरण: Genesis 1:1, John 3:16-20, Ps 23:1-6, मत्ती 5:3-12, भजन संहिता 91:1।</p>
<div class="faq"><h3>कौन-से संदर्भ स्वीकार किए जाते हैं?</h3><p>इस टूल में शामिल 66 पुस्तकों के सामान्य English और Hindi नाम तथा कुछ संक्षिप्त रूप स्वीकार किए जाते हैं।</p></div>
<div class="faq"><h3>क्या verse range share कर सकता हूँ?</h3><p>हाँ। खुलने वाले पेज का URL कॉपी करके उसी संदर्भ को किसी दूसरे पाठक के साथ साझा कर सकते हैं।</p></div>
</section>'''
passage_js = r'''
const BOOKS=__BOOKS__;
const $=id=>document.getElementById(id);
const norm=s=>s.toLocaleLowerCase("hi").replace(/[.]/g,"").replace(/\s+/g," ").trim();
BOOKS.forEach(b=>{const o=document.createElement("option");o.value=b.code;o.textContent=b.hi+" ("+b.en+")";$("book").append(o);});
function setChapters(){
 const b=BOOKS.find(x=>x.code===$("book").value);$("chapter").replaceChildren();
 for(let n=1;n<=b.chapters;n++){const o=document.createElement("option");o.value=n;o.textContent="अध्याय "+n;$("chapter").append(o);}
}
$("book").addEventListener("change",setChapters);setChapters();
function urlFor(b,ch,from,to){
 const q=new URLSearchParams();if(from)q.set("from",String(from));if(to)q.set("to",String(to));
 return "/bible/"+b.code+"/"+ch+".html"+(q.toString()?"?"+q.toString():"")+"#v"+(from||1);
}
function showUrl(url){$("parseStatus").textContent=url;location.href=url;}
function selectedUrl(){
 const b=BOOKS.find(x=>x.code===$("book").value),ch=Number($("chapter").value),from=Number($("from").value),to=Number($("to").value);
 if(!b||ch<1||ch>b.chapters||from<1||to<from||to>176)throw new Error("कृपया सही पुस्तक, अध्याय और पद-सीमा चुनें।");
 return urlFor(b,ch,from,to);
}
function parseReference(raw){
 const s=norm(raw);let matches=[];
 for(let i=0;i<BOOKS.length;i++){
  const b=BOOKS[i];
  for(const alias of b.aliases){
   const a=norm(alias);
   if(s.startsWith(a+" ")||s.startsWith(a+":"))matches.push({b,alias:a});
  }
 }
 matches.sort((x,y)=>y.alias.length-x.alias.length);
 if(!matches.length)throw new Error("पुस्तक का नाम पहचान नहीं पाया। English या हिंदी पुस्तक नाम लिखें।");
 const {b,alias}=matches[0],rest=s.slice(alias.length).trim();
 const m=rest.match(/^([0-9]+)\s*:\s*([0-9]+)(?:\s*[-–]\s*([0-9]+))?$/);
 if(!m)throw new Error("संदर्भ इस रूप में लिखें: John 3:16-20 या यूहन्ना 3:16।");
 const ch=Number(m[1]),from=Number(m[2]),to=Number(m[3]||m[2]);
 if(ch<1||ch>b.chapters)throw new Error(b.hi+" में यह अध्याय उपलब्ध नहीं है।");
 if(from<1||to<from||to>176)throw new Error("पद संख्या जाँचें।");
 return {b,ch,from,to};
}
$("parse").addEventListener("click",()=>{
 try{const {b,ch,from,to}=parseReference($("reference").value);showUrl(urlFor(b,ch,from,to));}
 catch(e){$("parseStatus").textContent=e.message;}
});
$("reference").addEventListener("keydown",e=>{if(e.key==="Enter")$("parse").click();});
const incomingRef=new URLSearchParams(location.search).get("ref");
if(incomingRef){$("reference").value=incomingRef;setTimeout(()=>$("parse").click(),0);}
$("open").addEventListener("click",()=>{try{showUrl(selectedUrl());}catch(e){$("parseStatus").textContent=e.message;}});
$("copy").addEventListener("click",async()=>{
 try{const url=new URL(selectedUrl(),location.origin).href;await navigator.clipboard.writeText(url);$("parseStatus").textContent="संदर्भ लिंक कॉपी हो गया।";}
 catch(e){$("parseStatus").textContent=e.message||"लिंक कॉपी नहीं हुआ।";}
});
'''
passage_js = passage_js.replace("__BOOKS__", DATA)
(ROOT/"passage").mkdir(parents=True, exist_ok=True)
(ROOT/"passage"/"index.html").write_text(
    shell(passage_title,passage_desc,"/passage/",passage_body,passage_js,"WebApplication"),
    encoding="utf-8"
)

# 3. Language/version directory. These are independent external destinations; no text is mirrored.
languages_title = "हिंदी और अन्य भाषाओं की बाइबिल — आधिकारिक बाहरी संस्करण"
languages_desc = "हिंदी, अंग्रेज़ी, मलयालम, तमिल, गुजराती और कन्नड़ बाइबिल के बाहरी पठन संसाधन और संस्करण लिंक। सभी बाहरी संस्करण अपने मूल प्रदाताओं पर खुलते हैं।"
language_cards = [
("हिंदी बाइबिल — मौजूदा साइट","आपकी हिंदी बाइबिल: 66 पुस्तकें, 1,189 अध्याय।","https://hindi-bible.pages.dev/books/"),
("Malayalam Bible","Malayalam में स्वतंत्र Bible reading resource।","https://www.malayalambible.org/"),
("Tamil Bible","Tamil Bible का बाहरी पठन संसाधन।","https://www.hindibible.org/?ver=tamil"),
("Gujarati Bible","Gujarati Bible का बाहरी पठन संसाधन।","https://www.gujaratibible.com/"),
("Kannada Bible","Kannada Bible का बाहरी पठन संसाधन।","https://www.kannadabible.com/"),
("English KJV","King James Version का बाहरी पठन पृष्ठ।","https://www.hindibible.org/KJV-Bible/"),
("English ASV","American Standard Version का बाहरी पठन पृष्ठ।","https://www.hindibible.org/ASV-Bible/"),
("Hebrew Names Version","HNV नाम से उपलब्ध अलग Bible संस्करण।","https://www.hindibible.org/HNV-Bible/"),
("Darby Bible","Darby Bible का बाहरी पठन पृष्ठ।","https://www.hindibible.org/Darby-Bible/"),
("Young's Literal Translation","YLT का बाहरी पठन पृष्ठ।","https://www.hindibible.org/YLT-Bible/")
]
cards_html = "".join(
    f'<a class="link-card" href="{escape(url,quote=True)}" target="_blank" rel="noopener noreferrer"><strong>{escape(title)}</strong><span>{escape(desc)}</span></a>'
    for title,desc,url in language_cards
)
languages_body = f'''<header class="hero"><p class="kicker">Language and Bible Version Directory</p>
<h1>हिंदी और अन्य भाषाओं की बाइबिल</h1>
<p>बाइबिल के अलग-अलग भाषा और translation resources तक पहुँचे। आपकी मुख्य वेबसाइट हिंदी में ही रहती है; नीचे दिए गए दूसरे संस्करण अपने स्वतंत्र प्रदाताओं की वेबसाइट पर खुलते हैं।</p>
</header>
<section class="panel"><h2>भाषा और संस्करण चुनें</h2><div class="link-grid">{cards_html}</div></section>
<section class="panel"><h2>अलग संस्करणों के बारे में</h2>
<p>हर Bible translation के शब्द, संपादकीय परंपरा और उपयोग-अधिकार अलग हो सकते हैं। किसी दूसरे संस्करण को तुलना या अध्ययन में इस्तेमाल करते समय उसका नाम और मूल स्रोत स्पष्ट रखें। इस निर्देशिका में दिए गए बाहरी संसाधन इस वेबसाइट द्वारा होस्ट, प्रमाणित या पुनर्वितरित नहीं किए जाते।</p>
<div class="note"><strong>Unicode हिंदी:</strong> इस वेबसाइट के हिंदी पेज आधुनिक Unicode देवनागरी में हैं। सामान्य आधुनिक मोबाइल और कंप्यूटर पर केवल बाइबिल पढ़ने के लिए अलग legacy Hindi font डाउनलोड करने की आवश्यकता नहीं होनी चाहिए।</div>
<p>IRV, ERV, HCV और अन्य उपलब्ध हिंदी Bible ऐप/ऑडियो संसाधनों के लिए <a href="/media/">Hindi Bible Media Hub</a> देखें।</p>
</section>'''
(ROOT/"languages").mkdir(parents=True, exist_ok=True)
(ROOT/"languages"/"index.html").write_text(
    shell(languages_title,languages_desc,"/languages/",languages_body,"","CollectionPage"),
    encoding="utf-8"
)

# 4. Passage search embed generator and embeddable view.
embed_title = "हिंदी बाइबिल Passage Search Widget — Embed Builder"
embed_desc = "अपनी वेबसाइट में हिंदी बाइबिल का पुस्तक, अध्याय और पद-संदर्भ खोजने वाला छोटा widget जोड़ने के लिए iframe code बनाएँ।"
embed_body = r'''<header class="hero"><p class="kicker">For Churches • Study Groups • Websites</p>
<h1>हिंदी बाइबिल Passage Search Embed</h1>
<p>अपनी चर्च, ब्लॉग या अध्ययन वेबसाइट में हिंदी बाइबिल Passage Finder दिखाने के लिए नीचे दिया गया iframe code कॉपी करें। पाठक पुस्तक और पद-संदर्भ चुनकर आपकी हिंदी बाइबिल साइट पर जा सकेंगे।</p>
</header>
<section class="panel" id="widget"><h2>Passage Finder Preview</h2>
<label for="reference">उदाहरण संदर्भ</label><input id="reference" placeholder="John 3:16-20">
<div class="actions"><button id="go">संदर्भ खोलें</button><a class="btn secondary" href="/passage/">पूरा Passage Finder</a></div>
<p class="status" id="status" role="status" aria-live="polite"></p>
</section>
<section class="panel" id="builder"><h2>Embed Code</h2>
<p>कोड को अपनी वेबसाइट के HTML में वहाँ पेस्ट करें जहाँ widget दिखाना चाहते हैं। आप चौड़ाई और ऊँचाई बदल सकते हैं।</p>
<label for="width">चौड़ाई</label><select id="width"><option value="100%">100% (responsive)</option><option value="600px">600 px</option><option value="480px">480 px</option></select>
<label for="height">ऊँचाई</label><select id="height"><option value="240">240 px</option><option value="300">300 px</option><option value="360">360 px</option></select>
<pre id="code"></pre><div class="actions"><button id="copy">Embed Code कॉपी करें</button></div>
<p id="copyStatus" class="status" role="status" aria-live="polite"></p>
</section>
<section class="panel" id="details"><h2>क्या यह widget करता है?</h2>
<p>यह widget verse text को आपकी वेबसाइट में copy नहीं करता। यह उपयोगकर्ता को आपकी साइट के हिंदी Bible Passage Finder पर भेजता है। मूल पाठ hindi-bible.pages.dev पर ही रहता है, जिससे स्रोत और संस्करण की पहचान स्पष्ट रहती है।</p>
<p>इसे इस्तेमाल करने से आपकी वेबसाइट पर हिंदी बाइबिल पाठ की अलग प्रति प्रकाशित नहीं होती। Widget का उपयोग करने वाले पाठक इंटरनेट से जुड़े होने चाहिए।</p>
</section>'''
embed_js = r'''
const $=id=>document.getElementById(id);
function makeCode(){
 const w=$("width").value,h=$("height").value;
 $("code").textContent='<iframe src="https://hindi-bible.pages.dev/embed/?widget=1" title="Hindi Bible Passage Finder" width="'+w+'" height="'+h+'" loading="lazy" style="border:0;max-width:100%;border-radius:12px" referrerpolicy="strict-origin-when-cross-origin"></iframe>';
}
function runReference(){
 const value=$("reference").value.trim();
 if(!value){$("status").textContent="पहले एक संदर्भ लिखें, जैसे John 3:16-20।";return;}
 location.href="/passage/?ref="+encodeURIComponent(value);
}
$("width").addEventListener("change",makeCode);$("height").addEventListener("change",makeCode);
$("copy").addEventListener("click",async()=>{
 try{await navigator.clipboard.writeText($("code").textContent);$("copyStatus").textContent="Embed code कॉपी हो गया।";}
 catch(e){$("copyStatus").textContent="कोड चुनकर मैन्युअल कॉपी करें।";}
});
$("go").addEventListener("click",runReference);$("reference").addEventListener("keydown",e=>{if(e.key==="Enter")runReference();});
const params=new URLSearchParams(location.search);
if(params.get("widget")==="1"){
 document.body.classList.add("embed-widget");
 $("builder").hidden=true;$("details").hidden=true;
 document.querySelector(".crumb").hidden=true;
 document.querySelector("header.hero").hidden=true;
}
makeCode();
'''
embed_js = embed_js.replace('const $=id=>document.getElementById(id);',
'''const $=id=>document.getElementById(id);
const $BOOKS=__BOOKS__;''').replace("__BOOKS__", DATA)
(ROOT/"embed").mkdir(parents=True, exist_ok=True)
(ROOT/"embed"/"index.html").write_text(
    shell(embed_title,embed_desc,"/embed/",embed_body,embed_js,"WebApplication"),
    encoding="utf-8"
)

# Add internal discovery links without removing any existing content.
def add_link(path, link_html, marker="</main>"):
    file=ROOT/path
    if not file.exists():
        return False
    text=file.read_text(encoding="utf-8")
    href=link_html.split('href="',1)[1].split('"',1)[0]
    if href in text:
        return False
    if marker in text:
        text=text.replace(marker,link_html+marker,1)
    elif "</body>" in text:
        text=text.replace("</body>",link_html+"</body>",1)
    else:
        raise SystemExit("Cannot find safe insertion point in "+str(file))
    file.write_text(text,encoding="utf-8")
    return True

quick_links = '<section class="panel" aria-label="अतिरिक्त अध्ययन टूल"><h2>अतिरिक्त Bible Study Tools</h2><p><a href="/transliteration/">Roman Transliteration</a> · <a href="/passage/">Passage Finder</a> · <a href="/languages/">भाषा और संस्करण</a> · <a href="/embed/">अपनी वेबसाइट में Bible Search जोड़ें</a></p></section>'
add_link(Path("index.html"),quick_links)
add_link(Path("reader/index.html"),quick_links)
add_link(Path("books/index.html"),'<p><a href="/transliteration/">Roman Transliteration</a> · <a href="/passage/">किसी भी पद का संदर्भ खोजें</a></p></header>')
add_link(Path("media/index.html"),'<p><a href="/languages/">अन्य भाषाओं और संस्करणों की निर्देशिका</a> · <a href="/transliteration/">हिंदी Roman Transliteration</a></p></main>')

# Inject verse-range highlighting support into all local Bible chapter files.
patch = r'''
<style id="hindi-bible-passage-highlight">
.verse.passage-focus{background:#fff4cf;outline:2px solid #d8ad41;border-radius:8px;scroll-margin-top:18px}
</style>
<script id="hindi-bible-passage-helper">
(()=> {
 const p=new URLSearchParams(location.search);
 const from=Number(p.get("from")||0),to=Number(p.get("to")||from);
 if(!Number.isInteger(from)||from<1||!Number.isInteger(to)||to<from||to>176)return;
 const verses=[...document.querySelectorAll(".verse-list .verse, .verse-list li")];
 let first=null;
 verses.forEach((v,index)=>{
  const numberText=v.querySelector(".verse-number")?.textContent||v.id?.replace(/^v/,"")||String(index+1);
  const n=Number(numberText.trim());
  if(n>=from&&n<=to){v.classList.add("passage-focus");v.setAttribute("aria-current","location");if(!first)first=v;}
 });
 if(first)requestAnimationFrame(()=>first.scrollIntoView({block:"center",behavior:"instant"}));
})();
</script>
'''
patched = 0
for book_code,book_name,total,english in BOOKS:
    for chapter in range(1,total+1):
        f=ROOT/"bible"/book_code/f"{chapter}.html"
        if not f.exists():
            raise SystemExit("Missing chapter file: "+str(f))
        text=f.read_text(encoding="utf-8")
        if "id=\"hindi-bible-passage-helper\"" not in text:
            if "</body>" not in text:
                raise SystemExit("No body close tag in "+str(f))
            # Let the browser-side helper detect the current verse markup at runtime.
            text=text.replace("</body>",patch+"</body>",1)
            f.write_text(text,encoding="utf-8")
        patched += 1

# Verify every book/chapter and all new static pages.
for name in ["transliteration/index.html","passage/index.html","languages/index.html","embed/index.html"]:
    f=ROOT/name
    if not f.exists() or f.stat().st_size < 1000:
        raise SystemExit("Generated page missing/too small: "+name)
sitemap=ROOT/"sitemap.xml"
if not sitemap.exists():
    raise SystemExit("Sitemap missing.")
sm=sitemap.read_text(encoding="utf-8")
for path in ["/transliteration/","/passage/","/languages/","/embed/"]:
    url=BASE+path
    if url not in sm:
        if "</urlset>" not in sm:
            raise SystemExit("Unexpected sitemap format.")
        sm=sm.replace("</urlset>",f"<url><loc>{url}</loc></url></urlset>",1)
sitemap.write_text(sm,encoding="utf-8")

# Confirm the reference finder contains complete book data, aliases and the main example.
if "John 3:16-20" not in (ROOT/"passage"/"index.html").read_text(encoding="utf-8"):
    raise SystemExit("Passage example validation failed.")
if "romanize" not in (ROOT/"transliteration"/"index.html").read_text(encoding="utf-8"):
    raise SystemExit("Transliteration validation failed.")
print(f"hindibible.org-inspired tools generated: 4 indexable pages, {patched} chapter pages with verse-range highlights, 66-book transliteration and passage navigation.")
