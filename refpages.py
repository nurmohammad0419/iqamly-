"""Batch 3 reference pages (tables, directories, checklists) under /{lang}/guides/<slug>/.
build_refpages(t, lang, base, pages, layout, e, write, DOMAIN) → list of (slug, icon, title, summary) for the guides index."""
import json

# Every fact here was checked against official or well-known sources in Dec 2026; each page says where to confirm.
P = {}

P["remittance-apps-comparison"] = {
 "icon": "💸",
 "bn": {"title": "সৌদি থেকে দেশে টাকা পাঠানোর অ্যাপ তুলনা: STC Bank, urpay, Barq, Al Rajhi, Western Union",
        "summary": "কোন অ্যাপে টাকা কোথায় যায় (ব্যাংক, বিকাশ, ক্যাশ), কত দ্রুত, ফি আর নিরাপদ থাকার উপায় — এক নজরে।",
        "intro": "সব অ্যাপই সৌদি কেন্দ্রীয় ব্যাংক (SAMA)-এর লাইসেন্সপ্রাপ্ত বৈধ পথ — বৈধ পথে পাঠালে দেশে ২.৫% সরকারি প্রণোদনা পাওয়া যায়। আসল খরচ = ফি + রেটের পার্থক্য, তাই পাঠানোর আগে অ্যাপে রেট আর ফি দুটোই মিলিয়ে নিন।",
        "head": ["অ্যাপ / প্রতিষ্ঠান", "ধরন", "দেশে কোথায় পৌঁছায়", "সময়", "খেয়াল করুন"],
        "rows": [["STC Bank (আগের STC Pay)", "ডিজিটাল ব্যাংক", "ব্যাংক অ্যাকাউন্ট, বিকাশ, ক্যাশ পিকআপ", "সাধারণত কয়েক মিনিট থেকে একই দিন", "ফি অ্যাপে দেখায়; রেট প্রতিদিন বদলায়"],
                 ["urpay (Al Rajhi গ্রুপ)", "ডিজিটাল ওয়ালেট", "ব্যাংক অ্যাকাউন্ট, বিকাশ, ক্যাশ", "সাধারণত একই দিন", "ইকামা দিয়ে খোলা যায়; লিমিট অ্যাপে দেখুন"],
                 ["Barq", "ডিজিটাল ওয়ালেট", "অ্যাপে দেখানো দেশ/মাধ্যম অনুযায়ী", "অ্যাপ অনুযায়ী", "বাংলাদেশে কোন মাধ্যমে যায় অ্যাপে মিলিয়ে নিন"],
                 ["Al Rajhi Bank / Tahweel Al Rajhi", "ব্যাংক ও এক্সচেঞ্জ", "সব বড় ব্যাংক, বিকাশ, ক্যাশ পিকআপ", "একই দিন থেকে ২৪ ঘণ্টা", "অ্যাপ, ATM বা শাখা থেকে পাঠানো যায়"],
                 ["Western Union", "আন্তর্জাতিক মানি ট্রান্সফার", "ব্যাংক, বিকাশ, ক্যাশ পিকআপ", "কয়েক মিনিট থেকে একই দিন", "অনলাইন ফি সাধারণত শাখার চেয়ে কম"]],
        "tips_h": "নিরাপদ থাকার নিয়ম",
        "tips": ["শুধু অফিসিয়াল অ্যাপ (App Store / Google Play) থেকে নামান।", "OTP, পাসওয়ার্ড বা কার্ডের PIN কাউকে দেবেন না — অ্যাপের লোকও চায় না।",
                 "হুন্ডি নয়: অবৈধ পথে পাঠালে প্রণোদনা পান না, টাকা হারানোর আর আইনি ঝামেলার ঝুঁকি থাকে।",
                 "প্রাপকের নাম, ব্যাংক/বিকাশ নম্বর দুবার মিলিয়ে নিন — ভুল নম্বরে গেলে ফেরত পাওয়া কঠিন।", "প্রতিটা লেনদেনের রসিদ (স্ক্রিনশট) রাখুন।"],
        "note": "ফি, লিমিট আর রেট প্রতিষ্ঠান নিজেরা বদলায় — এখানে স্থায়ী সংখ্যা দেওয়া হয়নি। পাঠানোর আগে অ্যাপে দেখা হিসাবটাই চূড়ান্ত।",
        "links": [("tool:riyal-rate", "💱 আজকের রিয়াল রেট ও প্রণোদনা হিসাব"), ("guide:remittance-incentive", "🎁 ২.৫% প্রণোদনা কীভাবে পাবেন")]},
 "en": {"title": "Remittance apps compared: STC Bank, urpay, Barq, Al Rajhi, Western Union",
        "summary": "Where the money arrives (bank, bKash, cash), how fast, fees, and how to stay safe — at a glance.",
        "intro": "All of these are licensed by the Saudi Central Bank (SAMA), so they are legal channels — and money sent legally gets Bangladesh's 2.5% government incentive. The real cost is fee + exchange-rate margin, so compare both in the app before you send.",
        "head": ["App / company", "Type", "Arrives in Bangladesh as", "Speed", "Note"],
        "rows": [["STC Bank (formerly STC Pay)", "Digital bank", "Bank account, bKash, cash pickup", "Usually minutes to same day", "Fee shown in the app; rate changes daily"],
                 ["urpay (Al Rajhi group)", "Digital wallet", "Bank account, bKash, cash", "Usually same day", "Open with your iqama; check limits in the app"],
                 ["Barq", "Digital wallet", "As shown in the app", "As shown in the app", "Check which Bangladesh options it offers"],
                 ["Al Rajhi Bank / Tahweel Al Rajhi", "Bank & exchange", "All major banks, bKash, cash pickup", "Same day to 24 hours", "Send from the app, ATM or branch"],
                 ["Western Union", "International money transfer", "Bank, bKash, cash pickup", "Minutes to same day", "Online fees are usually lower than at a branch"]],
        "tips_h": "Stay safe",
        "tips": ["Download only the official app (App Store / Google Play).", "Never share your OTP, password or card PIN — the app's staff never ask for them.",
                 "Avoid hundi: illegal channels get no incentive and risk losing money and legal trouble.",
                 "Check the receiver's name and bank/bKash number twice — money sent to a wrong number is hard to recover.", "Keep a receipt (screenshot) of every transfer."],
        "note": "Fees, limits and rates are set by each company and change — no fixed numbers are given here. The amount shown in the app before you send is final.",
        "links": [("tool:riyal-rate", "💱 Today's SAR rate & incentive calculator"), ("guide:remittance-incentive", "🎁 How to get the 2.5% incentive")]},
}

