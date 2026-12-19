"""Arabic letter maker for Iqamly: common Saudi workplace letters in Arabic + English, printed to PDF in the browser.
Nothing the reader types leaves the phone (saved only in localStorage, like the CV maker).
Imported by build.py: build_letter_tool(t, lang, base, pages, layout, e, write, has_page)."""
import json

SLUG = "letter-maker"
TYPES = ["leave", "salary", "transfer", "resign", "exit", "reentry", "salcert", "expcert", "passport", "dues"]
ICONS = {"leave": "🏖️", "salary": "💰", "transfer": "🔄", "resign": "✉️", "exit": "✈️", "reentry": "🛫",
         "salcert": "📄", "expcert": "🏅", "passport": "🛂", "dues": "🧾"}
# which detail fields each letter needs (data-for on the field wrapper)
FIELDS = [("from", "date", "leave"), ("until", "date", "leave"), ("tk", "chk", "leave"), ("re", "chk", "leave"),
          ("m1", "month", "salary"), ("m2", "month", "salary"),
          ("last", "date", "resign exit expcert dues"), ("amt", "num", "salary dues"),
          ("newco", "text", "transfer"), ("trav", "date", "reentry"), ("mon", "num", "reentry"), ("vt", "vt", "reentry"),
          ("pur", "pur", "salcert"), ("pno", "text", "passport"), ("cmp", "chk", "salary dues")]

