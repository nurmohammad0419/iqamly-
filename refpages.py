import re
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
        "links": [("guide:emergency-what-to-do", "🚨 বিপদে পড়লে কী করবেন"), ("url:https://dailypdflife.com/emergency-numbers", "📍 কাছের হাসপাতাল ও লোকেশন পাঠান (DailyPdfLife)"), ("guide:report-lost-iqama", "🪪 ইকামা হারালে কী করবেন")]},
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
        "links": [("guide:emergency-what-to-do", "🚨 What to do in an emergency"), ("url:https://dailypdflife.com/emergency-numbers", "📍 Nearest hospital & share location (DailyPdfLife)"), ("guide:report-lost-iqama", "🪪 What to do if you lose your iqama")]},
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
        "links": [("guide:visa-check-fake-visa", "🛂 ভিসা আসল না ভুয়া — অনলাইনে চেক"), ("guide:apply-jobs-online-cv", "📝 দালাল ছাড়া সিভি বানিয়ে অনলাইনে আবেদন"), ("guide:check-huroob", "⚠️ হুরুব চেক করুন"), ("guide:helplines-directory", "☎️ দূতাবাস ও জরুরি নম্বর")]},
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
        "links": [("guide:visa-check-fake-visa", "🛂 Real or fake visa — check online"), ("guide:apply-jobs-online-cv", "📝 Apply online with your CV, no agent"), ("guide:check-huroob", "⚠️ Check huroob"), ("guide:helplines-directory", "☎️ Embassy & emergency numbers")]},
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
        "links": [("guide:get-sim-card", "📱 ইকামা দিয়ে সিম কার্ড নিন"), ("guide:sim-balance-recharge-codes", "📱 ব্যালেন্স, রিচার্জ আর নম্বর দেখার কোড")]},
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
        "links": [("guide:get-sim-card", "📱 Get a SIM card with your iqama"), ("guide:sim-balance-recharge-codes", "📱 Balance, recharge & own-number codes")]},
}

P["sim-balance-recharge-codes"] = {
 "icon": "📱",
 "bn": {"title": "STC, Mobily, Zain সিমের ব্যালেন্স, নিজের নম্বর, রিচার্জ আর মেয়াদ দেখার কোড",
        "summary": "ব্যালেন্স আর মেয়াদ দেখা, ইন্টারনেট প্যাকেজ কত বাকি, কার্ড দিয়ে রিচার্জ, নিজের নম্বর বের করা — অপারেটর অনুযায়ী কোড।",
        "intro": "কোড ডায়াল করে কল বাটন চাপুন — স্ক্রিনে উত্তর আসবে। কোড কাজ না করলে অপারেটরের অ্যাপে (mystc, Mobily, Zain) সব তথ্য পাবেন।",
        "search": "খুঁজুন: ব্যালেন্স, রিচার্জ, নম্বর…",
        "cards": True,
        "head": ["কাজ", "STC (Sawa)", "Mobily", "Zain"],
        "rows": [["ব্যালেন্স আর নম্বরের মেয়াদ", "*166#", "*1411#", "*142#"],
                 ["ইন্টারনেট / প্যাকেজ কত বাকি", "900-তে SMS: 2220", "*1411#", "Zain অ্যাপ বা *405#"],
                 ["কার্ড দিয়ে রিচার্জ", "*155*কার্ডের নম্বর#", "*1400*কার্ডের নম্বর#", "*141*কার্ডের নম্বর#"],
                 ["নিজের নম্বর দেখা", "mystc অ্যাপ", "*222#", "*144#"],
                 ["কাস্টমার কেয়ার", "900", "1100", "959"],
                 ["অ্যাপ (প্যাকেজ কেনা, রিচার্জ)", "mystc", "Mobily", "Zain KSA"]],
        "groups": [
          ("💳 রিচার্জের অন্য উপায়", ["দোকান থেকে রিচার্জ কার্ড কিনে ওপরের কোডে ভরুন", "অপারেটরের অ্যাপ থেকে মাদা কার্ড দিয়ে",
                                     "ব্যাংক অ্যাপ (Al Rajhi ইত্যাদি) → SADAD / বিল পেমেন্ট → অপারেটর বেছে নম্বর আর টাকা দিন", "STC Bank, urpay-এর মতো ওয়ালেট থেকেও রিচার্জ করা যায়"]),
          ("📦 ইন্টারনেট প্যাকেজ নেওয়া", ["সবচেয়ে সহজ: অপারেটরের অ্যাপে ঢুকে Packages / Bundles থেকে বেছে নিন — দাম আর মেয়াদ সেখানেই দেখায়",
                                       "প্যাকেজ নেওয়ার আগে ব্যালেন্সে যথেষ্ট টাকা আছে কিনা দেখুন", "অটো-রিনিউ চালু থাকলে মেয়াদ শেষে টাকা কেটে নেয় — না চাইলে অ্যাপে বন্ধ করুন"]),
          ("⚠️ সাবধান", ["রিচার্জ কার্ডের নম্বর বা OTP কাউকে পাঠাবেন না — \"ভুল করে রিচার্জ হয়ে গেছে, ফেরত দিন\" বলে প্রতারণা হয়",
                         "নম্বরের মেয়াদ শেষ হয়ে অনেক দিন রিচার্জ না করলে নম্বর বাতিল হতে পারে — মাঝে মাঝে রিচার্জ করুন",
                         "Virgin, Lebara, FRiENDi, Salam-এর কোড আলাদা — তাদের অ্যাপে সব তথ্য পাবেন"])],
        "note": "কোড অপারেটর বদলাতে পারে, আর পোস্টপেইড লাইনে কিছু কোড কাজ করে না। কোড না চললে অপারেটরের অ্যাপ বা কাস্টমার কেয়ারই নির্ভরযোগ্য।",
        "links": [("guide:get-sim-card", "📱 ইকামা দিয়ে সিম কার্ড নিন"), ("guide:internet-apn-settings", "📶 ইন্টারনেট সেটিং (APN)")]},
 "en": {"title": "STC, Mobily, Zain codes: check balance, own number, recharge and validity",
        "summary": "Check balance and validity, remaining data, recharge with a card, find your own number — codes for each operator.",
        "intro": "Dial the code and press call — the answer appears on screen. If a code doesn't work, the operator's app (mystc, Mobily, Zain) shows everything.",
        "search": "Search: balance, recharge, number…",
        "cards": True,
        "head": ["Task", "STC (Sawa)", "Mobily", "Zain"],
        "rows": [["Balance and number validity", "*166#", "*1411#", "*142#"],
                 ["Remaining internet / package", "SMS 2220 to 900", "*1411#", "Zain app or *405#"],
                 ["Recharge with a card", "*155*card number#", "*1400*card number#", "*141*card number#"],
                 ["Show your own number", "mystc app", "*222#", "*144#"],
                 ["Customer care", "900", "1100", "959"],
                 ["App (buy packages, recharge)", "mystc", "Mobily", "Zain KSA"]],
        "groups": [
          ("💳 Other ways to recharge", ["Buy a recharge card at a shop and use the code above", "In the operator's app with a mada card",
                                         "Bank app (Al Rajhi etc.) → SADAD / bill payment → choose the operator, enter number and amount", "Wallets like STC Bank and urpay can also recharge"]),
          ("📦 Buying an internet package", ["Easiest: open the operator's app → Packages / Bundles — price and validity are shown there",
                                              "Make sure you have enough balance before subscribing", "Auto-renew charges you again when it ends — turn it off in the app if you don't want it"]),
          ("⚠️ Be careful", ["Never send a recharge card number or OTP to anyone — \"I recharged you by mistake, send it back\" is a common scam",
                              "If your number stays expired without recharge for a long time it can be cancelled — recharge now and then",
                              "Virgin, Lebara, FRiENDi and Salam use different codes — their apps show everything"])],
        "note": "Operators can change codes, and some codes don't work on postpaid lines. If a code fails, the operator's app or customer care is the reliable way.",
        "links": [("guide:get-sim-card", "📱 Get a SIM card with your iqama"), ("guide:internet-apn-settings", "📶 Internet settings (APN)")]},
}

