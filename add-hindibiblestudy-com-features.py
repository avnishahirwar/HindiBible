#!/usr/bin/env python3
"""Generate an original Hindi Bible Study & Resources Center.

The generator creates original educational copy and local-first tools. It does not
copy third-party articles, testimonies, photographs, PDFs, videos, account systems,
or premium/paywalled content.
"""
from pathlib import Path
from html import escape
import json
import sys

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
BASE = "https://hindi-bible.pages.dev"
TODAY = "2026-12-26"

STYLE = r"""
:root{--ink:#182638;--muted:#5d6b7d;--line:#dbe3ed;--blue:#174ea6;--soft:#f4f7fb;--green:#176b45;--gold:#ead7a7}
*{box-sizing:border-box}body{margin:0;background:#f5f7fb;color:var(--ink);font:16px/1.75 system-ui,-apple-system,"Noto Sans Devanagari",sans-serif}
main{width:min(100% - 28px,1040px);margin:auto;padding:20px 0 48px}
a{color:var(--blue)}h1{font-size:clamp(1.7rem,5vw,2.5rem);line-height:1.25;margin:.15rem 0 .65rem}
h2{font-size:1.28rem;line-height:1.4;margin:.1rem 0 .65rem}h3{font-size:1.05rem;line-height:1.45;margin:.1rem 0 .35rem}
p{margin:.5rem 0 .9rem}.crumb{font-size:.92rem;color:var(--muted)}.kicker{font-size:.93rem;color:var(--muted);font-weight:650;letter-spacing:.02em}
.hero,.panel,.article-card,.resource-card{background:#fff;border:1px solid var(--line);border-radius:17px;padding:20px;margin:14px 0}
.hero{background:linear-gradient(130deg,#edf4ff,#fff)}.panel{box-shadow:0 3px 14px rgba(28,49,79,.035)}
.muted,.hint{color:var(--muted)}.note{background:#f0f5fc;border-left:4px solid #7e9fcd;padding:12px 15px;border-radius:9px;margin:13px 0}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.grid.three{grid-template-columns:repeat(3,minmax(0,1fr))}
.card-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.resource-card{display:block;text-decoration:none;color:var(--ink);margin:0;transition:transform .15s ease,border-color .15s ease}
.resource-card:hover{transform:translateY(-2px);border-color:#a9bfdc}.resource-card strong{display:block;color:var(--blue);font-size:1.04rem;margin-bottom:4px}.resource-card p{color:var(--muted);font-size:.96rem;margin:.25rem 0}
.meta{font-size:.9rem;color:var(--muted);margin-bottom:12px}.actions{display:flex;flex-wrap:wrap;gap:9px;margin-top:13px}
button,.btn{display:inline-flex;align-items:center;justify-content:center;min-height:43px;border:0;border-radius:10px;padding:9px 15px;background:var(--blue);color:white;font:inherit;font-weight:650;cursor:pointer;text-decoration:none}
button.secondary,.btn.secondary{background:#edf2fa;color:#1d365c;border:1px solid #d3dfed}
button.danger{background:#fff0ef;color:#9b2821;border:1px solid #f1c8c4}
input,select,textarea{width:100%;min-height:44px;border:1px solid #c8d4e2;border-radius:10px;padding:9px 11px;background:#fff;color:var(--ink);font:inherit}
textarea{min-height:130px;resize:vertical}label{display:block;font-weight:650;margin:9px 0 4px}
.status{min-height:1.4em;color:var(--green);font-weight:650}.results{display:grid;gap:10px;margin-top:12px}
.faq{border-top:1px solid var(--line);padding:12px 0}.faq:first-child{border-top:0}
.article-body section{margin:18px 0}.article-body p{line-height:1.9}.article-body ul{padding-left:24px}
.tags{display:flex;gap:7px;flex-wrap:wrap}.tag{display:inline-flex;border:1px solid var(--line);border-radius:999px;background:#f8fafd;padding:4px 10px;font-size:.84rem;color:var(--muted)}
.toolbar{display:flex;gap:10px;align-items:center;flex-wrap:wrap}.toolbar input{flex:1;min-width:220px}
.sheet{background:white;border:1px solid #bfcadb;border-radius:12px;padding:18px;margin:18px 0;break-inside:avoid}
.sheet h2{border-bottom:1px solid var(--line);padding-bottom:9px}.line{height:35px;border-bottom:1px solid #aeb9c9}
.field-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}.prompt{margin:10px 0}.prompt strong{display:block;margin-bottom:5px}
.journal-entry{background:#f8fafd;border:1px solid var(--line);border-radius:12px;padding:13px;margin:10px 0}
.journal-entry p{white-space:pre-wrap;overflow-wrap:anywhere}.visual-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.visual{min-height:180px;border-radius:18px;padding:22px;display:flex;flex-direction:column;justify-content:space-between;border:1px solid #d1dbea;background:linear-gradient(140deg,#e8f1ff,#fff)}
.visual:nth-child(2){background:linear-gradient(140deg,#f7f0df,#fff)}.visual:nth-child(3){background:linear-gradient(140deg,#e5f2ec,#fff)}.visual:nth-child(4){background:linear-gradient(140deg,#f0eafe,#fff)}
.visual small{color:var(--muted);font-weight:700}.visual strong{font-size:1.25rem}.visual a{font-size:.92rem}
footer.local-note{border-top:1px solid var(--line);padding-top:14px;margin-top:28px;color:var(--muted);font-size:.93rem}
[hidden]{display:none!important}
@media(max-width:720px){.grid,.grid.three,.card-grid,.visual-grid,.field-grid{grid-template-columns:1fr}.hero,.panel,.article-card{padding:16px}.toolbar input{min-width:100%}}
@media print{
 body{background:#fff}main{width:100%;padding:0}.crumb,.actions,.no-print,button{display:none!important}
 .hero,.panel,.sheet,.article-card{box-shadow:none;border:0;border-radius:0;margin:0 0 14px;padding:10px}
 .sheet{page-break-after:always;break-after:page}.sheet:last-child{page-break-after:auto;break-after:auto}
}
"""

def meta(title, description, path, schema=None):
    data = schema or {
        "@context":"https://schema.org","@type":"WebPage","name":title,
        "description":description,"inLanguage":"hi","url":BASE+path,
        "isAccessibleForFree":True
    }
    return f'''<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description, quote=True)}">
<link rel="canonical" href="{BASE}{path}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="पवित्र बाइबिल — हिंदी">
<meta property="og:title" content="{escape(title, quote=True)}"><meta property="og:description" content="{escape(description, quote=True)}">
<meta property="og:url" content="{BASE}{path}"><meta name="twitter:card" content="summary">
<script type="application/ld+json">{json.dumps(data,ensure_ascii=False)}</script>'''

def page(title, description, path, body, script="", schema=None):
    return f'''<!doctype html><html lang="hi"><head>{meta(title,description,path,schema)}<style>{STYLE}</style></head>
<body><main><p class="crumb"><a href="/">मुख्य पृष्ठ</a> / <a href="/study/">बाइबिल अध्ययन केंद्र</a> / {escape(title)}</p>{body}
<footer class="local-note">यह स्वतंत्र अध्ययन-सहायता पृष्ठ है। पूरा संदर्भ पढ़ें; किसी एक पद या लेख को पूरे बाइबिल संदर्भ का विकल्प न मानें। <a href="/books/">सभी बाइबिल पुस्तकें</a> · <a href="/passage/">Passage Finder</a> · <a href="/study/">अध्ययन केंद्र</a></footer>
</main><script>{script}</script></body></html>'''

def write(path, text):
    file = ROOT / path
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(text,encoding="utf-8")

