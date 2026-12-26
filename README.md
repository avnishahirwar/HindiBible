# पवित्र बाइबिल — संपूर्ण हिंदी बाइबिल

यह Friendly Calculator से पूरी तरह अलग हिंदी बाइबिल वेबसाइट और स्वतंत्र GitHub repository है।

## लाइव वेबसाइट

**https://hindi-bible.pages.dev/**

यह वेबसाइट Cloudflare Pages पर प्रकाशित है। Cloudflare Pages इस repository से `hindi-bible-site.zip` पढ़ता है, उसे extract करता है और production website को deploy करता है। GitHub Pages का उपयोग नहीं किया जाता, क्योंकि GitHub खाते का default Pages domain Friendly Calculator से जुड़ा है।

## सामग्री और सुविधाएँ

- 66 पुस्तकें — 39 पुराना नियम और 27 नया नियम
- 1,189 अध्याय और 31,102 पद
- हिंदी में पुस्तक/अध्याय नेविगेशन और पूरी बाइबिल में खोज
- 18 विषयवार अध्ययन पृष्ठ, phrase/wildcard खोज और testament/book filters
- 7-दिन की तीन पठन योजनाएँ और पूरी बाइबिल के लिए 365-दिन की योजना (1,189 अध्याय)
- दैनिक वचन, मनन, बाइबिल तथ्य और छोटी प्रश्नोत्तरी; वचन कॉपी/शेयर
- 23 शब्दों का हिंदी बाइबिल शब्दकोश, संदर्भ सहित
- /media/ पर हिंदी Bible versions, आधिकारिक Audio Bible, 24×7 Hindi Radio और Gospel/Jesus video संसाधनों का हिंदी hub
- /playlists/ पर 66 पुस्तकों और 1,189 अध्यायों से अपनी पठन सूची बनाना, स्थानीय रूप से सहेजना और shareable URL से साझा करना
- /verse-cards/ पर वचन को पांच डिजाइन थीम और तीन आकारों में PNG इमेज बनाना, डाउनलोड करना और समर्थित फोन पर साझा करना
- ब्राउज़र की उपलब्ध हिंदी आवाज़ से पढ़कर सुनना; यह रिकॉर्डेड ऑडियो स्ट्रीम नहीं है
- बुकमार्क और पिछला पढ़ा अध्याय ब्राउज़र में स्थानीय रूप से सहेजना
- प्रत्येक पद पर निजी नोट और रंगीन हाईलाइट; नोट/हाईलाइट इसी डिवाइस पर सहेजें और JSON बैकअप डाउनलोड/रीस्टोर करें
- मोबाइल पर अध्याय बदलने के लिए बाएँ/दाएँ swipe; reader से अलग टैब में Free Bibles India का Indian Revised Version audio/parallel text खोलें। बाहरी audio/text उसी provider पर रहता है
- फ़ॉन्ट आकार बदलना, पद कॉपी करना और प्रिंट
- `/books/` पर सभी 66 पुस्तकों और 1,189 अध्यायों की खोजने योग्य, फ़िल्टर करने योग्य निर्देशिका; हर अध्याय का सीधा लिंक और प्रिंट विकल्प
- `/reader/` पर Quick Reader: पुस्तक/अध्याय dropdown, पिछला/अगला अध्याय और इसी ब्राउज़र में पिछला पढ़ा अध्याय जारी रखें
- `/transliteration/` पर हिंदी अध्यायों को ब्राउज़र में Roman Hindi अक्षरों में पढ़ने का transliteration टूल; पूरा अध्याय या अपना पाठ बदलें और कॉपी करें
- `/passage/` पर `John 3:16-20` या `यूहन्ना 3:16-20` जैसे संदर्भ से सीधे अध्याय/पद खोलें; चुनी गई verse range अध्याय पर highlight होती है
- `/languages/` पर स्वतंत्र बाहरी भाषा और Bible-version resources की निर्देशिका; बाहरी पाठ यहीं कॉपी या re-host नहीं किया जाता
- `/embed/` पर Passage Finder का responsive iframe code बनाएँ, ताकि दूसरी वेबसाइट इसे दिखा सके
- `/study/` पर Hindi Bible Study Center: सात मौलिक हिंदी अध्ययन लेख, searchable article library, 16-topic FAQ, प्रिंट योग्य worksheets, private Prayer Journal, private Reflection, public free-video resource links, original visual gallery और shareable community resources
- PWA/offline fallback और अपडेट किया गया offline ZIP (इसमें पुस्तक-अध्याय निर्देशिका, Quick Reader, Transliteration, Passage Finder, language directory और Embed Builder शामिल हैं)
- मोबाइल-अनुकूल स्थिर HTML वेबसाइट

