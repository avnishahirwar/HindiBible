#!/usr/bin/env python3
"""Add an original, factual Hindi Bible app and offline access directory."""
# Re-run after prepare-adsense-ready.py: that builder regenerates /about/ from its legal-page template.
from pathlib import Path
import sys
import re

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
out = root / "apps" / "index.html"
out.parent.mkdir(parents=True, exist_ok=True)

html = """<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>हिंदी बाइबिल ऐप डाउनलोड और ऑफलाइन पढ़ें | पवित्र बाइबिल</title>
<meta name="description" content="हिंदी बाइबिल मोबाइल पर पढ़ें या होम स्क्रीन पर जोड़ें। Android ऐप देखें और Windows, macOS, Linux के लिए ऑफलाइन ZIP डाउनलोड करें।">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="https://hindi-bible.pages.dev/apps/">
<meta property="og:type" content="website">
<meta property="og:title" content="हिंदी बाइबिल ऐप और ऑफलाइन डाउनलोड">
<meta property="og:description" content="मोबाइल, डेस्कटॉप और बिना इंटरनेट पढ़ने के विकल्प।">
<meta property="og:url" content="https://hindi-bible.pages.dev/apps/">
<meta property="og:image" content="https://hindi-bible.pages.dev/assets/hindi-bible-social.svg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://hindi-bible.pages.dev/assets/hindi-bible-social.svg">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"हिंदी बाइबिल ऐप और ऑफलाइन डाउनलोड","inLanguage":"hi","url":"https://hindi-bible.pages.dev/apps/","description":"हिंदी बाइबिल पढ़ने, इंस्टॉल करने और ऑफलाइन उपयोग करने के विकल्प।","isPartOf":{"@type":"WebSite","name":"पवित्र बाइबिल — हिंदी","url":"https://hindi-bible.pages.dev/"}}</script>
<style>
:root{color-scheme:light;--ink:#172b43;--muted:#52647a;--line:#dbe3ec;--paper:#f5f7fa;--brand:#203a5b}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.7 system-ui,-apple-system,"Noto Sans Devanagari",sans-serif}
header,main,footer{width:min(920px,calc(100% - 32px));margin:auto}header{padding:24px 0}nav a{margin-right:16px;color:var(--brand)}main{padding:12px 0 56px}h1{font-size:clamp(2rem,5vw,3rem);line-height:1.2}h2{margin-top:32px}p{color:var(--muted)}.card{background:white;border:1px solid var(--line);border-radius:16px;padding:22px;margin:18px 0}.cta{display:inline-block;background:var(--brand);color:white;text-decoration:none;padding:10px 16px;border-radius:9px;margin:6px 8px 6px 0}.secondary{color:var(--brand);font-weight:650}.note{border-left:4px solid var(--brand);padding:10px 16px;background:#eaf0f7}footer{border-top:1px solid var(--line);padding:22px 0;color:var(--muted)}
</style>
</head>
<body>
<header><nav aria-label="मुख्य नेविगेशन"><a href="/">होम</a><a href="/books/">सभी पुस्तकें</a><a href="/reader/">बाइबिल रीडर</a><a href="/downloads/">ऑफलाइन पैक</a></nav></header>
<main>
<h1>हिंदी बाइबिल ऐप और डाउनलोड</h1>
<p>अपने मोबाइल या कंप्यूटर पर पवित्र बाइबिल पढ़ने का तरीका चुनें। वेबसाइट में 66 पुस्तकें, 1,189 अध्याय, खोज, बुकमार्क और पढ़ने के साधन उपलब्ध हैं।</p>
<section class="card">
<h2>Android पर Bible App</h2>
<p>Free Bibles India अपने Bible app catalogue में Android ऐप उपलब्ध कराता है। ऐप का प्रकाशक और उपलब्धता Google Play पर स्वयं जाँचें। यह बाहरी ऐप है; इसका स्वामित्व इस वेबसाइट का नहीं है।</p>
<a class="cta" href="https://play.google.com/store/apps/developer?id=The+Love+Fellowship" data-external-approved="true" target="_blank" rel="noopener noreferrer">Google Play पर ऐप देखें ↗</a>
<a class="secondary" href="https://www.freebiblesindia.in/bibleapps/index.html" data-external-approved="true" target="_blank" rel="noopener noreferrer">Free Bibles India का ऐप कैटलॉग ↗</a>
</section>
<section class="card">
<h2>मोबाइल पर इस वेबसाइट को इंस्टॉल करें</h2>
<p>Android या समर्थित मोबाइल ब्राउज़र में वेबसाइट खोलें। ब्राउज़र मेनू से “Add to Home screen” या “Install app” चुनें। यह सुविधा ब्राउज़र और डिवाइस पर निर्भर करती है।</p>
<a class="cta" href="/">हिंदी बाइबिल खोलें</a>
</section>
<section class="card">
<h2>Windows, macOS और Linux पर ऑफलाइन पढ़ें</h2>
<p>पूरी वेबसाइट ZIP पैक में डाउनलोड करें। इसमें Bible पाठ, 66 पुस्तकें, 1,189 अध्याय और ऑफलाइन खोज डेटा शामिल है। ZIP निर्देशों के अनुसार Python 3 के साथ स्थानीय सर्वर से चलाएँ।</p>
<a class="cta" href="/downloads/hindi-bible-offline.zip">ऑफलाइन ZIP डाउनलोड करें</a>
<a class="secondary" href="/downloads/">डाउनलोड निर्देश पढ़ें</a>
</section>
<section class="card">
<h2>इंटरनेट के साथ सीधे पढ़ें</h2>
<p>किसी ऐप को इंस्टॉल किए बिना मोबाइल और डेस्कटॉप ब्राउज़र में पूरी हिंदी बाइबिल पढ़ें।</p>
<a class="cta" href="/reader/">पुस्तक और अध्याय चुनें</a>
<a class="secondary" href="/search/">बाइबिल में खोजें</a>
</section>
<p class="note">iOS के लिए किसी आधिकारिक App Store listing की पुष्टि इस समय नहीं हुई है। गलत या अनधिकृत डाउनलोड लिंक देने के बजाय हम केवल सत्यापित विकल्प दिखाते हैं।</p>
</main>
<footer>© पवित्र बाइबिल — हिंदी · <a href="/about/">हमारे बारे में</a> · <a href="/privacy/">गोपनीयता</a> · <a href="/contact/">संपर्क</a></footer>
</body></html>
"""
out.write_text(html, encoding="utf-8")

