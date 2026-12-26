#!/usr/bin/env python3
"""Generate a first-party Hindi Bible verse image maker using only browser Canvas."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
site = "https://hindi-bible.pages.dev"
target = root / "verse-cards" / "index.html"
target.parent.mkdir(parents=True, exist_ok=True)
description = "हिंदी बाइबिल का कोई भी पद सुंदर PNG इमेज कार्ड में बनाएं, डाउनलोड करें और फोन के share menu से साझा करें।"

html = r'''<!doctype html>
<html lang="hi"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>बाइबिल वचन इमेज बनाएं | हिंदी बाइबिल Verse Card Maker</title>
<meta name="description" content="__DESC__">
<link rel="canonical" href="__SITE__/verse-cards/">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="पवित्र बाइबिल — हिंदी">
<meta property="og:title" content="बाइबिल वचन इमेज बनाएं"><meta property="og:description" content="__DESC__">
<meta property="og:url" content="__SITE__/verse-cards/">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebApplication","name":"हिंदी बाइबिल वचन इमेज निर्माता","applicationCategory":"DesignApplication","operatingSystem":"Any","isAccessibleForFree":true,"inLanguage":"hi","url":"__SITE__/verse-cards/"}</script>
<style>
:root{color-scheme:light;--ink:#172234;--muted:#5a687b;--line:#dce4ee;--blue:#174ea6}
*{box-sizing:border-box}body{margin:0;background:#f5f7fb;color:var(--ink);font:16px/1.7 system-ui,-apple-system,'Noto Sans Devanagari',sans-serif}
main{width:min(100% - 28px,1040px);margin:0 auto;padding:22px 0 42px}
.crumb{font-size:.92rem;color:var(--muted)}.crumb a{color:var(--blue)}
.hero,.panel{background:white;border:1px solid var(--line);border-radius:18px;padding:20px;margin:15px 0}
.hero{background:linear-gradient(130deg,#edf4ff,#fff)}h1{font-size:clamp(1.8rem,5vw,2.45rem);line-height:1.24;margin:.2rem 0 .7rem}h2{font-size:1.28rem;margin:.1rem 0 .7rem}
p{margin:.4rem 0 .8rem}.muted{color:var(--muted)}
.layout{display:grid;grid-template-columns:minmax(280px,.85fr) minmax(300px,1.15fr);gap:16px;align-items:start}
label{display:block;font-weight:650;margin:10px 0 4px}
textarea,input,select,button{font:inherit}textarea,input,select{width:100%;padding:10px 12px;border:1px solid #cbd6e3;border-radius:10px;background:white;color:var(--ink)}
textarea{resize:vertical;min-height:130px;line-height:1.8}
.row{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.actions{display:flex;flex-wrap:wrap;gap:9px;margin-top:13px}
button,.btn{border:0;background:var(--blue);color:white;border-radius:10px;padding:10px 14px;font-weight:650;cursor:pointer;text-decoration:none;display:inline-flex;justify-content:center;align-items:center}
button.secondary,.btn.secondary{background:#edf2fa;color:#1c365c;border:1px solid #d7e0ed}
#preview{width:100%;height:auto;display:block;border-radius:16px;border:1px solid var(--line);background:#fff}
#status{min-height:1.5em;color:#176b45;font-weight:600}
.note{background:#f0f5fc;border-left:4px solid #86a7d7;padding:12px 15px;border-radius:8px;margin:15px 0}
.site-footer{border-top:1px solid var(--line);margin-top:25px;padding-top:17px;color:var(--muted)}
@media(max-width:760px){.layout{grid-template-columns:1fr}.hero,.panel{padding:16px}}
</style></head>
<body><main>
<p class="crumb"><a href="/">मुख्य पृष्ठ</a> / <a href="/daily/">दैनिक मनन</a> / वचन इमेज निर्माता</p>
<section class="hero"><p class="muted">VERSE · DESIGN · SHARE</p>
<h1>अपना बाइबिल वचन इमेज कार्ड बनाएं</h1>
<p>अपनी पसंद का हिंदी बाइबिल पद लिखें, संदर्भ जोड़ें, डिजाइन चुनें और सोशल मीडिया के लिए PNG इमेज बनाएं। पूरा काम आपके डिवाइस के ब्राउज़र में होता है।</p>
</section>
<div class="layout">
<section class="panel">
<h2>वचन और डिजाइन</h2>
<label for="verse">बाइबिल वचन</label>
<textarea id="verse" maxlength="900">यहोवा मेरा चरवाहा है, मुझे कुछ घटी न होगी।</textarea>
<label for="reference">पद का संदर्भ</label>
<input id="reference" maxlength="100" value="भजन संहिता 23:1">
<div class="row">
<div><label for="theme">डिजाइन थीम</label><select id="theme"><option value="blue">नीला आकाश</option><option value="cream">शांत क्रीम</option><option value="forest">हरा प्रकृति</option><option value="night">रात्रि नीला</option><option value="rose">गुलाबी सौम्य</option></select></div>
<div><label for="size">इमेज आकार</label><select id="size"><option value="square">Square 1080 × 1080</option><option value="story">Story 1080 × 1920</option><option value="landscape">Landscape 1200 × 675</option></select></div>
</div>
<div class="actions"><button id="download">PNG डाउनलोड करें</button><button id="share" class="secondary">इमेज साझा करें</button></div>
<p id="status" role="status" aria-live="polite"></p>
</section>
<section class="panel">
<h2>लाइव प्रीव्यू</h2>
<canvas id="preview" width="1080" height="1080" aria-label="बाइबिल वचन इमेज प्रीव्यू"></canvas>
<p class="muted">डाउनलोड की गई PNG इमेज आपके फोन की Gallery / Downloads में मिलेगी।</p>
</section>
</div>
<div class="note"><strong>गोपनीयता:</strong> वचन और संदर्भ आपके ब्राउज़र में ही प्रोसेस होते हैं। कोई फोटो, नाम या व्यक्तिगत जानकारी हमारे सर्वर पर अपलोड नहीं होती। पद का सही बाइबिल संदर्भ अवश्य जांचें।</div>
<section class="panel"><h2>इसे साझा करें</h2><p>PNG को WhatsApp, Instagram Stories, Facebook या किसी अन्य ऐप में साझा कर सकते हैं। साझा करने का तरीका आपके फोन और ब्राउज़र की सुविधाओं पर निर्भर करता है।</p><p><a href="/daily/">आज का वचन और दैनिक मनन →</a> · <a href="/playlists/">अपनी अध्याय-पठन प्लेलिस्ट बनाएं →</a> · <a href="/media/">हिंदी बाइबिल मीडिया संसाधन →</a></p></section>
</main>
<script>
(() => {
const $ = id => document.getElementById(id);
const canvas = $("preview");
const ctx = canvas.getContext("2d");
const palettes = {
  blue:{a:"#14345b",b:"#315f91",ink:"#ffffff",soft:"rgba(255,255,255,.18)",line:"rgba(255,255,255,.48)"},
  cream:{a:"#fbf1da",b:"#e9d8b7",ink:"#3b3124",soft:"rgba(255,255,255,.62)",line:"rgba(91,70,43,.25)"},
  forest:{a:"#123d35",b:"#3c735e",ink:"#ffffff",soft:"rgba(255,255,255,.15)",line:"rgba(255,255,255,.45)"},
  night:{a:"#0e1c3b",b:"#2b2e5f",ink:"#ffffff",soft:"rgba(255,255,255,.14)",line:"rgba(255,255,255,.4)"},
  rose:{a:"#f4dfe2",b:"#ead1c9",ink:"#51323c",soft:"rgba(255,255,255,.58)",line:"rgba(112,63,78,.24)"}
};
function roundedRect(c,x,y,w,h,r){
 c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();
}
function wrapLines(text,maxWidth,font){
 const words=(text||"").split(/s+/).filter(Boolean), lines=[];let line="";
 ctx.font=font;
 for(const word of words){
   const candidate=line?line+" "+word:word;
   if(ctx.measureText(candidate).width>maxWidth && line){lines.push(line);line=word;}else{line=candidate;}
 }
 if(line)lines.push(line);
 return lines.length?lines:[""];
}
function render(){
 const size=$("size").value;
 const width=size==="landscape"?1200:1080;
 const height=size==="story"?1920:(size==="landscape"?675:1080);
 canvas.width=width;canvas.height=height;
 const p=palettes[$("theme").value]||palettes.blue;
 const gradient=ctx.createLinearGradient(0,0,width,height);
 gradient.addColorStop(0,p.a);gradient.addColorStop(1,p.b);
 ctx.fillStyle=gradient;ctx.fillRect(0,0,width,height);
 const margin=width*.07, cardX=margin, cardY=margin, cardW=width-2*margin, cardH=height-2*margin;
 roundedRect(ctx,cardX,cardY,cardW,cardH,width*.035);ctx.fillStyle=p.soft;ctx.fill();
 ctx.strokeStyle=p.line;ctx.lineWidth=Math.max(2,width*.002);ctx.stroke();
 ctx.fillStyle=p.ink;ctx.textAlign="center";ctx.textBaseline="middle";
 const centerX=width/2;
 ctx.font="600 "+Math.round(width*.035)+"px system-ui, sans-serif";
 ctx.fillText("पवित्र बाइबिल",centerX,height*.19);
 ctx.font="700 "+Math.round(width*.12)+"px Georgia, serif";ctx.fillText("“",centerX,height*.29);
 const verse=$("verse").value.trim()||"अपना पसंदीदा वचन यहां लिखें";
 let fontSize=Math.round(width*(size==="story"?.052:.047));
 let lines=wrapLines(verse,width*.72,"600 "+fontSize+"px 'Noto Sans Devanagari', system-ui, sans-serif");
 while(lines.length>(size==="story"?9:7) && fontSize>Math.round(width*.027)){
   fontSize-=2;lines=wrapLines(verse,width*.72,"600 "+fontSize+"px 'Noto Sans Devanagari', system-ui, sans-serif");
 }
 const lineHeight=fontSize*1.55;
 let y=height*.46-(lines.length-1)*lineHeight/2;
 ctx.font="600 "+fontSize+"px 'Noto Sans Devanagari', system-ui, sans-serif";
 for(const line of lines){ctx.fillText(line,centerX,y);y+=lineHeight;}
 ctx.strokeStyle=p.line;ctx.lineWidth=Math.max(2,width*.002);
 ctx.beginPath();ctx.moveTo(width*.35,height*.72);ctx.lineTo(width*.65,height*.72);ctx.stroke();
 ctx.font="700 "+Math.round(width*.035)+"px 'Noto Sans Devanagari', system-ui, sans-serif";
 ctx.fillText($("reference").value.trim()||"बाइबिल संदर्भ",centerX,height*.78);
 ctx.font="500 "+Math.round(width*.021)+"px system-ui, sans-serif";
 ctx.fillText("hindi-bible.pages.dev",centerX,height*.88);
}
function blob(){
 return new Promise(resolve=>canvas.toBlob(resolve,"image/png"));
}
$("verse").addEventListener("input",render);
$("reference").addEventListener("input",render);
$("theme").addEventListener("change",render);
$("size").addEventListener("change",render);
$("download").addEventListener("click",async()=>{
 const file=await blob();if(!file){$("status").textContent="इमेज तैयार नहीं हो सकी।";return;}
 const url=URL.createObjectURL(file),a=document.createElement("a");
 a.href=url;a.download="hindi-bible-verse-card.png";document.body.appendChild(a);a.click();a.remove();
 setTimeout(()=>URL.revokeObjectURL(url),1500);
 $("status").textContent="PNG इमेज डाउनलोड के लिए तैयार है।";
});
$("share").addEventListener("click",async()=>{
 const file=await blob();if(!file){$("status").textContent="इमेज तैयार नहीं हो सकी।";return;}
 const imageFile=new File([file],"hindi-bible-verse-card.png",{type:"image/png"});
 if(navigator.share && (!navigator.canShare || navigator.canShare({files:[imageFile]}))){
   try{await navigator.share({title:"बाइबिल वचन",text:$("reference").value,files:[imageFile]});$("status").textContent="Share menu खोल दिया गया।";}
   catch(e){if(e.name!=="AbortError")$("status").textContent="इमेज डाउनलोड करके अपने ऐप से साझा करें।";}
 }else{$("status").textContent="आपका ब्राउज़र इमेज शेयर नहीं करता। PNG डाउनलोड करके साझा करें।";}
});
render();
})();
</script></body></html>'''
html = html.replace("__SITE__", site).replace("__DESC__", description)
target.write_text(html, encoding="utf-8")

# Add discovery links without changing any existing content.
for rel, marker, insert in [
    ("index.html", "</body>", '<p><a href="/verse-cards/">अपना बाइबिल वचन इमेज कार्ड बनाएं →</a></p>'),
    ("daily/index.html", "</body>", '<p><a href="/verse-cards/">आज के वचन की इमेज बनाएं और साझा करें →</a></p>'),
    ("media/index.html", "</body>", '<p><a class="link" href="/verse-cards/">बाइबिल वचन इमेज कार्ड बनाएं →</a></p>'),
]:
    page = root / rel
    if page.exists():
        text = page.read_text(encoding="utf-8")
        if 'href="/verse-cards/"' not in text and marker in text:
            page.write_text(text.replace(marker, insert + marker, 1), encoding="utf-8")

sitemap = root / "sitemap.xml"
if not sitemap.exists():
    raise SystemExit("sitemap.xml missing")
sm = sitemap.read_text(encoding="utf-8")
url = site + "/verse-cards/"
if url not in sm:
    sm = sm.replace("</urlset>", f"<url><loc>{url}</loc></url></urlset>", 1)
sitemap.write_text(sm, encoding="utf-8")
if not target.exists() or target.stat().st_size < 9000:
    raise SystemExit("Verse card maker generation failed")
print("Verse image maker added: live preview, 5 themes, square/story/landscape PNG, download and supported device sharing.")