P["traffic-fines-chart"] = {
 "icon": "🚨",
 "bn": {"title": "সৌদি ট্রাফিক জরিমানার তালিকা (রিয়ালে)",
        "summary": "রেড লাইট, মোবাইল ফোন, সিটবেল্ট, গতিসীমা — সাধারণ ট্রাফিক আইন ভঙ্গের জরিমানা কত, খুঁজে দেখুন।",
        "intro": "সৌদি ট্রাফিক আইনে জরিমানা একটা সীমার মধ্যে ধরা হয় (সর্বনিম্ন–সর্বোচ্চ)। আপনার আসল জরিমানা কত, তা Absher বা Efaa-তে দেখুন।",
        "search": "খুঁজুন: মোবাইল, সিটবেল্ট, লাইসেন্স…",
        "head": ["আইন ভঙ্গ", "জরিমানা (SAR)"],
        "rows": [["লাল বাতিতে সিগন্যাল পার হওয়া", "৩,০০০ – ৬,০০০"], ["উল্টো দিকে (রং সাইড) গাড়ি চালানো", "৩,০০০ – ৬,০০০"],
                 ["গাড়ি চালানোর সময় হাতে মোবাইল ফোন ব্যবহার", "৫০০ – ৯০০"], ["সিটবেল্ট না পরা (চালক বা যাত্রী)", "১৫০ – ৩০০"],
                 ["লাইসেন্স ছাড়া গাড়ি চালানো", "৫০০ – ৯০০"], ["গতিসীমার বেশি চালানো (কত বেশি তার উপর নির্ভর করে)", "১৫০ – ২,০০০"]],
        "tips_h": "জরিমানা কমাতে / এড়াতে",
        "tips": ["Absher-এ নিয়মিত ট্রাফিক ভায়োলেশন চেক করুন — অনেক সময় SMS আসে না।", "সাহের (Saher) ক্যামেরা সব জায়গায় — গতিসীমা আর লাল বাতি মেনে চলুন।",
                 "জরিমানা ভুল মনে হলে নির্দিষ্ট সময়ের মধ্যে আপত্তি (objection) জানানো যায়।", "অনেক দিন না দিলে কিছু সরকারি সেবা আটকে যেতে পারে — সময়মতো দিন।"],
        "note": "জরিমানার পরিমাণ সরকার বদলাতে পারে, আর একই ভুল বারবার করলে বেশি হয়। এই তালিকা শুধু ধারণার জন্য — চূড়ান্ত পরিমাণ Absher / Efaa / ট্রাফিক বিভাগের।",
        "links": [("guide:check-traffic-violations", "🚦 নিজের ট্রাফিক জরিমানা চেক করুন"), ("guide:pay-traffic-fines", "💳 জরিমানা কীভাবে দেবেন")]},
 "en": {"title": "Saudi traffic fines chart (SAR)",
        "summary": "Red light, mobile phone, seatbelt, speeding — find the fine range for common traffic violations.",
        "intro": "Saudi traffic law sets each fine as a range (minimum–maximum). See your exact fine in Absher or Efaa.",
        "search": "Search: phone, seatbelt, licence…",
        "head": ["Violation", "Fine (SAR)"],
        "rows": [["Running a red light", "3,000 – 6,000"], ["Driving against traffic (wrong way)", "3,000 – 6,000"],
                 ["Using a handheld mobile phone while driving", "500 – 900"], ["Not wearing a seatbelt (driver or passenger)", "150 – 300"],
                 ["Driving without a licence", "500 – 900"], ["Speeding (depends on how far over the limit)", "150 – 2,000"]],
        "tips_h": "Avoid or reduce fines",
        "tips": ["Check your violations in Absher regularly — an SMS does not always arrive.", "Saher cameras are everywhere — respect speed limits and red lights.",
                 "If a fine looks wrong, you can file an objection within the allowed time.", "Unpaid fines can block some government services — pay on time."],
        "note": "Fine amounts can change, and repeat violations cost more. This chart is a guide only — the final amount is the one in Absher / Efaa / the Traffic Department.",
        "links": [("guide:check-traffic-violations", "🚦 Check your traffic fines"), ("guide:pay-traffic-fines", "💳 How to pay fines")]},
}

