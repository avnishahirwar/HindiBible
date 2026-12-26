#!/usr/bin/env python3
"""Add original, browser-local Bible reading and study tools to the static Hindi Bible site."""
from pathlib import Path
from datetime import date
from html import escape
from xml.etree import ElementTree as ET
import json, re, zipfile

ROOT = Path(__import__("sys").argv[1] if len(__import__("sys").argv) > 1 else "dist")
BASE = "https://hindi-bible.pages.dev"
TODAY = date.today().isoformat()

def write_page(rel, title, description, content):
    path = ROOT / rel / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    canonical = f"{BASE}/{rel}/"
    doc = f"""<!doctype html>
<html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description, quote=True)}">
<link rel="canonical" href="{canonical}"><meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:locale" content="hi_IN">
<meta property="og:title" content="{escape(title, quote=True)}"><meta property="og:description" content="{escape(description, quote=True)}">
<meta property="og:url" content="{canonical}"><meta name="twitter:card" content="summary">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"WebPage","name":title,"description":description,"inLanguage":"hi","url":canonical}, ensure_ascii=False)}</script>
<style>
:root{{--hb-primary:#245b4a;--hb-bg:#f6f8f6;--hb-line:#dce5df;--hb-ink:#20312a}}
.hb-wrap{{max-width:960px;margin:0 auto;padding:24px 16px 56px;color:var(--hb-ink);font-family:system-ui,sans-serif;line-height:1.75}}
.hb-hero{{padding:26px;border-radius:20px;background:linear-gradient(135deg,#e8f2ec,#f7f4e9);border:1px solid var(--hb-line)}}
.hb-hero h1{{margin:0 0 8px;font-size:clamp(1.7rem,4vw,2.4rem)}}
.hb-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin:20px 0}}
.hb-card{{background:white;border:1px solid var(--hb-line);border-radius:16px;padding:18px}}
.hb-card h2,.hb-card h3{{margin-top:0}}
.hb-btn,.hb-linkbtn{{display:inline-block;background:var(--hb-primary);color:white!important;padding:9px 14px;border:0;border-radius:10px;text-decoration:none;font:inherit;cursor:pointer}}
.hb-soft{{background:#eef4ef;color:var(--hb-primary)!important}}
.hb-small{{font-size:.92rem;color:#52645a}}
.hb-item{{padding:15px 0;border-bottom:1px solid var(--hb-line)}}
.hb-item p{{margin:5px 0}}
.hb-field{{box-sizing:border-box;width:100%;padding:12px;border:1px solid #b8c8bd;border-radius:10px;font:inherit;background:white}}
.hb-nav{{display:flex;gap:8px;flex-wrap:wrap;margin:16px 0}}
.hb-nav a{{border:1px solid var(--hb-line);border-radius:99px;padding:7px 12px;text-decoration:none;color:var(--hb-primary);background:white}}
.hb-progress{{height:9px;border-radius:9px;background:#e6ece7;overflow:hidden}}.hb-progress span{{display:block;height:100%;background:var(--hb-primary)}}
@media(max-width:560px){{.hb-wrap{{padding:14px 12px 40px}}.hb-hero{{padding:20px}}}}
</style></head><body>
<main class="hb-wrap">
<div class="hb-nav"><a href="/">मुखपृष्ठ</a><a href="/daily/">आज का पद</a><a href="/plans/">पठन योजनाएँ</a><a href="/stories/">बाइबल की कहानियाँ</a><a href="/prayer/">प्रार्थना जर्नल</a><a href="/topics/">विषयवार अध्ययन</a><a href="/search/">खोज</a></div>
{content}
<p class="hb-small">आपकी निजी गतिविधियाँ इस ब्राउज़र में ही सहेजी जाती हैं। किसी पद को साझा करते समय पुस्तक, अध्याय और पद का पूरा संदर्भ दें।</p>
</main><footer class="site-footer"><div class="footer-inner"><div><strong>पवित्र बाइबिल — हिंदी</strong><p>इस वेबसाइट पर पवित्र बाइबिल का पाठ सरल और सुविधाजनक रूप में उपलब्ध है। मूल पदों के शब्दों और विराम-चिह्नों में कोई संपादकीय बदलाव नहीं किया गया है।</p></div><div><p>यह डिजिटल संस्करण बाइबिल पठन और अध्ययन को सहज बनाने के उद्देश्य से प्रस्तुत किया गया है। किसी पद को उद्धृत या साझा करते समय उसका पूरा संदर्भ अवश्य दें।</p><p class="footer-small">आपकी पढ़ने की प्रगति और बुकमार्क केवल इसी ब्राउज़र में स्थानीय रूप से सहेजे जाते हैं।</p></div></div></footer></body></html>"""
    path.write_text(doc, encoding="utf-8")
    return path