## तकनीकी व्यवस्था

- Source repository: https://github.com/avnishahirwar/HindiBible
- Hosting: Cloudflare Pages
- Cloudflare Pages project: `hindi-bible`
- Production domain: https://hindi-bible.pages.dev/
- Production branch: `main`
- Build: `hindi-bible-site.zip` extract करके `dist/` में प्रकाशित करना
- Build के दौरान HTML canonical URLs, Open Graph URLs और sitemap को live domain पर सेट किया जाता है।
- किसी भी नए GitHub commit पर Cloudflare Pages production deployment अपने आप चलता है।
- Build में `add-reading-plans.py`, `add-sajeeva-part1.b64`, `add-sajeeva-part2.b64` और `add-sajeeva-part3.b64` और `apply-footer.py` क्रम से चलाए जाते हैं।

## पाठ स्रोत और श्रेय

पाठ उपयोगकर्ता द्वारा उपलब्ध कराए गए HHBD / Dharmasastra स्रोत से लिया गया है। पाठ के मूल शब्दों और विराम-चिह्नों को संपादकीय रूप से नहीं बदला गया। स्रोत की वेबसाइट, CSS, JavaScript, चित्र या ऑडियो कॉपी नहीं किए गए।

- स्रोत: https://www.wordproject.org/
- हिंदी उपयोग शर्तें: https://wordproject.org/bibles/resources/languages/hindi/1-disclaimer.htm

पाठ के पुनर्वितरण और किसी व्यावसायिक/विज्ञापन उपयोग से पहले स्रोत की वर्तमान शर्तें जाँचें। ऑडियो का उपयोग नहीं किया गया है; Wordproject की शर्तों के अनुसार उसके ऑडियो के लिए अलग गैर-लाभकारी प्रतिबंध हैं।

## Free Bibles India reader comparison

The chapter reader adds private verse notes/highlights, JSON export/restore, mobile swipe navigation and a chapter-specific external Indian Revised Version (IRV) audio/parallel-reading link. The IRV reader remains hosted by Free Bibles India / its media provider; no text, audio files, scripts, stylesheets or images are copied or re-hosted. The existing local Bible corpus remains the WordProject HHBD/Dharmasastra text, not IRV. A site-owned Open Graph preview image is applied to HTML pages, and root homepage links are normalized to the single canonical homepage URL.

## Build-time quality checks

Cloudflare Pages build `robots.txt` के wildcard को मानक `User-agent: *` निर्देश में सामान्य करता है। Production publish से पहले यह homepage, robots.txt, sitemap.xml, 1,380 HTML files, और sitemap के 1,379 URLs की जाँच करता है। नई reading/study pages में neutral footer भी validate होता है।

## Website footer

The Cloudflare Pages build uses a neutral, site-owned footer across all HTML pages. It describes the reading experience and browser-local bookmarks without displaying external-site promotional links. The Bible text itself is not edited by this footer step. The transformation is implemented and validated by `apply-footer.py`.

## Reading plans and study tools