P["apply-jobs-online-cv"] = {
 "icon": "📝",
 "bn": {"title": "দালাল ছাড়া অনলাইনে চাকরি খোঁজা: LinkedIn, Bayt, Indeed-এ প্রোফাইল, সিভি বানানো আর আবেদন",
        "summary": "LinkedIn, Bayt, Indeed, Naukrigulf-এ প্রোফাইল খোলা, ভালো সিভি বানানো, নিজে আবেদন করা আর প্রতারণা এড়ানো — ধাপে ধাপে।",
        "intro": "আসল কোম্পানি চাকরির আবেদন নিতে টাকা নেয় না। নিচের ধাপগুলো মেনে নিজের মোবাইল থেকেই আবেদন করতে পারবেন — কোনো দালালের দরকার নেই।",
        "groups": [
          ("1️⃣ কোন সাইটে খুঁজবেন", ["LinkedIn (linkedin.com) — বড় কোম্পানি, ইঞ্জিনিয়ার, সুপারভাইজার, অফিস কাজ",
                                    "Bayt (bayt.com) আর Naukrigulf (naukrigulf.com) — সৌদি আর গালফের চাকরি বেশি",
                                    "Indeed (sa.indeed.com) — সব ধরনের কাজ", "কোম্পানির নিজের ওয়েবসাইটের Careers / Jobs পাতা",
                                    "সৌদিতে থাকলে চাকরির অফার আর ট্রান্সফার শেষ পর্যন্ত Qiwa-তেই আসে"]),
          ("2️⃣ সিভি (CV) বানান — ১-২ পাতা, ইংরেজিতে", ["ওপরে: নাম, পদবি (যেমন Plumbing Supervisor), ফোন, ইমেইল, শহর, ইকামা আছে কিনা / ট্রান্সফারযোগ্য কিনা",
                                    "Summary: ২-৩ লাইনে কত বছরের অভিজ্ঞতা আর কী কাজে দক্ষ",
                                    "Experience: নতুন চাকরি আগে — কোম্পানি, পদ, সাল, আর ৩-৪টা পয়েন্টে কী কাজ করেছেন (সংখ্যা দিন: \"২০ জনের টিম\", \"৫০টা ভিলার প্লাম্বিং\")",
                                    "Skills: কাজের দক্ষতা (যেমন PPR, HDPE, ড্রইং পড়া, AutoCAD), ভাষা (বাংলা, ইংরেজি, আরবি, হিন্দি/উর্দু)",
                                    "Education ও সার্টিফিকেট: SVP/Takamol, ড্রাইভিং লাইসেন্স, সেফটি ট্রেনিং",
                                    "ছবি, পাসপোর্ট নম্বর, ইকামা নম্বর, জন্মতারিখ সিভিতে দেবেন না — দরকার হলে কোম্পানি পরে চাইবে",
                                    "সিভি PDF করে রাখুন, ফাইলের নাম দিন যেমন Name_Plumbing_Supervisor_CV.pdf",
                                    "✨ সহজে বানাতে: DailyPdfLife-এর ফ্রি CV Maker (dailypdflife.com/cv-maker) — ঘর পূরণ করলেই সুন্দর সিভি PDF হিসেবে ডাউনলোড হবে"]),
          ("3️⃣ LinkedIn প্রোফাইল ঠিক করুন", ["অ্যাপ নামিয়ে ইমেইল দিয়ে অ্যাকাউন্ট খুলুন", "পরিষ্কার মুখের ছবি আর Headline দিন (যেমন \"Plumbing Supervisor | 9 yrs MEP | Saudi Arabia\")",
                                    "Experience আর Skills সিভির মতো পূরণ করুন", "Open to work চালু করুন — চাকরির ধরন আর শহর বেছে দিন",
                                    "নিজের কাজের ক্ষেত্রের মানুষ আর কোম্পানির HR-দের সাথে Connect করুন"]),
          ("4️⃣ চাকরি খুঁজে আবেদন করুন", ["সার্চে পদবি আর শহর লিখুন (যেমন \"plumbing foreman Riyadh\"), তারপর Date posted: Past week দিয়ে নতুনগুলো দেখুন",
                                    "Job Alert চালু করুন — নতুন চাকরি এলে নোটিফিকেশন আসবে", "বিজ্ঞাপন পুরোটা পড়ুন; যে যোগ্যতা চায় তার সাথে মিললে তবেই আবেদন করুন",
                                    "Easy Apply / Apply চেপে সিভি আপলোড করুন; প্রশ্ন থাকলে সত্যি উত্তর দিন", "চাইলে HR-কে ছোট একটা মেসেজ পাঠান: কোন পদে আবেদন করেছেন আর কেন আপনি উপযুক্ত",
                                    "প্রতিদিন কয়েকটা করে আবেদন করুন আর একটা খাতায় লিখে রাখুন কোথায় কবে আবেদন করলেন"]),
          ("5️⃣ ইন্টারভিউ আর অফার", ["ফোন বা ভিডিও কলে ইন্টারভিউ হতে পারে — শান্ত জায়গা, ভালো নেট রাখুন", "নিজের কাজের উদাহরণ আর ছবি (কাজের সাইটের, মানুষের মুখ ছাড়া) দেখাতে পারেন",
                                    "অফার লিখিত নিন — বেতন, আবাসন, যাতায়াত, ছুটি, কাজের সময় দেখে নিন", "সৌদিতে থাকলে অফার আর চুক্তি Qiwa-তে এসেছে কিনা মিলিয়ে নিন, তারপর রাজি হন"]),
          ("🚩 সাবধান", ["আবেদন, ইন্টারভিউ, ভিসা বা মেডিকেলের নামে আগে টাকা চাইলে সেটা প্রতারণা", "Gmail/WhatsApp থেকে \"অফার লেটার\" পাঠিয়ে টাকা চাইলে কোম্পানির অফিসিয়াল ওয়েবসাইট বা নম্বরে খোঁজ নিন",
                         "Absher, Nafath, Qiwa-র পাসওয়ার্ড বা OTP কাউকে দেবেন না", "পাসপোর্ট বা ইকামার ছবি শুধু যাচাই করা কোম্পানিকে দিন"])],
        "note": "সৌদিতে থাকা অবস্থায় চাকরি বদলাতে নতুন কোম্পানির অফার Qiwa-তে আসতে হয়। নিজের চুক্তির শর্ত আর বর্তমান কোম্পানির সাথে নোটিশের নিয়ম আগে জেনে নিন।",
        "links": [("url:https://dailypdflife.com/cv-maker", "📄 ফ্রি সিভি বানান (DailyPdfLife CV Maker)"), ("guide:saudi-job-search-guide", "💼 নিরাপদে চাকরি খোঁজা ও প্রতারণা চেনা")]},
 "en": {"title": "Find a job online without an agent: LinkedIn, Bayt, Indeed profile, CV and applying",
        "summary": "Set up LinkedIn, Bayt, Indeed and Naukrigulf, write a good CV, apply yourself and avoid scams — step by step.",
        "intro": "Real companies never charge you to apply. Follow these steps and you can apply from your own phone — no agent needed.",
        "groups": [
          ("1️⃣ Where to look", ["LinkedIn (linkedin.com) — large companies, engineers, supervisors, office jobs",
                                "Bayt (bayt.com) and Naukrigulf (naukrigulf.com) — many Saudi and Gulf jobs", "Indeed (sa.indeed.com) — all kinds of work",
                                "The Careers / Jobs page on a company's own website", "If you are in Saudi Arabia, the job offer and transfer finally come through Qiwa"]),
          ("2️⃣ Make your CV — 1–2 pages, in English", ["Top: name, job title (e.g. Plumbing Supervisor), phone, email, city, whether you have a transferable iqama",
                                "Summary: 2–3 lines on years of experience and what you are good at",
                                "Experience: latest job first — company, title, years, and 3–4 points on what you did (use numbers: \"team of 20\", \"plumbing for 50 villas\")",
                                "Skills: trade skills (e.g. PPR, HDPE, reading drawings, AutoCAD), languages (Bangla, English, Arabic, Hindi/Urdu)",
                                "Education and certificates: SVP/Takamol, driving licence, safety training",
                                "Don't put your passport number, iqama number or date of birth on the CV — the company will ask later if needed",
                                "Save it as a PDF named like Name_Plumbing_Supervisor_CV.pdf",
                                "✨ Easiest way: the free DailyPdfLife CV Maker (dailypdflife.com/cv-maker) — fill in the fields and download a clean CV as a PDF"]),
          ("3️⃣ Set up LinkedIn", ["Install the app and sign up with your email", "Add a clear face photo and a headline (e.g. \"Plumbing Supervisor | 9 yrs MEP | Saudi Arabia\")",
                                 "Fill in Experience and Skills like your CV", "Turn on Open to work and choose job types and cities",
                                 "Connect with people in your field and with company HR staff"]),
          ("4️⃣ Search and apply", ["Search job title and city (e.g. \"plumbing foreman Riyadh\") and filter Date posted: Past week",
                                   "Turn on Job Alerts to get new jobs as notifications", "Read the whole ad; apply when your experience matches",
                                   "Tap Easy Apply / Apply and upload your CV; answer questions honestly", "Optionally send HR a short message: which job you applied for and why you fit",
                                   "Apply to a few jobs every day and keep a list of where and when you applied"]),
          ("5️⃣ Interview and offer", ["Interviews may be by phone or video — find a quiet place with good internet", "You can show examples and photos of your work (site photos, no faces)",
                                       "Get the offer in writing — check salary, housing, transport, leave and hours", "In Saudi Arabia, check the offer and contract appear in Qiwa before you accept"]),
          ("🚩 Be careful", ["Anyone asking money for applying, interview, visa or medical is a scam", "If an \"offer letter\" comes from Gmail/WhatsApp asking for money, check with the company's official website or number",
                             "Never share your Absher, Nafath or Qiwa password or OTP", "Send passport or iqama copies only to a verified company"])],
        "note": "To change jobs while in Saudi Arabia, the new company's offer must come through Qiwa. Check your contract terms and notice rules with your current employer first.",
        "links": [("url:https://dailypdflife.com/cv-maker", "📄 Make a free CV (DailyPdfLife CV Maker)"), ("guide:saudi-job-search-guide", "💼 Safe job search and spotting scams")]},
}