daily_refs = [
    ("उत्पत्ति 1:1","01/1"),("भजन संहिता 23","19/23"),("भजन संहिता 27","19/27"),
    ("भजन संहिता 46","19/46"),("नीतिवचन 3","20/3"),("यशायाह 40","23/40"),
    ("मत्ती 5","40/5"),("मत्ती 6","40/6"),("लूका 15","42/15"),
    ("यूहन्ना 1","43/1"),("यूहन्ना 15","43/15"),("रोमियो 8","45/8"),
    ("1 कुरिन्थियों 13","46/13"),("फिलिप्पियों 4","50/4")
]
day_no = date.today().timetuple().tm_yday
daily = daily_refs[(day_no-1) % len(daily_refs)]
daily_path = f"/bible/{daily[1]}.html"
write_page("daily", "आज का बाइबल पद और दैनिक मनन | हिंदी बाइबिल",
           "हर दिन एक बाइबल संदर्भ, आत्मचिंतन का प्रश्न और प्रार्थना का समय।",
           f"""<section class="hb-hero"><p>दैनिक पठन · {TODAY}</p><h1>आज का बाइबल पद</h1>
<p>आज के लिए चुना गया संदर्भ: <strong>{escape(daily[0])}</strong></p>
<a class="hb-btn" href="{daily_path}">आज का अध्याय पढ़ें</a></section>
<div class="hb-grid"><section class="hb-card"><h2>आज का मनन</h2><p>आज पढ़े गए अंश में कौन-सी बात आपके मन को छूती है? उसे अपने दिन के किसी निर्णय या व्यवहार से जोड़कर देखें।</p></section>
<section class="hb-card"><h2>आत्मचिंतन</h2><p>आज आप किस एक छोटे कदम से प्रेम, धैर्य, क्षमा या विश्वास को अपने व्यवहार में उतार सकते हैं?</p></section>
<section class="hb-card"><h2>छोटी प्रार्थना</h2><p>हे परमेश्वर, आज पढ़े गए वचन को समझने और अपने जीवन में उतारने के लिए मुझे बुद्धि और सामर्थ्य दें। आमीन।</p></section></div>
<p class="hb-small">आज का संदर्भ हर दिन बदलता है। यह पृष्ठ अध्ययन का मार्गदर्शन देता है; पूरा संदर्भ और उसके आसपास का अध्याय अवश्य पढ़ें।</p>""")