- `add-reading-plans.py` adds three original Hindi 7-day reading plans (21 daily readings total).
- `add-sajeeva-part1.b64`, `add-sajeeva-part2.b64` and `add-sajeeva-part3.b64` generate Daily Highlights, the 365-day plan, 23 Hindi dictionary terms and detail pages.
- `add-hindibible-media.py` adds the original Hindi media directory, verified partner links for Bible versions, recorded audio, radio, five video categories and homepage links.
- `add-hindibible-playlists.py` adds a local-first shareable chapter playlist builder; the shared URL contains only chapter references and no user data is sent to a server.
- `add-verse-cards.py` adds a browser Canvas PNG verse-card maker with five themes, square/story/landscape sizes, download and native share support; no image or user data is uploaded.
- `add-books-index.py` creates a static, searchable 66-book / 1,189-chapter directory with direct chapter links, Old/New Testament filters and print layout; build validation checks every chapter target before publishing.
- `add-quick-reader.py` adds a reader launcher with dynamic book/chapter dropdowns, previous/next navigation and browser-local resume. It opens the site's existing chapter pages; it does not create or alter Bible text. The resume record stays on the same browser/device and is not cloud-synced.
- `add-hindibible-org-features.py` adds an on-device Unicode-to-Roman Hindi transliteration tool, English/Hindi Bible reference parser with verse-range highlighting, a language/version directory and an embeddable passage finder. It patches navigation code only; existing Bible verses are not changed.
- `add-hindibiblestudy-com-features.py` adds 16 original Hindi Bible Study Center pages, including seven long-form articles, a searchable article directory, FAQ, printable worksheets, local-only private prayer/reflection journals, a public-video link directory, an original visual gallery and shareable study resources. It does not copy the reference site's articles, photographs, videos, testimonies, paid membership system or account features.
- `add-biblevani-inspired-features.py` adds 43 original BibleVani-inspired resource pages: six sermon outlines plus a browser-local Sermon Outline Builder; twelve Bible story guides; fifteen Bible character profiles; 50 curated verse references; fifteen original Scripture-inspired reflection prompts; a seven-day Daily Bread sequence; and separate audio-sermon, Hindi radio and YouTube resource directories.
- `refresh-offline-zip.py` repacks the full static website so the ZIP download includes all generated study, media, playlist, verse-card, book-directory, reader, transliteration, passage, language-directory, embed and 59 Study Center pages, then verifies archive integrity and required files.
- These are original study aids; the existing Bible verse corpus is not edited.
- This website currently has one Hindi Bible text corpus. Parallel-language comparison and alternate Bible versions are not enabled without additional licensed text sources.
- Third-party recorded audio, live radio and videos are linked to their official providers; they are not copied or re-hosted. Browser-native text-to-speech remains available on local chapter pages.

<!-- Reading plan build validation update -->
<!-- Sajeeva-inspired original study tools build validation update -->


## Jayesu Hindi Catholic Bible comparison