P["helplines-directory"] = {
 "icon": "☎️",
 "bn": {"title": "জরুরি নম্বর ও দূতাবাস: সৌদি হেল্পলাইন, ব্যাংক আর বাংলাদেশ দূতাবাস",
        "summary": "এক চাপেই ফোন: পুলিশ, অ্যাম্বুলেন্স, ফায়ার, ট্রাফিক, নাজম, ব্যাংক আর রিয়াদ দূতাবাস ও জেদ্দা কনস্যুলেটের নম্বর।",
        "intro": "নম্বরে চাপ দিলেই ফোন হবে। এখনই দরকারি নম্বরগুলো ফোনে সেভ করে রাখুন — বিপদের সময় খুঁজতে হবে না।",
        "groups": [
          ("🚑 জরুরি সেবা (ফ্রি)", [("911", "একক জরুরি নম্বর — রিয়াদ, মক্কা, মদিনা ও পূর্বাঞ্চল"), ("999", "পুলিশ (অন্য অঞ্চলে)"), ("997", "অ্যাম্বুলেন্স (সৌদি রেড ক্রিসেন্ট)"),
                                   ("998", "সিভিল ডিফেন্স — আগুন, বন্যা, উদ্ধার"), ("993", "ট্রাফিক পুলিশ — দুর্ঘটনায় কেউ আহত হলে"), ("996", "হাইওয়ে / রোড সিকিউরিটি")]),
          ("🚗 গাড়ি ও সরকারি সেবা", [("920000560", "নাজম — ছোট দুর্ঘটনা (কেউ আহত নয়, ইন্স্যুরেন্সের জন্য)"), ("992", "জাওয়াজাত (পাসপোর্ট বিভাগ)"), ("940", "বালাদি / পৌরসভা"), ("933", "সৌদি ইলেকট্রিসিটি — জরুরি")]),
          ("🏦 ব্যাংক ও ওয়ালেট", [("920003344", "Al Rajhi Bank"), ("8001180008", "STC Bank (আগের STC Pay)")]),
          ("🇧🇩 বাংলাদেশ দূতাবাস ও কনস্যুলেট", [("+966114195300", "বাংলাদেশ দূতাবাস, রিয়াদ"), ("8001000125", "দূতাবাস — শ্রম বিষয়ক (টোল-ফ্রি)"),
                                   ("8001000126", "দূতাবাস — পাসপোর্ট বিষয়ক (টোল-ফ্রি)"), ("8001000124", "দূতাবাস — ডিপ্লোম্যাটিক উইং (টোল-ফ্রি)"),
                                   ("+966570212180", "মৃত্যু-সংক্রান্ত জরুরি হটলাইন"), ("+966126878465", "বাংলাদেশ কনস্যুলেট জেনারেল, জেদ্দা"), ("8002440051", "জেদ্দা কনস্যুলেট হটলাইন (টোল-ফ্রি)")])],
        "note": "অন্য ব্যাংক বা ওয়ালেটের (SNB, urpay ইত্যাদি) নম্বর তাদের অফিসিয়াল অ্যাপ বা ওয়েবসাইটে দেখুন। নম্বর বদলাতে পারে — ভুল পেলে আমাদের জানান। দূতাবাস: রবি–বৃহস্পতি, সকাল ৮টা–বিকাল ৪টা।",
        "links": [("guide:report-lost-iqama", "🪪 ইকামা হারালে কী করবেন")]},
 "en": {"title": "Emergency numbers & embassy directory: Saudi helplines, banks and Bangladesh missions",
        "summary": "One tap to call: police, ambulance, fire, traffic, Najm, banks, and the Bangladesh Embassy Riyadh and Consulate Jeddah.",
        "intro": "Tap a number to call. Save the important ones in your phone now — you will not have time to search in an emergency.",
        "groups": [
          ("🚑 Emergency (free)", [("911", "Unified emergency number — Riyadh, Makkah, Madinah & Eastern Province"), ("999", "Police (other regions)"), ("997", "Ambulance (Saudi Red Crescent)"),
                                  ("998", "Civil Defense — fire, floods, rescue"), ("993", "Traffic police — accidents with injuries"), ("996", "Highway / road security")]),
          ("🚗 Vehicles & government", [("920000560", "Najm — minor accidents (no injuries, for insurance)"), ("992", "Jawazat (Passports)"), ("940", "Balady / municipality"), ("933", "Saudi Electricity — emergency")]),
          ("🏦 Banks & wallets", [("920003344", "Al Rajhi Bank"), ("8001180008", "STC Bank (formerly STC Pay)")]),
          ("🇧🇩 Bangladesh Embassy & Consulate", [("+966114195300", "Embassy of Bangladesh, Riyadh"), ("8001000125", "Embassy — labour matters (toll-free)"),
                                   ("8001000126", "Embassy — passport services (toll-free)"), ("8001000124", "Embassy — diplomatic wing (toll-free)"),
                                   ("+966570212180", "Death-related emergency hotline"), ("+966126878465", "Consulate General of Bangladesh, Jeddah"), ("8002440051", "Jeddah consulate hotline (toll-free)")])],
        "note": "For other banks and wallets (SNB, urpay…) use the number in their official app or website. Numbers can change — tell us if one is wrong. Embassy hours: Sunday–Thursday, 8 am–4 pm.",
        "links": [("guide:report-lost-iqama", "🪪 What to do if you lose your iqama")]},
}