plans = [
    ("विश्वास की नींव","परमेश्वर पर भरोसा और विश्वास के अभ्यास की सात-दिवसीय यात्रा",
     [("विश्वास का अर्थ","इब्रानियों 11"),("विश्वास और कर्म","याकूब 2"),("परमेश्वर पर भरोसा","नीतिवचन 3"),("भय के बीच विश्वास","भजन संहिता 27"),("प्रतीक्षा में धैर्य","रोमियो 8"),("आशा और भरोसा","यशायाह 40"),("विश्वास की प्रार्थना","मरकुस 9")],
     ["58/11","59/2","20/3","19/27","45/8","23/40","41/9"]),
    ("शांति और चिंता","मन की शांति और भरोसे पर सात दिन का मनन",
     [("शांति का निमंत्रण","मत्ती 11"),("चिंता और भरोसा","मत्ती 6"),("परमेश्वर हमारी शरण","भजन संहिता 46"),("मन की रक्षा","फिलिप्पियों 4"),("शांति का वरदान","यूहन्ना 14"),("धैर्य और आशा","रोमियो 12"),("शांति के लिए प्रार्थना","कुलुस्सियों 3")],
     ["40/11","40/6","19/46","50/4","43/14","45/12","51/3"]),
    ("प्रेम का जीवन","दैनिक जीवन में प्रेम, दया और क्षमा के अभ्यास",
     [("प्रेम की पहचान","1 कुरिन्थियों 13"),("एक-दूसरे से प्रेम","यूहन्ना 13"),("क्षमा का अभ्यास","मत्ती 18"),("दया और करुणा","लूका 10"),("शत्रुओं से प्रेम","मत्ती 5"),("सेवा का उदाहरण","यूहन्ना 15"),("प्रेम में स्थिर रहें","1 यूहन्ना 4")],
     ["46/13","43/13","40/18","42/10","40/5","43/15","62/4"]),
    ("प्रार्थना के सात दिन","प्रार्थना, धन्यवाद और आत्मचिंतन की यात्रा",
     [("प्रार्थना का नमूना","मत्ती 6"),("एकांत में प्रार्थना","मत्ती 6"),("धन्यवाद देना","1 थिस्सलुनीकियों 5"),("विश्वास से माँगना","मत्ती 7"),("दूसरों के लिए प्रार्थना","1 तीमुथियुस 2"),("प्रार्थना में स्थिरता","लूका 11"),("प्रार्थना और शांति","फिलिप्पियों 4")],
     ["40/6","40/6","52/5","40/7","54/2","42/11","50/4"])
]
plan_html = ['<section class="hb-hero"><p>निर्देशित अध्ययन</p><h1>सात-दिवसीय बाइबल पठन योजनाएँ</h1><p>हर दिन एक अध्याय, एक विचार और एक छोटा अभ्यास। आपकी पूरी प्रगति इसी डिवाइस में सहेजी जाएगी।</p></section>']
for ix,(name,desc,days,paths) in enumerate(plans):
    pid=f"plan-{ix+1}"
    plan_html.append(f'<section class="hb-card"><h2>{escape(name)}</h2><p>{escape(desc)}</p><div class="hb-progress"><span data-progress="{pid}" style="width:0%"></span></div><p class="hb-small" data-count="{pid}">0/7 दिन पूरे</p>')
    for j,((heading,ref),bookpath) in enumerate(zip(days,paths)):
        plan_html.append(f'<label class="hb-item" style="display:block"><input type="checkbox" data-plan="{pid}" data-day="{j+1}"> <strong>दिन {j+1}: {escape(heading)}</strong><p>{escape(ref)} · <a href="/bible/{bookpath}.html">अध्याय पढ़ें</a></p><span class="hb-small">पढ़ने के बाद इस दिन को पूरा चिह्नित करें।</span></label>')
    plan_html.append('</section>')
plan_html.append("""<script>
(()=>{const key='hb-plan-progress-v1';let state={};try{state=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){}
document.querySelectorAll('[data-plan][data-day]').forEach(el=>{const id=el.dataset.plan,day=el.dataset.day;el.checked=!!(state[id]||[]).includes(day);el.addEventListener('change',()=>{let a=new Set(state[id]||[]);el.checked?a.add(day):a.delete(day);state[id]=[...a];localStorage.setItem(key,JSON.stringify(state));refresh(id)})});
function refresh(id){let done=(state[id]||[]).length;let bar=document.querySelector('[data-progress="'+id+'"]');let count=document.querySelector('[data-count="'+id+'"]');if(bar)bar.style.width=(done/7*100)+'%';if(count)count.textContent=done+'/7 दिन पूरे'}
['plan-1','plan-2','plan-3','plan-4'].forEach(refresh)})();
</script>""")
write_page("plans","हिंदी बाइबल पठन योजनाएँ — 7 दिन के अध्ययन","विश्वास, शांति, प्रेम और प्रार्थना पर चार मौलिक सात-दिवसीय हिंदी बाइबल अध्ययन योजनाएँ।","".join(plan_html))

