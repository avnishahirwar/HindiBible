#!/usr/bin/env python3
"""Add Indian Hindi hi-IN setup guidance to the local audio help page after legal-page generation."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
page = root / "media" / "audio" / "index.html"
if not page.exists():
    raise SystemExit("Local audio help page missing: " + str(page))

html = page.read_text(encoding="utf-8")
marker = 'id="indian-hindi-voice-help"'
if marker not in html:
    section = """
<section class="section" id="indian-hindi-voice-help" aria-labelledby="indian-hindi-voice-title">
  <h2 id="indian-hindi-voice-title">भारतीय हिंदी (hi-IN) आवाज़ कैसे चुनें</h2>
  <p>अध्याय रीडर वाचन के लिए भारतीय हिंदी locale <code>hi-IN</code> अनुरोध करता है और डिवाइस में उपलब्ध Hindi (India) आवाज़ को प्राथमिकता देता है।</p>
  <ol class="list">
    <li>बाइबिल का कोई अध्याय खोलें और “सुनें” control तक जाएँ।</li>
    <li>“भारतीय हिंदी आवाज़” सूची में <code>hi-IN</code> वाली आवाज़ चुनें।</li>
    <li>“आवाज़ जाँचें” दबाकर नमूना सुनें। चुनी हुई आवाज़ इसी ब्राउज़र में सेव होगी।</li>
  </ol>
  <p>यदि सूची में <code>hi-IN</code> आवाज़ नहीं दिखती, तो अपने Android फोन की Text-to-speech settings में Hindi (India) voice data डाउनलोड या सक्रिय करें। सेटिंग के नाम और उपलब्ध आवाज़ें फोन, speech engine और ब्राउज़र के अनुसार बदल सकती हैं।</p>
  <p class="note">यदि डिवाइस पर Indian Hindi voice उपलब्ध नहीं है, तो रीडर उपलब्ध Hindi voice का fallback इस्तेमाल कर सकता है; इस स्थिति को voice control में स्पष्ट दिखाया जाता है।</p>
</section>
"""
    if "</main>" not in html:
        raise SystemExit("Audio help main content closing marker missing.")
    html = html.replace("</main>", section + "\n</main>", 1)
    page.write_text(html, encoding="utf-8")

if html.count(marker) != 1 or "hi-IN" not in html or "आवाज़ जाँचें" not in html:
    raise SystemExit("Indian Hindi voice help validation failed.")

print("Indian Hindi hi-IN audio guidance verified on the local audio help page.")