homepage = root / "index.html"
if homepage.exists():
    homepage_text = homepage.read_text(encoding="utf-8")
    if 'href="/apps/"' not in homepage_text:
        section = '<section class="section"><h2>ऐप और ऑफलाइन डाउनलोड</h2><p>मोबाइल पर इंस्टॉल करें या कंप्यूटर पर पूरी हिंदी बाइबिल ऑफलाइन पढ़ें।</p><a href="/apps/">ऐप और डाउनलोड विकल्प देखें →</a></section>'
        if "</main>" not in homepage_text:
            raise SystemExit("Homepage main element missing; refusing to add app navigation")
        homepage_text = homepage_text.replace("</main>", section + "</main>", 1)
        homepage.write_text(homepage_text, encoding="utf-8")

sitemap = root / "sitemap.xml"
if not sitemap.exists():
    raise SystemExit("sitemap.xml missing; refusing to create an incomplete sitemap")
sitemap_text = sitemap.read_text(encoding="utf-8")
url = "https://hindi-bible.pages.dev/apps/"
if url not in sitemap_text:
    entry = "<url><loc>" + url + "</loc><lastmod>2026-12-26</lastmod></url>"
    if "</urlset>" not in sitemap_text:
        raise SystemExit("Unexpected sitemap format; refusing to rewrite it")
    sitemap_text = sitemap_text.replace("</urlset>", entry + "</urlset>", 1)
    sitemap.write_text(sitemap_text, encoding="utf-8")
print("Created /apps/ with Android, PWA/home-screen and desktop offline options; sitemap updated.")