TX = {
 "bn": {
  "lt_title": "আরবি চিঠি বানান: ছুটি, বেতন, রিলিজ, পদত্যাগ ও অন্যান্য আবেদন",
  "lt_desc": "কোম্পানির কাছে দেওয়ার মতো আনুষ্ঠানিক চিঠি আরবি আর ইংরেজিতে বানান: ছুটির আবেদন, বেতন না পাওয়ার অভিযোগ, রিলিজ, পদত্যাগ, এক্সিট ভিসা, সার্টিফিকেট। ফ্রি, PDF সেভ করা যায়।",
  "lt_seo": "আরবি চিঠি মেকার: ছুটির আবেদন, বেতনের দাবি, রিলিজ লেটার, পদত্যাগপত্র আরবি ও ইংরেজিতে, PDF",
  "lt_card": "আরবি চিঠি বানান", "lt_card_desc": "ছুটি, বেতন, রিলিজ, পদত্যাগ, এক্সিট ভিসার আবেদন আরবি ও ইংরেজিতে, PDF করে প্রিন্ট।",
  "lt_intro": "চিঠির ধরন বেছে নিন, ঘরগুলো পূরণ করুন। নিচে সাথে সাথে আরবি আর ইংরেজি চিঠি তৈরি হবে। নাম আর কোম্পানির নাম ইংরেজি অক্ষরে লিখুন, যেমন ইকামায় আছে।",
  "lt_priv": "আপনার তথ্য শুধু এই ফোনে থাকে, কোথাও পাঠানো হয় না।",
  "lt_s_type": "১. কোন চিঠি লাগবে?", "lt_s_me": "২. আপনার তথ্য", "lt_s_co": "৩. কোম্পানি", "lt_s_det": "৪. চিঠির বিবরণ",
  "lt_t_leave": "বার্ষিক ছুটির আবেদন", "lt_t_salary": "বকেয়া বেতনের দাবি", "lt_t_transfer": "রিলিজ / ট্রান্সফারের অনুমতি",
  "lt_t_resign": "পদত্যাগপত্র (ইস্তেফা)", "lt_t_exit": "ফাইনাল এক্সিট ভিসার আবেদন", "lt_t_reentry": "এক্সিট রি-এন্ট্রি ভিসার আবেদন",
  "lt_t_salcert": "বেতনের সার্টিফিকেট (তারিফ রাতিব)", "lt_t_expcert": "অভিজ্ঞতার সার্টিফিকেট", "lt_t_passport": "পাসপোর্ট ফেরত চাওয়া",
  "lt_t_dues": "চাকরি শেষের পাওনার দাবি",
  "lt_h_leave": "আইন অনুযায়ী বছরে বেতনসহ ২১ দিন ছুটি, একই কোম্পানিতে ৫ বছর হলে ৩০ দিন।",
  "lt_h_salary": "চিঠি দেওয়ার পরও বেতন না দিলে Qiwa-র Wady সেবায় ফ্রি অভিযোগ করা যায় (হেল্পলাইন 19911)। গৃহকর্মীরা Musaned-এ।",
  "lt_h_transfer": "ট্রান্সফারের আবেদন নতুন কোম্পানি Qiwa-তে করে। এই চিঠিতে বর্তমান কোম্পানিকে সেটা মেনে নিতে অনুরোধ করা হয়।",
  "lt_h_resign": "অনির্দিষ্ট মেয়াদের মাসিক বেতনের চুক্তিতে অন্তত ৩০ দিন আগে লিখিত নোটিশ দিতে হয় (শ্রম আইন ধারা ৭৫)। আপনার চুক্তিতে কী লেখা আছে দেখে নিন।",
  "lt_h_exit": "চুক্তি শেষে ফাইনাল এক্সিট আর দেশে ফেরার টিকিটের খরচ কোম্পানির।",
  "lt_h_reentry": "এক্সিট রি-এন্ট্রি ভিসার খরচ আইন অনুযায়ী কোম্পানির।",
  "lt_h_salcert": "ব্যাংক, দূতাবাস বা বাসা ভাড়ার জন্য প্রায়ই এই চিঠি চায়।",
  "lt_h_expcert": "চাইলে কোম্পানিকে বিনা খরচে সার্ভিস সার্টিফিকেট দিতে হয় (শ্রম আইন ধারা ৬৪)।",
  "lt_h_passport": "আইন অনুযায়ী কোম্পানি কর্মীর পাসপোর্ট বা ইকামা নিজের কাছে রাখতে পারে না।",
  "lt_h_dues": "চাকরি শেষ হওয়ার ১২ মাসের মধ্যে দাবি করুন, দেরি করলে মামলা শোনা নাও হতে পারে। পাওনা কত, নিচের হিসাব টুলে দেখুন।",
  "lt_g": "আপনি (আরবি ব্যাকরণের জন্য)", "lt_gm": "পুরুষ", "lt_gf": "মহিলা",
  "lt_name": "পুরো নাম (ইকামার মতো)", "lt_nat": "দেশ (Nationality)", "lt_nat_o": "অন্য দেশ", "lt_nat_ot": "দেশের নাম ইংরেজিতে",
  "lt_iq": "ইকামা নম্বর", "lt_emp": "এমপ্লয়ি আইডি (থাকলে)", "lt_job": "পদ / পেশা (ইংরেজিতে)", "lt_job_ph": "Electrician", "lt_ph": "মোবাইল নম্বর (ঐচ্ছিক)",
  "lt_co": "কোম্পানির নাম", "lt_to": "কার কাছে লিখবেন", "lt_to_hr": "এইচআর ম্যানেজার", "lt_to_gm": "জেনারেল ম্যানেজার", "lt_to_pm": "প্রজেক্ট ম্যানেজার", "lt_to_own": "মালিক / কফিল",
  "lt_join": "কাজে যোগ দেওয়ার তারিখ", "lt_date": "চিঠির তারিখ",
  "lt_from": "ছুটি শুরু", "lt_until": "ছুটি শেষ (শেষ দিন)", "lt_tk": "টিকিট চাই", "lt_re": "এক্সিট রি-এন্ট্রি ভিসা চাই",
  "lt_m1": "কোন মাস থেকে বেতন পাননি", "lt_m2": "কোন মাস পর্যন্ত (এক মাস হলে খালি রাখুন)", "lt_amt": "মোট টাকা, রিয়াল (ঐচ্ছিক)",
  "lt_cmp": "লিখে দিন: না দিলে মন্ত্রণালয়ে অভিযোগ করব", "lt_newco": "নতুন কোম্পানির নাম (ঐচ্ছিক)", "lt_last": "শেষ কর্মদিবস",
  "lt_trav": "কবে যেতে চান", "lt_mon": "ভিসা কত মাসের", "lt_vt": "ভিসার ধরন", "lt_vs": "সিঙ্গেল (একবার)", "lt_vm": "মাল্টিপল (বারবার)",
  "lt_pur": "চিঠি কোথায় জমা দেবেন", "lt_p_bank": "ব্যাংক", "lt_p_emb": "দূতাবাস", "lt_p_land": "বাসা ভাড়া (মালিক)", "lt_p_oth": "অন্য অফিস",
  "lt_pno": "পাসপোর্ট নম্বর (ঐচ্ছিক)", "lt_rcpt": "নিচে কোম্পানির রিসিভ করার ঘর রাখুন",
  "lt_prev": "আপনার চিঠি", "lt_view": "কোন ভাষায়", "lt_v_both": "আরবি + ইংরেজি", "lt_v_ar": "শুধু আরবি", "lt_v_en": "শুধু ইংরেজি",
  "lt_print": "🖨️ PDF সেভ / প্রিন্ট", "lt_cp_ar": "📋 আরবি কপি", "lt_cp_en": "📋 ইংরেজি কপি", "lt_copied": "কপি হয়েছে",
  "lt_clear": "সব মুছে নতুন করুন", "lt_sure": "সব তথ্য মুছে যাবে। নিশ্চিত?",
  "lt_tip": "PDF সেভ করতে: বোতাম চাপার পর প্রিন্টারের জায়গায় \"Save as PDF\" বেছে নিন। আরবি আর ইংরেজি আলাদা পাতায় আসবে।",
  "lt_how": "প্রিন্ট করে নিজে সই করুন, কোম্পানিকে দিন। একটা কপিতে কোম্পানির রিসিভ সই বা সিল আর তারিখ নিয়ে নিজের কাছে রাখুন।",
  "lt_pdf": "সই ও মোহরসহ কপিটা ফোনে স্ক্যান করে PDF রাখুন, বা ইমেইলে পাঠাতে PDF-এ সই করুন (ফ্রি):", "lt_pdf_scan": "কাগজ স্ক্যান করে PDF", "lt_pdf_sign": "PDF-এ সই করুন",
  "lt_note": "এটা একটা নমুনা চিঠি, আইনি পরামর্শ নয়। দেওয়ার আগে সব তথ্য মিলিয়ে নিন।",
  "lt_route": "অফিসিয়াল অভিযোগ ফ্রি: মানবসম্পদ মন্ত্রণালয় (HRSD) / Qiwa-র Wady সেবা, গৃহকর্মীরা Musaned, হেল্পলাইন 19911। ট্রান্সফার Qiwa-তে।",
  "lt_more_c": "শ্রম অভিযোগ কীভাবে করবেন", "lt_more_r": "সৌদিতে শ্রমিকের অধিকার", "lt_more_e": "চাকরি শেষের পাওনা হিসাব",
  "lt_more_t": "Qiwa-তে ট্রান্সফার মেনে নেওয়া", "lt_more_x": "ফাইনাল এক্সিট ভিসা দেখা",
  "lt_home_h": "চিঠি বানানোর টুল",
 },
 "en": {
  "lt_title": "Arabic letter maker: leave, salary, release, resignation and other requests",
  "lt_desc": "Make a formal letter for your employer in Arabic and English: leave request, unpaid salary, release, resignation, exit visa, certificates. Free, save as PDF.",
  "lt_seo": "Arabic letter maker for Saudi workers: leave request, unpaid salary, release letter, resignation in Arabic and English (PDF)",
  "lt_card": "Arabic letter maker", "lt_card_desc": "Leave, salary, release, resignation and exit visa letters in Arabic and English, ready to print as PDF.",
  "lt_intro": "Pick the kind of letter and fill in the boxes. The Arabic and English letter appears below as you type. Write names in English letters, as on your iqama.",
  "lt_priv": "Your details stay on this phone. Nothing is sent anywhere.",
  "lt_s_type": "1. Which letter?", "lt_s_me": "2. Your details", "lt_s_co": "3. Company", "lt_s_det": "4. Letter details",
  "lt_t_leave": "Annual leave request", "lt_t_salary": "Unpaid salary demand", "lt_t_transfer": "Release / transfer approval",
  "lt_t_resign": "Resignation letter", "lt_t_exit": "Final exit visa request", "lt_t_reentry": "Exit re-entry visa request",
  "lt_t_salcert": "Salary certificate request", "lt_t_expcert": "Experience certificate request", "lt_t_passport": "Passport return request",
  "lt_t_dues": "End-of-service dues claim",
  "lt_h_leave": "By law: 21 days of paid leave a year, 30 days after 5 years with the same employer.",
  "lt_h_salary": "If salary is still not paid, you can complain free through Qiwa's Wady service (helpline 19911). Domestic workers use Musaned.",
  "lt_h_transfer": "The new employer files the transfer on Qiwa. This letter asks your current employer to accept it.",
  "lt_h_resign": "On an open-ended, monthly-paid contract you must give at least 30 days' written notice (Labor Law Art. 75). Check your contract.",
  "lt_h_exit": "At the end of the contract, the final exit and the ticket home are the employer's cost.",
  "lt_h_reentry": "By law, the exit re-entry visa is the employer's cost.",
  "lt_h_salcert": "Banks, embassies and landlords often ask for this letter.",
  "lt_h_expcert": "The employer must give a service certificate free of charge when you ask (Labor Law Art. 64).",
  "lt_h_passport": "By law, the employer may not keep a worker's passport or iqama.",
  "lt_h_dues": "Claim within 12 months of the job ending, or the case may not be heard. Check what you are owed with the calculator below.",
  "lt_g": "You are (needed for Arabic grammar)", "lt_gm": "Male", "lt_gf": "Female",
  "lt_name": "Full name (as on iqama)", "lt_nat": "Nationality", "lt_nat_o": "Other", "lt_nat_ot": "Nationality in English",
  "lt_iq": "Iqama number", "lt_emp": "Employee ID (if any)", "lt_job": "Job title (in English)", "lt_job_ph": "Electrician", "lt_ph": "Mobile number (optional)",
  "lt_co": "Company name", "lt_to": "Addressed to", "lt_to_hr": "HR Manager", "lt_to_gm": "General Manager", "lt_to_pm": "Project Manager", "lt_to_own": "Owner / sponsor",
  "lt_join": "Joining date", "lt_date": "Letter date",
  "lt_from": "Leave starts", "lt_until": "Leave ends (last day)", "lt_tk": "I need the air ticket", "lt_re": "I need an exit re-entry visa",
  "lt_m1": "Unpaid from month", "lt_m2": "Up to month (leave empty for one month)", "lt_amt": "Total amount, SAR (optional)",
  "lt_cmp": "Say that I will complain to the ministry if not paid", "lt_newco": "New company name (optional)", "lt_last": "Last working day",
  "lt_trav": "Travel date", "lt_mon": "Visa for how many months", "lt_vt": "Visa type", "lt_vs": "Single", "lt_vm": "Multiple",
  "lt_pur": "Where you will submit it", "lt_p_bank": "Bank", "lt_p_emb": "Embassy", "lt_p_land": "Landlord", "lt_p_oth": "Other office",
  "lt_pno": "Passport number (optional)", "lt_rcpt": "Add a box for the company to sign as received",
  "lt_prev": "Your letter", "lt_view": "Language", "lt_v_both": "Arabic + English", "lt_v_ar": "Arabic only", "lt_v_en": "English only",
  "lt_print": "🖨️ Save PDF / print", "lt_cp_ar": "📋 Copy Arabic", "lt_cp_en": "📋 Copy English", "lt_copied": "Copied",
  "lt_clear": "Clear and start again", "lt_sure": "All details will be deleted. Are you sure?",
  "lt_tip": "To save a PDF: after tapping the button, choose \"Save as PDF\" as the printer. Arabic and English print on separate pages.",
  "lt_how": "Print it, sign it yourself and hand it to the company. Keep a copy with the company's signature or stamp and the date as proof.",
  "lt_pdf": "Keep the stamped copy as a PDF by scanning it with your phone, or sign the PDF to send it by email (free):", "lt_pdf_scan": "Scan papers to PDF", "lt_pdf_sign": "Sign a PDF",
  "lt_note": "This is a sample letter, not legal advice. Check every detail before you hand it in.",
  "lt_route": "Official complaints are free: Ministry of Human Resources (HRSD) / Qiwa's Wady service, Musaned for domestic workers, helpline 19911. Transfers are done on Qiwa.",
  "lt_more_c": "How to file a labor complaint", "lt_more_r": "Worker rights in Saudi Arabia", "lt_more_e": "End-of-service calculator",
  "lt_more_t": "Accept a transfer on Qiwa", "lt_more_x": "Check a final exit visa",
  "lt_home_h": "Letter maker",
 },
 "hi": {
  "lt_title": "अरबी पत्र बनाएं: छुट्टी, वेतन, रिलीज़, इस्तीफ़ा और दूसरे आवेदन",
  "lt_desc": "कंपनी को देने के लिए औपचारिक पत्र अरबी और अंग्रेज़ी में बनाएं: छुट्टी का आवेदन, बकाया वेतन, रिलीज़, इस्तीफ़ा, एग्ज़िट वीज़ा, सर्टिफ़िकेट। मुफ़्त, PDF सेव करें।",
  "lt_seo": "अरबी पत्र मेकर: छुट्टी आवेदन, बकाया वेतन, रिलीज़ लेटर, इस्तीफ़ा अरबी और अंग्रेज़ी में (PDF)",
  "lt_card": "अरबी पत्र बनाएं", "lt_card_desc": "छुट्टी, वेतन, रिलीज़, इस्तीफ़ा और एग्ज़िट वीज़ा के पत्र अरबी और अंग्रेज़ी में, PDF प्रिंट के लिए तैयार।",
  "lt_intro": "पत्र का प्रकार चुनें और खाने भरें। नीचे तुरंत अरबी और अंग्रेज़ी पत्र बन जाएगा। नाम और कंपनी का नाम अंग्रेज़ी अक्षरों में लिखें, जैसे इक़ामा पर है।",
  "lt_priv": "आपकी जानकारी सिर्फ़ इसी फ़ोन में रहती है, कहीं भेजी नहीं जाती।",
  "lt_s_type": "1. कौन सा पत्र?", "lt_s_me": "2. आपकी जानकारी", "lt_s_co": "3. कंपनी", "lt_s_det": "4. पत्र का विवरण",
  "lt_t_leave": "सालाना छुट्टी का आवेदन", "lt_t_salary": "बकाया वेतन की मांग", "lt_t_transfer": "रिलीज़ / ट्रांसफ़र की अनुमति",
  "lt_t_resign": "इस्तीफ़ा पत्र", "lt_t_exit": "फ़ाइनल एग्ज़िट वीज़ा का आवेदन", "lt_t_reentry": "एग्ज़िट री-एंट्री वीज़ा का आवेदन",
  "lt_t_salcert": "वेतन सर्टिफ़िकेट का आवेदन", "lt_t_expcert": "अनुभव सर्टिफ़िकेट का आवेदन", "lt_t_passport": "पासपोर्ट वापस मांगना",
  "lt_t_dues": "नौकरी ख़त्म होने के बकाये की मांग",
  "lt_h_leave": "क़ानून के अनुसार साल में 21 दिन की वेतन सहित छुट्टी, उसी कंपनी में 5 साल बाद 30 दिन।",
  "lt_h_salary": "पत्र के बाद भी वेतन न मिले तो Qiwa की Wady सेवा में मुफ़्त शिकायत कर सकते हैं (हेल्पलाइन 19911)। घरेलू कामगार Musaned पर।",
  "lt_h_transfer": "ट्रांसफ़र का आवेदन नई कंपनी Qiwa पर करती है। यह पत्र मौजूदा कंपनी से उसे मंज़ूर करने को कहता है।",
  "lt_h_resign": "अनिश्चित अवधि के मासिक वेतन वाले अनुबंध में कम से कम 30 दिन पहले लिखित नोटिस देना होता है (श्रम क़ानून धारा 75)। अपना अनुबंध देख लें।",
  "lt_h_exit": "अनुबंध ख़त्म होने पर फ़ाइनल एग्ज़िट और घर लौटने के टिकट का ख़र्च कंपनी का है।",
  "lt_h_reentry": "क़ानून के अनुसार एग्ज़िट री-एंट्री वीज़ा का ख़र्च कंपनी का है।",
  "lt_h_salcert": "बैंक, दूतावास या मकान मालिक अक्सर यह पत्र मांगते हैं।",
  "lt_h_expcert": "मांगने पर कंपनी को मुफ़्त में सर्विस सर्टिफ़िकेट देना होता है (श्रम क़ानून धारा 64)।",
  "lt_h_passport": "क़ानून के अनुसार कंपनी कर्मचारी का पासपोर्ट या इक़ामा अपने पास नहीं रख सकती।",
  "lt_h_dues": "नौकरी ख़त्म होने के 12 महीने के अंदर दावा करें, देर हुई तो केस सुना नहीं जा सकता। कितना बकाया है, नीचे के कैलकुलेटर से देखें।",
  "lt_g": "आप हैं (अरबी व्याकरण के लिए)", "lt_gm": "पुरुष", "lt_gf": "महिला",
  "lt_name": "पूरा नाम (इक़ामा जैसा)", "lt_nat": "देश (Nationality)", "lt_nat_o": "दूसरा देश", "lt_nat_ot": "देश का नाम अंग्रेज़ी में",
  "lt_iq": "इक़ामा नंबर", "lt_emp": "कर्मचारी आईडी (अगर हो)", "lt_job": "पद / पेशा (अंग्रेज़ी में)", "lt_job_ph": "Electrician", "lt_ph": "मोबाइल नंबर (वैकल्पिक)",
  "lt_co": "कंपनी का नाम", "lt_to": "किसके नाम", "lt_to_hr": "एचआर मैनेजर", "lt_to_gm": "जनरल मैनेजर", "lt_to_pm": "प्रोजेक्ट मैनेजर", "lt_to_own": "मालिक / कफ़ील",
  "lt_join": "काम शुरू करने की तारीख़", "lt_date": "पत्र की तारीख़",
  "lt_from": "छुट्टी शुरू", "lt_until": "छुट्टी ख़त्म (आख़िरी दिन)", "lt_tk": "टिकट चाहिए", "lt_re": "एग्ज़िट री-एंट्री वीज़ा चाहिए",
  "lt_m1": "किस महीने से वेतन नहीं मिला", "lt_m2": "किस महीने तक (एक महीना हो तो ख़ाली छोड़ें)", "lt_amt": "कुल रक़म, रियाल (वैकल्पिक)",
  "lt_cmp": "लिखें: न मिला तो मंत्रालय में शिकायत करूंगा", "lt_newco": "नई कंपनी का नाम (वैकल्पिक)", "lt_last": "आख़िरी कार्य दिवस",
  "lt_trav": "यात्रा की तारीख़", "lt_mon": "वीज़ा कितने महीने का", "lt_vt": "वीज़ा का प्रकार", "lt_vs": "सिंगल (एक बार)", "lt_vm": "मल्टीपल (कई बार)",
  "lt_pur": "पत्र कहां जमा करेंगे", "lt_p_bank": "बैंक", "lt_p_emb": "दूतावास", "lt_p_land": "मकान मालिक", "lt_p_oth": "दूसरा दफ़्तर",
  "lt_pno": "पासपोर्ट नंबर (वैकल्पिक)", "lt_rcpt": "नीचे कंपनी के रिसीव करने का खाना जोड़ें",
  "lt_prev": "आपका पत्र", "lt_view": "भाषा", "lt_v_both": "अरबी + अंग्रेज़ी", "lt_v_ar": "सिर्फ़ अरबी", "lt_v_en": "सिर्फ़ अंग्रेज़ी",
  "lt_print": "🖨️ PDF सेव / प्रिंट", "lt_cp_ar": "📋 अरबी कॉपी", "lt_cp_en": "📋 अंग्रेज़ी कॉपी", "lt_copied": "कॉपी हो गया",
  "lt_clear": "सब मिटाकर नया बनाएं", "lt_sure": "सारी जानकारी मिट जाएगी। पक्का?",
  "lt_tip": "PDF सेव करने के लिए: बटन दबाने के बाद प्रिंटर की जगह \"Save as PDF\" चुनें। अरबी और अंग्रेज़ी अलग पन्नों पर आएंगे।",
  "lt_how": "प्रिंट करके ख़ुद साइन करें और कंपनी को दें। एक कॉपी पर कंपनी का रिसीव साइन या मोहर और तारीख़ लेकर अपने पास रखें।",
  "lt_pdf": "मोहर लगी कॉपी को फ़ोन से स्कैन करके PDF रखें, या ईमेल से भेजने के लिए PDF पर साइन करें (मुफ़्त):", "lt_pdf_scan": "कागज़ स्कैन करके PDF", "lt_pdf_sign": "PDF पर साइन करें",
  "lt_note": "यह एक नमूना पत्र है, क़ानूनी सलाह नहीं। देने से पहले हर जानकारी जांच लें।",
  "lt_route": "आधिकारिक शिकायत मुफ़्त है: मानव संसाधन मंत्रालय (HRSD) / Qiwa की Wady सेवा, घरेलू कामगार Musaned, हेल्पलाइन 19911। ट्रांसफ़र Qiwa पर होता है।",
  "lt_more_c": "श्रम शिकायत कैसे करें", "lt_more_r": "सऊदी में कामगार के अधिकार", "lt_more_e": "नौकरी ख़त्म होने का बकाया कैलकुलेटर",
  "lt_more_t": "Qiwa पर ट्रांसफ़र मंज़ूर करना", "lt_more_x": "फ़ाइनल एग्ज़िट वीज़ा देखें",
  "lt_home_h": "पत्र बनाने का टूल",
 },
 "ur": {
  "lt_title": "عربی خط بنائیں: چھٹی، تنخواہ، ریلیز، استعفیٰ اور دوسری درخواستیں",
  "lt_desc": "کمپنی کو دینے کے لیے باضابطہ خط عربی اور انگریزی میں بنائیں: چھٹی کی درخواست، بقایا تنخواہ، ریلیز، استعفیٰ، ایگزٹ ویزا، سرٹیفکیٹ۔ مفت، PDF محفوظ کریں۔",
  "lt_seo": "عربی خط میکر: چھٹی کی درخواست، بقایا تنخواہ، ریلیز لیٹر، استعفیٰ عربی اور انگریزی میں (PDF)",
  "lt_card": "عربی خط بنائیں", "lt_card_desc": "چھٹی، تنخواہ، ریلیز، استعفیٰ اور ایگزٹ ویزا کے خط عربی اور انگریزی میں، PDF پرنٹ کے لیے تیار۔",
  "lt_intro": "خط کی قسم چنیں اور خانے بھریں۔ نیچے فوراً عربی اور انگریزی خط بن جائے گا۔ نام اور کمپنی کا نام انگریزی حروف میں لکھیں، جیسے اقامہ پر ہے۔",
  "lt_priv": "آپ کی معلومات صرف اسی فون میں رہتی ہیں، کہیں نہیں بھیجی جاتیں۔",
  "lt_s_type": "1. کون سا خط؟", "lt_s_me": "2. آپ کی معلومات", "lt_s_co": "3. کمپنی", "lt_s_det": "4. خط کی تفصیل",
  "lt_t_leave": "سالانہ چھٹی کی درخواست", "lt_t_salary": "بقایا تنخواہ کا مطالبہ", "lt_t_transfer": "ریلیز / ٹرانسفر کی اجازت",
  "lt_t_resign": "استعفیٰ", "lt_t_exit": "فائنل ایگزٹ ویزا کی درخواست", "lt_t_reentry": "ایگزٹ ری انٹری ویزا کی درخواست",
  "lt_t_salcert": "تنخواہ سرٹیفکیٹ کی درخواست", "lt_t_expcert": "تجربہ سرٹیفکیٹ کی درخواست", "lt_t_passport": "پاسپورٹ واپس مانگنا",
  "lt_t_dues": "ملازمت ختم ہونے کے واجبات کا مطالبہ",
  "lt_h_leave": "قانون کے مطابق سال میں 21 دن کی تنخواہ والی چھٹی، اسی کمپنی میں 5 سال بعد 30 دن۔",
  "lt_h_salary": "خط کے بعد بھی تنخواہ نہ ملے تو Qiwa کی Wady سروس میں مفت شکایت کر سکتے ہیں (ہیلپ لائن 19911)۔ گھریلو ملازمین Musaned پر۔",
  "lt_h_transfer": "ٹرانسفر کی درخواست نئی کمپنی Qiwa پر کرتی ہے۔ یہ خط موجودہ کمپنی سے اسے منظور کرنے کو کہتا ہے۔",
  "lt_h_resign": "غیر معینہ مدت کے ماہانہ تنخواہ والے معاہدے میں کم از کم 30 دن پہلے تحریری نوٹس دینا ہوتا ہے (لیبر قانون دفعہ 75)۔ اپنا معاہدہ دیکھ لیں۔",
  "lt_h_exit": "معاہدہ ختم ہونے پر فائنل ایگزٹ اور گھر واپسی کے ٹکٹ کا خرچ کمپنی کا ہے۔",
  "lt_h_reentry": "قانون کے مطابق ایگزٹ ری انٹری ویزا کا خرچ کمپنی کا ہے۔",
  "lt_h_salcert": "بینک، سفارت خانہ یا مالک مکان اکثر یہ خط مانگتے ہیں۔",
  "lt_h_expcert": "مانگنے پر کمپنی کو مفت سروس سرٹیفکیٹ دینا ہوتا ہے (لیبر قانون دفعہ 64)۔",
  "lt_h_passport": "قانون کے مطابق کمپنی ملازم کا پاسپورٹ یا اقامہ اپنے پاس نہیں رکھ سکتی۔",
  "lt_h_dues": "ملازمت ختم ہونے کے 12 مہینے کے اندر دعویٰ کریں، دیر ہوئی تو مقدمہ سنا نہیں جا سکتا۔ کتنا واجب ہے، نیچے کیلکولیٹر میں دیکھیں۔",
  "lt_g": "آپ ہیں (عربی گرامر کے لیے)", "lt_gm": "مرد", "lt_gf": "عورت",
  "lt_name": "پورا نام (اقامہ کی طرح)", "lt_nat": "ملک (Nationality)", "lt_nat_o": "دوسرا ملک", "lt_nat_ot": "ملک کا نام انگریزی میں",
  "lt_iq": "اقامہ نمبر", "lt_emp": "ملازم آئی ڈی (اگر ہو)", "lt_job": "عہدہ / پیشہ (انگریزی میں)", "lt_job_ph": "Electrician", "lt_ph": "موبائل نمبر (اختیاری)",
  "lt_co": "کمپنی کا نام", "lt_to": "کس کے نام", "lt_to_hr": "ایچ آر مینیجر", "lt_to_gm": "جنرل مینیجر", "lt_to_pm": "پروجیکٹ مینیجر", "lt_to_own": "مالک / کفیل",
  "lt_join": "کام شروع کرنے کی تاریخ", "lt_date": "خط کی تاریخ",
  "lt_from": "چھٹی شروع", "lt_until": "چھٹی ختم (آخری دن)", "lt_tk": "ٹکٹ چاہیے", "lt_re": "ایگزٹ ری انٹری ویزا چاہیے",
  "lt_m1": "کس مہینے سے تنخواہ نہیں ملی", "lt_m2": "کس مہینے تک (ایک مہینہ ہو تو خالی چھوڑیں)", "lt_amt": "کل رقم، ریال (اختیاری)",
  "lt_cmp": "لکھیں: نہ ملی تو وزارت میں شکایت کروں گا", "lt_newco": "نئی کمپنی کا نام (اختیاری)", "lt_last": "آخری کام کا دن",
  "lt_trav": "سفر کی تاریخ", "lt_mon": "ویزا کتنے مہینے کا", "lt_vt": "ویزا کی قسم", "lt_vs": "سنگل (ایک بار)", "lt_vm": "ملٹیپل (کئی بار)",
  "lt_pur": "خط کہاں جمع کریں گے", "lt_p_bank": "بینک", "lt_p_emb": "سفارت خانہ", "lt_p_land": "مالک مکان", "lt_p_oth": "دوسرا دفتر",
  "lt_pno": "پاسپورٹ نمبر (اختیاری)", "lt_rcpt": "نیچے کمپنی کے وصول کرنے کا خانہ رکھیں",
  "lt_prev": "آپ کا خط", "lt_view": "زبان", "lt_v_both": "عربی + انگریزی", "lt_v_ar": "صرف عربی", "lt_v_en": "صرف انگریزی",
  "lt_print": "🖨️ PDF محفوظ / پرنٹ", "lt_cp_ar": "📋 عربی کاپی", "lt_cp_en": "📋 انگریزی کاپی", "lt_copied": "کاپی ہو گیا",
  "lt_clear": "سب مٹا کر نیا بنائیں", "lt_sure": "ساری معلومات مٹ جائیں گی۔ پکا؟",
  "lt_tip": "PDF محفوظ کرنے کے لیے: بٹن دبانے کے بعد پرنٹر کی جگہ \"Save as PDF\" چنیں۔ عربی اور انگریزی الگ صفحوں پر آئیں گے۔",
  "lt_how": "پرنٹ کر کے خود دستخط کریں اور کمپنی کو دیں۔ ایک کاپی پر کمپنی کا وصولی کا دستخط یا مہر اور تاریخ لے کر اپنے پاس رکھیں۔",
  "lt_pdf": "مہر والی کاپی فون سے اسکین کر کے PDF رکھیں، یا ای میل سے بھیجنے کے لیے PDF پر دستخط کریں (مفت):", "lt_pdf_scan": "کاغذات اسکین کر کے PDF", "lt_pdf_sign": "PDF پر دستخط کریں",
  "lt_note": "یہ ایک نمونہ خط ہے، قانونی مشورہ نہیں۔ دینے سے پہلے ہر معلومات جانچ لیں۔",
  "lt_route": "سرکاری شکایت مفت ہے: وزارت افرادی قوت (HRSD) / Qiwa کی Wady سروس، گھریلو ملازمین Musaned، ہیلپ لائن 19911۔ ٹرانسفر Qiwa پر ہوتا ہے۔",
  "lt_more_c": "لیبر شکایت کیسے کریں", "lt_more_r": "سعودی عرب میں مزدور کے حقوق", "lt_more_e": "ملازمت ختم ہونے کے واجبات کا کیلکولیٹر",
  "lt_more_t": "Qiwa پر ٹرانسفر منظور کرنا", "lt_more_x": "فائنل ایگزٹ ویزا دیکھیں",
  "lt_home_h": "خط بنانے کا ٹول",
 },
}

