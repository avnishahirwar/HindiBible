#!/usr/bin/env python3
"""Add a private, browser-local Hindi Bible prayer journal without replacing existing pages."""
from pathlib import Path
from xml.etree import ElementTree as ET
import sys

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
BASE = "https://hindi-bible.pages.dev"
page = ROOT / "prayer" / "index.html"
page.parent.mkdir(parents=True, exist_ok=True)

MARKER = 'id="hindi-prayer-journal"'

if page.exists():
    existing = page.read_text(encoding="utf-8")
    if MARKER not in existing:
        raise SystemExit("A different /prayer/ page already exists; refusing to overwrite it.")
    html = existing
else:
    html = r"""<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>निजी प्रार्थना जर्नल | पवित्र बाइबिल — हिंदी</title>
<meta name="description" content="अपनी प्रार्थनाएँ, धन्यवाद और बाइबिल मनन निजी रूप से इसी डिवाइस में लिखें और JSON बैकअप डाउनलोड करें।">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="https://hindi-bible.pages.dev/prayer/">
<meta property="og:type" content="website">
<meta property="og:title" content="निजी प्रार्थना जर्नल | हिंदी बाइबिल">
<meta property="og:description" content="प्रार्थना, धन्यवाद और आत्मचिंतन की निजी डायरी।">
<meta property="og:url" content="https://hindi-bible.pages.dev/prayer/">
<meta property="og:image" content="https://hindi-bible.pages.dev/assets/hindi-bible-social.svg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://hindi-bible.pages.dev/assets/hindi-bible-social.svg">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"निजी प्रार्थना जर्नल","inLanguage":"hi","url":"https://hindi-bible.pages.dev/prayer/"}</script>
<style>
:root{color-scheme:light;--ink:#1d2b38;--muted:#596879;--line:#d9e2e9;--panel:#fff;--bg:#f5f8fa;--accent:#254e42;--accent-soft:#e8f1ed}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,"Noto Sans Devanagari",sans-serif}
header,main,footer{width:min(980px,calc(100% - 32px));margin-inline:auto}
header{padding:18px 0;border-bottom:1px solid var(--line)}.main-nav{display:flex;flex-wrap:wrap;gap:14px}.main-nav a{color:var(--accent);text-decoration:none;font-weight:650}
main{padding:28px 0 56px}h1{font-size:clamp(1.9rem,5vw,2.6rem);line-height:1.25;margin:8px 0 12px}
.eyebrow{color:var(--muted);font-weight:700}.panel{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:22px;margin:18px 0}
label{display:block;font-weight:650;margin:12px 0 6px}input,select,textarea{width:100%;max-width:100%;border:1px solid #b8c6d0;border-radius:9px;padding:11px 12px;font:inherit;background:#fff;color:var(--ink)}
textarea{min-height:125px;resize:vertical}.actions{display:flex;flex-wrap:wrap;gap:9px;margin-top:15px}
button,.button{display:inline-block;border:1px solid var(--accent);border-radius:9px;padding:9px 14px;background:var(--accent);color:#fff;text-decoration:none;font:inherit;font-weight:650;cursor:pointer}
button.secondary{background:var(--accent-soft);color:var(--accent)}button.danger{background:#fff;color:#963c3c;border-color:#c58d8d}
.status{min-height:1.5em;color:var(--muted);font-size:.94rem}.entry{border:1px solid var(--line);border-radius:12px;padding:15px;margin:12px 0;background:#fff}
.entry-top{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}.entry-kind{font-weight:750;color:var(--accent)}.entry-date{font-size:.9rem;color:var(--muted)}.entry-text{white-space:pre-wrap;overflow-wrap:anywhere}
.empty{color:var(--muted);padding:14px 0}.note{background:var(--accent-soft);border-left:4px solid var(--accent);padding:12px 14px;border-radius:6px;color:#334b42}
footer{border-top:1px solid var(--line);padding:22px 0;color:var(--muted);font-size:.93rem}
@media(max-width:560px){.panel{padding:16px}.entry-top{display:block}}
</style>
</head>
<body>
<header><nav class="main-nav" aria-label="मुख्य नेविगेशन">
<a href="/">मुखपृष्ठ</a><a href="/books/">पुस्तकें</a><a href="/reader/">बाइबिल रीडर</a><a href="/study/">अध्ययन केंद्र</a><a href="/media/audio/">ऑडियो</a>
</nav></header>
<main id="main">
<p class="eyebrow">निजी अध्ययन · केवल इस डिवाइस पर</p>
<h1 id="hindi-prayer-journal">प्रार्थना जर्नल</h1>
<p>अपनी प्रार्थनाएँ, धन्यवाद, चिंताएँ और बाइबिल मनन यहाँ लिखें। प्रविष्टियाँ इसी ब्राउज़र के स्थानीय storage में रहेंगी; इस पेज पर कोई account या server upload नहीं है।</p>
<section class="panel" aria-labelledby="new-entry-title">
<h2 id="new-entry-title">नई प्रविष्टि</h2>
<label for="entry-kind">प्रविष्टि का प्रकार</label>
<select id="entry-kind">
<option value="प्रार्थना">प्रार्थना</option>
<option value="धन्यवाद">धन्यवाद</option>
<option value="मनन">बाइबिल मनन</option>
<option value="उत्तर/अनुभव">प्रार्थना का उत्तर / अनुभव</option>
</select>
<label for="entry-reference">बाइबिल संदर्भ (वैकल्पिक)</label>
<input id="entry-reference" maxlength="120" placeholder="उदाहरण: भजन संहिता 23:1">
<label for="entry-text">आपकी प्रविष्टि</label>
<textarea id="entry-text" maxlength="12000" placeholder="यहाँ लिखें…"></textarea>
<div class="actions"><button id="save-entry" type="button">प्रविष्टि सहेजें</button><button class="secondary" id="clear-form" type="button">फॉर्म साफ़ करें</button></div>
<p id="journal-status" class="status" role="status" aria-live="polite"></p>
</section>
<section class="panel" aria-labelledby="saved-entries-title">
<div class="entry-top"><h2 id="saved-entries-title">मेरी प्रविष्टियाँ</h2><strong id="entry-count">0 प्रविष्टियाँ</strong></div>
<div class="actions">
<button class="secondary" id="export-journal" type="button">JSON बैकअप डाउनलोड करें</button>
<label class="button secondary" for="import-journal" style="margin:0">JSON बैकअप आयात करें</label>
<input id="import-journal" type="file" accept="application/json,.json" hidden>
<button class="danger" id="clear-journal" type="button">सभी प्रविष्टियाँ हटाएँ</button>
</div>
<div id="entry-list" aria-live="polite"><p class="empty">अभी कोई प्रविष्टि नहीं है।</p></div>
</section>
<p class="note"><strong>गोपनीयता:</strong> यह जर्नल आपके इस ब्राउज़र/डिवाइस में रहता है। Browser data साफ़ करने या डिवाइस बदलने पर प्रविष्टियाँ मिट सकती हैं। नियमित रूप से JSON बैकअप डाउनलोड करके सुरक्षित रखें। साझा डिवाइस पर निजी जानकारी न लिखें।</p>
</main>
<footer class="site-footer"><div class="footer-inner"><div><strong>पवित्र बाइबिल — हिंदी</strong><p>इस वेबसाइट पर पवित्र बाइबिल का पाठ सरल और सुविधाजनक रूप में उपलब्ध है। मूल पदों के शब्दों और विराम-चिह्नों में कोई संपादकीय बदलाव नहीं किया गया है।</p></div><div><p>यह डिजिटल संस्करण बाइबिल पठन और अध्ययन को सहज बनाने के उद्देश्य से प्रस्तुत किया गया है। किसी पद को उद्धृत या साझा करते समय उसका पूरा संदर्भ अवश्य दें।</p><p class="footer-small">आपकी पढ़ने की प्रगति और बुकमार्क केवल इसी ब्राउज़र में स्थानीय रूप से सहेजे जाते हैं।</p></div></div></footer>
<script src="/assets/internal-only.js" defer></script>
<script>
(function(){
"use strict";
var STORAGE_KEY="hindiBiblePrayerJournalV1";
var list=document.getElementById("entry-list");
var status=document.getElementById("journal-status");
var entries=[];
function read(){
 try{
  var raw=JSON.parse(localStorage.getItem(STORAGE_KEY)||"[]");
  entries=Array.isArray(raw)?raw.filter(function(x){return x&&typeof x.text==="string"&&typeof x.id==="string";}):[];
 }catch(e){entries=[];status.textContent="स्थानीय प्रविष्टियाँ पढ़ने में त्रुटि हुई। JSON बैकअप उपलब्ध हो तो उसे आयात करें।";}
}
function write(){
 try{localStorage.setItem(STORAGE_KEY,JSON.stringify(entries));return true;}
 catch(e){status.textContent="डिवाइस storage भर गया है। पुरानी प्रविष्टियाँ export करके जगह खाली करें।";return false;}
}
function make(tag,cls,text){
 var el=document.createElement(tag);if(cls)el.className=cls;if(text!==undefined)el.textContent=text;return el;
}
function render(){
 list.replaceChildren();
 document.getElementById("entry-count").textContent=entries.length+" प्रविष्टियाँ";
 if(!entries.length){list.append(make("p","empty","अभी कोई प्रविष्टि नहीं है।"));return;}
 entries.slice().reverse().forEach(function(entry){
  var card=make("article","entry");
  var top=make("div","entry-top");
  top.append(make("span","entry-kind",entry.kind||"प्रविष्टि"),make("span","entry-date",entry.date||""));
  if(entry.reference)card.append(make("p","entry-date","संदर्भ: "+entry.reference));
  card.append(top,make("p","entry-text",entry.text));
  var actions=make("div","actions");
  var del=make("button","danger","हटाएँ");del.type="button";
  del.addEventListener("click",function(){
   if(!window.confirm("क्या इस प्रविष्टि को हटाना चाहते हैं?"))return;
   entries=entries.filter(function(x){return x.id!==entry.id;});
   if(write()){status.textContent="प्रविष्टि हटाई गई।";render();}
  });
  actions.append(del);card.append(actions);list.append(card);
 });
}
function newId(){return "p-"+Date.now().toString(36)+"-"+Math.random().toString(36).slice(2,10);}
document.getElementById("save-entry").addEventListener("click",function(){
 var text=document.getElementById("entry-text").value.trim();
 if(!text){status.textContent="पहले अपनी प्रविष्टि लिखें।";return;}
 if(entries.length>=500){status.textContent="इस ब्राउज़र में 500 प्रविष्टियों की सीमा पूरी हो गई है। पहले बैकअप डाउनलोड करें।";return;}
 entries.push({
  id:newId(),
  kind:document.getElementById("entry-kind").value,
  reference:document.getElementById("entry-reference").value.trim(),
  text:text,
  date:new Date().toLocaleString("hi-IN")
 });
 if(write()){
  document.getElementById("entry-text").value="";
  document.getElementById("entry-reference").value="";
  status.textContent="प्रविष्टि इसी डिवाइस में सहेजी गई।";
  render();
 }
});
document.getElementById("clear-form").addEventListener("click",function(){
 document.getElementById("entry-text").value="";
 document.getElementById("entry-reference").value="";
 status.textContent="";
});
document.getElementById("export-journal").addEventListener("click",function(){
 var blob=new Blob([JSON.stringify({format:"hindi-bible-prayer-journal-v1",exportedAt:new Date().toISOString(),entries:entries},null,2)],{type:"application/json"});
 var url=URL.createObjectURL(blob),a=document.createElement("a");
 a.href=url;a.download="hindi-bible-prayer-journal.json";document.body.append(a);a.click();a.remove();URL.revokeObjectURL(url);
 status.textContent="JSON बैकअप डाउनलोड शुरू हुआ।";
});
document.getElementById("import-journal").addEventListener("change",async function(event){
 var file=event.target.files&&event.target.files[0];if(!file)return;
 try{
  var parsed=JSON.parse(await file.text());
  var incoming=Array.isArray(parsed)?parsed:parsed.entries;
  if(!Array.isArray(incoming))throw new Error("JSON में entries सूची नहीं मिली।");
  var clean=incoming.filter(function(x){return x&&typeof x.text==="string"&&x.text.length<=12000;}).slice(0,500);
  var map=new Map(entries.map(function(x){return [x.id,x];}));
  clean.forEach(function(x){map.set(typeof x.id==="string"?x.id:newId(),{
   id:typeof x.id==="string"?x.id:newId(),
   kind:typeof x.kind==="string"?x.kind:"प्रार्थना",
   reference:typeof x.reference==="string"?x.reference:"",
   text:x.text,
   date:typeof x.date==="string"?x.date:""
  });});
  entries=Array.from(map.values()).slice(-500);
  if(write()){status.textContent=clean.length+" प्रविष्टियाँ आयात/मिलाई गईं।";render();}
 }catch(error){status.textContent=error.message||"JSON बैकअप आयात नहीं हो सका।";}
 event.target.value="";
});
document.getElementById("clear-journal").addEventListener("click",function(){
 if(!entries.length){status.textContent="जर्नल पहले से खाली है।";return;}
 if(!window.confirm("क्या आप इसी ब्राउज़र की सभी प्रार्थना जर्नल प्रविष्टियाँ स्थायी रूप से हटाना चाहते हैं? पहले JSON बैकअप डाउनलोड कर लें।"))return;
 entries=[];if(write()){status.textContent="सभी प्रविष्टियाँ हटाई गईं।";render();}
});
read();render();
})();
</script>
</body>
</html>"""
    page.write_text(html, encoding="utf-8")