stories = [
("सृष्टि की कहानी","उत्पत्ति 1–2","सृष्टि-वर्णन में संसार, जीवन और मनुष्य के स्थान पर विचार करें।","/bible/01/1.html"),
("नूह और जहाज़","उत्पत्ति 6–9","नूह की कथा में आज्ञाकारिता, धैर्य और नई शुरुआत के विषय देखें।","/bible/01/6.html"),
("अब्राहम की यात्रा","उत्पत्ति 12–22","विश्वास, बुलाहट और कठिन निर्णयों के बीच भरोसे की यात्रा।","/bible/01/12.html"),
("मूसा और निर्गमन","निर्गमन 3–14","दासत्व से मुक्ति और नेतृत्व की जिम्मेदारी पर मनन करें।","/bible/02/3.html"),
("रूत की निष्ठा","रूत 1–4","निष्ठा, करुणा और परिवार के प्रति प्रतिबद्धता की कहानी।","/bible/08/1.html"),
("दाऊद और गोलियत","1 शमूएल 17","साहस और विश्वास के दृष्टिकोण से इस प्रसिद्ध घटना को पढ़ें।","/bible/09/17.html"),
("दानिय्येल की दृढ़ता","दानिय्येल 1–6","दबाव में भी अपने विश्वास और सिद्धांतों पर स्थिर रहने का अध्ययन।","/bible/27/1.html"),
("योना की बुलाहट","योना 1–4","दया, जिम्मेदारी और अपने दृष्टिकोण की जाँच के लिए योना की पुस्तक पढ़ें।","/bible/32/1.html"),
("यीशु का जन्म","लूका 1–2","आशा, विनम्रता और आनंद के संदर्भ में जन्म-वृत्तांत पढ़ें।","/bible/42/1.html"),
("अच्छा सामरी","लूका 10","पड़ोसी-प्रेम और व्यावहारिक करुणा के अर्थ पर विचार करें।","/bible/42/10.html")
]
story_html=['<section class="hb-hero"><p>कथा के माध्यम से अध्ययन</p><h1>बाइबल की प्रमुख कहानियाँ</h1><p>हर कहानी के परिचय के साथ मूल अध्याय पढ़ने का लिंक दिया गया है। अंश का पूरा संदर्भ पढ़ना न भूलें।</p></section>','<div class="hb-grid">']
for title,ref,summary,link in stories:
    story_html.append(f'<article class="hb-card"><h2>{escape(title)}</h2><p><strong>{escape(ref)}</strong></p><p>{escape(summary)}</p><a class="hb-btn" href="{link}">कहानी पढ़ें</a></article>')
story_html.append('</div>')
write_page("stories","बाइबल की 10 प्रमुख कहानियाँ हिंदी में","सृष्टि, नूह, अब्राहम, मूसा, दाऊद, दानिय्येल, योना और यीशु से जुड़ी बाइबल कहानियों के अध्ययन परिचय।","".join(story_html))