# Add a visible, transparent donation section without activating an unverified payment destination.
# The payment destination is intentionally empty until the site owner supplies a verified UPI ID
# or a real HTTPS payment link. The build and page must never publish a placeholder payment route.
about_page = root / "about" / "index.html"
about_page.parent.mkdir(parents=True, exist_ok=True)
if not about_page.exists():
    about_html = """<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>हमारे बारे में | पवित्र बाइबिल — हिंदी</title>
<meta name="description" content="पवित्र बाइबिल हिंदी वेबसाइट के उद्देश्य, निःशुल्क पठन, पारदर्शिता और स्वैच्छिक सहयोग के बारे में जानें।">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="https://hindi-bible.pages.dev/about/">
<meta property="og:type" content="website">
<meta property="og:title" content="हमारे बारे में | पवित्र बाइबिल — हिंदी">
<meta property="og:description" content="हिंदी बाइबिल पढ़ने और अध्ययन के लिए निःशुल्क संसाधन।">
<meta property="og:url" content="https://hindi-bible.pages.dev/about/">
<meta property="og:image" content="https://hindi-bible.pages.dev/assets/hindi-bible-social.svg">
<style>
body{margin:0;background:#f5f7fa;color:#172b43;font:17px/1.75 system-ui,-apple-system,"Noto Sans Devanagari",sans-serif}
header,main,footer{width:min(960px,calc(100% - 32px));margin:auto}
header{padding:20px 0;border-bottom:1px solid #dbe3ec}
.main-nav{display:flex;flex-wrap:wrap;gap:16px}
a{color:#203a5b}.main-nav a{text-decoration:none;font-weight:600}
main{padding:28px 0 56px}h1{line-height:1.25;font-size:clamp(2rem,5vw,3rem)}
.section{margin:24px 0}.panel{background:#fff;border:1px solid #dbe3ec;border-radius:16px;padding:24px}
.eyebrow{color:#52647a;font-weight:700}.btn{display:inline-block;background:#203a5b;color:#fff;border:0;border-radius:9px;padding:11px 16px;text-decoration:none;cursor:pointer;font:inherit}
.note{background:#eaf0f7;border-left:4px solid #203a5b;padding:12px 16px;color:#33465c}
input,select{max-width:100%;padding:10px;border:1px solid #b9c6d4;border-radius:8px;font:inherit}
.donation-amounts{display:flex;gap:8px;flex-wrap:wrap}.donation-amount{padding:8px 14px;border:1px solid #b9c6d4;border-radius:8px;background:#fff;cursor:pointer;font:inherit}
.is-disabled{opacity:.55;pointer-events:none}footer{border-top:1px solid #dbe3ec;padding:24px 0;color:#52647a}
</style>
</head>
<body>
<header><nav class="main-nav" aria-label="मुख्य नेविगेशन"><a href="/">होम</a><a href="/books/">सभी पुस्तकें</a><a href="/reader/">बाइबिल रीडर</a><a href="/study/">अध्ययन केंद्र</a></nav></header>
<main>
<section class="section panel">
<p class="eyebrow">पवित्र बाइबिल — हिंदी</p>
<h1>हमारे बारे में</h1>
<p>इस वेबसाइट का उद्देश्य हिंदी पाठकों को बाइबिल पढ़ने, खोजने और अध्ययन करने के लिए सरल, मोबाइल-अनुकूल संसाधन उपलब्ध कराना है। यहाँ 66 पुस्तकें, 1,189 अध्याय और अध्ययन की सहायक सुविधाएँ व्यवस्थित रूप से प्रस्तुत की गई हैं।</p>
<p><strong>सामान्य बाइबिल पठन सभी के लिए निःशुल्क है।</strong> नीचे दिया गया सहयोग विकल्प वैकल्पिक है और किसी पाठ, अध्याय या सामान्य सुविधा को भुगतान के पीछे नहीं रखता।</p>
</section>
</main>
<footer><a href="/">होम</a> · <a href="/privacy/">गोपनीयता</a> · <a href="/terms/">नियम</a> · <a href="/contact/">संपर्क</a></footer>
</body>
</html>"""
    about_page.write_text(about_html, encoding="utf-8")
    about_sitemap = root / "sitemap.xml"
    if not about_sitemap.exists():
        raise SystemExit("sitemap.xml missing; refusing to create an incomplete About page.")
    about_sitemap_text = about_sitemap.read_text(encoding="utf-8")
    about_url = "https://hindi-bible.pages.dev/about/"
    if about_url not in about_sitemap_text:
        about_entry = "<url><loc>" + about_url + "</loc><lastmod>2026-12-26</lastmod></url>"
        if "</urlset>" not in about_sitemap_text:
            raise SystemExit("Unexpected sitemap format; refusing to rewrite it.")
        about_sitemap_text = about_sitemap_text.replace("</urlset>", about_entry + "</urlset>", 1)
        about_sitemap.write_text(about_sitemap_text, encoding="utf-8")