P["visa-check-fake-visa"] = {
 "icon": "🛂",
 "bn": {"title": "ভিসা আসল না ভুয়া? সৌদি, কাতার, দুবাই, ওমান, কুয়েত, মালয়েশিয়া, সিঙ্গাপুর ও ইউরোপের ভিসা অনলাইনে চেক",
        "summary": "দালালকে টাকা দেওয়ার আগে নিজেই সরকারি ওয়েবসাইটে ভিসা যাচাই করুন — দেশ অনুযায়ী লিংক, কী লাগবে আর ভুয়া ভিসা চেনার উপায়।",
        "intro": "দালালের দেওয়া ভিসার কাগজ দেখতে আসল মনে হলেও ভুয়া হতে পারে। টাকা দেওয়ার আগে নিচের সরকারি সাইটে পাসপোর্ট নম্বর আর ভিসা নম্বর দিয়ে নিজে চেক করুন। সাইটে যদি \"No record\" বা কিছু না আসে — সেই ভিসায় টাকা দেবেন না।",
        "rowcards": True,
        "search": "দেশ খুঁজুন: সৌদি, কাতার…",
        "head": ["দেশ", "কোথায় চেক করবেন", "কী লাগবে"],
        "rows": [["🇸🇦 সৌদি আরব", "visa.mofa.gov.sa (Enjaz/MOFA) — ই-ভিসার QR কোডও স্ক্যান করুন", "ভিসা নম্বর + পাসপোর্ট নম্বর + জাতীয়তা"],
                 ["🇶🇦 কাতার", "portal.moi.gov.qa → Visa Services → Visa Inquiry and Printing", "ভিসা নম্বর বা পাসপোর্ট নম্বর + জাতীয়তা"],
                 ["🇦🇪 দুবাই", "gdrfad.gov.ae → ভিসা স্ট্যাটাস / ফাইল ভ্যালিডিটি", "পাসপোর্ট নম্বর বা আবেদন/ফাইল নম্বর"],
                 ["🇦🇪 আবুধাবি, শারজাহ ও বাকি আমিরাত", "smartservices.icp.gov.ae → File Validity", "পাসপোর্ট নম্বর, মেয়াদ, জাতীয়তা"],
                 ["🇴🇲 ওমান", "evisa.rop.gov.om (Royal Oman Police)", "আবেদন নম্বর + পাসপোর্ট নম্বর + জাতীয়তা"],
                 ["🇰🇼 কুয়েত", "rnt.moi.gov.kw (ভিসা স্ট্যাটাস) / kuwaitvisa.moi.gov.kw (ই-ভিসা)", "ভিসা বা রেফারেন্স নম্বর + পাসপোর্ট নম্বর"],
                 ["🇲🇾 মালয়েশিয়া", "imi.gov.my → Online Inquiry (বিদেশি কর্মীর আবেদন / ই-ভিসা)", "পাসপোর্ট নম্বর + ভিসা বা আবেদন নম্বর"],
                 ["🇸🇬 সিঙ্গাপুর", "mom.gov.sg/check-wp (Check work pass and application status)", "জন্মতারিখ + পাসপোর্ট নম্বর"],
                 ["🇪🇺 ইউরোপ (রোমানিয়া, ক্রোয়েশিয়া ইত্যাদি)", "সেই দেশের দূতাবাস বা অফিসিয়াল ভিসা সেন্টার (যেমন VFS)-এর সাইট", "নিজের নামে আবেদন ও রসিদ নম্বর"]],
        "groups": [
          ("📞 বাংলাদেশ থেকে সহজ উপায়: আমি প্রবাসী ১৬৭৬৮", ["ওমান, কাতার ও সৌদিগামী কর্মীরা ১৬৭৬৮ নম্বরে কল করে ভিসার তথ্য দিলে যাচাই করে SMS-এ জানায় ভিসা বৈধ কিনা (সামান্য সার্ভিস চার্জ)",
                                     "ভিসা খুঁজে না পেলে সেই দেশের দূতাবাসে যোগাযোগ করতে বলা হয় — তখন টাকা দেবেন না"]),
          ("🚩 ভুয়া ভিসার লক্ষণ", ["সরকারি সাইটে ভিসা পাওয়া যায় না, বা নাম, পাসপোর্ট নম্বর, জন্মতারিখ মেলে না",
                                  "ভিসায় পেশা বা কোম্পানির নাম দালালের বলা কাজের সাথে মেলে না (যেমন বলেছে ড্রাইভার, ভিসায় লেখা অন্য কিছু)",
                                  "শুধু WhatsApp-এ ছবি বা PDF পাঠায়, আসল কপি বা অফিস দেখায় না", "\"আজই টাকা দিন, নইলে ভিসা বাতিল\" — তাড়াহুড়া করায়",
                                  "ইউরোপের ভিসা \"দূতাবাসে চেনা লোক আছে\" বলে বেশি টাকা চায় — দূতাবাস কোনো দালালের মাধ্যমে ভিসা দেয় না"]),
          ("✅ টাকা দেওয়ার আগে যা করবেন", ["নিজের পাসপোর্ট নম্বর দিয়ে ওপরের সরকারি সাইটে নিজে চেক করুন — দালালের দেওয়া লিংক বা স্ক্রিনশটে ভরসা করবেন না",
                                         "গুগলে \"visa check\" লিখে আসা অচেনা বাণিজ্যিক সাইটে পাসপোর্ট নম্বর দেবেন না — শুধু সরকারি (.gov) সাইট",
                                         "এজেন্সির BMET লাইসেন্স আছে কিনা bmet.gov.bd-তে দেখুন", "চাকরির চুক্তি লিখিত নিন — বেতন, কাজ, কোম্পানির নাম",
                                         "বিদেশে কাজে যেতে BMET-এর বহির্গমন ছাড়পত্র (স্মার্ট কার্ড) লাগে — এটা ছাড়া গেলে বিপদে পড়তে পারেন",
                                         "যত টাকা দেবেন, সব রসিদ নিন আর ব্যাংকে দিন, হাতে নগদ নয়"]),
          ("⚠️ প্রতারণার শিকার হলে", ["দেরি না করে BMET বা প্রবাসী কল্যাণ মন্ত্রণালয়ে অভিযোগ করুন, আর থানায় মামলা করুন",
                                    "দালালের নাম, নম্বর, টাকা দেওয়ার রসিদ, মেসেজের স্ক্রিনশট সব রেখে দিন"])],
        "note": "সাইটগুলোর ঠিকানা ও নিয়ম বদলাতে পারে। সন্দেহ হলে সেই দেশের ঢাকার দূতাবাসে সরাসরি জিজ্ঞেস করুন। ভিসা চেক করতে কোনো টাকা বা পাসওয়ার্ড লাগে না।",
        "links": [("guide:saudi-job-search-guide", "💼 নিরাপদে চাকরি খোঁজা ও প্রতারণা চেনা"), ("guide:apply-jobs-online-cv", "📝 দালাল ছাড়া অনলাইনে চাকরির আবেদন"), ("guide:bmet-card-check", "🪪 BMET কার্ড চেক")]},
 "en": {"title": "Is your visa real or fake? Check Saudi, Qatar, UAE, Oman, Kuwait, Malaysia, Singapore and Europe visas online",
        "summary": "Before paying an agent, check the visa yourself on the official government site — links per country, what you need, and signs of a fake visa.",
        "intro": "A visa paper from an agent can look real and still be fake. Before paying, check it yourself on the official site below with your passport and visa number. If the site shows \"No record\" or nothing at all — do not pay for that visa.",
        "rowcards": True,
        "search": "Find country: Saudi, Qatar…",
        "head": ["Country", "Where to check", "What you need"],
        "rows": [["🇸🇦 Saudi Arabia", "visa.mofa.gov.sa (Enjaz/MOFA) — also scan the QR code on the e-visa", "Visa number + passport number + nationality"],
                 ["🇶🇦 Qatar", "portal.moi.gov.qa → Visa Services → Visa Inquiry and Printing", "Visa number or passport number + nationality"],
                 ["🇦🇪 Dubai", "gdrfad.gov.ae → visa status / file validity", "Passport number or application/file number"],
                 ["🇦🇪 Abu Dhabi, Sharjah and other emirates", "smartservices.icp.gov.ae → File Validity", "Passport number, expiry, nationality"],
                 ["🇴🇲 Oman", "evisa.rop.gov.om (Royal Oman Police)", "Application number + passport number + nationality"],
                 ["🇰🇼 Kuwait", "rnt.moi.gov.kw (visa status) / kuwaitvisa.moi.gov.kw (e-visa)", "Visa or reference number + passport number"],
                 ["🇲🇾 Malaysia", "imi.gov.my → Online Inquiry (foreign worker application / e-visa)", "Passport number + visa or application number"],
                 ["🇸🇬 Singapore", "mom.gov.sg/check-wp (Check work pass and application status)", "Date of birth + passport number"],
                 ["🇪🇺 Europe (Romania, Croatia etc.)", "That country's embassy or official visa centre (e.g. VFS) website", "Your own application and receipt number"]],
        "groups": [
          ("📞 Easy way from Bangladesh: Ami Probashi 16768", ["Workers going to Oman, Qatar and Saudi Arabia can call 16768 with their visa details and get an SMS saying whether the visa is valid (small service fee)",
                                                               "If the visa isn't found you are told to contact that country's embassy — don't pay"]),
          ("🚩 Signs of a fake visa", ["The visa isn't on the official site, or the name, passport number or date of birth don't match",
                                      "The job title or company on the visa doesn't match the job the agent promised",
                                      "Only a photo or PDF on WhatsApp, no original and no office", "\"Pay today or the visa is cancelled\" — pressure to hurry",
                                      "For Europe, \"I know someone at the embassy\" for extra money — embassies don't issue visas through agents"]),
          ("✅ Before you pay", ["Check it yourself with your own passport number on the official site above — don't trust a link or screenshot from the agent",
                                 "Don't enter your passport number on unknown commercial \"visa check\" sites from Google — official (.gov) sites only",
                                 "Check the agency's BMET licence on bmet.gov.bd", "Get a written job contract — salary, job, company name",
                                 "Working abroad needs BMET emigration clearance (smart card) — going without it can get you into trouble",
                                 "Get a receipt for every payment and pay through a bank, not cash"]),
          ("⚠️ If you were scammed", ["Complain quickly to BMET or the Ministry of Expatriates' Welfare, and file a case with the police",
                                      "Keep the agent's name, number, payment receipts and message screenshots"])],
        "note": "Site addresses and rules can change. If in doubt, ask that country's embassy in Dhaka directly. Checking a visa never needs money or a password.",
        "links": [("guide:saudi-job-search-guide", "💼 Safe job search and spotting scams"), ("guide:apply-jobs-online-cv", "📝 Apply for jobs online, no agent"), ("guide:bmet-card-check", "🪪 BMET card check")]},
}

