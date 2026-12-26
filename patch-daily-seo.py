#!/usr/bin/env python3
"""Provide crawlable first-render content for the dynamic daily study page."""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
page = root / "daily" / "index.html"
if not page.exists():
    raise SystemExit("daily/index.html missing")
text = page.read_text(encoding="utf-8")
replacements = [
    ('<h2 id="daily-reference">आज का वचन</h2>', '<h2 id="daily-reference">भजन संहिता 23:1</h2>'),
    ('<blockquote id="daily-verse">वचन लोड हो रहा है…</blockquote>', '<blockquote id="daily-verse">यहोवा मेरा चरवाहा है, मुझे कुछ घटी न होगी।</blockquote>'),
    ('<a id="daily-open" href="/">पूरा अध्याय पढ़ें →</a>', '<a id="daily-open" href="/bible/19/23.html#v1">पूरा अध्याय पढ़ें →</a>'),
    ('<p id="daily-reflection"></p>', '<p id="daily-reflection">आज इस पद को धीरे-धीरे पढ़ें। कौन-सा शब्द आपके मन में ठहरता है?</p>'),
    ('<p id="daily-fact"></p>', '<p id="daily-fact">भजन संहिता 150 अध्यायों का संग्रह है।</p>'),
    ('<p id="daily-word"></p>', '<p id="daily-word">अनुग्रह — परमेश्वर की कृपा और उपहार</p>'),
    ('<a id="daily-word-link" href="/dictionary/">शब्दकोश में अर्थ पढ़ें →</a>', '<a id="daily-word-link" href="/dictionary/anugrah/">शब्दकोश में अर्थ पढ़ें →</a>'),
    ('<p id="quiz-question"></p><div id="quiz-options"></div>', '<p id="quiz-question">दस आज्ञाएँ किस पुस्तक में दी गई हैं?</p><div id="quiz-options"><label style="display:block"><input type="radio" name="daily-quiz" value="0"> उत्पत्ति</label><label style="display:block"><input type="radio" name="daily-quiz" value="1"> निर्गमन</label><label style="display:block"><input type="radio" name="daily-quiz" value="2"> भजन संहिता</label><label style="display:block"><input type="radio" name="daily-quiz" value="3"> मत्ती</label></div>')
]
for old, new in replacements:
    if old not in text:
        # Already patched is acceptable only if the desired static content exists.
        if new not in text:
            raise SystemExit("Daily page template changed; expected marker missing: " + old[:80])
    else:
        text = text.replace(old, new, 1)
if "वचन लोड हो रहा है" in text or '<p id="daily-fact"></p>' in text:
    raise SystemExit("Daily page still contains empty crawler-facing content")
page.write_text(text, encoding="utf-8")
print("Daily page first-render text verified: verse, reflection, fact, word and quiz are present in HTML.")