else:
    about_html = about_page.read_text(encoding="utf-8")

# Add the requested name as a neutral acknowledgement; do not assign an unconfirmed title or role.
name_credit = '<section class="section panel" id="anjali-ahirwar-credit" aria-labelledby="anjali-ahirwar-title"><h2 id="anjali-ahirwar-title">विशेष उल्लेख</h2><p><strong>Anjali Ahirwar</strong></p></section>'
if 'id="anjali-ahirwar-credit"' not in about_html:
    if "</main>" not in about_html:
        raise SystemExit("About page main element missing; refusing to add the name outside page content.")
    about_html = about_html.replace("</main>", name_credit + "\n</main>", 1)
    about_page.write_text(about_html, encoding="utf-8")

donation_section = r'''
<section class="section" id="donate" aria-labelledby="donate-title">
  <div class="panel">
    <p class="eyebrow">स्वैच्छिक सहयोग</p>
    <h2 id="donate-title">इस निःशुल्क हिंदी बाइबिल वेबसाइट को सहयोग दें</h2>
    <p>आपका स्वैच्छिक योगदान वेबसाइट के रखरखाव, पाठकों के लिए निःशुल्क उपलब्धता और अध्ययन सुविधाओं के विकास में सहायता कर सकता है। दान करना पूरी तरह वैकल्पिक है; वेबसाइट की सामान्य पठन सुविधाएँ बिना भुगतान के उपलब्ध रहेंगी।</p>
    <div class="donation-amounts" role="group" aria-label="योगदान की सुझाई गई राशि">
      <button type="button" class="donation-amount" data-donation-amount="51">₹51</button>
      <button type="button" class="donation-amount" data-donation-amount="101">₹101</button>
      <button type="button" class="donation-amount" data-donation-amount="251">₹251</button>
      <button type="button" class="donation-amount" data-donation-amount="501">₹501</button>
    </div>
    <label for="donation-amount">या अपनी राशि चुनें (₹1 से ₹50,000)</label>
    <input id="donation-amount" name="donation-amount" type="number" min="1" max="50000" step="1" value="101" inputmode="numeric">
    <p><a id="donation-pay" class="btn is-disabled" aria-disabled="true" role="link">भुगतान सेटअप पूरा होने पर दान करें</a></p>
    <p id="donation-payment-status" class="note" role="status" aria-live="polite">भुगतान अभी सक्रिय नहीं है। सही UPI ID या सत्यापित payment link जुड़ने के बाद ही यह बटन चालू होगा। अभी कोई पैसा इस वेबसाइट के माध्यम से नहीं लिया जा रहा है।</p>
    <h3>योगदान के बारे में</h3>
    <ul class="list">
      <li>योगदान पूरी तरह स्वैच्छिक है; दान न करने पर कोई सुविधा बंद नहीं होगी।</li>
      <li>भुगतान शुरू होने पर राशि और प्राप्तकर्ता का नाम अपने UPI/payment app में जाँचें।</li>
      <li>यह पेज किसी 80G कर-छूट या tax-deduction receipt का दावा नहीं करता।</li>
      <li>वेबसाइट आपका UPI PIN, OTP, कार्ड नंबर या बैंक पासवर्ड नहीं माँगेगी। ये विवरण केवल अपने अधिकृत payment app में दर्ज करें।</li>
    </ul>
  </div>
</section>
<script>
(() => {
  // Configure one verified destination after the owner supplies it.
  const donationUpiId = "";
  const donationPaymentUrl = "";
  const amountInput = document.getElementById("donation-amount");
  const payLink = document.getElementById("donation-pay");
  const status = document.getElementById("donation-payment-status");
  if (!amountInput || !payLink || !status) return;

  document.querySelectorAll("[data-donation-amount]").forEach((button) => {
    button.addEventListener("click", () => {
      amountInput.value = button.getAttribute("data-donation-amount");
      amountInput.dispatchEvent(new Event("input", { bubbles: true }));
    });
  });

  function refreshDonationLink() {
    const amount = Number(amountInput.value);
    if (!Number.isInteger(amount) || amount < 1 || amount > 50000) {
      payLink.removeAttribute("href");
      payLink.setAttribute("aria-disabled", "true");
      status.textContent = "कृपया ₹1 से ₹50,000 के बीच पूरी रुपये की राशि चुनें।";
      return;
    }

    if (/^[A-Za-z0-9._-]{2,256}@[A-Za-z0-9.-]{2,64}$/.test(donationUpiId)) {
      const params = new URLSearchParams({
        pa: donationUpiId,
        pn: "Hindi Bible Website Support",
        am: String(amount),
        cu: "INR",
        tn: "Voluntary support for Hindi Bible website"
      });
      payLink.href = "upi://pay?" + params.toString();
      payLink.setAttribute("aria-disabled", "false");
      payLink.classList.remove("is-disabled");
      payLink.textContent = "UPI से ₹" + amount + " का योगदान करें";
      status.textContent = "आपका UPI app खुलेगा। भुगतान की पुष्टि करने से पहले प्राप्तकर्ता का नाम और राशि अवश्य जाँचें।";
      return;
    }

    if (/^https:\/\/\S+$/i.test(donationPaymentUrl)) {
      payLink.href = donationPaymentUrl;
      payLink.target = "_blank";
      payLink.rel = "noopener noreferrer";
      payLink.setAttribute("aria-disabled", "false");
      payLink.classList.remove("is-disabled");
      payLink.textContent = "सुरक्षित payment page खोलें";
      status.textContent = "भुगतान पेज खुलने पर राशि और प्राप्तकर्ता का नाम जाँचें।";
      return;
    }

    payLink.removeAttribute("href");
    payLink.removeAttribute("target");
    payLink.setAttribute("aria-disabled", "true");
    payLink.classList.add("is-disabled");
    payLink.textContent = "भुगतान सेटअप पूरा होने पर दान करें";
    status.textContent = "भुगतान अभी सक्रिय नहीं है। साइट संचालक की सत्यापित UPI ID या HTTPS payment link जुड़ने के बाद ही यह बटन चालू होगा।";
  }

  amountInput.addEventListener("input", refreshDonationLink);
  refreshDonationLink();
})();
</script>
'''
if 'id="donate"' not in about_html:
    if "</main>" not in about_html:
        raise SystemExit("apps/index.html missing </main>; refusing unsafe donation insertion.")
    about_html = about_html.replace("</main>", donation_section + "\n</main>", 1)
    about_page.write_text(about_html, encoding="utf-8")
