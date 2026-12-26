#!/usr/bin/env python3
"""Create a private, local-first, shareable Hindi Bible chapter playlist builder."""
from pathlib import Path
import json
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
site = "https://hindi-bible.pages.dev"
path = root / "playlists" / "index.html"
path.parent.mkdir(parents=True, exist_ok=True)

books = [
("01","उत्पत्ति",50),("02","निर्गमन",40),("03","लैव्यव्यवस्था",27),("04","गिनती",36),("05","व्यवस्थाविवरण",34),
("06","यहोशू",24),("07","न्यायियों",21),("08","रूत",4),("09","1 शमूएल",31),("10","2 शमूएल",24),
("11","1 राजा",22),("12","2 राजा",25),("13","1 इतिहास",29),("14","2 इतिहास",36),("15","एज्रा",10),
("16","नहेमायाह",13),("17","एस्तेर",10),("18","अय्यूब",42),("19","भजन संहिता",150),("20","नीतिवचन",31),
("21","सभोपदेशक",12),("22","श्रेष्ठगीत",8),("23","यशायाह",66),("24","यिर्मयाह",52),("25","विलापगीत",5),
("26","यहेजकेल",48),("27","दानिय्येल",12),("28","होशे",14),("29","योएल",3),("30","आमोस",9),
("31","ओबद्दाह",1),("32","योना",4),("33","मीका",7),("34","नहूम",3),("35","हबक्कूक",3),
("36","सपन्याह",3),("37","हाग्गै",2),("38","जकर्याह",14),("39","मलाकी",4),
("40","मत्ती",28),("41","मरकुस",16),("42","लूका",24),("43","यूहन्ना",21),("44","प्रेरितों के काम",28),
("45","रोमियो",16),("46","1 कुरिन्थियों",16),("47","2 कुरिन्थियों",13),("48","गलातियों",6),("49","इफिसियों",6),
("50","फिलिप्पियों",4),("51","कुलुस्सियों",4),("52","1 थिस्सलुनीकियों",5),("53","2 थिस्सलुनीकियों",3),
("54","1 तीमुथियुस",6),("55","2 तीमुथियुस",4),("56","तीतुस",3),("57","फिलेमोन",1),
("58","इब्रानियों",13),("59","याकूब",5),("60","1 पतरस",5),("61","2 पतरस",3),("62","1 यूहन्ना",5),
("63","2 यूहन्ना",1),("64","3 यूहन्ना",1),("65","यहूदा",1),("66","प्रकाशित वाक्य",22)
]
book_options = "".join(f'<option value="{code}" data-chapters="{count}">{name}</option>' for code,name,count in books)
book_data = json.dumps({code:{"name":name,"chapters":count} for code,name,count in books},ensure_ascii=False)
desc = "अपनी पसंद के हिंदी बाइबिल अध्यायों की पठन सूची बनाएं, इसी ब्राउज़र में सहेजें और shareable link से परिवार या मित्रों के साथ साझा करें।"
html = f'''<!doctype html>
<html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>हिंदी बाइबिल पठन प्लेलिस्ट बनाएं | अध्याय संग्रह</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{site}/playlists/">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="पवित्र बाइबिल — हिंदी">
<meta property="og:title" content="हिंदी बाइबिल पठन प्लेलिस्ट बनाएं">
<meta property="og:description" content="{desc}"><meta property="og:url" content="{site}/playlists/">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebApplication","name":"हिंदी बाइबिल पठन प्लेलिस्ट","applicationCategory":"EducationApplication","operatingSystem":"Any","isAccessibleForFree":true,"inLanguage":"hi","url":"{site}/playlists/"}}</script>
<style>
:root{{--ink:#172234;--muted:#58687d;--line:#dce4ee;--soft:#f4f7fb;--blue:#174ea6;--green:#176b45}}
*{{box-sizing:border-box}}body{{margin:0;background:#f6f8fb;color:var(--ink);font:16px/1.7 system-ui,-apple-system,'Noto Sans Devanagari',sans-serif}}
main{{width:min(100% - 28px,900px);margin:0 auto;padding:24px 0 42px}}
.crumb{{color:var(--muted);font-size:.92rem}}.crumb a{{color:var(--blue)}}
.hero,.panel{{background:white;border:1px solid var(--line);border-radius:18px;padding:22px;margin:16px 0}}
.hero{{background:linear-gradient(130deg,#edf4ff,#fff)}}h1{{font-size:clamp(1.8rem,5vw,2.5rem);line-height:1.25;margin:.2rem 0 .7rem}}h2{{font-size:1.3rem;margin:.1rem 0 .7rem}}
p{{margin:.4rem 0 .75rem}}.muted{{color:var(--muted)}}
label{{display:block;font-weight:650;margin:8px 0 4px}}
select,input,button{{font:inherit}}select{{width:100%;padding:11px 12px;border:1px solid #c8d4e3;border-radius:10px;background:#fff;color:var(--ink);min-height:46px}}
.controls{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}.actions{{display:flex;flex-wrap:wrap;gap:9px;margin-top:14px}}
button,.btn{{border:0;background:var(--blue);color:white;border-radius:10px;padding:10px 15px;font-weight:650;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;justify-content:center}}
button.secondary,.btn.secondary{{background:#edf2fa;color:#1d365c;border:1px solid #d5dfec}}
button.danger{{background:#fff0f0;color:#8f2727;border:1px solid #f1cccc}}
button:disabled{{opacity:.5;cursor:not-allowed}}
ul#playlist{{list-style:none;padding:0;margin:12px 0}}#playlist li{{display:flex;align-items:center;justify-content:space-between;gap:12px;background:var(--soft);border:1px solid var(--line);padding:11px 12px;border-radius:12px;margin:8px 0}}
.item-title{{font-weight:650}}.item-actions{{display:flex;gap:5px;flex-wrap:wrap}}.item-actions button{{padding:5px 9px;font-size:.9rem}}
#status{{min-height:1.6em;color:var(--green);font-weight:600}}
.note{{background:#f0f5fc;border-left:4px solid #86a7d7;padding:12px 15px;border-radius:8px;margin:16px 0}}
.site-footer{{border-top:1px solid var(--line);margin-top:28px;padding-top:18px;color:var(--muted)}}
@media(max-width:600px){{.controls{{grid-template-columns:1fr}}.hero,.panel{{padding:17px}}#playlist li{{align-items:flex-start;flex-direction:column}}}}
</style></head><body>
<main>
<p class="crumb"><a href="/">मुख्य पृष्ठ</a> / <a href="/media/">मीडिया संसाधन</a> / मेरी पठन प्लेलिस्ट</p>
<section class="hero">
<p class="muted">अपनी बाइबिल पढ़ाई को व्यवस्थित करें</p>
<h1>अपनी हिंदी बाइबिल पठन प्लेलिस्ट बनाएं</h1>
<p>अपनी पसंद के अध्याय चुनें—जैसे प्रार्थना, यीशु का जीवन, परिवार या आशा। सूची इसी डिवाइस पर सहेजी जाती है। shareable link भेजकर वही अध्याय-संग्रह दूसरों के साथ साझा करें।</p>
</section>
<section class="panel" aria-labelledby="add-heading">
<h2 id="add-heading">अध्याय जोड़ें</h2>
<div class="controls">
<div><label for="book">बाइबिल की पुस्तक</label><select id="book">{book_options}</select></div>
<div><label for="chapter">अध्याय</label><select id="chapter"></select></div>
</div>
<div class="actions"><button id="add">प्लेलिस्ट में जोड़ें</button><a class="btn secondary" href="/search/">वचन खोजें</a></div>
</section>
<section class="panel" aria-labelledby="list-heading">
<h2 id="list-heading">आपकी पठन सूची <span id="count" class="muted">(0)</span></h2>
<p class="muted">अध्याय को ऊपर/नीचे करें या हटाएँ। अधिकतम 40 अध्याय जोड़ सकते हैं।</p>
<ul id="playlist" aria-live="polite"></ul>
<p id="empty" class="muted">अभी कोई अध्याय नहीं जोड़ा गया है। ऊपर से पुस्तक और अध्याय चुनें।</p>
<div class="actions">
<button id="share">प्लेलिस्ट लिंक साझा करें</button>
<button id="copy" class="secondary">लिंक कॉपी करें</button>
<button id="clear" class="danger">सूची साफ़ करें</button>
</div>
<p id="status" role="status" aria-live="polite"></p>
</section>
<div class="note"><strong>गोपनीयता:</strong> आपकी सूची इस ब्राउज़र में local storage में सहेजी जाती है। कोई account या server database नहीं है। साझा लिंक में केवल पुस्तक और अध्याय के codes शामिल होते हैं।</div>
<section class="panel">
<h2>प्लेलिस्ट कैसे साझा होगी?</h2>
<p>“प्लेलिस्ट लिंक साझा करें” दबाएँ। आपके फोन का share menu उपलब्ध हो तो वहीं से WhatsApp, Telegram या अन्य ऐप चुनें। साझा लिंक खोलने वाले व्यक्ति को भी वही अध्याय सूची दिखाई देगी।</p>
<p class="muted">यह अध्याय-संग्रह है, रिकॉर्डेड ऑडियो या वीडियो प्लेलिस्ट नहीं। मीडिया सामग्री के लिए <a href="/media/">हिंदी ऑडियो और वीडियो संसाधन</a> खोलें।</p>
</section>
</main>
<script>
(() => {{
const books = {book_data};
const storageKey = "hindiBibleReadingPlaylistV1";
const bookSelect = document.getElementById("book");
const chapterSelect = document.getElementById("chapter");
const listEl = document.getElementById("playlist");
const statusEl = document.getElementById("status");
const countEl = document.getElementById("count");
const emptyEl = document.getElementById("empty");
let items = [];
const safeRead = () => {{
  try {{ const parsed = JSON.parse(localStorage.getItem(storageKey) || "[]"); return Array.isArray(parsed) ? parsed : []; }}
  catch (_) {{ return []; }}
}};
const valid = item => item && books[item.book] && Number.isInteger(item.chapter) && item.chapter >= 1 && item.chapter <= books[item.book].chapters;
const normalize = arr => arr.filter(valid).slice(0,40);
const save = () => {{ try {{ localStorage.setItem(storageKey, JSON.stringify(items)); }} catch (_) {{ statusEl.textContent = "इस ब्राउज़र में स्थानीय सहेजना उपलब्ध नहीं है।"; }} }};
const bookName = code => books[code].name;
const linkFor = item => "/bible/" + item.book + "/" + item.chapter + ".html";
const shareUrl = () => {{
  const url = new URL(location.href);
  url.search = "";
  url.hash = "";
  url.searchParams.set("list", items.map(x => x.book + "-" + x.chapter).join(","));
  return url.toString();
}};
const refresh = () => {{
  listEl.innerHTML = "";
  items.forEach((item,index) => {{
    const li = document.createElement("li");
    const title = document.createElement("a");
    title.className = "item-title";
    title.href = linkFor(item);
    title.textContent = bookName(item.book) + " " + item.chapter + " पढ़ें";
    const buttons = document.createElement("div");
    buttons.className = "item-actions";
    const makeButton = (label,action,disabled=false,style="secondary") => {{
      const b = document.createElement("button");
      b.type="button"; b.className=style; b.textContent=label; b.disabled=disabled;
      b.addEventListener("click",action); return b;
    }};
    buttons.append(
      makeButton("↑",()=>move(index,-1),index===0),
      makeButton("↓",()=>move(index,1),index===items.length-1),
      makeButton("हटाएँ",()=>removeAt(index),false,"danger")
    );
    li.append(title,buttons); listEl.append(li);
  }});
  countEl.textContent = "(" + items.length + ")";
  emptyEl.hidden = items.length > 0;
  save();
}};
const addItem = item => {{
  if (!valid(item)) return;
  if (items.some(x=>x.book===item.book && x.chapter===item.chapter)) {{
    statusEl.textContent = "यह अध्याय सूची में पहले से है।"; return;
  }}
  if(items.length>=40) {{ statusEl.textContent="एक सूची में अधिकतम 40 अध्याय रख सकते हैं।"; return; }}
  items.push(item); refresh(); statusEl.textContent="अध्याय सूची में जोड़ दिया गया।";
}};
const removeAt = i => {{ items.splice(i,1); refresh(); statusEl.textContent="अध्याय हटा दिया गया।"; }};
const move = (i,delta) => {{
  const j=i+delta; if(j<0 || j>=items.length) return;
  [items[i],items[j]]=[items[j],items[i]]; refresh(); statusEl.textContent="सूची का क्रम बदल दिया गया।";
}};
const loadChapters = () => {{
  const code=bookSelect.value, total=books[code].chapters;
  chapterSelect.innerHTML="";
  for(let i=1;i<=total;i++) {{
    const op=document.createElement("option"); op.value=String(i); op.textContent="अध्याय "+i; chapterSelect.append(op);
  }}
}};
const fromUrl = () => {{
  const params=new URLSearchParams(location.search);
  const encoded=params.get("list");
  if(!encoded) return null;
  const decoded=encoded.split(",").map(part=>{{
    const m=/^([0-9]{{2}})-([0-9]{{1,3}})$/.exec(part);
    return m ? {{book:m[1],chapter:Number(m[2])}} : null;
  }}).filter(valid);
  return decoded.length ? normalize(decoded) : null;
}};
document.getElementById("add").addEventListener("click",()=>addItem({{book:bookSelect.value,chapter:Number(chapterSelect.value)}}));
document.getElementById("clear").addEventListener("click",()=>{{ items=[]; refresh(); statusEl.textContent="आपकी पठन सूची साफ़ कर दी गई।"; }});
document.getElementById("copy").addEventListener("click",async()=>{{
  if(!items.length) {{ statusEl.textContent="पहले कम से कम एक अध्याय जोड़ें।"; return; }}
  const url=shareUrl();
  try {{ await navigator.clipboard.writeText(url); statusEl.textContent="साझा लिंक कॉपी हो गया।"; }}
  catch (_) {{ statusEl.textContent=url; }}
}});
document.getElementById("share").addEventListener("click",async()=>{{
  if(!items.length) {{ statusEl.textContent="पहले कम से कम एक अध्याय जोड़ें।"; return; }}
  const url=shareUrl();
  if(navigator.share) {{
    try {{ await navigator.share({{title:"मेरी हिंदी बाइबिल पठन सूची",text:"इस पठन सूची को खोलें:",url}}); statusEl.textContent="Share menu खोला गया।"; }}
    catch(err) {{ if(err && err.name!=="AbortError") statusEl.textContent="लिंक कॉपी करें या फिर कोशिश करें।"; }}
  }} else {{
    try {{ await navigator.clipboard.writeText(url); statusEl.textContent="साझा लिंक कॉपी हो गया।"; }}
    catch (_) {{ statusEl.textContent=url; }}
  }}
}});
bookSelect.addEventListener("change",loadChapters);
loadChapters();
items = fromUrl() || normalize(safeRead());
refresh();
}})();
</script>
</body></html>
'''
path.write_text(html,encoding="utf-8")