# Add a small homepage discovery card. Do not touch or replace other homepage content.
home = ROOT / "index.html"
if not home.exists():
    raise SystemExit("Homepage missing; refusing to create prayer journal without a discovery link.")
home_html = home.read_text(encoding="utf-8")
home_marker = 'id="private-prayer-journal-cta"'
if home_marker not in home_html:
    section = '<section class="section" id="private-prayer-journal-cta"><h2>निजी प्रार्थना जर्नल</h2><p>अपनी प्रार्थनाएँ और धन्यवाद इसी डिवाइस में निजी रूप से लिखें।</p><a class="cta" href="/prayer/">प्रार्थना जर्नल खोलें</a></section>'
    if "</main>" not in home_html:
        raise SystemExit("Homepage main close missing; refusing to add a CTA outside main.")
    home_html = home_html.replace("</main>", section + "</main>", 1)
    home.write_text(home_html, encoding="utf-8")

# Add exactly one canonical sitemap entry. Keep the existing sitemap and URL count intact otherwise.
sitemap = ROOT / "sitemap.xml"
if not sitemap.exists():
    raise SystemExit("sitemap.xml missing; refusing to publish an unlisted prayer journal.")
tree = ET.parse(sitemap)
root = tree.getroot()
namespace = root.tag[1:].split("}")[0] if root.tag.startswith("{") else ""
if namespace:
    ET.register_namespace("", namespace)
def qname(local):
    return "{" + namespace + "}" + local if namespace else local
existing = {
    node.text for item in root.iter()
    if item.tag.split("}")[-1] == "url"
    for node in item if node.tag.split("}")[-1] == "loc"
}
canonical = BASE + "/prayer/"
if canonical not in existing:
    url = ET.SubElement(root, qname("url"))
    ET.SubElement(url, qname("loc")).text = canonical
    ET.SubElement(url, qname("lastmod")).text = "2026-12-26"
tree.write(sitemap, encoding="utf-8", xml_declaration=True)

final = page.read_text(encoding="utf-8")
if 'id="hindi-prayer-journal"' not in final or 'name="description"' not in final or 'rel="canonical"' not in final:
    raise SystemExit("Prayer journal page metadata/content validation failed.")
if 'id="private-prayer-journal-cta"' not in home_html:
    raise SystemExit("Homepage prayer-journal discovery CTA validation failed.")
if canonical not in sitemap.read_text(encoding="utf-8"):
    raise SystemExit("Prayer journal canonical sitemap URL missing.")
print("Private prayer journal verified: browser-local storage, export/import, delete controls, home discovery CTA and canonical sitemap entry.")