P["airport-travel-checklist"] = {
 "icon": "🧳",
 "bn": {"title": "দেশে যাওয়া-আসার চেকলিস্ট: ইকামা, এক্সিট-রিএন্ট্রি, পাসপোর্ট আর কাস্টমস",
        "summary": "সৌদি থেকে বাংলাদেশ যাওয়ার আগে আর ফেরার আগে যা যা মিলিয়ে নেবেন — টিক দিয়ে দিয়ে চেক করুন।",
        "intro": "প্রতিটা লাইনে টিক দিন — আপনার ফোনেই টিক মনে থাকবে।",
        "groups": [
          ("✈️ সৌদি থেকে রওনার আগে", ["ইকামার মেয়াদ আছে (Absher-এ দেখুন)", "এক্সিট-রিএন্ট্রি ভিসা ইস্যু হয়েছে, আর ফেরার তারিখ পর্যন্ত মেয়াদ আছে",
                                    "পাসপোর্টের মেয়াদ অন্তত ৬ মাস বাকি", "কোনো হুরুব, ট্রাভেল ব্যান বা মামলা নেই", "ট্রাফিক জরিমানা বা বকেয়া চেক করেছি",
                                    "এক্সিট-রিএন্ট্রি আর টিকিটের কপি / স্ক্রিনশট রেখেছি", "ওষুধ নিলে প্রেসক্রিপশন সাথে আছে"]),
          ("🇧🇩 বাংলাদেশ কাস্টমস (আনার নিয়ম)", ["সোনার গয়না: বছরে ১০০ গ্রাম পর্যন্ত ডিউটি-ফ্রি (রুপা ২০০ গ্রাম)",
                                    "সোনার বার: বছরে ১টা, ১০ তোলা (প্রায় ১১৭ গ্রাম) পর্যন্ত — তোলাপ্রতি ৫,০০০ টাকা ডিউটি দিয়ে, ঘোষণা করে",
                                    "মোবাইল: বছরে ২টা পুরোনো আর ১টা নতুন ফোন ডিউটি-ফ্রি (BMET কার্ডধারী প্রবাসী: ২টা নতুন)", "সীমার বেশি জিনিস থাকলে লাল চ্যানেলে ঘোষণা করুন"]),
          ("🔙 সৌদিতে ফেরার আগে", ["রিএন্ট্রি ভিসার মেয়াদ শেষের আগেই ফিরছি", "পাসপোর্ট আর ইকামার কপি সাথে আছে", "কফিল / কোম্পানিকে ফেরার তারিখ জানিয়েছি"]),
          ("🚫 সাথে নেবেন না", ["মাদক বা নেশাজাতীয় যেকোনো কিছু — কঠোর শাস্তি", "সৌদিতে: মদ, শূকরের মাংসজাত খাবার",
                                    "প্রেসক্রিপশন ছাড়া নিয়ন্ত্রিত ওষুধ (যেমন কিছু ঘুমের ওষুধ, শক্তিশালী ব্যথানাশক)", "অন্যের দেওয়া প্যাকেট যার ভেতরে কী আছে জানেন না"])],
        "reset": "সব টিক মুছুন",
        "note": "নিয়ম বদলাতে পারে — যাওয়ার আগে বাংলাদেশ কাস্টমস (NBR) আর সৌদি কর্তৃপক্ষের সর্বশেষ নিয়ম দেখে নিন। নিয়ন্ত্রিত ওষুধের জন্য সৌদিতে SFDA-এর অনুমতি লাগতে পারে।",
        "links": [("guide:check-exit-reentry-visa", "🛂 এক্সিট-রিএন্ট্রি ভিসা চেক করুন"), ("guide:check-huroob", "⚠️ হুরুব চেক করুন"), ("guide:bmet-card-check", "🪪 BMET কার্ড চেক")]},
 "en": {"title": "Travel checklist Saudi ↔ Bangladesh: iqama, exit/re-entry, passport and customs",
        "summary": "What to check before you fly home and before you come back — tick it off as you go.",
        "intro": "Tick each line — your phone remembers the ticks.",
        "groups": [
          ("✈️ Before leaving Saudi Arabia", ["Iqama is valid (check Absher)", "Exit/re-entry visa issued and valid until your return date",
                                    "Passport valid for at least 6 more months", "No huroob, travel ban or court case", "Checked traffic fines and dues",
                                    "Saved a copy / screenshot of the exit/re-entry visa and ticket", "Prescription with you for any medicine"]),
          ("🇧🇩 Bangladesh customs (what you can bring)", ["Gold jewellery: up to 100 g duty-free per year (silver 200 g)",
                                    "Gold bar: 1 per year, up to 10 tola (about 117 g) — declared, with Tk 5,000 duty per tola",
                                    "Phones: 2 used + 1 new duty-free per year (BMET card holders: 2 new)", "Declare anything above the limits at the red channel"]),
          ("🔙 Before returning to Saudi Arabia", ["Returning before the re-entry visa expires", "Passport and a copy of your iqama with you", "Told your kafeel / company your return date"]),
          ("🚫 Do not carry", ["Any drugs or narcotics — severe penalties", "Into Saudi Arabia: alcohol, pork products",
                               "Controlled medicines without a prescription (some sleeping pills, strong painkillers)", "A parcel from someone else when you don't know what is inside"])],
        "reset": "Clear all ticks",
        "note": "Rules can change — check the latest from Bangladesh Customs (NBR) and the Saudi authorities before you travel. Controlled medicines may need SFDA permission in Saudi Arabia.",
        "links": [("guide:check-exit-reentry-visa", "🛂 Check your exit/re-entry visa"), ("guide:check-huroob", "⚠️ Check huroob"), ("guide:bmet-card-check", "🪪 BMET card check")]},
}