prayer_html="""<section class="hb-hero"><p>निजी अध्ययन · केवल इस डिवाइस पर</p><h1>प्रार्थना जर्नल</h1><p>अपनी प्रार्थना, धन्यवाद और आत्मचिंतन के विचार लिखें। प्रविष्टियाँ इसी ब्राउज़र में रहेंगी; साइट सर्वर पर नहीं भेजी जातीं।</p></section>
<section class="hb-card"><label for="hb-prayer">आज की प्रार्थना या विचार</label><textarea id="hb-prayer" class="hb-field" rows="5" placeholder="यहाँ लिखें..."></textarea><p><button class="hb-btn" id="hb-save">प्रविष्टि सहेजें</button> <button class="hb-btn hb-soft" id="hb-export">जर्नल डाउनलोड करें</button></p></section>
<section class="hb-card"><h2>आपकी प्रविष्टियाँ</h2><div id="hb-entries"></div></section>
<script>
(()=>{const key='hb-prayer-journal-v1',input=document.getElementById('hb-prayer'),list=document.getElementById('hb-entries');let entries=[];try{entries=JSON.parse(localStorage.getItem(key)||'[]')}catch(e){}
function render(){list.innerHTML='';if(!entries.length){list.textContent='अभी कोई प्रविष्टि नहीं है।';return}entries.slice().reverse().forEach((e,i)=>{const box=document.createElement('article');box.className='hb-item';const when=document.createElement('strong');when.textContent=e.date;const body=document.createElement('p');body.textContent=e.text;const del=document.createElement('button');del.className='hb-btn hb-soft';del.textContent='हटाएँ';del.addEventListener('click',()=>{entries.splice(entries.length-1-i,1);localStorage.setItem(key,JSON.stringify(entries));render()});box.append(when,body,del);list.append(box)})}
document.getElementById('hb-save').addEventListener('click',()=>{let text=input.value.trim();if(!text)return;entries.push({date:new Date().toLocaleString('hi-IN'),text});localStorage.setItem(key,JSON.stringify(entries));input.value='';render()});
document.getElementById('hb-export').addEventListener('click',()=>{const blob=new Blob([JSON.stringify(entries,null,2)],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='hindi-bible-prayer-journal.json';a.click();URL.revokeObjectURL(a.href)});render()})();
</script>"""
write_page("prayer","हिंदी बाइबल प्रार्थना जर्नल — निजी नोट्स","अपनी प्रार्थनाएँ, धन्यवाद और अध्ययन के विचार निजी रूप से ब्राउज़र में लिखें और डाउनलोड करें।",prayer_html)