ARTICLES = [
{
"slug":"how-to-study-the-bible","title":"बाइबिल का अध्ययन कैसे करें: पढ़ें, समझें और जीवन में लागू करें",
"category":"अध्ययन की विधि","minutes":7,
"description":"बाइबिल अध्ययन की सरल विधि: प्रार्थना, संदर्भ, अवलोकन, अर्थ, मनन और व्यावहारिक कदम।",
"sections":[
("1. छोटे और स्पष्ट अंश से शुरुआत करें",[
"शुरुआत में पूरा अध्याय या पूरी पुस्तक एक साथ समझने का दबाव न लें। किसी छोटे अनुच्छेद को चुनें और उसे एक से अधिक बार ध्यान से पढ़ें। पहले पढ़ने पर मुख्य विचार पहचानें; दूसरी बार उन शब्दों, दोहराव और प्रश्नों पर ध्यान दें जो आपके मन में आते हैं।",
"पढ़ने से पहले यह तय करें कि आप क्या जानना चाहते हैं। उदाहरण के लिए, किसी घटना में कौन शामिल है, लेखक किस समस्या का उत्तर दे रहा है, या इस अनुच्छेद में कौन-सा विचार बार-बार आता है।"
]),
("2. संदर्भ को समझें",[
"अंश से पहले और बाद के अनुच्छेद पढ़ें। पुस्तक की भूमिका, पाठक, ऐतिहासिक परिस्थिति और साहित्यिक शैली को ध्यान में रखें। इतिहास, कविता, भविष्यवाणी, पत्र और दृष्टान्त एक ही तरह से नहीं पढ़े जाते।",
"एक पद को अलग करके ऐसा अर्थ न दें जो पूरे अनुच्छेद के विचार से मेल न खाता हो। यदि कोई बात अस्पष्ट लगे तो उसी पुस्तक के दूसरे हिस्सों को देखें और जल्दबाज़ी में निष्कर्ष न निकालें।"
]),
("3. अवलोकन करें: पाठ में क्या लिखा है?",[
"अपने शब्दों में लिखें कि वास्तव में क्या कहा गया है। पात्र, क्रिया, कारण, परिणाम, तुलना, आदेश और वादे पहचानें। पाठ में जो स्पष्ट है उसे अपनी कल्पना या पहले से बनी धारणा से अलग रखें।",
"एक उपयोगी तरीका है तीन कॉलम बनाना: 'मैंने क्या देखा?', 'मुझे क्या समझना है?' और 'मुझे कौन-सा प्रश्न पूछना चाहिए?' इससे विचार व्यवस्थित रहता है।"
]),
("4. अर्थ समझें: यह बात अपने मूल संदर्भ में क्या कहती है?",[
"लेखक का मुख्य उद्देश्य और मूल पाठकों की स्थिति सोचें। कठिन शब्दों को आसपास के वाक्य से समझें। यदि अलग-अलग अनुवाद उपलब्ध हों तो तुलना करते समय संस्करण का नाम नोट करें; किसी अनजाने ऑनलाइन उद्धरण को मूल पाठ न मानें।",
"ऐसे प्रश्न पूछें: लेखक किस बात पर ज़ोर दे रहा है? यह अनुच्छेद पहले और बाद के विचार से कैसे जुड़ता है? क्या यह वर्णन है, आदेश है, काव्यात्मक चित्र है या किसी प्रश्न का उत्तर?"
]),
("5. लागू करें: आज का एक जिम्मेदार कदम चुनें",[
"अर्थ समझने के बाद पूछें कि यह पाठ आपके विचार, व्यवहार, संबंध या निर्णय को कैसे चुनौती देता है। बहुत बड़े वादे करने के बजाय एक स्पष्ट और व्यावहारिक कदम चुनें। उदाहरण के लिए, किसी से ईमानदारी से बात करना, धन्यवाद देना, क्षमा माँगना या जरूरतमंद की सहायता करना।",
"लागू करने का अर्थ संदर्भ को अनदेखा करना नहीं है। किसी दूसरे व्यक्ति पर दबाव बनाने या नुकसान सहने के लिए किसी पद का उपयोग न करें। कठिन पारिवारिक, कानूनी या स्वास्थ्य-संबंधी स्थिति में सुरक्षित और योग्य सहायता लेना भी जिम्मेदार कदम हो सकता है।"
]),
("6. लिखें, प्रार्थना करें और फिर लौटकर देखें",[
"एक छोटी डायरी में तारीख, पढ़ा गया अंश, मुख्य विचार, प्रश्न और चुना हुआ कदम लिखें। प्रार्थना में धन्यवाद, समझ की विनती और अपने व्यवहार को सुधारने की इच्छा शामिल कर सकते हैं। कुछ दिनों बाद अपने नोट्स पढ़ें और देखें कि आपने क्या सीखा।",
"नियमितता का अर्थ हर दिन लंबा अध्ययन करना नहीं है। थोड़े समय का ध्यानपूर्ण अध्ययन भी उपयोगी हो सकता है, जब आप उसे ईमानदारी और निरंतरता से करें।"
])
],
"refs":[("भजन संहिता 1","/bible/19/1.html"),("यूहन्ना 20","/bible/43/20.html"),("2 तीमुथियुस 3","/bible/55/3.html"),("याकूब 1","/bible/59/1.html")],
"summary":"छोटा अंश चुनें, उसके संदर्भ को पढ़ें, जो लिखा है उसे पहचानें, अर्थ पर विचार करें और एक व्यावहारिक कदम लिखें।"
},
{
"slug":"read-the-bible-in-context","title":"बाइबिल को संदर्भ में कैसे पढ़ें: एक पद से आगे की बात समझें",
"category":"पाठ और संदर्भ","minutes":6,
"description":"बाइबिल के पदों को सही संदर्भ में समझने के लिए अनुच्छेद, पुस्तक, पाठक, शैली और ऐतिहासिक पृष्ठभूमि पढ़ने की मार्गदर्शिका।",
"sections":[
("एक पद पूरा संदेश नहीं होता",[
"बाइबिल पढ़ते समय किसी एक वाक्य को अलग करके उसका अर्थ तय करना आसान है, लेकिन इससे लेखक का तर्क छूट सकता है। किसी पद को समझने के लिए पहले उसी अनुच्छेद को पढ़ें जिसमें वह आता है। फिर पिछले और अगले हिस्से को देखें।",
"उदाहरण के लिए, किसी पत्र में दिया गया निर्देश उस प्रश्न, संघर्ष या स्थिति से जुड़ा हो सकता है जिसे लेखक संबोधित कर रहा है। संदर्भ पढ़ने से पता चलता है कि वह निर्देश किसके लिए, किस कारण और किस उद्देश्य से दिया गया था।"
]),
("पुस्तक और पाठकों की जानकारी लें",[
"पूछें कि यह पुस्तक किस प्रकार की है और मूल पाठक कौन थे। क्या यह किसी समुदाय को लिखा गया पत्र है, किसी घटना का वर्णन है, कविता है, ज्ञान-साहित्य है या भविष्यवाणी? शैली पहचानने से भाषा और चित्रों को समझने में मदद मिलती है।",
"यदि पुस्तक की ऐतिहासिक पृष्ठभूमि स्पष्ट न हो तो अनुमान को तथ्य की तरह प्रस्तुत न करें। अपने अध्ययन नोट्स में लिखें कि कौन-सी बात पाठ से स्पष्ट है और किस बात के लिए अतिरिक्त विश्वसनीय स्रोत चाहिए।"
]),
("शब्दों और दोहराव पर ध्यान दें",[
"किसी विचार, शब्द या तुलना का बार-बार आना अक्सर महत्वपूर्ण संकेत होता है। अनुच्छेद में 'इसलिए', 'क्योंकि', 'परन्तु', 'तब' और 'फिर' जैसे जोड़ने वाले शब्द तर्क का क्रम दिखाते हैं।",
"कठिन शब्दों के लिए शब्दकोश या अध्ययन सहायता देखें, लेकिन किसी एक आधुनिक अर्थ को हर जगह लागू न करें। अलग-अलग अनुवादों में शब्द चयन बदल सकता है।"
]),
("वर्णन, शिक्षा और आदेश में अंतर करें",[
"किसी घटना का वर्णन अपने आप में यह नहीं बताता कि हर पाठक को वही काम करना चाहिए। देखें कि लेखक घटना बता रहा है, उसकी प्रशंसा कर रहा है, चेतावनी दे रहा है या कोई स्पष्ट शिक्षा दे रहा है।",
"कविता और रूपक में चित्रात्मक भाषा हो सकती है। उसे बिना सोचे-समझे शाब्दिक निर्देश बनाना उचित नहीं। उसी पुस्तक और व्यापक बाइबिल संदर्भ को साथ रखकर विचार करें।"
]),
("एक जिम्मेदार निष्कर्ष लिखें",[
"अंत में दो वाक्य लिखें: 'इस अनुच्छेद का मुख्य विचार क्या है?' और 'इसका मेरे जीवन से क्या संबंध हो सकता है?' यदि आपका निष्कर्ष पाठ के स्पष्ट अर्थ से अधिक बड़ा है तो उसे प्रश्न के रूप में रखें, अंतिम सत्य के रूप में नहीं।",
"संदर्भ पढ़ना अध्ययन को धीमा कर सकता है, लेकिन इससे जल्दबाज़ी, गलत उद्धरण और किसी पद के अनुचित उपयोग की संभावना कम होती है।"
])
],
"refs":[("लूका 24","/bible/42/24.html"),("प्रेरितों के काम 17","/bible/44/17.html"),("2 पतरस 3","/bible/61/3.html")],
"summary":"अनुच्छेद, पुस्तक, पाठक, शैली, दोहराव और तर्क का क्रम देखकर ही पद का अर्थ तय करें।"
},
{
"slug":"prayer-in-daily-life","title":"दैनिक जीवन में प्रार्थना: एक सरल और व्यावहारिक दिनचर्या",
"category":"प्रार्थना और मनन","minutes":6,
"description":"प्रार्थना को दिनचर्या में शामिल करने के व्यावहारिक तरीके—कृतज्ञता, ईमानदारी, विनती, दूसरों के लिए प्रार्थना और मनन।",
"sections":[
("प्रार्थना को प्रदर्शन नहीं, संवाद समझें",[
"प्रार्थना के लिए खास भाषा या लंबा समय जरूरी नहीं। अपने विचार, चिंता, धन्यवाद और प्रश्न सच्चाई से व्यक्त करना एक सरल शुरुआत हो सकती है। यदि शब्द न मिलें तो कुछ क्षण शांत रहकर अपने मन की स्थिति को पहचानें।",
"प्रार्थना को दूसरों को प्रभावित करने या किसी निश्चित परिणाम की गारंटी पाने का तरीका न बनाएं। यह अपने विश्वास, आशा और जिम्मेदारी पर मनन करने का समय भी हो सकता है।"
]),
("सुबह: दिन की दिशा तय करें",[
"दिन की शुरुआत में कुछ मिनट निकालें। एक बात के लिए धन्यवाद दें, आज की एक चिंता लिखें और उस स्थिति में धैर्य, ईमानदारी या दया के लिए सहायता माँगें। यदि कोई निर्णय सामने है तो उसके तथ्य और परिणाम भी लिखें।",
"एक छोटा बाइबिल अंश पढ़कर देखें कि उसमें कौन-सा विचार आज के व्यवहार के लिए उपयोगी हो सकता है। उस विचार को पूरे संदर्भ में पढ़ें।"
]),
("दिन के बीच: छोटे विराम लें",[
"काम, पढ़ाई या परिवार की व्यस्तता के बीच एक छोटा विराम लें। किसी कठिन बातचीत से पहले मन को शांत करें। गलती होने पर उसे स्वीकार करने और सुधारने के लिए तैयार रहें। किसी दूसरे व्यक्ति की जरूरत याद आए तो उसके लिए प्रार्थना करें और संभव हो तो व्यावहारिक सहायता भी दें।"
]),
("शाम: दिन की समीक्षा करें",[
"दिन के अंत में तीन प्रश्न लिखें: आज किस बात के लिए धन्यवाद है? किस स्थिति में मुझे बेहतर प्रतिक्रिया देनी चाहिए थी? कल मैं कौन-सा एक कदम बदल सकता हूँ? यह अभ्यास दोष ढूँढ़ने के लिए नहीं, बल्कि सीखने और जिम्मेदारी लेने के लिए है।",
"यदि दिन कठिन रहा हो तो अपनी भावनाओं को छोटा न समझें। जरूरत पड़ने पर भरोसेमंद व्यक्ति से बात करें; प्रार्थना और मानवीय सहायता एक-दूसरे के विरोधी नहीं हैं।"
]),
("दूसरों के लिए प्रार्थना और सीमाएँ",[
"परिवार, मित्रों, समुदाय और जरूरतमंदों को याद करें। किसी की निजी समस्या को बिना अनुमति सार्वजनिक न करें। यदि किसी व्यक्ति को तत्काल खतरा है तो केवल प्रार्थना तक सीमित न रहें—उसे सुरक्षित और योग्य सहायता तक पहुँचने में मदद करें।",
"नियमित प्रार्थना का अभ्यास छोटा, ईमानदार और टिकाऊ रखें। किसी दिन छूट जाए तो अपराधबोध में फँसने के बजाय अगले अवसर पर फिर शुरुआत करें।"
])
],
"refs":[("मत्ती 6","/bible/40/6.html"),("फिलिप्पियों 4","/bible/50/4.html"),("1 थिस्सलुनीकियों 5","/bible/52/5.html"),("भजन संहिता 5","/bible/19/5.html")],
"summary":"सुबह धन्यवाद और दिशा, दिन में छोटे विराम, शाम को समीक्षा और जरूरतमंदों के लिए जिम्मेदार सहायता।"
},
{
"slug":"faith-in-hard-times","title":"कठिन समय में विश्वास और आशा: दुख को समझते हुए आगे बढ़ना",
"category":"जीवन और विश्वास","minutes":7,
"description":"कठिन समय में बाइबिल से आशा और धैर्य पर विचार करें, भावनाओं को स्वीकारें और व्यावहारिक मदद लेने के रास्ते पहचानें।",
"sections":[
("कठिनाई को नकारना जरूरी नहीं",[
"दुख, भय, निराशा और अनिश्चितता मनुष्य के वास्तविक अनुभव हैं। विश्वास का अर्थ यह नहीं कि व्यक्ति हर समय प्रसन्न दिखाई दे या अपनी परेशानी छिपाए। बाइबिल में विलाप, प्रश्न और सहायता की पुकार भी मिलती है।",
"अपनी परिस्थिति को स्पष्ट शब्दों में पहचानें। क्या चिंता स्वास्थ्य, परिवार, काम, आर्थिक स्थिति, शोक या किसी रिश्ते से जुड़ी है? समस्या का नाम लिखने से यह समझने में मदद मिल सकती है कि किस तरह की सहायता उपयोगी होगी।"
]),
("आशा का अर्थ निश्चित परिणाम का दावा नहीं",[
"आशा व्यक्ति को कठिन परिस्थिति में अर्थ, धैर्य और आगे बढ़ने की दिशा दे सकती है। इसका अर्थ यह दावा करना नहीं कि हर समस्या तुरंत समाप्त हो जाएगी या हर प्रार्थना का उत्तर हमारी अपेक्षा के अनुसार मिलेगा।",
"दूसरों को सांत्वना देते समय ऐसे वाक्य न कहें जो उनके दुख को छोटा कर दें। पहले सुनें, उनकी जरूरत पूछें और बिना दबाव के साथ दें।"
]),
("पदों को संदर्भ सहित पढ़ें",[
"भजन संहिता के विलाप और भरोसे से जुड़े अंश, यशायाह की सांत्वना, तथा पौलुस के पत्रों में आशा और धैर्य पर विचार किया जा सकता है। किसी एक वाक्य को लेकर पूरी परिस्थिति का सरल उत्तर देने की कोशिश न करें।",
"पढ़ते समय पूछें: लेखक किस स्थिति से बात कर रहा है? उसमें कौन-सी भावना दिखाई देती है? आशा किस आधार पर रखी गई है? यह मेरे लिए किस छोटे कदम की ओर संकेत करता है?"
]),
("सहायता माँगना कमजोरी नहीं",[
"विश्वसनीय मित्र, परिवार, समुदाय, योग्य परामर्शदाता या स्वास्थ्य विशेषज्ञ से बात करना समझदारी हो सकती है। यदि स्वयं को या किसी दूसरे को तत्काल खतरा है तो स्थानीय आपातकालीन सहायता लें। आध्यात्मिक अभ्यास पेशेवर सहायता का विकल्प नहीं है।",
"अपने लिए एक छोटा समर्थन-योजना लिखें: किससे बात करूँगा, कौन-सा काम आज कर सकता हूँ, किस बात को बाद में देखूँगा और कब मदद फिर माँगूँगा।"
]),
("धैर्य के छोटे कदम",[
"आज के लिए एक यथार्थवादी काम चुनें—किसी भरोसेमंद व्यक्ति को फोन करना, जरूरी जानकारी जुटाना, आराम करना, या किसी समस्या का पहला व्यावहारिक कदम उठाना। लगातार छोटे कदम अक्सर बड़े दबाव को संभालने योग्य बनाते हैं।"
])
],
"refs":[("भजन संहिता 23","/bible/19/23.html"),("भजन संहिता 42","/bible/19/42.html"),("यशायाह 40","/bible/23/40.html"),("रोमियो 12","/bible/45/12.html"),("फिलिप्पियों 4","/bible/50/4.html")],
"summary":"भावनाओं को स्वीकारें, पदों को संदर्भ में पढ़ें, परिणाम की गारंटी न दें और जरूरत पड़ने पर व्यावहारिक सहायता लें।"
},
{
"slug":"forgiveness-and-reconciliation","title":"क्षमा और मेल-मिलाप: करुणा के साथ जिम्मेदार सीमाएँ",
"category":"रिश्ते और व्यवहार","minutes":7,
"description":"क्षमा, मेल-मिलाप, जवाबदेही और व्यक्तिगत सुरक्षा के बीच अंतर समझने की एक संतुलित बाइबिल अध्ययन मार्गदर्शिका।",
"sections":[
("क्षमा का अर्थ गलत को सही कहना नहीं",[
"किसी ने नुकसान पहुँचाया हो तो उस घटना को छोटा बताना या उसके प्रभाव से इनकार करना आवश्यक नहीं। क्षमा पर विचार करते समय पहले यह स्वीकार करें कि क्या हुआ, किसे चोट पहुँची और किस तरह की जिम्मेदारी बनती है।",
"क्षमा का विचार बदले की भावना से बाहर निकलने और अपने मन में न्याय, करुणा तथा स्वतंत्रता पर विचार करने से जुड़ सकता है। लेकिन इसका अर्थ यह नहीं कि पीड़ित व्यक्ति को चुप रहना चाहिए या उसे हर परिणाम अकेले सहना चाहिए।"
]),
("क्षमा और मेल-मिलाप अलग बातें हैं",[
"क्षमा व्यक्तिगत प्रक्रिया हो सकती है। मेल-मिलाप के लिए दोनों पक्षों की इच्छा, सच्चाई, जिम्मेदारी, समय और व्यवहार में बदलाव आवश्यक हो सकते हैं। केवल एक व्यक्ति के कह देने से भरोसा अपने आप वापस नहीं आता।",
"यदि कोई व्यक्ति बार-बार नुकसान पहुँचा रहा है, तो सुरक्षित दूरी, स्पष्ट सीमाएँ और बाहरी सहायता जरूरी हो सकती हैं। असुरक्षित स्थिति में लौटना क्षमा की शर्त नहीं है।"
]),
("जवाबदेही और सुधार को महत्व दें",[
"जिस व्यक्ति ने नुकसान पहुँचाया है, उससे सच स्वीकारने, जिम्मेदारी लेने और व्यवहार बदलने की अपेक्षा उचित है। माफी के शब्द तभी अर्थपूर्ण होते हैं जब उनके साथ बदलाव और समय के साथ विश्वसनीयता दिखाई दे।",
"किसी गंभीर अपराध, हिंसा या शोषण के मामले में सुरक्षा और कानूनी सहायता को प्राथमिकता दें। धार्मिक भाषा का उपयोग करके किसी को शिकायत वापस लेने या सहायता से दूर रहने के लिए मजबूर न करें।"
]),
("बाइबिल अंशों पर विचार करें",[
"क्षमा, दया, सत्य और मेल-मिलाप के विषय पर पढ़ते समय संबंधित अनुच्छेद और पुस्तक का संदर्भ देखें। अलग-अलग परिस्थितियों में विवेक, न्याय और सुरक्षा की भूमिका पर भी विचार करें।",
"अपने अध्ययन में यह लिखें: किस बात को स्वीकारना है? कौन-सी सीमा जरूरी है? क्या सुरक्षित संवाद संभव है? क्या किसी मध्यस्थ या विशेषज्ञ की सहायता लेनी चाहिए?"
]),
("एक व्यावहारिक अगला कदम",[
"अपनी परिस्थिति के अनुसार एक सुरक्षित कदम तय करें—भावनाओं को लिखना, भरोसेमंद व्यक्ति से बात करना, किसी गलती की जिम्मेदारी लेना या आवश्यक दूरी बनाए रखना। किसी व्यक्ति पर क्षमा या मेल-मिलाप का समय थोपना उचित नहीं।"
])
],
"refs":[("मत्ती 18","/bible/40/18.html"),("रोमियो 12","/bible/45/12.html"),("इफिसियों 4","/bible/49/4.html"),("कुलुस्सियों 3","/bible/51/3.html")],
"summary":"क्षमा गलत को सही नहीं बनाती; मेल-मिलाप के लिए सच्चाई, जवाबदेही, बदलाव और सुरक्षा जरूरी हो सकते हैं।"
},
{
"slug":"wisdom-for-decisions","title":"जीवन के निर्णयों में बाइबिल की बुद्धि का उपयोग कैसे करें",
"category":"निर्णय और बुद्धि","minutes":6,
"description":"कठिन निर्णयों में प्रार्थना, बाइबिल सिद्धांत, तथ्य, सलाह, परिणाम और जिम्मेदारी को साथ लेकर चलने का तरीका।",
"sections":[
("पहले निर्णय को स्पष्ट लिखें",[
"कई बार उलझन इसलिए बढ़ती है क्योंकि प्रश्न साफ नहीं होता। लिखें कि आपको किस बात का निर्णय लेना है, कौन-सी समय-सीमा है और किन लोगों पर इसका प्रभाव पड़ेगा। तथ्य, अनुमान और भावनाओं को अलग-अलग नोट करें।",
"यदि निर्णय स्वास्थ्य, कानून, सुरक्षा या वित्त से संबंधित है, तो केवल एक धार्मिक वाक्य पर निर्भर न रहें। संबंधित क्षेत्र की योग्य और विश्वसनीय सलाह भी लें।"
]),
("सिद्धांत पहचानें, तैयार उत्तर न मानें",[
"बाइबिल के ज्ञान-साहित्य और पत्रों में सत्य, न्याय, दया, विनम्रता, परिश्रम और दूसरों के हित जैसे सिद्धांत मिलते हैं। देखें कि आपका निर्णय इन मूल्यों से कैसे जुड़ता है।",
"किसी एक पद को अपने मनचाहे उत्तर की मुहर न बनाएं। पूरे संदर्भ को पढ़ें और यह भी पूछें कि कहीं आप अपनी सुविधा के लिए अर्थ तो नहीं चुन रहे।"
]),
("प्रार्थना और विचार के लिए समय रखें",[
"प्रार्थना में केवल मनचाहा परिणाम माँगने के बजाय स्पष्टता, धैर्य और सही जानकारी की इच्छा रखें। तुरंत निर्णय लेना जरूरी न हो तो थोड़ा समय निकालें और विकल्पों के प्रभाव पर विचार करें।",
"भावनाएँ महत्वपूर्ण संकेत दे सकती हैं, लेकिन वे अकेली पर्याप्त जानकारी नहीं होतीं। भय, क्रोध, जल्दबाजी या सामाजिक दबाव में लिए गए निर्णय को दोबारा जाँचें।"
]),
("विश्वसनीय सलाह लें",[
"ऐसे व्यक्ति से सलाह लें जो आपकी बात ध्यान से सुने, हितों का टकराव न रखता हो और आपकी स्वतंत्रता का सम्मान करे। कई दृष्टिकोण सुनें, लेकिन अंतिम जिम्मेदारी समझकर निर्णय लें।",
"कोई भी सलाहकार आपकी जगह निर्णय नहीं जी सकता। यदि कोई व्यक्ति भय, अपराधबोध या धमकी से आपको नियंत्रित कर रहा है तो दूसरे सुरक्षित स्रोत से सहायता लें।"
]),
("निर्णय के बाद समीक्षा करें",[
"निर्णय के कारण, अपेक्षित परिणाम और अगला कदम लिखें। कुछ समय बाद देखें कि क्या सीख मिली और क्या बदलना आवश्यक है। बुद्धिमत्ता केवल सही उत्तर खोजने में नहीं, बल्कि गलती होने पर उसे स्वीकारने और सुधारने में भी दिखाई देती है।"
])
],
"refs":[("नीतिवचन 3","/bible/20/3.html"),("याकूब 1","/bible/59/1.html"),("याकूब 3","/bible/59/3.html"),("मीका 6","/bible/33/6.html")],
"summary":"निर्णय स्पष्ट करें, सिद्धांत और तथ्य देखें, प्रार्थना करें, विश्वसनीय सलाह लें और परिणामों की समीक्षा करें।"
},
{
"slug":"build-a-bible-reading-habit","title":"बाइबिल पढ़ने की नियमित आदत कैसे बनाएँ: व्यस्त दिनचर्या के लिए योजना",
"category":"पठन योजना","minutes":5,
"description":"रोज़ाना बाइबिल पढ़ने की छोटी और टिकाऊ आदत बनाएं: तय समय, छोटा लक्ष्य, नोट्स और लचीली पठन योजना।",
"sections":[
("छोटा लक्ष्य चुनें",[
"शुरुआत में प्रतिदिन कुछ मिनट या एक छोटा अनुच्छेद तय करें। बहुत बड़ा लक्ष्य चुनकर कुछ दिनों बाद छोड़ देने से अच्छा है कि ऐसा समय चुनें जिसे आप सामान्य दिनचर्या में निभा सकें।",
"आप अपनी गति के अनुसार एक अध्याय, कुछ पद या विषयवार अंश पढ़ सकते हैं। समझ और संदर्भ पर ध्यान देना केवल पृष्ठों की संख्या बढ़ाने से अधिक उपयोगी है।"
]),
("एक स्थिर समय और स्थान तय करें",[
"दिन का ऐसा समय चुनें जब ध्यान लगाना संभव हो—सुबह, दोपहर का विराम या सोने से पहले। फोन की अनावश्यक सूचनाएँ बंद करें और पढ़ने के लिए एक सरल स्थान तय करें।",
"यदि समय बदलता रहता है तो मोबाइल कैलेंडर या कागज़ पर एक छोटा संकेत रखें। याद दिलाने का उद्देश्य दबाव बनाना नहीं, आदत को आसान बनाना है।"
]),
("सिर्फ पढ़ें नहीं, एक बात लिखें",[
"हर सत्र के बाद एक वाक्य में लिखें कि आपने क्या समझा। एक प्रश्न या व्यावहारिक कदम भी नोट करें। सप्ताह के अंत में नोट्स देखने से पता चलता है कि कौन-से विचार बार-बार लौट रहे हैं।",
"यदि किसी अंश का अर्थ अस्पष्ट है तो उसे प्रश्न के रूप में लिखें और अगले अध्ययन में संदर्भ देखें। समझे बिना जल्दी आगे बढ़ने की जरूरत नहीं।"
]),
("योजना का चुनाव अपने समय के अनुसार करें",[
"आप पूरी बाइबिल की वर्षभर की योजना, छोटी 7-दिवसीय योजनाएँ या किसी एक पुस्तक का क्रमिक अध्ययन चुन सकते हैं। एक योजना पूरी न हो पाए तो उसे छोड़ने के बजाय अपनी गति के अनुसार संशोधित करें।",
"कई दिन छूट जाएँ तो शुरुआत से सब दोबारा करने की मजबूरी न रखें। वर्तमान दिन से आगे बढ़ें या आराम से पीछे छूटे हिस्से पढ़ें। आदत को टिकाऊ बनाना लक्ष्य है।"
]),
("साझा अध्ययन और समीक्षा",[
"किसी मित्र या परिवार के साथ एक अंश पर चर्चा करें, लेकिन अलग विचार रखने वाले व्यक्ति को भी सुनें। पाठ का संदर्भ, प्रश्न और व्यावहारिक उपयोग साझा करें।",
"हर सप्ताह पूछें: क्या समय उपयुक्त था? क्या लक्ष्य बहुत बड़ा था? कौन-सी बात याद रही? अगला सप्ताह थोड़ा सरल या अधिक व्यवस्थित कैसे बनाया जा सकता है?"
])
],
"refs":[("भजन संहिता 1","/bible/19/1.html"),("यहोशू 1","/bible/06/1.html"),("लूका 10","/bible/42/10.html"),("1 तीमुथियुस 4","/bible/54/4.html")],
"summary":"छोटा लक्ष्य, स्थिर समय, एक लिखित सीख और लचीली योजना से टिकाऊ पठन आदत बनती है।"
}
]