P["saudi-job-search-guide"] = {
 "icon": "💼",
 "bn": {"title": "সৌদিতে নিরাপদে চাকরি খোঁজা আর ভিসা প্রতারণা চেনার উপায়",
        "summary": "কোথায় আসল চাকরি পাবেন (Qiwa, LinkedIn, Bayt, কোম্পানির সাইট, BOESL) আর ভুয়া ভিসা-চাকরির প্রতারণা কীভাবে চিনবেন।",
        "intro": "সৌদিতে থাকা অবস্থায় চাকরি বদল আর দেশ থেকে নতুন ভিসা — দুই ক্ষেত্রেই প্রতারক চক্র সক্রিয়। শুধু অফিসিয়াল মাধ্যম ব্যবহার করুন।",
        "groups": [
          ("✅ আসল চাকরির জায়গা", ["Qiwa (qiwa.sa) — সৌদিতে থাকা কর্মীদের চাকরির অফার আর চাকরি বদল (ট্রান্সফার) এখানেই হয়",
                                  "LinkedIn আর Bayt.com — বড় কোম্পানিগুলো এখানে বিজ্ঞাপন দেয়", "কোম্পানির নিজের ওয়েবসাইটের Careers পাতা",
                                  "দেশ থেকে: সরকারি BOESL আর BMET-এ নিবন্ধিত লাইসেন্সধারী রিক্রুটিং এজেন্সি", "Jadarat — সৌদি জাতীয় চাকরির প্ল্যাটফর্ম (বেশিরভাগ চাকরি সৌদি নাগরিকদের জন্য)"]),
          ("🚩 প্রতারণার লক্ষণ", ["চাকরি বা ভিসার জন্য আগে টাকা চায়", "\"ফ্রি ভিসা\" — যেখানে কাজ করবেন সেই কোম্পানির নামে ভিসা নয়",
                                 "শুধু WhatsApp/Facebook-এ যোগাযোগ, কোনো অফিস বা লিখিত চুক্তি নেই", "বেতন বা সুবিধা অবিশ্বাস্য রকম বেশি",
                                 "আপনার Absher/Nafath পাসওয়ার্ড বা OTP চায়", "তাড়াহুড়ো করতে বলে — \"আজই টাকা না দিলে সিট শেষ\""]),
          ("🔎 যাচাই করুন", ["ভিসা নম্বর সৌদি পররাষ্ট্র মন্ত্রণালয়ের ভিসা যাচাই সাইটে (visa.mofa.gov.sa) মিলিয়ে নিন", "এজেন্সির লাইসেন্স BMET-এর ওয়েবসাইটে দেখুন",
                             "সৌদিতে থাকলে চাকরির অফার আর চুক্তি Qiwa-তে আসে কিনা দেখুন", "পাসপোর্ট কাউকে জমা রাখবেন না, শুধু অফিসিয়াল প্রক্রিয়ায় দিন"])],
        "note": "প্রতারণার শিকার হলে দেরি না করে দূতাবাসের শ্রম শাখা (৮০০১০০০১২৫) বা দেশে BMET-এ অভিযোগ করুন।",
        "links": [("guide:check-huroob", "⚠️ হুরুব চেক করুন"), ("guide:helplines-directory", "☎️ দূতাবাস ও জরুরি নম্বর")]},
 "en": {"title": "Safe job search in Saudi Arabia and how to spot visa scams",
        "summary": "Where real jobs are (Qiwa, LinkedIn, Bayt, company sites, BOESL) and how to spot fake job and visa offers.",
        "intro": "Scammers target both workers changing jobs inside Saudi Arabia and people getting a new visa from home. Use official channels only.",
        "groups": [
          ("✅ Where real jobs are", ["Qiwa (qiwa.sa) — job offers and job transfers for workers already in Saudi Arabia",
                                    "LinkedIn and Bayt.com — large companies advertise here", "The Careers page on a company's own website",
                                    "From Bangladesh: the government's BOESL and licensed recruiting agencies registered with BMET", "Jadarat — Saudi national jobs platform (most jobs are for Saudi nationals)"]),
          ("🚩 Scam warning signs", ["Asks for money up front for a job or visa", "\"Free visa\" — the visa is not in the name of the company you will work for",
                                     "Contact only on WhatsApp/Facebook, no office or written contract", "Salary or benefits that look too good to be true",
                                     "Asks for your Absher/Nafath password or OTP", "Pushes you to hurry — \"pay today or the seat is gone\""]),
          ("🔎 Verify", ["Check the visa number on the Saudi Foreign Ministry visa site (visa.mofa.gov.sa)", "Check the agency's licence on the BMET website",
                         "In Saudi Arabia, check that the job offer and contract appear in Qiwa", "Never leave your passport with anyone outside the official process"])],
        "note": "If you are scammed, report it quickly to the Embassy labour wing (8001000125) or to BMET in Bangladesh.",
        "links": [("guide:check-huroob", "⚠️ Check huroob"), ("guide:helplines-directory", "☎️ Embassy & emergency numbers")]},
}