# Add discoverable navigation and interactive verse tools to all existing HTML pages.
shared = r"""
<!-- HINDI-BIBLE-STUDY-TOOLS-V1 -->
<style>
.hb-site-tools{max-width:1100px;margin:24px auto;padding:14px 16px;border:1px solid #dce5df;border-radius:14px;background:#f7faf7;font:14px/1.5 system-ui,sans-serif}
.hb-site-tools nav{display:flex;flex-wrap:wrap;gap:8px}.hb-site-tools a{padding:7px 11px;border-radius:20px;background:#e7f0e9;color:#245b4a;text-decoration:none}
.hb-verse-tools{display:flex;flex-wrap:wrap;gap:5px;margin:8px 0 14px}.hb-verse-tools button{font:12px system-ui;border:1px solid #c8d7cc;background:#f4f8f4;color:#245b4a;border-radius:8px;padding:5px 8px;cursor:pointer}
.hb-note-indicator{font-size:12px;color:#52705d}.hb-daily-home{margin:18px 0;padding:18px;border-radius:16px;background:#eef5ef;border:1px solid #dce5df}
</style>
<div class="hb-site-tools"><strong>अध्ययन के अतिरिक्त साधन</strong><nav>
<a href="/daily/">आज का पद</a><a href="/plans/">7-दिवसीय योजनाएँ</a><a href="/stories/">बाइबल कहानियाँ</a><a href="/prayer/">प्रार्थना जर्नल</a><a href="/topics/">विषयवार अध्ययन</a><a href="/audio/">सुनें</a><a href="/search/">खोजें</a></nav></div>
<script>
(()=> {
 const store='hb-reading-progress-v1';
 try{let p=JSON.parse(localStorage.getItem(store)||'{}');p[location.pathname]=new Date().toISOString();localStorage.setItem(store,JSON.stringify(p));localStorage.setItem('hb-last-read',location.pathname)}catch(e){}
 const isHome=location.pathname==='/'||location.pathname==='/index.html';
 if(isHome){const h=document.querySelector('h1');if(h&&!document.querySelector('.hb-daily-home')){const box=document.createElement('section');box.className='hb-daily-home';box.innerHTML='<strong>आज पढ़ें और मनन करें</strong><p>दैनिक बाइबल पद, मार्गदर्शित योजनाएँ, कहानियाँ और निजी प्रार्थना जर्नल।</p><a href="/daily/">आज का पद पढ़ें</a> · <a href="/plans/">पठन योजना चुनें</a>';h.insertAdjacentElement('afterend',box)}}
 const chapterMatch=location.pathname.match(/\/bible\/(\d+)\/(\d+)(?:\.html)?\/?$/);
 if(chapterMatch){const book=document.title.split(' — ')[0].replace(/\s+\d+$/,'');const chapter=chapterMatch[2];document.querySelectorAll('li').forEach((li,index)=>{
   const verse=li.querySelector('.verse-text');if(!verse||li.querySelector('.hb-verse-tools'))return;
   const n=li.querySelector('[data-verse-number]')?.textContent?.trim()||String(index+1);
   const ref=book+' '+chapter+':'+n, key=location.pathname+'#'+n, noteKey='hb-note:'+key,markKey='hb-mark:'+key;
   li.dataset.hbVerse=n;const bar=document.createElement('div');bar.className='hb-verse-tools';
   const make=(label,fn)=>{const b=document.createElement('button');b.type='button';b.textContent=label;b.addEventListener('click',fn);bar.append(b)};
   make('हाइलाइट',()=>{const colors=['#fff1a8','#d8f1dd','#dceaff'];let idx=Number(li.dataset.hbColor||-1)+1;if(idx>=colors.length)idx=-1;li.dataset.hbColor=idx;verse.style.background=idx<0?'':colors[idx];verse.style.borderRadius='5px';try{localStorage.setItem(markKey,String(idx))}catch(e){}});
   make('नोट',()=>{let old='';try{old=localStorage.getItem(noteKey)||''}catch(e){}let note=prompt(ref+' — निजी नोट लिखें',old);if(note!==null){try{note.trim()?localStorage.setItem(noteKey,note.trim()):localStorage.removeItem(noteKey)}catch(e){}indicator.textContent=note.trim()?'नोट सहेजा गया':'नोट हटाया गया'}});
   make('बुकमार्क',()=>{let saved=[];try{saved=JSON.parse(localStorage.getItem('hb-verse-bookmarks-v1')||'[]')}catch(e){}if(!saved.some(x=>x.key===key)){saved.push({key,ref,url:location.pathname+'#'+n});localStorage.setItem('hb-verse-bookmarks-v1',JSON.stringify(saved));indicator.textContent='बुकमार्क सहेजा गया'}else{indicator.textContent='यह पद पहले से बुकमार्क है'}});
   make('कॉपी',async()=>{const t=ref+' — '+verse.innerText;try{await navigator.clipboard.writeText(t);indicator.textContent='पद कॉपी हुआ'}catch(e){prompt('पद कॉपी करें',t)}});
   make('शेयर',async()=>{const t=ref+' — '+verse.innerText;try{if(navigator.share)await navigator.share({title:ref,text:t,url:location.href+'#'+n});else if(navigator.clipboard){await navigator.clipboard.writeText(t);indicator.textContent='साझा करने का पाठ कॉपी हुआ'}else prompt('साझा करें',t)}catch(e){}});
   make('Verse Image',()=>{const c=document.createElement('canvas');c.width=1200;c.height=630;const x=c.getContext('2d');x.fillStyle='#f4f1e7';x.fillRect(0,0,c.width,c.height);x.fillStyle='#245b4a';x.font='bold 34px system-ui';x.fillText('पवित्र बाइबिल',70,90);x.fillStyle='#22352b';x.font='32px system-ui';let words=verse.innerText.split(/\s+/),lines=[],line='';words.forEach(w=>{let test=line?line+' '+w:w;if(x.measureText(test).width>1040){lines.push(line);line=w}else line=test});if(line)lines.push(line);lines.slice(0,8).forEach((l,i)=>x.fillText(l,70,190+i*54));x.fillStyle='#52705d';x.font='bold 25px system-ui';x.fillText(ref,70,570);const a=document.createElement('a');a.download='bible-verse-'+chapter+'-'+n+'.png';a.href=c.toDataURL('image/png');a.click()});
   const indicator=document.createElement('span');indicator.className='hb-note-indicator';bar.append(indicator);verse.insertAdjacentElement('afterend',bar);
   try{let v=Number(localStorage.getItem(markKey));if(v>=0&&v<=2){verse.style.background=['#fff1a8','#d8f1dd','#dceaff'][v];verse.style.borderRadius='5px';li.dataset.hbColor=v}if(localStorage.getItem(noteKey))indicator.textContent='निजी नोट मौजूद है'}catch(e){}
   li.appendChild(document.createElement('span')).className='hb-note-indicator';
 })}
})();
</script>
"""
for page in ROOT.rglob("*.html"):
    if page.parts[-2:] in [("daily","index.html"),("plans","index.html"),("stories","index.html"),("prayer","index.html")]:
        continue
    text=page.read_text(encoding="utf-8")
    if "HINDI-BIBLE-STUDY-TOOLS-V1" not in text and re.search(r"</body\s*>",text,re.I):
        text=re.sub(r"</body\s*>",lambda match: shared+"</body>",text,count=1,flags=re.I)
        page.write_text(text,encoding="utf-8")