# Generate individual original articles with Article structured data.
article_cards = []
for a in ARTICLES:
    path = "/study/articles/" + a["slug"] + "/"
    word_count = sum(len((h+" "+" ".join(paras)).split()) for h,paras in a["sections"])
    if word_count < 220:
        raise SystemExit("Article too short for useful publication: " + a["slug"])
    body_sections = []
    for heading, paragraphs in a["sections"]:
        body_sections.append(
            "<section><h2>"+escape(heading)+"</h2>"+
            "".join("<p>"+escape(p)+"</p>" for p in paragraphs)+"</section>"
        )
    ref_links = "".join(
        '<a class="tag" href="'+escape(href,quote=True)+'">'+escape(label)+'</a>'
        for label,href in a["refs"]
    )
    article_body = f'''<header class="hero">
<p class="kicker">Hindi Bible Study • {escape(a["category"])}</p>
<h1>{escape(a["title"])}</h1>
<p>{escape(a["description"])}</p>
<div class="meta">पठन समय: लगभग {a["minutes"]} मिनट · अपडेट: 26 दिसंबर 2026 · {word_count} शब्द (लगभग)</div>
</header>
<article class="article-card article-body">
{''.join(body_sections)}
<section class="note"><strong>मुख्य विचार:</strong> {escape(a["summary"])}</section>
<section><h2>संबंधित बाइबिल अध्याय</h2><div class="tags">{ref_links}</div></section>
<div class="actions no-print"><a class="btn" href="/study/worksheets/">अध्ययन कार्यपत्र खोलें</a><button class="secondary" type="button" onclick="window.print()">लेख प्रिंट करें</button><a class="btn secondary" href="/study/articles/">सभी लेख</a></div>
</article>'''
    schema = {
        "@context":"https://schema.org","@type":"Article",
        "headline":a["title"],"description":a["description"],
        "datePublished":TODAY,"dateModified":TODAY,"inLanguage":"hi",
        "wordCount":word_count,"articleSection":a["category"],
        "mainEntityOfPage":{"@type":"WebPage","@id":BASE+path},
        "publisher":{"@type":"Organization","name":"पवित्र बाइबिल — हिंदी","url":BASE+"/"}
    }
    write(Path("study/articles")/a["slug"]/"index.html",
          page(a["title"],a["description"],path,article_body,schema=schema))
    article_cards.append(
        '<a class="resource-card article-item" href="'+path+'" data-category="'+escape(a["category"],quote=True)+'" data-search="'+escape((a["title"]+" "+a["description"]+" "+a["category"]).lower(),quote=True)+'">'
        '<span class="tag">'+escape(a["category"])+'</span><strong>'+escape(a["title"])+'</strong>'
        '<p>'+escape(a["description"])+'</p><span class="muted">लगभग '+str(a["minutes"])+' मिनट पढ़ें →</span></a>'
    )