LT_JS = r"""var T=__T__,$=function(i){return document.getElementById(i)},K='iq-letter',
NAT={bd:['Bangladeshi','بنغلاديشي'],'in':['Indian','هندي'],pk:['Pakistani','باكستاني'],np:['Nepali','نيبالي'],ph:['Filipino','فلبيني'],lk:['Sri Lankan','سريلانكي'],eg:['Egyptian','مصري'],ye:['Yemeni','يمني'],sd:['Sudanese','سوداني'],id:['Indonesian','إندونيسي']},
TO={hr:['The HR Manager','مدير الموارد البشرية'],gm:['The General Manager','المدير العام'],pm:['The Project Manager','مدير المشروع'],own:['The Employer','صاحب العمل']},
PUR={bank:['my bank','البنك'],emb:['my embassy','سفارة بلدي'],land:['my landlord','المؤجر'],oth:['the concerned authorities','الجهات المعنية']},
MA='يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر'.split(' '),
ME='January February March April May June July August September October November December'.split(' '),
BL='..............',LRI='\u2066',PDI='\u2069',DEF={type:'leave',g:'m',nat:'bd',to:'hr',vt:'s',pur:'bank',mon:'2',rcpt:true,view:'both'};
var D={};try{D=JSON.parse(localStorage.getItem(K)||'{}')||{}}catch(_){D={}}
for(var k in DEF)if(D[k]==null)D[k]=DEF[k];
function td(){var d=new Date();return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
D.date=td();
function save(){var c={};for(var k in D)if(k!=='date')c[k]=D[k];try{localStorage.setItem(K,JSON.stringify(c))}catch(_){}}
function v(k){return String(D[k]==null?'':D[k]).trim()}
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return '&#'+c.charCodeAt(0)+';'})}
function I(s){return LRI+s+PDI}
function req(k){return v(k)||BL}
function dt(s){if(!/^\d{4}-\d\d-\d\d$/.test(s))return null;var p=s.split('-');return new Date(+p[0],+p[1]-1,+p[2],12)}
function fa(s){var d=dt(s);return d?I(('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+d.getFullYear())+'م':BL}
function fe(s){var d=dt(s);return d?d.getDate()+' '+ME[d.getMonth()]+' '+d.getFullYear():BL}
function hij(s){var d=dt(s);if(!d)return '';try{var o={};new Intl.DateTimeFormat('en-u-ca-islamic-umalqura-nu-latn',{day:'2-digit',month:'2-digit',year:'numeric'}).formatToParts(d).forEach(function(p){o[p.type]=p.value});
 if(!o.year||+o.year>1600)return '';return I(o.day+'/'+o.month+'/'+o.year)+'هـ'}catch(_){return ''}}
function add(s,n){var d=dt(s);if(!d)return '';d.setDate(d.getDate()+n);return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function ndays(){var a=dt(v('from')),b=dt(v('until'));if(!a||!b||b<a)return 0;return Math.round((b-a)/864e5)+1}
function arN(n,one,two,few,many){n=+n;if(n===1)return one;if(n===2)return two;if(n>=3&&n<=10)return '('+I(n)+') '+few;return '('+I(n)+') '+many}
function mo(s,ar){if(!/^\d{4}-\d\d$/.test(s))return '';var p=s.split('-');return ar?'شهر '+MA[+p[1]-1]+' '+I(p[0])+'م':ME[+p[1]-1]+' '+p[0]}
function money(){var n=parseFloat(v('amt'));return n>0?new Intl.NumberFormat('en-US',{maximumFractionDigits:2}).format(n):''}
function G(m,f){return D.g==='f'?f:m}
function natA(){if(D.nat==='o')return v('nato')?I(v('nato')):BL;return NAT[D.nat][1]+(D.g==='f'?'ة':'')}
function natE(){var n=D.nat==='o'?v('nato'):NAT[D.nat][0];if(!n)return 'a '+BL+' national';return (/^[aeiou]/i.test(n)?'an ':'a ')+n+' national'}
function letters(){var t=D.type,A=[],E=[],sub,subE,thx=G('شاكراً','شاكرةً')+' لكم حسن تعاونكم،',thxE='Thank you for your cooperation.',
 job=v('job')?I(v('job')):BL,emp=v('emp'),join=v('join'),cmpA='وفي حال عدم الصرف، '+G('سأضطر آسفاً','سأضطر آسفةً')+' إلى التقدم بشكوى إلى وزارة الموارد البشرية والتنمية الاجتماعية حفاظاً على حقوقي النظامية.',
 cmpE='If it is not paid, I will have to file a complaint with the Ministry of Human Resources and Social Development (HRSD) to protect my legal rights.';
 var intro='أنا '+G('الموقع','الموقعة')+' أدناه/ '+I(req('name'))+'، '+natA()+' الجنسية، وأحمل إقامة رقم ('+I(req('iq'))+')، وأعمل لديكم بمهنة ('+job+')'+(join?' منذ تاريخ '+fa(join):'')+(emp?'، برقم وظيفي ('+I(emp)+')':'')+'.';
 var introE='I, '+req('name')+', '+natE()+' holding Iqama No. '+req('iq')+', '+(join?'have worked with you as '+req('job')+' since '+fe(join):'work with you as '+req('job'))+(emp?' (Employee ID: '+emp+')':'')+'.';
 if(t==='leave'){var n=ndays();sub='طلب إجازة سنوية';subE='Request for annual leave';
  A.push('أتقدم إليكم بطلب الموافقة على منحي إجازتي السنوية المستحقة لمدة '+(n?arN(n,'يوم واحد','يومين','أيام','يوماً'):BL+' يوماً')+'، اعتباراً من تاريخ '+fa(v('from'))+' وحتى تاريخ '+fa(v('until'))+'، على أن أعود إلى العمل بتاريخ '+fa(add(v('until'),1))+'.');
  E.push('I would like to request my annual leave of '+(n?n+(n===1?' day':' days'):BL+' days')+', from '+fe(v('from'))+' to '+fe(v('until'))+'. I will return to work on '+fe(add(v('until'),1))+'.');
  if(D.re&&D.tk){A.push('كما أرجو التكرم بإصدار تأشيرة خروج وعودة لي وتأمين تذكرة السفر وفقاً لعقد العمل.');E.push('I also request an exit re-entry visa and my air ticket as per my employment contract.')}
  else if(D.re){A.push('كما أرجو التكرم بإصدار تأشيرة خروج وعودة لي لهذه الإجازة.');E.push('I also request an exit re-entry visa for this leave.')}
  else if(D.tk){A.push('كما أرجو التكرم بتأمين تذكرة السفر وفقاً لعقد العمل.');E.push('I also request my air ticket as per my employment contract.')}}
 else if(t==='salary'){var a=v('m1'),b=v('m2'),one=!b||b===a,amt=money();sub='مطالبة بصرف الرواتب المتأخرة';subE='Request for payment of unpaid salary';
  var pA=!a?BL:(one?mo(a,1):'الفترة من '+mo(a,1)+' حتى '+mo(b,1)),pE=!a?BL:(one?mo(a):mo(a)+' to '+mo(b));
  A.push('وأفيدكم بأنني لم أستلم '+(one?'راتبي':'رواتبي')+' عن '+pA+(amt?'، بإجمالي مبلغ وقدره ('+I(amt)+') ريال سعودي':'')+'.');
  A.push('لذا أرجو التكرم بصرف '+(one?'راتبي المتأخر':'رواتبي المتأخرة')+' في أقرب وقت ممكن، حيث إن هذا التأخير يسبب لي ولأسرتي ضرراً كبيراً.');
  E.push('I have not received my salary for '+pE+(amt?', a total of SAR '+amt:'')+'.');E.push('Please pay the unpaid salary as soon as possible, as the delay is causing serious hardship to me and my family.');
  if(D.cmp){A.push(cmpA);E.push(cmpE)}}
 else if(t==='transfer'){var nc=v('newco');sub='طلب الموافقة على نقل الخدمات';subE='Request for approval to transfer my services';
  A.push('أتقدم إليكم بطلب الموافقة على نقل خدماتي'+(nc?' إلى منشأة ('+I(nc)+')':'')+' عبر منصة قوى، وأرجو التكرم بقبول طلب النقل عند وروده إليكم.');A.push('وسأقوم بتسليم جميع ما في عهدتي قبل النقل.');
  E.push('I request your approval to transfer my services'+(nc?' to '+nc:'')+' through the Qiwa platform, and kindly ask you to accept the transfer request when it reaches you.');E.push('I will hand over everything in my custody before the transfer.');
  thx=G('شاكراً','شاكرةً')+' لكم ما قدمتموه لي طوال فترة عملي لديكم،';thxE='Thank you for your support during my time with you.'}
 else if(t==='resign'){sub='استقالة';subE='Resignation';
  A.push('أتقدم إليكم باستقالتي من العمل لديكم، على أن يكون آخر يوم عمل لي هو '+fa(v('last'))+'، وذلك التزاماً بفترة الإشعار المنصوص عليها في عقد العمل ونظام العمل.');
  A.push('وأرجو التكرم بقبول استقالتي، وصرف مستحقاتي النظامية، وتزويدي بشهادة الخدمة.');
  E.push('I hereby resign from my position. My last working day will be '+fe(v('last'))+', in line with the notice period in my contract and the Labor Law.');E.push('Please accept my resignation, pay my legal dues and give me my service certificate.');
  thx=G('شاكراً','شاكرةً')+' لكم ما قدمتموه لي طوال فترة عملي لديكم،';thxE='Thank you for the opportunity to work with you.'}
 else if(t==='exit'){var l=v('last');sub='طلب تأشيرة خروج نهائي';subE='Request for a final exit visa';
  A.push('نظراً لانتهاء علاقتي التعاقدية معكم'+(l?' بتاريخ '+fa(l):'')+'، أرجو التكرم بإصدار تأشيرة خروج نهائي لي، وصرف جميع مستحقاتي النظامية بما فيها مكافأة نهاية الخدمة، وتأمين تذكرة العودة إلى بلدي وفقاً لعقد العمل ونظام العمل.');
  E.push('As my employment with you '+(l?'ends on '+fe(l):'is ending')+', please issue my final exit visa, pay all my legal dues including the end-of-service benefit, and provide my ticket home as per my contract and the Labor Law.')}
 else if(t==='reentry'){var m=parseInt(v('mon'),10)||0,mul=D.vt==='m';sub='طلب تأشيرة خروج وعودة';subE='Request for an exit re-entry visa';
  A.push('أرجو التكرم بإصدار تأشيرة خروج وعودة '+(mul?'(متعددة)':'(سفرة واحدة)')+' لي لمدة '+(m?arN(m,'شهر واحد','شهرين','أشهر','شهراً'):BL+' أشهر')+'، حيث أرغب في السفر بتاريخ '+fa(v('trav'))+'.');
  E.push('Please issue me a '+(mul?'multiple':'single')+' exit re-entry visa for '+(m?m+(m===1?' month':' months'):BL+' months')+'. I plan to travel on '+fe(v('trav'))+'.')}
 else if(t==='salcert'){var pu=PUR[D.pur]||PUR.oth;sub='طلب تعريف بالراتب';subE='Request for a salary certificate';
  A.push('أرجو التكرم بتزويدي بخطاب تعريف بالراتب موضحاً فيه مهنتي وتاريخ التحاقي بالعمل وراتبي الشهري، وذلك لتقديمه إلى '+pu[1]+'.');
  E.push('Please give me a salary certificate showing my job title, joining date and monthly salary, to submit to '+pu[0]+'.')}
 else if(t==='expcert'){var l2=v('last');sub='طلب شهادة خبرة';subE='Request for an experience certificate';
  A.push('أرجو التكرم بتزويدي بشهادة خبرة (شهادة خدمة) توضح تاريخ التحاقي بالعمل'+(l2?' وتاريخ انتهائه ('+fa(l2)+')':'')+' ومهنتي، وذلك وفقاً لنظام العمل.');
  E.push('Please give me an experience (service) certificate showing my start date'+(l2?', my end date ('+fe(l2)+')':'')+' and my job title, as provided by the Labor Law.')}
 else if(t==='passport'){var pn=v('pno');sub='طلب استلام جواز السفر';subE='Request to return my passport';
  A.push('أرجو التكرم بتسليمي جواز سفري'+(pn?' رقم ('+I(pn)+')':'')+' المحفوظ لديكم لحاجتي إليه، علماً بأن نظام العمل يُلزم صاحب العمل بإعادة الوثائق التي أودعها العامل لديه.');
  E.push('Please return my passport'+(pn?' (No. '+pn+')':'')+', which is kept with you, as I need it. The Labor Law requires the employer to return documents that a worker has deposited with them.')}
 else if(t==='dues'){var amt2=money();sub='طلب صرف مستحقات نهاية الخدمة';subE='Request for payment of end-of-service dues';
  A.push('وأفيدكم بأن خدمتي لديكم انتهت بتاريخ '+fa(v('last'))+'، ولم أستلم حتى الآن مستحقاتي النظامية من مكافأة نهاية الخدمة'+(amt2?' والبالغة ('+I(amt2)+') ريال سعودي حسب تقديري':'')+' وما يتبعها من رواتب وبدلات مستحقة.');
  A.push('لذا أرجو التكرم بصرف كامل مستحقاتي في أقرب وقت ممكن.');
  E.push('My service with you ended on '+fe(v('last'))+', and I have not yet received my legal dues, including the end-of-service benefit'+(amt2?' (about SAR '+amt2+' by my calculation)':'')+' and any salary and allowances due.');E.push('Please pay all my dues as soon as possible.');
  if(D.cmp){A.push(cmpA);E.push(cmpE)}}
 var to=TO[D.to]||TO.hr,co=v('co'),h=hij(D.date),ph=v('ph');
 var ar={head:['التاريخ: '+fa(D.date)+(h?' الموافق '+h:''),'','السادة/ '+(co?I(co):BL)+'          المحترمين','عناية: '+to[1],''],sub:'الموضوع: '+sub,
  body:['تحية طيبة وبعد،',intro].concat(A,[thx,'وتفضلوا بقبول فائق الاحترام والتقدير،']),
  sign:[G('مقدم الطلب:','مقدمة الطلب:'),'الاسم: '+I(req('name')),'رقم الإقامة: '+I(req('iq'))].concat(emp?['الرقم الوظيفي: '+I(emp)]:[],['المهنة: '+job],ph?['رقم الجوال: '+I(ph)]:[],['التوقيع: ....................................']),
  rcpt:['للاستخدام من قبل الشركة: تم الاستلام','الاسم: ....................  التوقيع/الختم: ....................  التاريخ: ..........']};
 var en={head:['Date: '+fe(D.date),'','To: '+to[0],co||BL,''],sub:'Subject: '+subE,
  body:['Dear Sir/Madam,',introE].concat(E,[thxE]),
  sign:['Yours faithfully,','','Name: '+req('name'),'Iqama No.: '+req('iq')].concat(emp?['Employee ID: '+emp]:[],['Job title: '+req('job')],ph?['Mobile: '+ph]:[],['Signature: ....................................']),
  rcpt:['For the company: received by','Name: ....................  Signature/Stamp: ....................  Date: ..........']};
 return {ar:ar,en:en}}
function html(L,rtl){var x=function(s){return esc(s).replace(/\u2066/g,'<bdi dir="ltr">').replace(/\u2069/g,'</bdi>')};
 return '<div class="ltpage" dir="'+(rtl?'rtl':'ltr')+'" lang="'+(rtl?'ar':'en')+'">'+L.head.map(function(s){return s?'<p>'+x(s)+'</p>':'<p class="ltgap"></p>'}).join('')
 +'<p class="ltsub">'+x(L.sub)+'</p>'+L.body.map(function(s){return '<p>'+x(s)+'</p>'}).join('')+'<div class="ltsign">'+L.sign.map(function(s){return s?'<p>'+x(s)+'</p>':'<p class="ltgap"></p>'}).join('')+'</div>'
 +(D.rcpt?'<div class="ltrcpt">'+L.rcpt.map(function(s){return '<p>'+x(s)+'</p>'}).join('')+'</div>':'')+'</div>'}
function text(L){return L.head.concat([L.sub,''],L.body.join('\n\n').split('\n'),['',''],L.sign).join('\n')}
var CUR;
function draw(){CUR=letters();var h='';if(D.view!=='en')h+=html(CUR.ar,1);if(D.view!=='ar')h+=html(CUR.en,0);$('ltdoc').innerHTML=h;$('ltprint').innerHTML=h;
 [].forEach.call(document.querySelectorAll('[data-for]'),function(el){el.hidden=(' '+el.dataset.for+' ').indexOf(' '+D.type+' ')<0});
 $('nato_w').hidden=D.nat!=='o';[].forEach.call(document.querySelectorAll('.lthint'),function(el){el.hidden=el.dataset.t!==D.type});
 [].forEach.call(document.querySelectorAll('.ltlinks a[data-t]'),function(el){el.hidden=(' '+el.dataset.t+' ').indexOf(' '+D.type+' ')<0});
 [].forEach.call(document.querySelectorAll('.lttypes button'),function(b){b.setAttribute('aria-pressed',b.dataset.t===D.type?'true':'false')});}
[].forEach.call(document.querySelectorAll('.lttypes button'),function(b){b.onclick=function(){D.type=b.dataset.t;save();draw();var f=$('ltdet');if(f&&f.scrollIntoView&&window.innerWidth<900)f.scrollIntoView({behavior:'smooth',block:'start'})}});
[].forEach.call(document.querySelectorAll('[data-k]'),function(el){var k=el.dataset.k;
 if(el.type==='checkbox')el.checked=!!D[k];else if(el.type==='radio')el.checked=String(D[k])===el.value;else el.value=D[k]==null?'':D[k];
 var f=function(){if(el.type==='radio'){if(!el.checked)return;D[k]=el.value}else D[k]=el.type==='checkbox'?el.checked:el.value;save();draw()};el.addEventListener('input',f);el.addEventListener('change',f)});
document.body.classList.add('ltpg');var pr=document.createElement('div');pr.id='ltprint';document.body.appendChild(pr);
$('pr').onclick=function(){draw();window.print()};
function cp(btn,L){var t=text(L);function ok(){var o=btn.textContent;btn.textContent=T.lt_copied+' ✓';setTimeout(function(){btn.textContent=o},1500)}
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(ok).catch(function(){});else{var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');ok()}catch(_){}a.remove()}}
$('cpa').onclick=function(){cp(this,CUR.ar)};$('cpe').onclick=function(){cp(this,CUR.en)};
$('clr').onclick=function(){if(!confirm(T.lt_sure))return;try{localStorage.removeItem(K)}catch(_){}D={};for(var k in DEF)D[k]=DEF[k];D.date=td();
 [].forEach.call(document.querySelectorAll('[data-k]'),function(el){var k=el.dataset.k;if(el.type==='checkbox')el.checked=!!D[k];else if(el.type==='radio')el.checked=String(D[k])===el.value;else el.value=D[k]==null?'':D[k]});draw()};
draw();"""