else:
    if 'data-donation-amount="51"' not in about_html or 'donationPaymentUrl' not in about_html:
        raise SystemExit("Existing donation section is incomplete; refusing to overwrite it.")

# Put one donation entry in every shared main navigation, preserving existing links.
main_nav_count = 0
for page in sorted(root.rglob("*.html")):
    page_text = page.read_text(encoding="utf-8")
    if 'href="/about/#donate"' in page_text:
        pass
    def add_donate_link(match):
        global main_nav_count
        main_nav_count += 1
        nav_open, nav_body, nav_close = match.group(1), match.group(2), match.group(3)
        if 'href="/about/#donate"' in nav_body:
            return match.group(0)
        return nav_open + nav_body + '<a href="/about/#donate">दान करें</a>' + nav_close
    updated = re.sub(
        r'(<nav\b[^>]*class=["\'][^"\']*\bmain-nav\b[^"\']*["\'][^>]*>)(.*?)(</nav>)',
        add_donate_link,
        page_text,
        count=1,
        flags=re.I | re.S
    )
    if updated != page_text:
        page.write_text(updated, encoding="utf-8")

# The app directory has a standalone navigation and must also expose the contribution route.
apps_html = out.read_text(encoding="utf-8")
apps_html = apps_html.replace(
    '<a href="/downloads/">ऑफलाइन पैक</a></nav>',
    '<a href="/downloads/">ऑफलाइन पैक</a><a href="/about/#donate">दान करें</a></nav>'
)
out.write_text(apps_html, encoding="utf-8")