# Add a discovery link to the multimedia hub.
media = root/"media"/"index.html"
if media.exists():
    text = media.read_text(encoding="utf-8")
    if 'href="/playlists/"' not in text:
        marker = '<h2>ऑडियो, रेडियो और वीडियो</h2>'
        insert = '<section class="card"><h2>अपनी अध्याय-पठन प्लेलिस्ट बनाएं</h2><p>पसंद के अध्याय चुनें, सूची सहेजें और shareable link से भेजें।</p><p><a class="link" href="/playlists/">पठन प्लेलिस्ट बनाएं →</a></p></section>'
        text = text.replace(marker,insert+marker,1)
        media.write_text(text,encoding="utf-8")

# Add the new indexable URL to the sitemap.
sitemap = root/"sitemap.xml"
sm = sitemap.read_text(encoding="utf-8")
url = site+"/playlists/"
if url not in sm:
    sm = sm.replace("</urlset>", f"<url><loc>{url}</loc></url></urlset>",1)
sitemap.write_text(sm,encoding="utf-8")

# Add a small homepage link while preserving all existing content.
home = root/"index.html"
s = home.read_text(encoding="utf-8")
if 'href="/playlists/"' not in s and "</body>" in s:
    s=s.replace("</body>",'<p><a href="/playlists/">अपनी बाइबिल अध्याय-पठन प्लेलिस्ट बनाएं →</a></p></body>',1)
    home.write_text(s,encoding="utf-8")

# Sanity-check coverage of the chapter index.
if sum(item[2] for item in books) != 1189 or len(books)!=66:
    raise SystemExit("Bible book/chapter data validation failed")
if not path.exists() or path.stat().st_size < 8000:
    raise SystemExit("Playlist page generation failed")
print("Shareable Bible reading playlist added: 66 books, 1,189 chapters, local save and URL sharing.")