def letter_card(t, lang, e):
    X = TX[lang]
    return (f'<a class="card" href="/{lang}/tools/{SLUG}/"><span class="ic">✉️</span>'
            f'<span class="cbody"><h3>{e(X["lt_card"])}</h3><p>{e(X["lt_card_desc"])}</p></span></a>')


def build_letter_tool(t, lang, base, pages, layout, e, write, has_page):
    X = TX[lang]
    J = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    gl = lambda slug: f"/{lang}/guides/{slug}/" if has_page(lang, f"guides/{slug}/") else f"/en/guides/{slug}/"
    tl = lambda slug: f"/{lang}/tools/{slug}/" if has_page(lang, f"tools/{slug}/") else f"/en/tools/{slug}/"
    types = "".join(f'<button type="button" class="btn" data-t="{k}" aria-pressed="false"><span>{ICONS[k]}</span> {e(X["lt_t_" + k])}</button>' for k in TYPES)
    hints = "".join(f'<p class="note lthint" data-t="{k}" hidden>ℹ️ {e(X["lt_h_" + k])}</p>' for k in TYPES)
    inp = lambda k, typ="text", ph="", extra="": f'<label>{e(X["lt_" + k])}<input data-k="{k}" type="{typ}" placeholder="{e(ph)}" autocomplete="off"{extra}></label>'
    chk = lambda k: f'<label class="chk"><input data-k="{k}" type="checkbox"> {e(X["lt_" + k])}</label>'
    nat = "".join(f'<option value="{c}">{n}</option>' for c, n in (("bd", "Bangladesh"), ("in", "India"), ("pk", "Pakistan"), ("np", "Nepal"), ("ph", "Philippines"),
                                                                       ("lk", "Sri Lanka"), ("eg", "Egypt"), ("ye", "Yemen"), ("sd", "Sudan"), ("id", "Indonesia"))) + f'<option value="o">{e(X["lt_nat_o"])}</option>'
    to = "".join(f'<option value="{k}">{e(X["lt_to_" + k])}</option>' for k in ("hr", "gm", "pm", "own"))
    det = []
    for k, kind, fr in FIELDS:
        if kind == "date": w = inp(k, "date")
        elif kind == "month": w = inp(k, "month", "2026-10")
        elif kind == "num": w = inp(k, "number", "", ' min="0" step="any" inputmode="decimal"' if k == "amt" else ' min="1" max="24" step="1" inputmode="numeric"')
        elif kind == "chk": w = chk(k)
        elif kind == "vt": w = f'<label>{e(X["lt_vt"])}<select data-k="vt"><option value="s">{e(X["lt_vs"])}</option><option value="m">{e(X["lt_vm"])}</option></select></label>'
        elif kind == "pur": w = f'<label>{e(X["lt_pur"])}<select data-k="pur">' + "".join(f'<option value="{p}">{e(X["lt_p_" + p])}</option>' for p in ("bank", "emb", "land", "oth")) + '</select></label>'
        else: w = inp(k)
        det.append(f'<div data-for="{fr}">{w}</div>')
    links = (f'<a data-t="salary dues resign transfer passport" href="{gl("labor-complaint")}">📢 {e(X["lt_more_c"])} →</a>'
             f'<a data-t="dues exit resign" href="{tl("end-of-service")}">🧮 {e(X["lt_more_e"])} →</a>'
             f'<a data-t="transfer" href="{gl("qiwa-accept-transfer")}">🔄 {e(X["lt_more_t"])} →</a>'
             f'<a data-t="exit" href="{gl("check-final-exit")}">✈️ {e(X["lt_more_x"])} →</a>'
             f'<a href="{gl("worker-rights")}">⚖️ {e(X["lt_more_r"])} →</a>')
    title = X["lt_title"]
    body = f"""<div class="wrap"><div class="page"><h1>✉️ {e(title)}</h1><p class="lead">{e(X['lt_intro'])}</p><p class="meta">🔒 {e(X['lt_priv'])}</p>
<div class="ltwrap"><div class="ltform">
<h2>{e(X['lt_s_type'])}</h2><div class="lttypes">{types}</div>{hints}
<h2>{e(X['lt_s_me'])}</h2><div class="form">
<fieldset class="ltg"><legend>{e(X['lt_g'])}</legend><label class="chk"><input type="radio" name="ltg" data-k="g" value="m"> {e(X['lt_gm'])}</label><label class="chk"><input type="radio" name="ltg" data-k="g" value="f"> {e(X['lt_gf'])}</label></fieldset>
{inp('name', 'text', 'MD RAHIM UDDIN')}<label>{e(X['lt_nat'])}<select data-k="nat">{nat}</select></label><div id="nato_w" hidden>{inp('nat_ot', 'text', 'Ethiopian').replace('data-k="nat_ot"', 'data-k="nato"')}</div>
{inp('iq', 'text', '2XXXXXXXXX', ' inputmode="numeric"')}{inp('emp')}{inp('job', 'text', X['lt_job_ph'])}{inp('join', 'date')}{inp('ph', 'tel', '05XXXXXXXX')}</div>
<h2>{e(X['lt_s_co'])}</h2><div class="form">{inp('co', 'text', 'ABC Contracting Co.')}<label>{e(X['lt_to'])}<select data-k="to">{to}</select></label></div>
<h2 id="ltdet">{e(X['lt_s_det'])}</h2><div class="form">{"".join(det)}{inp('date', 'date')}{chk('rcpt')}</div>
</div>
<div class="ltout"><h2>{e(X['lt_prev'])}</h2>
<div class="ltview" role="radiogroup" aria-label="{e(X['lt_view'])}"><label class="chk"><input type="radio" name="ltv" data-k="view" value="both"> {e(X['lt_v_both'])}</label><label class="chk"><input type="radio" name="ltv" data-k="view" value="ar"> {e(X['lt_v_ar'])}</label><label class="chk"><input type="radio" name="ltv" data-k="view" value="en"> {e(X['lt_v_en'])}</label></div>
<div id="ltdoc" class="ltdoc"></div>
<p class="cvbtns"><button type="button" class="btn btn-main" id="pr">{e(X['lt_print'])}</button> <button type="button" class="btn" id="cpa">{e(X['lt_cp_ar'])}</button> <button type="button" class="btn" id="cpe">{e(X['lt_cp_en'])}</button></p>
<p class="meta">{e(X['lt_tip'])}</p><p class="meta">✍️ {e(X['lt_how'])}</p><p class="meta ptip">🛠️ {e(X['lt_pdf'])} <a href="https://dailypdflife.com/scan-to-pdf" target="_blank" rel="noopener">📄 {e(X['lt_pdf_scan'])} ↗</a> · <a href="https://dailypdflife.com/sign-pdf" target="_blank" rel="noopener">🖊️ {e(X['lt_pdf_sign'])} ↗</a></p>
<p class="note">⚖️ {e(X['lt_note'])} {e(X['lt_route'])}</p>
<p><button type="button" class="btn cvclr" id="clr">{e(X['lt_clear'])}</button></p></div></div>
<p class="ltlinks">{links}</p></div></div>
<script>(function(){{{LT_JS.replace("__T__", J({k: X[k] for k in ('lt_copied', 'lt_sure')}))}}})();</script>"""
    write(base / "tools" / SLUG / "index.html", layout(t, lang, title, body, f"tools/{SLUG}/", "tools", X["lt_desc"], seo_title=X["lt_seo"]))
    pages.append(f"tools/{SLUG}/")