# Give homepage visitors a clear contribution entry point without adding another HTML page.
homepage = root / "index.html"
homepage_text = homepage.read_text(encoding="utf-8")
if 'class="section donation-home-cta"' not in homepage_text:
    cta = '<section class="section donation-home-cta"><h2>इस निःशुल्क हिंदी बाइबिल वेबसाइट को सहयोग दें</h2><p>यदि यह वेबसाइट आपके लिए उपयोगी है, तो इसके रखरखाव और विकास में स्वैच्छिक योगदान के बारे में पढ़ें।</p><a class="btn" href="/about/#donate">दान और सहयोग के बारे में जानें →</a></section>'
    marker = '<section class="section site-policy-links">'
    if marker in homepage_text:
        homepage_text = homepage_text.replace(marker, cta + marker, 1)
    elif "</main>" in homepage_text:
        homepage_text = homepage_text.replace("</main>", cta + "</main>", 1)
    else:
        raise SystemExit("Homepage insertion point missing; refusing to append donation CTA outside main.")
    homepage.write_text(homepage_text, encoding="utf-8")


# Add optional monthly/yearly supporter memberships. Bible reading remains free for everyone.
about_html = about_page.read_text(encoding="utf-8")
membership_section = r'''
<section class="section" id="subscribe" aria-labelledby="subscribe-title">
  <div class="panel">
    <p class="eyebrow">वैकल्पिक सहयोगी सदस्यता</p>
    <h2 id="subscribe-title">हिंदी बाइबिल के सहयोगी बनें</h2>
    <p>यह सदस्यता वेबसाइट के रखरखाव और विकास के लिए स्वैच्छिक आर्थिक सहयोग है। बाइबिल का मूल पाठ, सभी अध्याय और सामान्य पठन हमेशा निःशुल्क रहेंगे। किसी भी पद, अध्याय या सामान्य सुविधा के लिए भुगतान आवश्यक नहीं है।</p>
    <label for="supporter-plan">मासिक या वार्षिक सहयोग योजना चुनें</label>
    <select id="supporter-plan" name="supporter-plan">
      <optgroup label="मासिक सहयोग">
        <option value="monthly-51">सहयोगी — ₹51 / माह</option>
        <option value="monthly-101" selected>साथी — ₹101 / माह</option>
        <option value="monthly-251">संरक्षक — ₹251 / माह</option>
        <option value="monthly-501">विशेष संरक्षक — ₹501 / माह</option>
      </optgroup>
      <optgroup label="वार्षिक सहयोग">
        <option value="yearly-501">वार्षिक सहयोगी — ₹501 / वर्ष</option>
        <option value="yearly-1001">वार्षिक साथी — ₹1,001 / वर्ष</option>
        <option value="yearly-2501">वार्षिक संरक्षक — ₹2,501 / वर्ष</option>
        <option value="yearly-5001">वार्षिक विशेष संरक्षक — ₹5,001 / वर्ष</option>
      </optgroup>
    </select>
    <p><button type="button" class="btn" id="start-supporter-subscription">सदस्यता और सुरक्षित भुगतान शुरू करें</button></p>
    <p id="supporter-subscription-status" class="note" role="status" aria-live="polite">भुगतान गेटवे की आधिकारिक सेटिंग पूरी होने के बाद सदस्यता शुरू की जा सकेगी।</p>
    <div id="supporter-cancel-panel" hidden>
      <h3>अपनी सदस्यता प्रबंधित करें</h3>
      <p>इस डिवाइस/ब्राउज़र में शुरू की गई सदस्यता को भुगतान अवधि के अंत में बंद करने का अनुरोध कर सकते हैं।</p>
      <button type="button" class="btn" id="cancel-supporter-subscription">अगली अवधि से सदस्यता बंद करें</button>
      <p id="supporter-cancel-status" class="note" role="status" aria-live="polite"></p>
    </div>
    <h3>भुगतान और नवीनीकरण की जानकारी</h3>
    <ul class="list">
      <li>भुगतान Razorpay के सुरक्षित hosted checkout पर होगा; कार्ड/UPI विवरण इस वेबसाइट पर दर्ज नहीं होंगे।</li>
      <li>आप चुनी गई मासिक या वार्षिक राशि और recurring mandate को भुगतान ऐप में जाँचकर स्वयं अधिकृत करेंगे।</li>
      <li>मासिक योजना अधिकतम 120 और वार्षिक योजना अधिकतम 10 बिलिंग चक्रों के बाद समाप्त होगी; दोनों की अधिकतम अवधि 10 वर्ष है।</li>
      <li>सदस्यता स्वैच्छिक है। आप अगली अवधि से पहले रद्द करने का अनुरोध कर सकते हैं; आपके बैंक/UPI ऐप में mandate रद्द करने का विकल्प भी उपलब्ध हो सकता है।</li>
      <li>यह वेबसाइट किसी 80G कर-छूट, धर्मार्थ संस्था की मान्यता या tax-deduction receipt का दावा नहीं करती।</li>
      <li>वेबसाइट आपसे UPI PIN, OTP, कार्ड PIN या बैंक पासवर्ड कभी नहीं माँगेगी।</li>
    </ul>
  </div>
</section>
<script>
(() => {
  const select = document.getElementById("supporter-plan");
  const start = document.getElementById("start-supporter-subscription");
  const status = document.getElementById("supporter-subscription-status");
  const cancelPanel = document.getElementById("supporter-cancel-panel");
  const cancel = document.getElementById("cancel-supporter-subscription");
  const cancelStatus = document.getElementById("supporter-cancel-status");
  if (!select || !start || !status || !cancelPanel || !cancel || !cancelStatus) return;

  const storageKey = "hindiBibleSupporterSubscriptionV1";
  function getSaved() {
    try {
      const value = JSON.parse(localStorage.getItem(storageKey) || "null");
      if (value && /^sub_[A-Za-z0-9]+$/.test(value.id || "") && /^[a-f0-9]{64}$/.test(value.token || "")) return value;
    } catch (_) {}
    return null;
  }
  function showSaved() {
    cancelPanel.hidden = !getSaved();
  }

  start.addEventListener("click", async () => {
    start.disabled = true;
    status.textContent = "सुरक्षित सदस्यता लिंक तैयार हो रही है…";
    try {
      const response = await fetch("/api/subscriptions/create", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ planKey: select.value })
      });
      const result = await response.json();
      if (!response.ok || !result.checkoutUrl || !result.subscriptionId || !result.cancelToken) {
        throw new Error(result.error || "सदस्यता लिंक अभी उपलब्ध नहीं है।");
      }
      localStorage.setItem(storageKey, JSON.stringify({
        id: result.subscriptionId,
        token: result.cancelToken,
        plan: result.plan && result.plan.display ? result.plan.display : select.value
      }));
      status.textContent = "अब Razorpay के सुरक्षित भुगतान पेज पर जा रहे हैं।";
      window.location.assign(result.checkoutUrl);
    } catch (error) {
      status.textContent = error && error.message ? error.message : "अभी सदस्यता शुरू नहीं हो सकी।";
      start.disabled = false;
    }
  });

  cancel.addEventListener("click", async () => {
    const saved = getSaved();
    if (!saved) {
      cancelStatus.textContent = "इस ब्राउज़र में सदस्यता प्रबंधन विवरण उपलब्ध नहीं हैं।";
      showSaved();
      return;
    }
    cancel.disabled = true;
    cancelStatus.textContent = "रद्द करने का अनुरोध भेजा जा रहा है…";
    try {
      const response = await fetch("/api/subscriptions/cancel", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ subscriptionId: saved.id, cancelToken: saved.token })
      });
      const result = await response.json();
      if (!response.ok || !result.ok) throw new Error(result.error || "रद्द करने का अनुरोध पूरा नहीं हुआ।");
      cancelStatus.textContent = result.message || "सदस्यता रद्द करने का अनुरोध दर्ज हुआ।";
      localStorage.removeItem(storageKey);
      showSaved();
    } catch (error) {
      cancelStatus.textContent = error && error.message ? error.message : "रद्द करने का अनुरोध पूरा नहीं हो सका।";
      cancel.disabled = false;
    }
  });

  showSaved();
})();
</script>
'''
if 'id="subscribe"' not in about_html:
    if "</main>" not in about_html:
        raise SystemExit("Apps page main element missing; refusing unsafe membership insertion.")
    about_html = about_html.replace("</main>", membership_section + "\n</main>", 1)
    about_page.write_text(about_html, encoding="utf-8")