# Article index with client-side search and category filtering.
article_index_body = f'''<header class="hero"><p class="kicker">Original Hindi Study Articles</p>
<h1>हिंदी बाइबिल अध्ययन लेख</h1>
<p>बाइबिल पढ़ने की विधि, संदर्भ, प्रार्थना, विश्वास, क्षमा और जीवन के निर्णयों पर मौलिक हिंदी मार्गदर्शिकाएँ। हर लेख संबंधित अध्यायों तक ले जाता है।</p>
<div class="meta">{len(ARTICLES)} मौलिक अध्ययन लेख · कोई सदस्यता या भुगतान आवश्यक नहीं</div></header>
<section class="panel"><div class="toolbar">
<input type="search" id="articleSearch" placeholder="लेख या विषय खोजें…" aria-label="लेख खोजें">
<select id="articleCategory" aria-label="श्रेणी चुनें"><option value="all">सभी श्रेणियाँ</option>{''.join('<option value="'+escape(cat,quote=True)+'">'+escape(cat)+'</option>' for cat in sorted({x["category"] for x in ARTICLES}))}</select>
</div><p id="articleCount" class="status" aria-live="polite"></p>
<div class="card-grid" id="articleGrid">{''.join(article_cards)}</div></section>
<section class="panel"><h2>और अध्ययन करें</h2><p><a href="/topics/">विषयवार बाइबिल पद</a> · <a href="/reader/">Quick Reader</a> · <a href="/passage/">Passage Finder</a> · <a href="/study/worksheets/">प्रिंट योग्य कार्यपत्र</a></p></section>'''
article_index_js = r'''(()=>{
const search=document.getElementById("articleSearch"),category=document.getElementById("articleCategory");
const cards=[...document.querySelectorAll(".article-item")],count=document.getElementById("articleCount");
function update(){const q=search.value.trim().toLocaleLowerCase("hi"),c=category.value;let n=0;
cards.forEach(card=>{const ok=(c==="all"||card.dataset.category===c)&&card.dataset.search.includes(q);card.hidden=!ok;if(ok)n++;});
count.textContent=n+" लेख दिखाई दे रहे हैं।";}
search.addEventListener("input",update);category.addEventListener("change",update);update();
})();'''
article_index_schema={"@context":"https://schema.org","@type":"CollectionPage","name":"हिंदी बाइबिल अध्ययन लेख","description":"मौलिक हिंदी बाइबिल अध्ययन लेखों का संग्रह।","inLanguage":"hi","url":BASE+"/study/articles/","numberOfItems":len(ARTICLES),"isAccessibleForFree":True}
write("study/articles/index.html",page("हिंदी बाइबिल अध्ययन लेख","संदर्भ, प्रार्थना, विश्वास और व्यावहारिक जीवन पर मौलिक हिंदी बाइबिल अध्ययन लेख।","/study/articles/",article_index_body,article_index_js,article_index_schema))