P["internet-apn-settings"] = {
 "icon": "📶",
 "bn": {"title": "সৌদি আরবে মোবাইল ইন্টারনেট সেটিং (APN): STC, Mobily, Zain, Virgin, Lebara, Salam",
        "summary": "নতুন সিম বা ফোনে ইন্টারনেট চলছে না? প্রতিটা অপারেটরের APN আর Android ও iPhone-এ বসানোর নিয়ম।",
        "intro": "নতুন সিম, eSIM বা ফোন রিসেটের পর অনেক সময় ডাটা চালু থাকলেও ইন্টারনেট চলে না। তখন ফোনে নিচের APN বসিয়ে ফোন রিস্টার্ট দিন। শুধু APN ঘরটা পূরণ করুন — Username, Password, Proxy, Port খালি রাখুন।",
        "search": "অপারেটর খুঁজুন: STC, Mobily…",
        "head": ["অপারেটর", "APN"],
        "rows": [["STC (Jawwy-ও)", "jawalnet.com.sa"], ["Mobily", "web2"], ["Zain", "zain"], ["Virgin Mobile", "internet"],
                 ["Lebara", "lebara"], ["FRiENDi mobile", "internet"], ["Salam Mobile", "salam"], ["Red Bull MOBILE", "internet"]],
        "groups": [
          ("🤖 Android-এ বসানোর নিয়ম", ["Settings খুলুন → Connections / Network & internet → Mobile networks / SIM", "Access Point Names (APN) চাপুন → উপরে + বা Add",
                                       "Name: যেকোনো নাম (যেমন STC Internet), APN: ওপরের টেবিল থেকে আপনার অপারেটরের APN", "⋮ → Save, তারপর নতুন APN-টা বেছে নিন",
                                       "ফোন একবার বন্ধ করে চালু করুন, মোবাইল ডাটা অন করুন"]),
          ("🍎 iPhone-এ বসানোর নিয়ম", ["Settings → Cellular (Mobile Data) → Cellular Data Network", "Cellular Data অংশে APN ঘরে আপনার অপারেটরের APN লিখুন (বাকি ঘর খালি)",
                                      "পেছনে এসে ফোন রিস্টার্ট দিন", "এই অপশন না দেখালে iPhone নিজে থেকেই সেটিং নেয় — iOS আপডেট দিন, তারপর রিস্টার্ট"]),
          ("🛠️ তারপরও না চললে", ["মোবাইল ডাটা আর রোমিং ঠিক আছে কিনা দেখুন; প্যাকেজ বা ব্যালেন্স শেষ কিনা চেক করুন",
                                  "Airplane mode একবার চালু করে বন্ধ করুন", "সিম আপনার ইকামা দিয়ে রেজিস্টার করা আছে কিনা দেখুন — নিবন্ধন না থাকলে সেবা বন্ধ থাকে",
                                  "Settings → Reset network settings (Wi-Fi পাসওয়ার্ড মুছে যাবে)", "অপারেটরের অ্যাপ বা কাস্টমার কেয়ারে যোগাযোগ করুন"])],
        "note": "APN অপারেটর বদলাতে পারে — না চললে অপারেটরের অ্যাপ বা ওয়েবসাইটে সর্বশেষ সেটিং দেখুন। সেটিং বসাতে কাউকে টাকা বা পাসওয়ার্ড দেওয়ার দরকার নেই।",
        "links": [("guide:get-sim-card", "📱 ইকামা দিয়ে সিম কার্ড নিন")]},
 "en": {"title": "Saudi mobile internet settings (APN): STC, Mobily, Zain, Virgin, Lebara, Salam",
        "summary": "Mobile data not working on a new SIM or phone? The APN for every operator and how to set it on Android and iPhone.",
        "intro": "After a new SIM, eSIM or a phone reset, data can be switched on but the internet still won't work. Add the APN below and restart your phone. Fill in only the APN field — leave Username, Password, Proxy and Port empty.",
        "search": "Find operator: STC, Mobily…",
        "head": ["Operator", "APN"],
        "rows": [["STC (also Jawwy)", "jawalnet.com.sa"], ["Mobily", "web2"], ["Zain", "zain"], ["Virgin Mobile", "internet"],
                 ["Lebara", "lebara"], ["FRiENDi mobile", "internet"], ["Salam Mobile", "salam"], ["Red Bull MOBILE", "internet"]],
        "groups": [
          ("🤖 On Android", ["Open Settings → Connections / Network & internet → Mobile networks / SIM", "Tap Access Point Names (APN) → + or Add",
                            "Name: anything (e.g. STC Internet), APN: your operator's APN from the table", "⋮ → Save, then select the new APN",
                            "Restart the phone and switch mobile data on"]),
          ("🍎 On iPhone", ["Settings → Cellular (Mobile Data) → Cellular Data Network", "Under Cellular Data, type your operator's APN (leave the other fields empty)",
                           "Go back and restart the phone", "If you don't see this option, the iPhone sets it automatically — update iOS, then restart"]),
          ("🛠️ Still not working?", ["Check mobile data and roaming are on, and that your package or balance hasn't run out", "Turn Airplane mode on and off once",
                                    "Make sure the SIM is registered to your iqama — unregistered SIMs are blocked", "Settings → Reset network settings (this deletes Wi-Fi passwords)",
                                    "Contact your operator's app or customer care"])],
        "note": "Operators can change their APN — if it doesn't work, check the latest setting in the operator's app or website. Nobody needs your money or password to set this up.",
        "links": [("guide:get-sim-card", "📱 Get a SIM card with your iqama")]},
}