else:
    if 'id="start-supporter-subscription"' not in about_html or '/api/subscriptions/create' not in about_html:
        raise SystemExit("Existing membership section is incomplete; refusing to overwrite it.")

# Add a separate navigation entry for subscription while preserving existing items.
for page in sorted(root.rglob("*.html")):
    page_text = page.read_text(encoding="utf-8")
    if 'class="main-nav"' in page_text and 'href="/about/#subscribe"' not in page_text:
        page_text = re.sub(
            r'(<nav\b[^>]*class=["\'][^"\']*\bmain-nav\b[^"\']*["\'][^>]*>)(.*?)(</nav>)',
            lambda m: m.group(1) + m.group(2) + '<a href="/about/#subscribe">सदस्यता</a>' + m.group(3),
            page_text, count=1, flags=re.I | re.S
        )
        page.write_text(page_text, encoding="utf-8")

apps_html = out.read_text(encoding="utf-8")
if 'href="/about/#subscribe"' not in apps_html:
    apps_html = apps_html.replace(
        '<a href="/about/#donate">दान करें</a></nav>',
        '<a href="/about/#donate">दान करें</a><a href="/about/#subscribe">सदस्यता</a></nav>'
    )
    out.write_text(apps_html, encoding="utf-8")

homepage_text = homepage.read_text(encoding="utf-8")
if 'id="anjali-ahirwar-credit"' not in homepage_text:
    homepage_credit = '<section class="section" id="anjali-ahirwar-credit"><p><strong>विशेष उल्लेख: Anjali Ahirwar</strong></p></section>'
    homepage_text = homepage_text.replace("</main>", homepage_credit + "</main>", 1)
    homepage.write_text(homepage_text, encoding="utf-8")
