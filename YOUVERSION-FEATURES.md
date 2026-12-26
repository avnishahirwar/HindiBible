# Hindi Bible — अतिरिक्त अध्ययन सुविधाएँ

इस branch में YouVersion जैसी सामान्य उपयोगकर्ता सुविधाओं से प्रेरित, मौलिक हिंदी अध्ययन उपकरण जोड़े जाते हैं। यह किसी बाहरी वेबसाइट के कोड, ब्रांडिंग, चित्र, ऑडियो या अनुवाद की नकल नहीं है।

## जोड़े गए अनुभव
- दैनिक पद और संक्षिप्त मनन
- 7-दिवसीय निर्देशित बाइबल अध्ययन योजनाएँ
- बाइबल की प्रमुख घटनाओं और पात्रों के कहानी-पृष्ठ
- ब्राउज़र में निजी प्रार्थना जर्नल
- पदों पर Highlight और निजी Notes
- Bookmark, Share और Verse Image export
- स्थानीय Reading Progress

## गोपनीयता और सीमाएँ
- Notes, highlights, प्रार्थना जर्नल और योजना-प्रगति डिवाइस के browser storage में रहते हैं।
- कोई लॉगिन, cloud sync या third-party analytics आवश्यक नहीं।
- किसी दूसरी Bible translation की सामग्री शामिल नहीं की गई है; version comparison के लिए अलग से वैध रूप से उपलब्ध text आवश्यक होगा।
- मौजूदा 66 पुस्तकें, 1,189 अध्याय और 31,102 पदों का मूल पाठ अपरिवर्तित रखा गया है।

## Build
Cloudflare Pages project का build command, मूल enhancer के बाद add-youversion-features.lzma.b64 को decode करके चलाता है। इसके बाद footer तथा sitemap checks चलते हैं।