# Append the new canonical pages to the existing sitemap, keeping previous URLs intact.
sitemap=ROOT/"sitemap.xml"
if sitemap.exists():
    tree=ET.parse(sitemap); root=tree.getroot()
    namespace=root.tag[1:].split("}")[0] if root.tag.startswith("{") else ""
    if namespace: ET.register_namespace("",namespace)
    def qname(local):
        return f"{{{namespace}}}{local}" if namespace else local
    url_nodes=[el for el in root.iter() if el.tag.split("}")[-1]=="url"]
    existing={child.text for el in url_nodes for child in el if child.tag.split("}")[-1]=="loc"}
    for rel in ("daily","plans","stories","prayer"):
        url=f"{BASE}/{rel}/"
        if url not in existing:
            item=ET.SubElement(root,qname("url"))
            ET.SubElement(item,qname("loc")).text=url
            ET.SubElement(item,qname("lastmod")).text=TODAY
    tree.write(sitemap,encoding="utf-8",xml_declaration=True)

# Rebuild the offline archive so downloaded copies include these improvements.
archive=ROOT/"downloads"/"hindi-bible-offline.zip"
if archive.parent.exists():
    temp=archive.with_suffix(".tmp")
    with zipfile.ZipFile(temp,"w",zipfile.ZIP_DEFLATED,compresslevel=7) as z:
        for f in ROOT.rglob("*"):
            if f.is_file() and f not in (archive,temp) and ".git" not in f.parts:
                z.write(f,f.relative_to(ROOT).as_posix())
    temp.replace(archive)

required=[ROOT/"daily/index.html",ROOT/"plans/index.html",ROOT/"stories/index.html",ROOT/"prayer/index.html"]
if not all(p.exists() for p in required): raise SystemExit("New feature page validation failed")
if sitemap.exists():
    count=sum(1 for el in ET.parse(sitemap).getroot().iter() if el.tag.split("}")[-1]=="url")
    if count < 1283: raise SystemExit(f"Sitemap validation failed: only {count} URLs")
pages=list(ROOT.rglob("*.html"))
for p in required:
    t=p.read_text(encoding="utf-8")
    if 'rel="canonical"' not in t or 'name="description"' not in t or 'application/ld+json' not in t:
        raise SystemExit(f"SEO metadata missing in {p}")
print(f"YouVersion-inspired add-on verified: {len(pages)} HTML pages, {count if sitemap.exists() else 'no sitemap'} sitemap URLs, 4 new study tools; offline archive rebuilt.")