The reference page [Jayesu Hindi Catholic Bible](https://www.jayesu.com/HindiBible/mainpage.htm) presents a 73-book Catholic Bible table of contents, with direct chapter links, and offers a separate downloadable ZIP for offline desktop use. This site provides a similarly direct, searchable chapter directory at [https://hindi-bible.pages.dev/books/](https://hindi-bible.pages.dev/books/) for its existing 66-book Hindi corpus, including all 1,189 chapter links, testament filters and a print view. A separate dropdown Quick Reader is available at [https://hindi-bible.pages.dev/reader/](https://hindi-bible.pages.dev/reader/).

The 73-book Catholic canon contains additional Deuterocanonical books and passages not present in this site's current 66-book corpus. They are not copied into or mixed with the existing Bible text. Readers who need the Catholic edition are directed to Jayesu's original page. A separate authorized Hindi Catholic text corpus and explicit redistribution rights would be required before adding those books locally.


## HindiBible.org feature comparison

The [HindiBible.org](https://www.hindibible.org/) reference page offers Hindi and other language Bible links, English and alternate Bible-version links, Roman transliteration, book/chapter/verse selectors, side-by-side reading options, a passage-search embed snippet, legacy font-download instructions and an audio control credited to WCOI. Its pages also state that its Hindi text is from the Bible Society of India and that proofreading is in progress.

This site implements the transferable reader utilities as original features:
- Unicode Hindi chapter text can be rendered into an approximate Roman Hindi reading aid locally in the browser; this is transliteration, not an English translation.
- Passage references in common English/Hindi forms can open and highlight a verse range in the site's own 66-book corpus.
- A small iframe embed code is available for the Passage Finder.
- An external language/version directory provides links to separate resources.

It does not copy HindiBible.org's Bible text, transliteration corpus, font files, site code, styles, images or audio. The local site uses Unicode Hindi, so legacy font installation is not required on supported modern browsers. Browser-native text-to-speech is a device voice, not WCOI's recorded narration. Side-by-side alternate translation text is not locally combined until the exact corpus and redistribution rights have been verified. External language/version links lead to independent providers and their own terms.


## HindiBibleStudy.com feature comparison

The [Hindi Bible Study — The Good Cross](https://www.hindibiblestudy.com/) reference presents articles, free and premium video areas, a photo gallery, downloadable tracts, FAQs, testimonies, beliefs, community and a talent hub. It also exposes account and paid video-package features.

This project adds an original, free-first study resource center rather than cloning that ministry:
- Seven original Hindi long-form study articles with local chapter references and a searchable article catalogue.
- A Hindi FAQ covering reading, translation boundaries, privacy, offline access, study tools and external content.
- Three print-ready worksheets for passage observation, weekly reading and prayer/reflection.
- Browser-local private Prayer Journal and private Reflection notes with text export; no account or server upload.
- A directory linking to a public free-video page and a public playlist, while identifying the third-party provider; premium/paywalled areas are not replicated.
- An original CSS visual-study gallery and a community resource page that reuses the site's shareable chapter playlists, embed builder and verse-card tool.

The project does not copy the reference site's copyrighted article text, photos, video assets, PDF/gospel tracts, testimonials, logo, private community, account system, payment details or premium membership. It does not invent public testimonials. Personal prayer and reflection entries stay in the same browser/device and can be lost when browser storage is cleared; users should avoid entering highly sensitive information.

These original pages are a content and study-resource expansion. They do not guarantee Google rankings or traffic. Search Console sitemap submission and indexing/performance measurement still require authorized access to the correct property.




## BibleProject Hindi feature comparison and resource release

The public [BibleProject Hindi](https://bibleproject.com/hi/) library includes book overviews, thematic videos, a "How to Read the Bible" series, insights, Hebrew/Greek word studies, wisdom literature and Shema/Torah series. The page also lists ten Hindi YouVersion reading plans, including the 365-day Books of the Bible plan.

This project adds an independent discovery and study companion:
- [BibleProject Hindi Video Library](https://hindi-bible.pages.dev/study/bibleproject/): 180 distinct official YouTube video links, grouped into 16 source categories, with live text search and category filtering. Where a title clearly identifies a Bible book, the card also links to the corresponding chapter in this site's own 66-book Bible.
- User-triggered privacy-enhanced YouTube playback: the embedded player is created only after the visitor chooses to play; every card also retains a direct YouTube link.
- [BibleProject Hindi Reading Plans](https://hindi-bible.pages.dev/study/bibleproject/reading-plans/): ten externally hosted YouVersion reading plans with title and duration, from 3 to 365 days. These are listed separately from the site's own reading plans.
- [Video Study Notes](https://hindi-bible.pages.dev/study/bibleproject/notes/): a browser-local observation and reflection worksheet with local save, TXT export and print/PDF. Notes are not sent to a server.
- The new library is linked from the existing Study Center, video resources, YouTube directory, Media hub and homepage. The offline ZIP validator also requires the three new pages.

No BibleProject MP4 files, posters, artwork, descriptions, app assets, course text or source code are copied or re-hosted. Only public video titles, category labels, YouTube IDs/URLs and YouVersion plan titles/durations/links are indexed. YouTube video playback and YouVersion plan access remain subject to their original providers' terms and availability. The site does not claim an official partnership with BibleProject.

This addition creates three indexable pages. Final production build checks 1,384 HTML files, 1,383 sitemap URLs and 63 Study Center index pages; the existing Bible text and 1,189 chapter links remain intact. This content expansion can improve search discovery but does not guarantee ranking, indexing or traffic.

## BibleVani feature comparison and original study-resource release

The public [Bible Vani](https://biblevani.com/) site presents Hindi Christian radio, sermon notes and outlines, Bible messages, Bible/inspirational stories, biographies of Bible characters, devotional reflections, Bible questions and answers, seasonal messages, and public audio/video resources.

This project adds original, free-first equivalents while preserving existing functionality:
- Six original Hindi sermon outlines with main passages, introductions, three teaching points, cross-references and practical application.
- A browser-local Sermon Outline Builder with preview, copy, TXT export and print/PDF; draft content is not uploaded.
- Twelve original Bible story study guides with local chapter references and discussion prompts.
- Fifteen Bible character profiles based on the existing local chapter corpus.
- Fifty curated verse references across topical collections, linked to local chapters without duplicating the Bible text.
- A searchable Bible Questions & Answers page with 18 original Hindi answers, FAQ structured data and local chapter links.
- Fifteen original Scripture-inspired reflection prompts, clearly distinguished from verbatim Bible quotations.
- A seven-day Daily Bread devotional sequence; the existing daily verse/reflection/fact/quiz page is preserved.
- Separate directories for public audio sermons/podcasts, Hindi radio and YouTube resources. Existing Hindi audio/radio/video discovery in the Media Center remains intact.

No BibleVani sermon text, outline, story prose, images, audio, video, podcast recording, logo or site code was copied or re-hosted. External media links remain with their original providers and terms. Existing Bible text, the earlier Hindi Bible Study Center, local Prayer Journal/Reflection, offline reader and other study tools remain additive and unchanged.

This release adds 44 static pages. The full site build validates 1,381 HTML pages, 1,380 sitemap URLs and 60 Study Center index pages (16 previously published plus 44 new pages). The existing 1,189 Bible chapter links continue to be validated. The offline ZIP validator requires the new resource pages and checks archive integrity.

This content and navigation expansion can improve crawl discovery and provide more useful study resources, but it does not guarantee Google ranking, indexing or traffic. Search Console indexing and performance measurements still require authorized access to the correct `hindi-bible.pages.dev` property.


## UECF Hindi Bible reader feature comparison

The public [UECF Hindi Bible reader](https://www.uecf.net/hindibible/) provides book and chapter navigation, search, reading settings, themes, keyboard navigation, favorites and external Bible-version/language entry points. This project adds original, browser-local reading controls to its existing 66-book Hindi corpus:
- Four reader themes (light, sepia, dark and black) with settings persisted locally in the current browser.
- Adjustable reading width (narrow/normal/wide), line spacing and reading density, plus the existing font-size control.
- Keyboard shortcuts: `/` focuses search; left/right arrow keys navigate to previous/next chapters when focus is not inside a form control or dialog.
- First/last chapter links and an accessible chapter-picker dialog on chapter pages.
- Book and chapter scoped search, reusing the existing local search index.
- English and Romanized book-name aliases alongside Hindi names and numeric book codes.
- Browser-local favorite-book controls and Old/New Testament/Favorites filters in the Books directory and Quick Reader.
- A tap/click verse action sheet to copy a verse, copy its reference, share it, add a private browser-local note or highlight the verse. Notes and highlights can be exported/imported as a JSON backup; a mobile swipe gesture navigates between chapters. The chapter reader remains on this site's local Hindi Bible text; no external parallel-reader link is rendered.

Preferences, favorite-book selections, verse notes and highlights stay in browser localStorage; no account or server profile was added. JSON backups are user-initiated and remain on the user's device until they choose to download or restore them. The new reader layer does not copy UECF or Free Bibles India's markup, CSS, scripts, fonts, logos, Bible text or media. No external Bible reader, audio stream or third-party promotional page is rendered in the reader.

These UI improvements are intended to improve reading usability and return visits. They do not guarantee Google ranking, indexing or traffic. Search Console submission and measured search performance remain separate verification steps.

### Final UECF parity additions — 26 Dec 2026
- The existing Books directory displays Hindi and English names for all 66 books; search aliases include Romanized forms and numeric codes.
- Advanced Bible search adds book-group categories (Gospels, Pauline letters, Prophets, Pentateuch, Poetry/Wisdom, Historical books, General Epistles) plus a dynamic chapter filter, alongside existing testament and book filters.
- The existing chapter search selector limits a query to the whole Bible, the current book, or the current chapter.
- The external language directory now also links to Telugu Bible BSI and WBTC pages at the original UECF provider; no Telugu or other alternate-version Bible text is copied or hosted.
- Existing browser-local preferences include Light, Sepia, Dark and Black themes, reading width, line spacing, density and font sizing. Chapter navigation includes first/last, previous/next, a chapter picker, keyboard navigation and a per-verse copy/share action sheet.
- The build validates the UECF reader CSS/JS assets, per-chapter settings/search controls, favorites in the Books directory and all 1,189 original chapter targets.


### UECF reader controls — production verification, 26 Dec 2026

The UECF-inspired reader generator is part of the Cloudflare Pages build. The published reader keeps the original local 66-book / 1,189-chapter Hindi Bible text unchanged and adds:
- Persistent Light, Sepia, Dark and Black reader themes.
- Narrow/normal/wide reading width; compact/comfortable/relaxed line spacing; compact/comfortable verse density; existing font-size controls.
- First/previous/next/last chapter navigation and a chapter-number picker.
- Verse action sheet with copy verse, copy full reference and native device share; references include book, chapter and verse (for example, “यूहन्ना 3:16”).
- Whole-Bible, current-book and current-chapter search scopes using the local search index.
- English and Romanized book-name search, testament filters, and browser-local Favorites in the Books directory and Quick Reader.
- Slash-to-focus-search and left/right chapter keyboard shortcuts outside input controls.

Browser preference and favorite selections use localStorage on the user's device; no account or server profile is added. Third-party UECF content, scripts, styles, fonts, Bible translations and media are not copied. Other languages and Bible versions remain external source links until redistribution rights are verified.

Final production deployment: `ff6f74f4-f666-4452-a0f3-b822161032d7` at [https://ff6f74f4.hindi-bible.pages.dev](https://ff6f74f4.hindi-bible.pages.dev); stable production site [https://hindi-bible.pages.dev](https://hindi-bible.pages.dev). GitHub commit: `c0fa886211758455fe82d0e2a4389c5a61690f52`. Cloudflare build/deploy stages succeeded. The build validates 1,384 HTML pages, 1,383 sitemap URLs, 63 Study Center index pages, all 1,189 chapter targets, reader assets and favorite/chapter-picker/verse-reference hooks. Footer verified on all 1,384 HTML pages. Offline ZIP integrity passed with 1,404 files (9,907,002 bytes).

Live browser QA confirmed settings persist after moving to the next chapter; Genesis favorites filter returns only the saved favorite; Quick Reader recognizes “John” as “यूहन्ना”; chapter picker identifies the current chapter; the verse action sheet displays “यूहन्ना 3:16”; and scoped search for “प्रेम” in John 3 returns John 3:16 and 3:35.

This usability work does not guarantee Google indexing, rankings or traffic. Search Console submission and measured performance remain separate checks.


## First-party-only experience and AdSense readiness — 26 Dec 2026

- `prepare-adsense-ready.py` adds nine first-party policy/trust pages: About, Contact, Privacy Policy, Terms, Disclaimer, Copyright and Sources, Editorial Policy, Cookies Policy, and Advertising Policy.
- The Contact page transparently states that a public contact address and server-side message receiver have not yet been configured; no private email address is published without approval.
- Sixty-six book introduction pages receive original Hindi context notes to strengthen each directory page's standalone usefulness.
- Audio, video, radio, BibleProject, YouTube and other reference-provider pages are rewritten as first-party study/read/listen pages. External hyperlinks, remote embeds, external images, external image candidates, linked stylesheets, media sources and external scripts are removed from generated HTML. A local click guard removes external anchors injected by older client scripts.
- The built-in chapter reader retains native device Hindi text-to-speech, chapter navigation, scoped search, favorites, notes, highlights and JSON backup/restore; the external Free Bibles India parallel-reader link is removed from the rendered page.
- Cloudflare `_headers` applies static cache policy and basic security response headers. HTML and chapter content use short revalidation windows; static assets are cached longer without assuming filenames are content-hashed.
- The build repacks the offline ZIP and checks that all nine policy pages, the internal-link guard and performance headers are included.
- No Google AdSense script, publisher identifier, ad slot or placeholder `ads.txt` has been fabricated. AdSense activation remains pending the owner's real publisher ID, account/site approval, a working public contact route and confirmation that the main Bible text corpus has commercial redistribution rights. No ads are served on the Bible text until those rights are verified.
- AdSense advertisements, once enabled, inherently may link to advertisers outside the website. The first-party-only reader and content navigation do not prevent this; visitors may encounter external advertiser destinations only if they choose to click an ad.
- These updates improve local navigation, reader usability, privacy transparency and static caching; they do not guarantee Google approval, indexing, ranking or a particular loading-time record. Performance must be measured on real devices and networks.