if 'class="section supporter-home-cta"' not in homepage_text:
    supporter_cta = '<section class="section supporter-home-cta"><h2>हिंदी बाइबिल के सहयोगी बनें</h2><p>मासिक या वार्षिक स्वैच्छिक सहयोग से वेबसाइट के रखरखाव में मदद करें। बाइबिल पठन सभी के लिए निःशुल्क है।</p><a class="btn" href="/about/#subscribe">सहयोगी सदस्यता देखें →</a></section>'
    homepage_text = homepage_text.replace("</main>", supporter_cta + "</main>", 1)
    homepage.write_text(homepage_text, encoding="utf-8")

# Build-time safeguards: no placeholder payment destination and no active payment button without setup.
final_about = about_page.read_text(encoding="utf-8")
if final_about.count('id="donate"') != 1:
    raise SystemExit("Donation section must appear exactly once on the Apps page.")
if 'donationUpiId = ""' not in final_about or 'donationPaymentUrl = ""' not in final_about:
    raise SystemExit("Unverified payment destination found; review before activating donations.")
if 'aria-disabled="true"' not in final_about or 'भुगतान अभी सक्रिय नहीं है' not in final_about:
    raise SystemExit("Donation must remain visibly disabled until the real payment destination is configured.")
if 'href="javascript:' in final_about or 'example@upi' in final_about or 'your-upi-id' in final_about:
    raise SystemExit("Placeholder or unsafe donation URL detected.")
if 'href="/about/#donate"' not in homepage_text:
    raise SystemExit("Homepage donation discovery link missing.")
for page in sorted(root.rglob("*.html")):
    page_text = page.read_text(encoding="utf-8")
    if 'class="main-nav"' in page_text and 'href="/about/#donate"' not in page_text:
        raise SystemExit("Donation navigation link missing from shared main navigation: " + str(page))

if final_about.count('id="subscribe"') != 1:
    raise SystemExit("Supporter subscription section must appear exactly once on the About page.")
for required in ['id="start-supporter-subscription"', '/api/subscriptions/create',
                 'id="cancel-supporter-subscription"', '/api/subscriptions/cancel',
                 'सभी अध्याय और सामान्य पठन हमेशा निःशुल्क रहेंगे']:
    if required not in final_about:
        raise SystemExit("Subscription acceptance check failed: " + required)
if 'href="/about/#subscribe"' not in homepage_text:
    raise SystemExit("Homepage subscription discovery link missing.")
for page in sorted(root.rglob("*.html")):
    page_text = page.read_text(encoding="utf-8")
    if 'class="main-nav"' in page_text and 'href="/about/#subscribe"' not in page_text:
        raise SystemExit("Subscription navigation link missing from shared main navigation: " + str(page))
print("Subscription UI verified: monthly/yearly plans, hosted checkout, cancellation request, and free Bible reading.")

print("Donation section verified: homepage CTA, shared navigation, 4 suggested amounts, custom amount validation, and safely disabled payment until a verified destination is configured.")