P["emergency-what-to-do"] = {
 "icon": "🚨",
 "bn": {"title": "সৌদিতে বিপদে পড়লে কী করবেন: দুর্ঘটনা, অসুস্থতা, আগুন, ইকামা হারানো — জরুরি গাইড",
        "summary": "দুর্ঘটনা, হঠাৎ অসুস্থতা, আগুন, কাগজ হারানো বা কারো মৃত্যু — কোন নম্বরে ফোন দেবেন আর ধাপে ধাপে কী করবেন।",
        "intro": "বিপদের সময় মাথা ঠান্ডা রাখুন। আগে নিজে নিরাপদ হোন, তারপর ফোন দিন। রিয়াদ, মক্কা, মদিনা ও পূর্বাঞ্চলে সব জরুরি সেবার একটাই নম্বর: 911। অন্য অঞ্চলে পুলিশ 999, অ্যাম্বুলেন্স 997, আগুন 998। এই নম্বরগুলো ফ্রি — ব্যালেন্স না থাকলেও কল যায়।",
        "groups": [
          ("📍 প্রথমেই: আপনি কোথায় আছেন জানান", ["DailyPdfLife-এর Emergency numbers পাতা খুললে দেশ আর শহর অনুযায়ী জরুরি নম্বর, কাছের হাসপাতাল, থানা, ফার্মেসি আর দূতাবাস ম্যাপে দেখায় — এক চাপে ফোন দেওয়া যায়",
                                        "একই পাতা থেকে নিজের লোকেশন WhatsApp-এ পরিবার বা বন্ধুকে পাঠাতে পারবেন", "ফোনে বলুন: কী হয়েছে, কোথায় (শহর, রাস্তা, কাছের মসজিদ/দোকান), কতজন আহত",
                                        "আরবি না পারলে ধীরে ইংরেজিতে বলুন, বা আশেপাশের কাউকে ফোন ধরিয়ে দিন", "ফোন রাখবেন না যতক্ষণ না তারা বলে"]),
          ("🚗 গাড়ি দুর্ঘটনা", ["কেউ আহত হলে: 911 / 997 (অ্যাম্বুলেন্স) আর 993 (ট্রাফিক পুলিশ)", "কেউ আহত না হলে: গাড়ির ছবি তুলে গাড়ি রাস্তার পাশে সরান, তারপর নাজম 920000560-এ ফোন দিন বা নাজম অ্যাপে রিপোর্ট করুন",
                                  "অন্য গাড়ির নম্বর প্লেট আর চালকের তথ্য রাখুন", "নিজে ঝগড়া বা মীমাংসা করবেন না — নাজম/পুলিশের রিপোর্ট ছাড়া ইন্স্যুরেন্স পাবেন না"]),
          ("🏥 হঠাৎ অসুস্থতা বা কাজে আঘাত", ["গুরুতর হলে 911 / 997 — অ্যাম্বুলেন্স আসা পর্যন্ত রোগীর পাশে থাকুন", "সামান্য হলে কাছের হাসপাতালের Emergency-তে যান; সাথে ইকামা আর ইন্স্যুরেন্স কার্ড (বা Absher/Tawakkalna-র ডিজিটাল কার্ড) রাখুন",
                                          "কাজের সাইটে আঘাত পেলে সাথে সাথে সুপারভাইজার/সেফটি অফিসারকে জানান আর রিপোর্ট লিখিয়ে রাখুন — GOSI-র ক্ষতিপূরণে এটা লাগে",
                                          "স্বাস্থ্য পরামর্শের জন্য 937 (স্বাস্থ্য মন্ত্রণালয়) ফোন দিতে পারেন"]),
          ("🔥 আগুন, গ্যাস লিক, বন্যা", ["সবাইকে নিয়ে বাইরে বের হন, লিফট ব্যবহার করবেন না", "বাইরে এসে 911 / 998 (সিভিল ডিফেন্স)-এ ফোন দিন",
                                        "গ্যাসের গন্ধ পেলে সুইচ, লাইটার, মোবাইল চার্জার চালু করবেন না; জানালা খুলে বের হন", "বৃষ্টি বা বন্যার সময় পানিভরা রাস্তায় গাড়ি নামাবেন না"]),
          ("🪪 ইকামা, পাসপোর্ট বা মোবাইল হারালে", ["ইকামা হারালে Absher-এ হারানোর রিপোর্ট করুন (আমাদের ইকামা হারানোর গাইড দেখুন)", "পাসপোর্ট হারালে কাছের থানায় রিপোর্ট করুন, তারপর দূতাবাসে (পাসপোর্ট শাখা 8001000126) নতুন পাসপোর্টের জন্য যোগাযোগ করুন",
                                                  "মোবাইল হারালে সিম বন্ধ করতে অপারেটরকে ফোন দিন আর ব্যাংক অ্যাপের পাসওয়ার্ড বদলান", "আগে থেকেই ইকামা আর পাসপোর্টের কপি ফোনে ও ইমেইলে রেখে দিন"]),
          ("👷 কোম্পানি বেতন দিচ্ছে না বা বিপদে আছেন", ["দূতাবাসের শ্রম শাখা: 8001000125 (টোল-ফ্রি)", "মানব সম্পদ মন্ত্রণালয় (HRSD): 19911 — অভিযোগ আর শ্রম সংক্রান্ত সাহায্য",
                                                        "নির্যাতন বা মানবপাচারের শিকার হলে দেরি না করে 911 / 999 আর দূতাবাসে জানান"]),
          ("🕊️ কেউ মারা গেলে", ["প্রথমে 911 / 997 ও পুলিশকে জানান", "বাংলাদেশ দূতাবাসের মৃত্যু-সংক্রান্ত জরুরি হটলাইন: +966570212180",
                                 "মরদেহ দেশে পাঠানো বা দাফনের কাগজ, আর ক্ষতিপূরণের জন্য কোম্পানি ও দূতাবাসের সাথে যোগাযোগ রাখুন"]),
          ("✅ এখনই করে রাখুন", ["জরুরি নম্বরগুলো ফোনে সেভ করুন", "DailyPdfLife-এর Emergency numbers পাতা ফোনের হোম স্ক্রিনে যোগ করুন — নেট ছাড়াও খোলে",
                                 "পরিবারের একজনের নম্বর ফোনের লক স্ক্রিনে Emergency contact হিসেবে রাখুন", "রক্তের গ্রুপ আর কোনো ওষুধ/অ্যালার্জি থাকলে ফোনের Medical ID-তে লিখে রাখুন"])],
        "note": "জীবনের ঝুঁকি থাকলে আগে 911 বা 997-এ ফোন দিন, তারপর গাইড পড়ুন। নম্বর বদলাতে পারে — ভুল পেলে আমাদের জানান।",
        "links": [("url:https://dailypdflife.com/emergency-numbers", "🚨 জরুরি নম্বর, কাছের হাসপাতাল ও লোকেশন পাঠান (DailyPdfLife)"), ("guide:helplines-directory", "☎️ সব জরুরি নম্বর ও দূতাবাস"),
                  ("guide:report-lost-iqama", "🪪 ইকামা হারালে কী করবেন")]},
 "en": {"title": "What to do in an emergency in Saudi Arabia: accident, illness, fire, lost iqama",
        "summary": "Accident, sudden illness, fire, lost documents or a death — which number to call and what to do, step by step.",
        "intro": "Stay calm. Get yourself safe first, then call. In Riyadh, Makkah, Madinah and the Eastern Province every emergency service is on one number: 911. Elsewhere: police 999, ambulance 997, fire 998. These calls are free — they work even with no balance.",
        "groups": [
          ("📍 First: tell them where you are", ["DailyPdfLife's Emergency numbers page shows emergency numbers by country and city, and the nearest hospital, police station, pharmacy and embassy on a map — tap to call",
                                                "From the same page you can send your location to family or friends on WhatsApp", "On the phone say: what happened, where (city, street, nearby mosque/shop), how many are hurt",
                                                "If you don't speak Arabic, speak slowly in English or hand the phone to someone nearby", "Don't hang up until they tell you to"]),
          ("🚗 Car accident", ["If anyone is hurt: 911 / 997 (ambulance) and 993 (traffic police)", "If nobody is hurt: photograph the cars, move them to the side, then call Najm 920000560 or report in the Najm app",
                               "Note the other car's plate and the driver's details", "Don't settle it yourselves — without a Najm/police report there's no insurance claim"]),
          ("🏥 Sudden illness or injury at work", ["If serious: 911 / 997 — stay with the patient until the ambulance comes", "If minor: go to the nearest hospital Emergency; carry your iqama and insurance card (or the digital card in Absher/Tawakkalna)",
                                                   "If you're injured on site, tell your supervisor/safety officer at once and get a written report — GOSI compensation needs it",
                                                   "For health advice you can call 937 (Ministry of Health)"]),
          ("🔥 Fire, gas leak, flood", ["Get everyone out, don't use the lift", "Once outside, call 911 / 998 (Civil Defense)",
                                        "If you smell gas, don't switch on lights, lighters or chargers; open windows and leave", "Don't drive into flooded roads during rain"]),
          ("🪪 Lost iqama, passport or phone", ["Lost iqama: report it in Absher (see our lost iqama guide)", "Lost passport: report at the nearest police station, then contact the embassy (passport wing 8001000126) for a new one",
                                               "Lost phone: call your operator to block the SIM and change your bank app passwords", "Keep copies of your iqama and passport on your phone and email in advance"]),
          ("👷 Unpaid salary or in danger at work", ["Embassy labour wing: 8001000125 (toll-free)", "Ministry of Human Resources (HRSD): 19911 — complaints and labour help",
                                                    "If you face abuse or trafficking, tell 911 / 999 and the embassy without delay"]),
          ("🕊️ If someone dies", ["First tell 911 / 997 and the police", "Bangladesh Embassy death-related emergency hotline: +966570212180",
                                  "Stay in touch with the company and embassy for repatriation or burial papers and compensation"]),
          ("✅ Do this now", ["Save the emergency numbers in your phone", "Add DailyPdfLife's Emergency numbers page to your home screen — it opens offline too",
                              "Set a family member as Emergency contact on your phone's lock screen", "Add your blood group and any medicines/allergies to your phone's Medical ID"])],
        "note": "If a life is at risk, call 911 or 997 first and read the guide later. Numbers can change — tell us if one is wrong.",
        "links": [("url:https://dailypdflife.com/emergency-numbers", "🚨 Emergency numbers, nearest hospital & share location (DailyPdfLife)"), ("guide:helplines-directory", "☎️ All emergency numbers & embassy"),
                  ("guide:report-lost-iqama", "🪪 What to do if you lose your iqama")]},
}