# FAQ: answer site-use questions and provide careful, non-denominational study guidance.
FAQS = [
("इस वेबसाइट पर कितनी पुस्तकें और अध्याय हैं?","इस स्थानीय हिंदी पाठ में 66 पुस्तकें, 1,189 अध्याय और 31,102 पद हैं। पुस्तक सूची में सभी अध्यायों के सीधे लिंक हैं।","/books/"),
("बाइबिल पढ़ना कहाँ से शुरू करूँ?","यदि आप नए पाठक हैं तो किसी सुसमाचार की पुस्तक से शुरुआत कर सकते हैं। Quick Reader में पुस्तक और अध्याय चुनें; फिर अनुच्छेद को उसके संदर्भ सहित पढ़ें।","/reader/"),
("किसी विशेष पद का संदर्भ कैसे खोलूँ?","Passage Finder में John 3:16-20 या यूहन्ना 3:16-20 जैसे संदर्भ लिखें। यह उपलब्ध स्थानीय हिंदी पाठ में अध्याय खोलेगा और चुने हुए पदों को highlight करेगा।","/passage/"),
("क्या एक साथ कई Bible translations की तुलना कर सकता हूँ?","इस समय स्थानीय साइट पर एक ही हिंदी पाठ उपलब्ध है। दूसरे संस्करणों के लिंक भाषा निर्देशिका और मीडिया केंद्र में अलग स्रोतों पर खुलते हैं। अलग पाठ को तभी जोड़ा जा सकता है जब उसका स्रोत और पुनर्वितरण अधिकार सत्यापित हों।","/languages/"),
("क्या यह कैथोलिक 73-पुस्तक संस्करण है?","नहीं। स्थानीय पाठ 66-पुस्तक क्रम का है। कैथोलिक बाइबिल में अतिरिक्त Deuterocanonical पुस्तकें और अंश होते हैं; उन्हें इस पाठ में मिलाया नहीं गया है।","/books/"),
("क्या पढ़ने के लिए खाता बनाना पड़ता है?","नहीं। Quick Reader, पुस्तक सूची, खोज, विषयवार अध्ययन और डाउनलोड बिना खाते के उपलब्ध हैं।","/reader/"),
("मेरे बुकमार्क और पढ़ने की प्रगति कहाँ सुरक्षित रहती है?","कुछ व्यक्तिगत सुविधाएँ इसी ब्राउज़र के local storage में रहती हैं। वे दूसरे डिवाइस पर अपने आप sync नहीं होतीं; ब्राउज़र डेटा हटाने पर मिट सकती हैं।","/reader/"),
("Prayer Journal में लिखी बातें कहाँ जाती हैं?","निजी Prayer Journal की प्रविष्टियाँ केवल आपके इसी ब्राउज़र में local storage में रहती हैं। उन्हें इस वेबसाइट के सर्वर पर अपलोड या सार्वजनिक नहीं किया जाता।","/study/prayer-journal/"),
("क्या मैं अपनी प्रार्थना या व्यक्तिगत अनुभव सार्वजनिक कर सकता हूँ?","इस साइट पर अभी सार्वजनिक प्रार्थना अनुरोध, testimonial posting या user account सुविधा नहीं है। Reflection पेज पर अपना नोट स्थानीय रूप से लिखकर स्वयं export कर सकते हैं।","/study/reflection/"),
("क्या अध्याय की आवाज़ रिकॉर्डेड ऑडियो है?","नहीं। अध्याय पेज आपके डिवाइस/ब्राउज़र की उपलब्ध हिंदी Text-to-Speech आवाज़ का उपयोग करता है। यह रिकॉर्डेड MP3 या किसी बाहरी मंत्रालय की narration नहीं है।","/media/audio/"),
("क्या पूरी वेबसाइट ऑफलाइन पढ़ सकता हूँ?","हाँ। ZIP डाउनलोड करके उसमें दिए निर्देशों के अनुसार स्थानीय रूप से चलाएँ। पूरे संग्रह को ऑफलाइन उपयोग करने के लिए ZIP पैक अधिक विश्वसनीय है।","/downloads/"),
("Roman Transliteration कितना सटीक है?","यह देवनागरी को Roman अक्षरों में दिखाने वाला नियम-आधारित पढ़ने का सहायक है। यह आधिकारिक उच्चारण, विद्वत्तापूर्ण लिप्यंतरण या English translation नहीं है।","/transliteration/"),
("क्या इस वेबसाइट पर सभी वीडियो और अध्ययन लेख मुफ्त हैं?","इस वेबसाइट पर उपलब्ध स्थानीय अध्ययन लेख और tools बिना भुगतान के हैं। बाहरी वीडियो और सेवाएँ अपने मूल प्रदाता के नियमों के अनुसार चलती हैं; किसी बाहरी प्रदाता की कीमत या उपलब्धता बदल सकती है।","/study/videos/"),
("क्या दूसरे व्यक्ति के साथ reading list साझा कर सकता हूँ?","हाँ। Playlist Builder एक shareable URL बनाता है जिसमें अध्याय संदर्भ होते हैं। वह आपके निजी journal या स्थानीय notes साझा नहीं करता।","/playlists/"),
("क्या मैं किसी लेख या कार्यपत्र को प्रिंट कर सकता हूँ?","हाँ। लेख पेज का Print विकल्प और Worksheets पेज के प्रिंट योग्य प्रारूप का उपयोग करें। आपके ब्राउज़र में Save as PDF विकल्प भी हो सकता है।","/study/worksheets/"),
("क्या यह वेबसाइट किसी दूसरे मंत्रालय से जुड़ी है?","नहीं। यह स्वतंत्र हिंदी बाइबिल पढ़ने और अध्ययन की वेबसाइट है। बाहरी वीडियो या भाषा-संसाधन केवल उनके मूल प्रदाताओं के लिंक हैं; इससे कोई साझेदारी या समर्थन अभिप्रेत नहीं है।","/study/")
]
faq_html = "".join(
    '<section class="faq"><h3>'+escape(q)+'</h3><p>'+escape(ans)+'</p><a class="muted" href="'+escape(link,quote=True)+'">संबंधित सुविधा देखें →</a></section>'
    for q,ans,link in FAQS
)
faq_body = f'''<header class="hero"><p class="kicker">Hindi Bible Study Help</p><h1>अक्सर पूछे जाने वाले प्रश्न</h1>
<p>वेबसाइट की सुविधाओं, बाइबिल पाठ, पठन प्रगति, अध्ययन और ऑफलाइन उपयोग से जुड़े स्पष्ट उत्तर।</p></header>
<section class="panel">{faq_html}</section>'''
faq_schema={"@context":"https://schema.org","@type":"FAQPage","name":"हिंदी बाइबिल वेबसाइट FAQ","inLanguage":"hi","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q,ans,link in FAQS],"url":BASE+"/study/faq/"}
write("study/faq/index.html",page("हिंदी बाइबिल FAQ — अक्सर पूछे जाने वाले प्रश्न","बाइबिल पढ़ने, खोज, ऑफलाइन उपयोग, Privacy और अध्ययन टूल के बारे में उत्तर।","/study/faq/",faq_body,schema=faq_schema))

# Printable, original worksheets. No third-party PDFs or images are re-hosted.
worksheets_body = '''<header class="hero"><p class="kicker">Free Printable Study Resources</p><h1>बाइबिल अध्ययन के प्रिंट योग्य कार्यपत्र</h1>
<p>व्यक्तिगत अध्ययन, छोटे समूह या साप्ताहिक पठन के लिए खाली कार्यपत्र। ब्राउज़र के Print विकल्प से कागज़ पर प्रिंट करें या उपलब्ध होने पर PDF में सहेजें।</p>
<div class="actions no-print"><button type="button" onclick="window.print()">तीनों कार्यपत्र प्रिंट करें</button><a class="btn secondary" href="/downloads/">पूरी बाइबिल का Offline ZIP</a></div></header>
<section class="sheet"><h2>कार्यपत्र 1 — एक अनुच्छेद का अध्ययन</h2>
<p><strong>तारीख:</strong> ____________________ <strong>पुस्तक / अध्याय / पद:</strong> ____________________</p>
<div class="prompt"><strong>1. पाठ में वास्तव में क्या लिखा है? (अवलोकन)</strong><div class="line"></div><div class="line"></div><div class="line"></div></div>
<div class="prompt"><strong>2. आसपास का संदर्भ क्या बताता है?</strong><div class="line"></div><div class="line"></div></div>
<div class="prompt"><strong>3. मेरे प्रश्न या कठिन शब्द कौन-से हैं?</strong><div class="line"></div><div class="line"></div></div>
<div class="prompt"><strong>4. इस अंश का मुख्य विचार क्या है?</strong><div class="line"></div><div class="line"></div></div>
<div class="prompt"><strong>5. आज मैं कौन-सा एक जिम्मेदार कदम चुनूँगा?</strong><div class="line"></div><div class="line"></div></div>
<div class="prompt"><strong>प्रार्थना / मनन के नोट्स</strong><div class="line"></div><div class="line"></div><div class="line"></div></div></section>
<section class="sheet"><h2>कार्यपत्र 2 — सात दिन की पठन योजना</h2>
<p><strong>सप्ताह शुरू होने की तारीख:</strong> ____________________ <strong>मुख्य विषय:</strong> ____________________</p>
<table style="width:100%;border-collapse:collapse"><thead><tr><th style="border:1px solid #9aa9bd;padding:8px">दिन</th><th style="border:1px solid #9aa9bd;padding:8px">पठन संदर्भ</th><th style="border:1px solid #9aa9bd;padding:8px">एक सीख / प्रश्न</th><th style="border:1px solid #9aa9bd;padding:8px">पूरा?</th></tr></thead><tbody>{''.join('<tr><td style="border:1px solid #9aa9bd;padding:18px">'+d+'</td><td style="border:1px solid #9aa9bd"></td><td style="border:1px solid #9aa9bd"></td><td style="border:1px solid #9aa9bd"></td></tr>' for d in ["सोमवार","मंगलवार","बुधवार","गुरुवार","शुक्रवार","शनिवार","रविवार"])}</tbody></table>
<div class="prompt"><strong>इस सप्ताह का मुख्य विचार</strong><div class="line"></div><div class="line"></div></div>
<div class="prompt"><strong>अगले सप्ताह के लिए एक छोटा लक्ष्य</strong><div class="line"></div><div class="line"></div></div></section>
<section class="sheet"><h2>कार्यपत्र 3 — प्रार्थना और मनन सूची</h2>
<p><strong>सप्ताह / महीना:</strong> ____________________</p>
<table style="width:100%;border-collapse:collapse"><thead><tr><th style="border:1px solid #9aa9bd;padding:8px">तारीख</th><th style="border:1px solid #9aa9bd;padding:8px">विषय / व्यक्ति</th><th style="border:1px solid #9aa9bd;padding:8px">प्रार्थना / अगला कदम</th><th style="border:1px solid #9aa9bd;padding:8px">फिर देखें</th></tr></thead><tbody>{''.join('<tr><td style="border:1px solid #9aa9bd;padding:20px"></td><td style="border:1px solid #9aa9bd"></td><td style="border:1px solid #9aa9bd"></td><td style="border:1px solid #9aa9bd"></td></tr>' for _ in range(8))}</tbody></table>
<p class="note">किसी दूसरे व्यक्ति की निजी जानकारी लिखते समय उसकी गोपनीयता का सम्मान करें। यह कार्यपत्र आपकी निजी उपयोग के लिए है; इसमें लिखी जानकारी इस वेबसाइट पर जमा नहीं होती।</p></section>'''
write("study/worksheets/index.html",page("बाइबिल अध्ययन कार्यपत्र — प्रिंट योग्य संसाधन","बाइबिल अध्ययन, पठन योजना और प्रार्थना के लिए मौलिक, प्रिंट योग्य हिंदी कार्यपत्र।","/study/worksheets/",worksheets_body))

# Private local-first prayer journal; all entries remain in this browser.
prayer_body = '''<header class="hero"><p class="kicker">Private • Stored on this device only</p><h1>निजी Prayer Journal</h1>
<p>अपनी प्रार्थना, धन्यवाद और मनन के नोट्स लिखें। प्रविष्टियाँ केवल इसी ब्राउज़र के local storage में रहती हैं; कोई खाता या सर्वर अपलोड नहीं है।</p>
<div class="note"><strong>गोपनीयता:</strong> यह सार्वजनिक prayer-request board नहीं है। ब्राउज़र डेटा हटाने पर प्रविष्टियाँ मिट सकती हैं। बहुत संवेदनशील व्यक्तिगत जानकारी लिखने से बचें।</div></header>
<section class="panel"><h2>नई प्रविष्टि जोड़ें</h2>
<label for="entryDate">तारीख</label><input id="entryDate" type="date">
<label for="entryTitle">विषय / शीर्षक</label><input id="entryTitle" maxlength="100" placeholder="उदाहरण: परिवार के लिए प्रार्थना">
<label for="entryNote">प्रार्थना या मनन नोट</label><textarea id="entryNote" maxlength="4000" placeholder="अपनी बात अपने शब्दों में लिखें…"></textarea>
<label for="entryStatus">स्थिति</label><select id="entryStatus"><option value="जारी">प्रार्थना जारी है</option><option value="धन्यवाद">धन्यवाद / उत्तर मिला</option><option value="फिर देखना">बाद में फिर देखें</option></select>
<div class="actions"><button id="saveEntry">प्रविष्टि सुरक्षित करें</button><button class="secondary" id="exportEntries">मेरे नोट्स Export करें</button></div><p id="journalStatus" class="status" role="status" aria-live="polite"></p></section>
<section class="panel"><h2>मेरी प्रविष्टियाँ</h2><p class="muted" id="entryCount"></p><div id="entries" class="results"></div></section>'''
prayer_js = r'''(()=>{
const KEY="hindiBiblePrivatePrayerJournalV1", $=id=>document.getElementById(id);
const status=$("journalStatus"),list=$("entries"),count=$("entryCount");
let items=[];
function load(){try{const v=JSON.parse(localStorage.getItem(KEY)||"[]");items=Array.isArray(v)?v:[];}catch(e){items=[];status.textContent="स्थानीय डेटा पढ़ने में समस्या हुई।";}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(items));return true;}catch(e){status.textContent="ब्राउज़र में स्टोरेज उपलब्ध नहीं है। अपने नोट्स Export करें।";return false;}}
function render(){
 list.replaceChildren();count.textContent=items.length+" निजी प्रविष्टियाँ";
 if(!items.length){const p=document.createElement("p");p.className="muted";p.textContent="अभी कोई प्रविष्टि नहीं है। ऊपर से पहली प्रविष्टि लिखें।";list.append(p);return;}
 [...items].sort((a,b)=>(b.date||"").localeCompare(a.date||"")).forEach(item=>{
  const card=document.createElement("article");card.className="journal-entry";
  const h=document.createElement("h3");h.textContent=item.title||"बिना शीर्षक की प्रविष्टि";
  const meta=document.createElement("p");meta.className="muted";meta.textContent=(item.date||"")+" · "+(item.status||"जारी");
  const note=document.createElement("p");note.textContent=item.note||"";
  const del=document.createElement("button");del.className="danger";del.type="button";del.textContent="इस प्रविष्टि को हटाएँ";
  del.addEventListener("click",()=>{if(confirm("क्या आप यह स्थानीय प्रविष्टि हटाना चाहते हैं?")){items=items.filter(x=>x.id!==item.id);if(save()){status.textContent="प्रविष्टि हटाई गई।";render();}}});
  card.append(h,meta,note,del);list.append(card);
 });
}
$("saveEntry").addEventListener("click",()=>{
 const title=$("entryTitle").value.trim(),note=$("entryNote").value.trim(),date=$("entryDate").value;
 if(!note){status.textContent="पहले अपना नोट लिखें।";return;}
 items.push({id:String(Date.now())+"-"+String(items.length),date,title,note,status:$("entryStatus").value});
 if(save()){status.textContent="प्रविष्टि इसी ब्राउज़र में सुरक्षित हुई।";$("entryTitle").value="";$("entryNote").value="";render();}
});
$("exportEntries").addEventListener("click",()=>{
 const text=items.map(x=>[x.date,x.title,x.status,x.note].join("\n")).join("\n\n----------------\n\n");
 const blob=new Blob([text],{type:"text/plain;charset=utf-8"}),url=URL.createObjectURL(blob),a=document.createElement("a");
 a.href=url;a.download="hindi-bible-prayer-journal.txt";a.click();URL.revokeObjectURL(url);
 status.textContent="नोट्स की टेक्स्ट फाइल आपके डिवाइस पर export की गई।";
});
$("entryDate").value=new Date().toISOString().slice(0,10);load();render();
})();'''
write("study/prayer-journal/index.html",page("निजी Prayer Journal — हिंदी बाइबिल","प्रार्थना और मनन नोट्स इसी ब्राउज़र में निजी रूप से लिखें और सुरक्षित रखें।","/study/prayer-journal/",prayer_body,prayer_js,{"@context":"https://schema.org","@type":"WebApplication","name":"निजी Prayer Journal","applicationCategory":"LifestyleApplication","operatingSystem":"Any","inLanguage":"hi","isAccessibleForFree":True,"url":BASE+"/study/prayer-journal/"}))

# Private reflection / testimony preparation. Not a public testimony board.
reflection_body = '''<header class="hero"><p class="kicker">निजी अनुभव और मनन</p><h1>मेरी विश्वास यात्रा — निजी Reflection</h1>
<p>अपने जीवन में सीखी गई बातों, धन्यवाद, प्रश्न और बदलाव के अनुभव को क्रम से लिखें। यह पेज किसी सार्वजनिक testimonial संग्रह में पोस्ट नहीं करता। आपका लेख केवल इसी ब्राउज़र में रहता है।</p>
<div class="note">किसी दूसरे व्यक्ति का नाम, फोटो या निजी घटना उसकी अनुमति के बिना साझा न करें। यदि कभी अपना अनुभव सार्वजनिक करना चाहें तो पहले अपनी और संबंधित लोगों की गोपनीयता जाँचें।</div></header>
<section class="panel">
<label for="storyDate">तारीख</label><input type="date" id="storyDate">
<label for="storyTitle">शीर्षक</label><input id="storyTitle" maxlength="120" placeholder="मेरी सीख / धन्यवाद / अनुभव">
<label for="storyBefore">पहले मैं क्या सोचता या महसूस करता था?</label><textarea id="storyBefore"></textarea>
<label for="storyLearned">मैंने क्या सीखा? कौन-सा बाइबिल अंश पढ़ा?</label><textarea id="storyLearned"></textarea>
<label for="storyNext">अब मेरा अगला व्यावहारिक कदम क्या है?</label><textarea id="storyNext"></textarea>
<div class="actions"><button id="saveStory">निजी नोट सुरक्षित करें</button><button class="secondary" id="exportStory">टेक्स्ट फाइल Export करें</button></div>
<p id="storyStatus" class="status" role="status" aria-live="polite"></p></section>
<section class="panel"><h2>पहले सुरक्षित किए गए नोट</h2><div id="storyList" class="results"></div></section>'''
reflection_js = r'''(()=>{
const KEY="hindiBiblePrivateReflectionV1",$=id=>document.getElementById(id),status=$("storyStatus"),list=$("storyList");
let items=[];try{const v=JSON.parse(localStorage.getItem(KEY)||"[]");items=Array.isArray(v)?v:[];}catch(e){}
function render(){list.replaceChildren();if(!items.length){const p=document.createElement("p");p.className="muted";p.textContent="अभी कोई निजी reflection सुरक्षित नहीं है।";list.append(p);return;}
items.slice().reverse().forEach(item=>{const box=document.createElement("article");box.className="journal-entry";const h=document.createElement("h3");h.textContent=item.title||"निजी reflection";const d=document.createElement("p");d.className="muted";d.textContent=item.date||"";const p=document.createElement("p");p.textContent="सीख: "+item.learned;box.append(h,d,p);list.append(box);});}
$("saveStory").addEventListener("click",()=>{
 const item={id:String(Date.now()),date:$("storyDate").value,title:$("storyTitle").value.trim(),before:$("storyBefore").value.trim(),learned:$("storyLearned").value.trim(),next:$("storyNext").value.trim()};
 if(!item.before&&!item.learned&&!item.next){status.textContent="पहले कोई नोट लिखें।";return;}
 items.push(item);try{localStorage.setItem(KEY,JSON.stringify(items));status.textContent="निजी note इसी ब्राउज़र में सुरक्षित हुआ।";render();}catch(e){status.textContent="स्थानीय storage उपलब्ध नहीं है; अभी export करें।";}
});
$("exportStory").addEventListener("click",()=>{
 const text=items.map(x=>[x.date,x.title,"पहले:",x.before,"सीख:",x.learned,"अगला कदम:",x.next].join("\n")).join("\n\n----------------\n\n");
 const blob=new Blob([text],{type:"text/plain;charset=utf-8"}),url=URL.createObjectURL(blob),a=document.createElement("a");a.href=url;a.download="hindi-bible-private-reflections.txt";a.click();URL.revokeObjectURL(url);status.textContent="Reflection notes export हुए।";
});
$("storyDate").value=new Date().toISOString().slice(0,10);render();
})();'''
write("study/reflection/index.html",page("मेरी विश्वास यात्रा — निजी Reflection Journal","अपने विश्वास और अध्ययन अनुभव को निजी रूप से लिखें; नोट्स सार्वजनिक नहीं होते।","/study/reflection/",reflection_body,reflection_js,{"@context":"https://schema.org","@type":"WebApplication","name":"निजी Reflection Journal","applicationCategory":"LifestyleApplication","operatingSystem":"Any","inLanguage":"hi","isAccessibleForFree":True,"url":BASE+"/study/reflection/"}))

# Free video directory: only public links, no copying/re-hosting or paid packages.
video_body = '''<header class="hero"><p class="kicker">Video Learning Resources</p><h1>हिंदी बाइबिल अध्ययन वीडियो संसाधन</h1>
<p>बाइबिल अध्ययन के लिए वीडियो और संदेश देखने के बाहरी संसाधन। वीडियो अपने मूल प्रकाशक के पेज या चैनल पर खुलते हैं; यहाँ उन्हें डाउनलोड, re-host या किसी दूसरे संगठन की सामग्री के रूप में प्रस्तुत नहीं किया गया है।</p></header>
<section class="panel"><h2>बाहरी सार्वजनिक संसाधन</h2>
<div class="card-grid">
<a class="resource-card" href="https://www.hindibiblestudy.com/videos" target="_blank" rel="noopener noreferrer"><strong>Hindi Bible Study — Free Videos</strong><p>The Good Cross की सार्वजनिक वीडियो लाइब्रेरी; सामग्री और उपलब्धता मूल वेबसाइट के नियंत्रण में है।</p><span class="muted">मूल वेबसाइट पर खोलें ↗</span></a>
<a class="resource-card" href="https://www.youtube.com/playlist?list=PLgkbyoPwHaNFXNjERggELen0bbYLfjyKL" target="_blank" rel="noopener noreferrer"><strong>संदेशों की सार्वजनिक YouTube Playlist</strong><p>मूल प्रकाशक की सार्वजनिक playlist के लिंक पर जाएँ।</p><span class="muted">YouTube पर खोलें ↗</span></a>
<a class="resource-card" href="/media/video/"><strong>हिंदी Gospel Films</strong><p>यीशु के जीवन और सुसमाचार पर आधारित स्वतंत्र video resources।</p><span class="muted">हमारी वीडियो निर्देशिका →</span></a>
<a class="resource-card" href="/media/audio/"><strong>Audio Bible और Radio</strong><p>आधिकारिक audio और radio प्रदाताओं तक पहुँचें।</p><span class="muted">ऑडियो संसाधन →</span></a>
</div></section>
<section class="panel"><h2>वीडियो देखते समय अध्ययन कैसे करें?</h2>
<p>वीडियो के विषय को बाइबिल के मूल अध्याय से मिलाएँ। वक्ता के मुख्य दावे लिखें, संबंधित पदों को पूरे संदर्भ में पढ़ें और किसी अनिश्चित दावे की स्वतंत्र जाँच करें। वीडियो का शीर्षक या प्रस्तुति अपने आप में किसी व्याख्या को प्रमाणित नहीं करती।</p>
<div class="actions"><a class="btn" href="/passage/">Passage Finder</a><a class="btn secondary" href="/study/worksheets/">Study Worksheet</a></div></section>
<section class="note"><strong>स्वामित्व और उपलब्धता:</strong> बाहरी वीडियो, चैनल और playlist के नियम, भाषा, विज्ञापन और उपलब्धता उनके मूल प्रदाताओं के अधीन हैं। इस वेबसाइट का उनसे कोई स्वामित्व या आधिकारिक संबंध नहीं है। Paid/premium पैकेज इस साइट में जोड़े नहीं गए हैं।</section>'''
write("study/videos/index.html",page("हिंदी बाइबिल अध्ययन वीडियो — सार्वजनिक संसाधन","मुफ्त हिंदी बाइबिल अध्ययन वीडियो और सार्वजनिक संदेश playlist के बाहरी लिंक।","/study/videos/",video_body,kind if False else ""))

# Original CSS-based visual learning card gallery (not third-party photographs).
gallery_body = '''<header class="hero"><p class="kicker">Visual Study Gallery</p><h1>बाइबिल अध्ययन Visual Gallery</h1>
<p>पढ़ने की प्रक्रिया को चार छोटे दृश्य चरणों में देखें। ये इस वेबसाइट के मौलिक CSS अध्ययन कार्ड हैं; किसी ministry, व्यक्ति या संस्था की तस्वीरें नहीं हैं।</p></header>
<section class="visual-grid">
<article class="visual"><small>01 · READ</small><strong>पाठ को ध्यान से पढ़ें</strong><span>अनुच्छेद और आसपास के संदर्भ को पहचानें।</span><a href="/reader/">Quick Reader खोलें →</a></article>
<article class="visual"><small>02 · OBSERVE</small><strong>क्या लिखा है?</strong><span>मुख्य शब्द, पात्र, कारण और परिणाम नोट करें।</span><a href="/study/worksheets/">अध्ययन कार्यपत्र →</a></article>
<article class="visual"><small>03 · UNDERSTAND</small><strong>अर्थ और संदर्भ समझें</strong><span>लेखक, पाठक और साहित्यिक शैली पर विचार करें।</span><a href="/study/articles/read-the-bible-in-context/">संदर्भ गाइड →</a></article>
<article class="visual"><small>04 · APPLY</small><strong>एक जिम्मेदार कदम चुनें</strong><span>जो सीखा है उसे व्यवहार में लाने की योजना बनाएँ।</span><a href="/study/prayer-journal/">निजी मनन नोट →</a></article>
</section>
<section class="panel"><h2>अपना Verse Card बनाएँ</h2><p>किसी पद को अपनी पसंद के रंग और आकार में साझा करने योग्य इमेज में बदलें।</p><a class="btn" href="/verse-cards/">Verse Picture Maker खोलें →</a></section>
<section class="note">यह पेज किसी अन्य वेबसाइट की फोटो गैलरी या निजी लोगों की तस्वीरें कॉपी नहीं करता। आपकी बनाई गई Verse Card इमेज आपके डिवाइस में तैयार होती है।</section>'''
write("study/gallery/index.html",page("हिंदी बाइबिल Visual Gallery — अध्ययन कार्ड","बाइबिल अध्ययन के लिए मौलिक visual cards और Verse Picture Maker।","/study/gallery/",gallery_body))

# Community hub: use existing share features; no public forum or user accounts.
community_body = '''<header class="hero"><p class="kicker">Study Together</p><h1>साथ मिलकर बाइबिल अध्ययन करें</h1>
<p>किसी मित्र, परिवार या अध्ययन समूह के साथ अध्याय सूची, पद संदर्भ और अध्ययन कार्यपत्र साझा करें। यह पेज किसी सार्वजनिक फोरम या सदस्य खाते का दावा नहीं करता।</p></header>
<section class="card-grid">
<a class="resource-card" href="/playlists/"><strong>Shareable Reading Playlist</strong><p>चुने हुए अध्याय क्रम में रखें और URL के माध्यम से साझा करें।</p></a>
<a class="resource-card" href="/embed/"><strong>अपनी वेबसाइट में Passage Finder</strong><p>चर्च, ब्लॉग या समूह वेबसाइट में responsive Bible reference finder जोड़ें।</p></a>
<a class="resource-card" href="/verse-cards/"><strong>Verse Picture Maker</strong><p>किसी पद की मौलिक image बनाकर अपने डिवाइस से साझा करें।</p></a>
<a class="resource-card" href="/study/worksheets/"><strong>Printable Study Worksheets</strong><p>समूह चर्चा, पठन योजना और व्यक्तिगत मनन के लिए कार्यपत्र।</p></a>
</section>
<section class="panel"><h2>विचार साझा करने के सरल नियम</h2>
<ul><li>पद के साथ पुस्तक, अध्याय और पद संख्या साझा करें।</li><li>एक पद के साथ उसका पूरा अनुच्छेद भी पढ़ें।</li><li>दूसरे व्यक्ति की निजता और अलग दृष्टिकोण का सम्मान करें।</li><li>किसी निजी प्रार्थना या अनुभव को अनुमति के बिना सार्वजनिक न करें।</li><li>किसी गंभीर संकट में केवल ऑनलाइन चर्चा पर निर्भर न रहें; योग्य स्थानीय सहायता लें।</li></ul>
<div class="actions"><button id="shareCommunity">इस अध्ययन केंद्र का लिंक साझा करें</button><button class="secondary" id="copyCommunity">लिंक कॉपी करें</button></div><p id="communityStatus" class="status" role="status" aria-live="polite"></p></section>'''
community_js = r'''(()=>{
const status=document.getElementById("communityStatus"),url=location.href;
document.getElementById("shareCommunity").addEventListener("click",async()=>{
 if(navigator.share){try{await navigator.share({title:"हिंदी बाइबिल अध्ययन केंद्र",text:"बाइबिल अध्ययन लेख, कार्यपत्र और साझा पठन संसाधन",url});status.textContent="Share panel खुला।";}catch(e){status.textContent="Sharing रद्द की गई या उपलब्ध नहीं है।";}}
 else {try{await navigator.clipboard.writeText(url);status.textContent="लिंक कॉपी हो गया।";}catch(e){status.textContent="लिंक कॉपी नहीं हुआ; ब्राउज़र address bar से कॉपी करें।";}}
});
document.getElementById("copyCommunity").addEventListener("click",async()=>{try{await navigator.clipboard.writeText(url);status.textContent="लिंक कॉपी हो गया।";}catch(e){status.textContent="लिंक कॉपी नहीं हुआ।";}});
})();'''
write("study/community/index.html",page("हिंदी बाइबिल अध्ययन Community — साथ मिलकर पढ़ें","पठन सूची, कार्यपत्र और Bible passage links मित्रों और अध्ययन समूहों के साथ साझा करें।","/study/community/",community_body,community_js,{"@context":"https://schema.org","@type":"WebPage","name":"हिंदी बाइबिल अध्ययन Community","description":"साझा पठन सूची और अध्ययन संसाधन।","inLanguage":"hi","url":BASE+"/study/community/","isAccessibleForFree":True}))

# Study center hub. Explicitly separates original local resources from third-party provider links.
hub_cards = [
("/study/articles/","हिंदी अध्ययन लेख","7 मौलिक और विस्तृत लेख—पाठ, संदर्भ, प्रार्थना, विश्वास, क्षमा और जीवन के निर्णय।"),
("/study/faq/","FAQ और सहायता","वेबसाइट, पाठ, Privacy, offline और अध्ययन साधनों के स्पष्ट उत्तर।"),
("/study/worksheets/","Printable Worksheets","पाठ अध्ययन, सात-दिवसीय पठन और प्रार्थना के लिए प्रिंट योग्य कार्यपत्र।"),
("/study/prayer-journal/","Private Prayer Journal","अपने नोट्स इसी डिवाइस में निजी रूप से लिखें और export करें।"),
("/study/reflection/","मेरी विश्वास यात्रा","निजी Reflection लिखें; यह कोई सार्वजनिक testimonial पोस्ट नहीं करता।"),
("/study/videos/","वीडियो संसाधन","सार्वजनिक Bible study videos और स्वतंत्र audio/video प्रदाताओं के लिंक।"),
("/study/gallery/","Visual Study Gallery","चार मौलिक अध्ययन कार्ड और Verse Picture Maker।"),
("/study/community/","Study Together","Reading playlists, worksheets और Passage Finder को साझा करें।"),
("/study/worksheets/","मुफ्त अध्ययन डाउनलोड","कार्यपत्रों को प्रिंट करें या ब्राउज़र में PDF के रूप में सहेजें।")
]
hub_html = ''.join('<a class="resource-card" href="'+u+'"><strong>'+escape(t)+'</strong><p>'+escape(d)+'</p><span class="muted">खोलें →</span></a>' for u,t,d in hub_cards)
hub_body = f'''<header class="hero"><p class="kicker">Hindi Bible Study & Learning Center</p>
<h1>हिंदी बाइबिल अध्ययन केंद्र</h1>
<p>बाइबिल पढ़ने के साथ अध्ययन लेख, प्रश्न-जवाब, कार्यपत्र, निजी प्रार्थना नोट्स, वीडियो संसाधन और समूह में साझा करने के साधन। ये सभी स्थानीय अध्ययन सुविधाएँ बिना खाते और बिना सदस्यता के उपलब्ध हैं।</p>
<div class="actions"><a class="btn" href="/study/articles/">अध्ययन लेख पढ़ें</a><a class="btn secondary" href="/reader/">बाइबिल पढ़ें</a></div></header>
<section class="panel"><h2>अध्ययन और उपयोगी संसाधन</h2><div class="card-grid">{hub_html}</div></section>
<section class="panel"><h2>अध्ययन कैसे शुरू करें?</h2>
<ol><li>एक छोटा अनुच्छेद चुनें और पूरा संदर्भ पढ़ें।</li><li>अवलोकन करें: पाठ में क्या लिखा है?</li><li>समझें: लेखक और मूल पाठक के संदर्भ में इसका अर्थ क्या है?</li><li>लागू करें: आज कौन-सा एक जिम्मेदार कदम लिया जा सकता है?</li><li>अपने प्रश्न और सीख को कार्यपत्र या निजी जर्नल में लिखें।</li></ol>
<p><a href="/study/articles/how-to-study-the-bible/">बाइबिल अध्ययन की विस्तृत विधि पढ़ें →</a></p></section>
<section class="note"><strong>सामग्री और पारदर्शिता:</strong> इस केंद्र के लेख और कार्यपत्र मौलिक रूप से तैयार किए गए हैं। बाहरी वीडियो/वेबसाइट अपने मूल प्रदाताओं पर खुलते हैं। यहाँ किसी दूसरे संगठन के लेख, फोटो, वीडियो, testimonial, भुगतान प्रणाली या premium membership की प्रतिलिपि नहीं की गई है।</section>'''
hub_schema={"@context":"https://schema.org","@type":"CollectionPage","name":"हिंदी बाइबिल अध्ययन केंद्र","description":"मौलिक हिंदी बाइबिल अध्ययन लेख, FAQ, worksheet, private prayer journal और study resources।","inLanguage":"hi","url":BASE+"/study/","isAccessibleForFree":True,"numberOfItems":len(hub_cards)}
write("study/index.html",page("हिंदी बाइबिल अध्ययन केंद्र — लेख, FAQ और संसाधन","मौलिक हिंदी बाइबिल अध्ययन लेख, FAQ, प्रिंट योग्य कार्यपत्र, निजी Prayer Journal और वीडियो संसाधन।","/study/",hub_body,schema=hub_schema))

# Add relevant links to existing navigation pages, preserving existing content.
def add_link(relpath, markup):
    f=ROOT/relpath
    if not f.exists():
        return False
    text=f.read_text(encoding="utf-8")
    if 'href="/study/"' in text:
        return False
    marker="</main>"
    if marker not in text:
        marker="</body>"
    if marker not in text:
        raise SystemExit("Cannot add study hub link safely to "+str(f))
    text=text.replace(marker,markup+marker,1)
    f.write_text(text,encoding="utf-8")
    return True

hub_link='<section class="panel"><h2>हिंदी बाइबिल अध्ययन केंद्र</h2><p><a href="/study/">अध्ययन लेख, FAQ, प्रिंट योग्य कार्यपत्र और निजी Prayer Journal खोलें →</a></p></section>'
add_link("index.html",hub_link)
add_link("reader/index.html",'<p class="study-hub-link"><a href="/study/">लेख, कार्यपत्र और निजी Prayer Journal — अध्ययन केंद्र →</a></p>')
add_link("resources/index.html",'<p class="study-hub-link"><a href="/study/">हिंदी बाइबिल अध्ययन केंद्र: लेख, FAQ और worksheets →</a></p>')
add_link("media/index.html",'<p class="study-hub-link"><a href="/study/videos/">Bible Study वीडियो और लेख संसाधन →</a></p>')

# Add all new pages to the sitemap without deleting or replacing existing URLs.
sitemap=ROOT/"sitemap.xml"
if not sitemap.exists():
    raise SystemExit("sitemap.xml missing; refusing to publish study center pages without the existing sitemap.")
sm=sitemap.read_text(encoding="utf-8")
new_paths=[
"/study/","/study/articles/",
]+["/study/articles/"+a["slug"]+"/" for a in ARTICLES]+[
"/study/faq/","/study/worksheets/","/study/prayer-journal/","/study/reflection/",
"/study/videos/","/study/gallery/","/study/community/"
]
for path in new_paths:
    url=BASE+path
    if url not in sm:
        if "</urlset>" not in sm:
            raise SystemExit("Unexpected sitemap format; refusing to rewrite.")
        sm=sm.replace("</urlset>",f"<url><loc>{url}</loc><lastmod>{TODAY}</lastmod></url></urlset>",1)
sitemap.write_text(sm,encoding="utf-8")

# Validate all generated outputs, all article content sizes and local chapter targets.
for path in [
"study/index.html","study/articles/index.html","study/faq/index.html",
"study/worksheets/index.html","study/prayer-journal/index.html","study/reflection/index.html",
"study/videos/index.html","study/gallery/index.html","study/community/index.html"
]:
    f=ROOT/path
    if not f.exists() or f.stat().st_size<1400:
        raise SystemExit("Generated study page missing or too small: "+path)
for a in ARTICLES:
    f=ROOT/"study"/"articles"/a["slug"]/"index.html"
    if not f.exists() or f.stat().st_size<3500:
        raise SystemExit("Generated article missing or too small: "+a["slug"])
    if "href=" not in f.read_text(encoding="utf-8"):
        raise SystemExit("Article has no internal links: "+a["slug"])
if len(new_paths)!=16:
    raise SystemExit("Study center sitemap count validation failed: expected 16, got "+str(len(new_paths)))
for url in [BASE+p for p in new_paths]:
    if url not in sm:
        raise SystemExit("Missing study sitemap URL: "+url)
if not (ROOT/"bible"/"43"/"1.html").exists() or not (ROOT/"bible"/"59"/"1.html").exists():
    raise SystemExit("Required Bible chapter targets missing.")
print("Hindi Bible Study Center generated: 16 static pages (7 original long-form articles, searchable article index, FAQ, printable worksheets, local-only Prayer Journal and reflection, public free-video links, visual gallery and shareable community hub); sitemap and internal links verified.")