def build_refpages(t, lang, base, pages, layout, e, write, DOMAIN, by, tool_names):
    out = []
    for slug, d in P.items():
        L = d[lang]; icon = d["icon"]; url = f"{DOMAIN}/{lang}/guides/{slug}/"; parts = []
        if "rows" in L:
            srch = f'<input class="phq rsearch" type="search" placeholder="{e(L["search"])}" aria-label="{e(L["search"])}">' if "search" in L else ""
            parts.append(srch + f'<div class="ntable{" wide" if len(L["head"]) > 3 else ""}"><table><thead><tr>' + "".join(f"<th>{e(h)}</th>" for h in L["head"]) + "</tr></thead><tbody>"
                         + "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in L["rows"]) + "</tbody></table></div>")
        if "tips" in L:
            parts.append(f'<h2>{e(L["tips_h"])}</h2><ul>' + "".join(f"<li>{e(x)}</li>" for x in L["tips"]) + "</ul>")
        if slug == "helplines-directory":
            for h, items in L["groups"]:
                parts.append(f"<h2>{e(h)}</h2><div class=\"tels\">" + "".join(
                    f'<a class="tel" href="tel:{n}"><b>{e(n)}</b><span>{e(lab)}</span><i aria-hidden="true">📞</i></a>' for n, lab in items) + "</div>")
        elif slug == "airport-travel-checklist":
            k = 0
            for h, items in L["groups"]:
                rows = []
                for it in items:
                    rows.append(f'<label class="ck"><input type="checkbox" data-k="{k}"><span>{e(it)}</span></label>'); k += 1
                parts.append(f"<h2>{e(h)}</h2><div class=\"cklist\">{''.join(rows)}</div>")
            parts.append(f'<button class="btn btn-soft ckreset" type="button">{e(L["reset"])}</button>')
        elif "groups" in L:
            for h, items in L["groups"]:
                parts.append(f"<h2>{e(h)}</h2><ul>" + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>")
        links = []
        for ref, lab in L.get("links", []):
            kind, s = ref.split(":", 1)
            if kind == "tool": links.append(f'<a href="/{lang}/tools/{s}/">{e(lab)}</a>')
            elif s in by or s in P: links.append(f'<a href="/{lang}/guides/{s}/">{e(lab)}</a>')
        rel = f'<section class="related"><h2>🔗 {e(t["related_title"])}</h2><div class="pop">{"".join(links)}</div></section>' if links else ""
        script = ""
        if "search" in L:
            script = """<script>(function(){var q=document.querySelector('.rsearch'),R=[].slice.call(document.querySelectorAll('.ntable tbody tr'));
q.addEventListener('input',function(){var v=q.value.trim().toLowerCase();R.forEach(function(r){r.hidden=v&&r.textContent.toLowerCase().indexOf(v)<0;});});})();</script>"""
        if slug == "airport-travel-checklist":
            script = """<script>(function(){var K='iq-travel-ck',s={};try{s=JSON.parse(localStorage.getItem(K)||'{}')}catch(_){}
var B=[].slice.call(document.querySelectorAll('.ck input'));B.forEach(function(b){b.checked=!!s[b.dataset.k];b.addEventListener('change',function(){s[b.dataset.k]=b.checked;try{localStorage.setItem(K,JSON.stringify(s))}catch(_){}});});
document.querySelector('.ckreset').onclick=function(){s={};B.forEach(function(b){b.checked=false});try{localStorage.removeItem(K)}catch(_){}};})();</script>"""
        body = f"""<div class="wrap"><nav class="crumb"><a href="/{lang}/">{e(t['nav_home'])}</a> › <a href="/{lang}/guides/">{e(t['nav_guides'])}</a></nav><article class="page guide">
<header class="ghead"><span class="gic">{icon}</span><div><h1>{e(L['title'])}</h1><p class="lead">{e(L['summary'])}</p></div></header>
<p>{e(L['intro'])}</p>{''.join(parts)}<p class="note">ℹ️ {e(L['note'])}</p>
<p class="safety">🔒 {e(t['safety'])}</p>{rel}
<p><a href="/{lang}/guides/">← {e(t['back'])}</a></p></article></div>{script}"""
        ld = [{"@context": "https://schema.org", "@type": "Article", "headline": L["title"], "description": L["summary"], "inLanguage": lang, "url": url,
               "author": {"@type": "Organization", "name": "Iqamly", "url": DOMAIN},
               "publisher": {"@type": "Organization", "name": "Iqamly", "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/apple-touch-icon.png"}}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": t["nav_home"], "item": f"{DOMAIN}/{lang}/"},
                  {"@type": "ListItem", "position": 2, "name": t["nav_guides"], "item": f"{DOMAIN}/{lang}/guides/"},
                  {"@type": "ListItem", "position": 3, "name": L["title"], "item": url}]}]
        path = f"guides/{slug}/"
        write(base / path / "index.html", layout(t, lang, L["title"], body, path, "guides", L["summary"], "", ld))
        pages.append(path); out.append((slug, icon, L["title"], L["summary"]))
    return out