def build_refpages(t, lang, base, pages, layout, e, write, DOMAIN, by, tool_names):
    out = []
    for slug, d in P.items():
        L = d[lang]; icon = d["icon"]; url = f"{DOMAIN}/{lang}/guides/{slug}/"; parts = []
        if L.get("rowcards"):   # one card per row; official domains become links
            def linkify(txt):
                return re.sub(r'\b((?:[a-z0-9-]+\.)+(?:gov\.sa|gov\.qa|gov\.ae|gov\.om|gov\.kw|gov\.my|gov\.sg)(?:/[A-Za-z0-9/_-]*)?)',
                              lambda m: f'<a href="https://{m.group(1)}" target="_blank" rel="noopener nofollow">{m.group(1)} ↗</a>', e(txt))
            srch = f'<input class="phq rsearch" type="search" placeholder="{e(L["search"])}" aria-label="{e(L["search"])}">' if "search" in L else ""
            cards = "".join(f'<div class="opcard oprow rowcard"><h3>{e(r[0])}</h3>' + "".join(f'<p><span>{e(L["head"][j])}:</span> {linkify(r[j])}</p>' for j in range(1, len(r))) + '</div>' for r in L["rows"])
            parts.append(srch + f'<div class="opcards">{cards}</div>')
        elif L.get("cards"):   # one card per operator (columns) — easier to read on a phone than a wide table
            srch = f'<input class="phq rsearch" type="search" placeholder="{e(L["search"])}" aria-label="{e(L["search"])}">' if "search" in L else ""
            cards = []
            for j in range(1, len(L["head"])):
                items = "".join(f'<div class="oprow"><span>{e(r[0])}</span><b dir="ltr">{e(r[j])}</b></div>' for r in L["rows"])
                cards.append(f'<div class="opcard"><h3>{e(L["head"][j])}</h3>{items}</div>')
            parts.append(srch + f'<div class="opcards">{"".join(cards)}</div>')
        elif "rows" in L:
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
            if kind == "url": links.append(f'<a href="{e(s)}" target="_blank" rel="noopener">{e(lab)} ↗</a>')
            elif kind == "tool": links.append(f'<a href="/{lang}/tools/{s}/">{e(lab)}</a>')
            elif s in by or s in P: links.append(f'<a href="/{lang}/guides/{s}/">{e(lab)}</a>')
        rel = f'<section class="related"><h2>🔗 {e(t["related_title"])}</h2><div class="pop">{"".join(links)}</div></section>' if links else ""
        script = ""
        if "search" in L:
            script = """<script>(function(){var q=document.querySelector('.rsearch'),R=[].slice.call(document.querySelectorAll('.ntable tbody tr, .oprow'));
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
