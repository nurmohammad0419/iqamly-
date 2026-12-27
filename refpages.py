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
 "p": "visa check online ভিসা চেক অনলাইন অনলাইনে वीज़ा चेक ऑनलाइन ویزا چیک آن لائن",   # comes first in the search for these words
 "k": "visa status validity fake real dubai abu dhabi uae emirates bahrain jordan iraq korea romania italy croatia work visa",
 "bn": {"title": "অনলাইনে ভিসা চেক: সৌদি, কাতার, দুবাই, ওমান, কুয়েত, বাহরাইন, মালয়েশিয়া, সিঙ্গাপুর ও ইউরোপের ভিসা আসল না ভুয়া",
        "summary": "দালালকে টাকা দেওয়ার আগে নিজেই সরকারি ওয়েবসাইটে ভিসা চেক করুন: ১৪টা দেশের লিংক, কী লাগবে, আর ভুয়া ভিসা চেনার উপায়।",
        "intro": "দালালের দেওয়া ভিসার কাগজ দেখতে আসল মনে হলেও ভুয়া হতে পারে। টাকা দেওয়ার আগে নিচের সরকারি সাইটে নিজে চেক করুন। সাইটে যদি \"No record\" বা কিছু না আসে, সেই ভিসায় টাকা দেবেন না।",
        "rowcards": True, "search": "দেশ খুঁজুন: সৌদি, কাতার…",
        "head": ["দেশ", "কোথায় চেক করবেন", "কী লাগবে"],
        "rows": [["🇸🇦 সৌদি আরব", "visa.mofa.gov.sa/visaservices/searchvisa — সৌদি পররাষ্ট্র মন্ত্রণালয়ের সাইট। ই-ভিসার QR কোডও স্ক্যান করে দেখুন", "যেকোনো দুটো: ভিসা নম্বর, পাসপোর্ট নম্বর বা আবেদন নম্বর। সাথে জাতীয়তা আর ছবির কোড"],
                 ["🇶🇦 কাতার", "portal.moi.gov.qa → Visa Services → Visa Inquiry and Printing", "ভিসা নম্বর বা পাসপোর্ট নম্বর + জাতীয়তা"],
                 ["🇦🇪 দুবাই", "gdrfad.gov.ae → ভিসা স্ট্যাটাস / ফাইল ভ্যালিডিটি", "পাসপোর্ট নম্বর বা আবেদন/ফাইল নম্বর"],
                 ["🇦🇪 আবুধাবি, শারজাহ ও বাকি আমিরাত", "smartservices.icp.gov.ae → File Validity", "পাসপোর্ট নম্বর, মেয়াদ, জাতীয়তা"],
                 ["🇴🇲 ওমান", "evisa.rop.gov.om (Royal Oman Police)", "আবেদন নম্বর + পাসপোর্ট নম্বর + জাতীয়তা"],
                 ["🇰🇼 কুয়েত", "rnt.moi.gov.kw (ভিসা স্ট্যাটাস) / kuwaitvisa.moi.gov.kw (ভিজিট ই-ভিসা)। গৃহকর্মীর ভিসা মালিক Sahel অ্যাপে চেক করতে পারেন", "ভিসা বা রেফারেন্স নম্বর + পাসপোর্ট নম্বর"],
                 ["🇧🇭 বাহরাইন", "www.evisa.gov.bh → ভিসার আবেদনের অবস্থা। বাহরাইনে থাকলে কাজের পারমিটের মেয়াদ www.lmra.gov.bh-এর Expatriate Portal-এ", "ভিসা: পাসপোর্ট নম্বর, জাতীয়তা, জন্মতারিখ, আবেদনের রেফারেন্স নম্বর। পারমিট: পার্সোনাল নম্বর (CPR) + পাসপোর্টের মেয়াদ"],
                 ["🇯🇴 জর্ডান", "eservices.moi.gov.jo/MOI_EVISA (স্বরাষ্ট্র মন্ত্রণালয়, অ্যাপও আছে)", "আবেদনের তথ্য; মালিক আবেদন করে থাকলে তার কাছ থেকে আবেদন নম্বর নিন"],
                 ["🇮🇶 ইরাক", "evisa.iq (ইরাকের স্বরাষ্ট্র মন্ত্রণালয়ের ই-ভিসা)", "আবেদন নম্বর + পাসপোর্ট নম্বর"],
                 ["🇲🇾 মালয়েশিয়া", "www.imi.gov.my → Online Inquiry (বিদেশি কর্মীর আবেদন / ই-ভিসা)", "পাসপোর্ট নম্বর + ভিসা বা আবেদন নম্বর"],
                 ["🇸🇬 সিঙ্গাপুর", "mom.gov.sg/check-wp (Check work pass and application status)", "জন্মতারিখ + পাসপোর্ট নম্বর"],
                 ["🇰🇷 দক্ষিণ কোরিয়া", "www.visa.go.kr → ENGLISH → Check Application Status & Print → Diplomatic Office", "পাসপোর্ট নম্বর + পাসপোর্টের মতো পুরো নাম + জন্মতারিখ"],
                 ["🇷🇴 রোমানিয়া", "eviza.mae.ro/CheckVisaSticker (পাসপোর্টে লাগানো ভিসা স্টিকার চেক)", "স্টিকার নম্বর (ROU-এর পরে ৯ সংখ্যা) + পাসপোর্ট নম্বর"],
                 ["🇮🇹 ইতালি", "যে দূতাবাসে আবেদন করেছেন সেখানে জিজ্ঞেস করতে হয় (ঢাকা: ambdhaka.esteri.it)। কাজের অনুমতি Nulla Osta ইতালির অফিস যাচাই করার পরেই ভিসা হয়", "নিজের আবেদনের রসিদ + Nulla Osta-র কপি"],
                 ["🇭🇷 ক্রোয়েশিয়া ও ইউরোপের অন্য দেশ", "সেই দেশের দূতাবাস বা তাদের ঠিক করা ভিসা সেন্টার (যেমন VFS)। ক্রোয়েশিয়ার নিয়ম: mvep.gov.hr", "নিজের নামে আবেদনের রসিদ। ক্রোয়েশিয়ার কাজের ভিসার আগে থাকা ও কাজের পারমিট লাগে"]],
        "groups": [
          ("📋 চেক করার সহজ নিয়ম", ["দালালের কাছ থেকে ভিসা নম্বর বা আবেদন নম্বর আর ভিসার কপি নিন", "ওপরের তালিকা থেকে নিজের দেশের সরকারি সাইট খুলুন। পেজ আরবিতে হলে ভাষা English করুন বা ব্রাউজারের Translate চাপুন",
                                   "নম্বর, জাতীয়তা (Bangladesh) আর ছবির কোড দিয়ে খুঁজুন", "নাম, পাসপোর্ট নম্বর, পেশা, কোম্পানি বা স্পন্সর আর মেয়াদ নিজের কাগজের সাথে মিলিয়ে নিন", "ফলাফলের স্ক্রিনশট রেখে দিন"]),
          ("🗂️ কোন ধরনের ভিসা", ["কাজের ভিসা: পেশা আর কোম্পানির নাম চুক্তির সাথে মিলতেই হবে", "ভিজিট, ফ্যামিলি বা টুরিস্ট ভিসা: এই ভিসায় কাজ করা যায় না। \"গিয়ে কাজের ভিসা করে দেব\" কথায় যাবেন না",
                                 "সৌদির ওমরাহ ও হজ ভিসা: একই visa.mofa.gov.sa পেজে হজ মন্ত্রণালয়ের রেফারেন্স নম্বর দিয়েও খোঁজা যায়", "সৌদিতে থাকা কর্মীর ছুটি বা ফাইনাল এক্সিট ভিসা: Absher-এ দেখুন (নিচে গাইডের লিংক আছে)"]),
          ("🔤 সাইটে যা লেখা থাকে", ["Under process / Under review: আবেদন জমা আছে, ভিসা এখনো হয়নি। এই অবস্থায় টিকিট কাটবেন না", "Approved / Issued: ভিসা হয়েছে, মেয়াদ দেখে নিন", "Rejected / Denied: আবেদন বাতিল হয়েছে",
                                    "Expired / Cancelled: এই ভিসায় যাওয়া যাবে না", "সৌদি ফ্যামিলি ভিজিটে \"মুস্তানাদ\" (مستند تأشيرة) মানে শুধু অনুমোদনের কাগজ, আসল ভিসা নয়"]),
          ("📞 বাংলাদেশ থেকে সহজ উপায়: আমি প্রবাসী ১৬৭৬৮", ["ওমান, কাতার ও সৌদিগামী কর্মীরা ১৬৭৬৮ নম্বরে কল করে ভিসার তথ্য দিলে যাচাই করে SMS-এ জানায় ভিসা বৈধ কিনা (সামান্য সার্ভিস চার্জ)",
                                     "ভিসা খুঁজে না পেলে সেই দেশের দূতাবাসে যোগাযোগ করতে বলা হয়। তখন টাকা দেবেন না"]),
          ("🚩 ভুয়া ভিসার লক্ষণ", ["সরকারি সাইটে ভিসা পাওয়া যায় না, বা নাম, পাসপোর্ট নম্বর, জন্মতারিখ মেলে না",
                                  "ভিসায় পেশা বা কোম্পানির নাম দালালের বলা কাজের সাথে মেলে না (যেমন বলেছে ড্রাইভার, ভিসায় লেখা অন্য কিছু)",
                                  "শুধু WhatsApp-এ ছবি বা PDF পাঠায়, আসল কপি বা অফিস দেখায় না", "\"আজই টাকা দিন, নইলে ভিসা বাতিল\" বলে তাড়াহুড়া করায়",
                                  "ইউরোপের ভিসা \"দূতাবাসে চেনা লোক আছে\" বলে বেশি টাকা চায়। দূতাবাস কোনো দালালের মাধ্যমে ভিসা দেয় না"]),
          ("✅ টাকা দেওয়ার আগে যা করবেন", ["নিজে ওপরের সরকারি সাইটে চেক করুন। দালালের দেওয়া লিংক বা স্ক্রিনশটে ভরসা করবেন না",
                                         "গুগলে \"visa check\" লিখে আসা অচেনা বাণিজ্যিক সাইটে পাসপোর্ট নম্বর দেবেন না",
                                         "এজেন্সির লাইসেন্স (RL নম্বর) oep.gov.bd/agencies তালিকায় Active আছে কিনা দেখুন", "চাকরির চুক্তি লিখিত নিন: বেতন, কাজ, কোম্পানির নাম",
                                         "বিদেশে কাজে যেতে BMET-এর বহির্গমন ছাড়পত্র লাগে। এটা ছাড়া গেলে বিপদে পড়তে পারেন",
                                         "যত টাকা দেবেন, সব রসিদ নিন আর ব্যাংকে দিন, হাতে নগদ নয়"]),
          ("⚠️ প্রতারণার শিকার হলে", ["দেরি না করে BMET বা প্রবাসী কল্যাণ মন্ত্রণালয়ে অভিযোগ করুন, আর থানায় মামলা করুন",
                                    "দালালের নাম, নম্বর, টাকা দেওয়ার রসিদ, মেসেজের স্ক্রিনশট সব রেখে দিন"])],
        "note": "তালিকা আপডেট: ২৭ ডিসেম্বর ২০২৬। সাইটের ঠিকানা ও নিয়ম বদলাতে পারে। সন্দেহ হলে সেই দেশের দূতাবাসে সরাসরি জিজ্ঞেস করুন। ভিসা চেক করতে কোনো পাসওয়ার্ড বা OTP লাগে না।",
        "links": [("guide:check-exit-reentry-visa", "✈️ এক্সিট রি-এন্ট্রি / ফাইনাল এক্সিট ভিসা চেক"), ("guide:saudi-job-search-guide", "💼 নিরাপদে চাকরি খোঁজা ও প্রতারণা চেনা"), ("guide:apply-jobs-online-cv", "📝 দালাল ছাড়া অনলাইনে চাকরির আবেদন"), ("guide:bmet-card-check", "🪪 BMET কার্ড চেক")]},
 "en": {"title": "Visa check online: is your Saudi, Qatar, UAE, Oman, Kuwait, Bahrain, Malaysia, Singapore or Europe visa real or fake?",
        "summary": "Before paying an agent, check the visa yourself on the official government site: links for 14 countries, what you need, and signs of a fake visa.",
        "intro": "A visa paper from an agent can look real and still be fake. Before paying, check it yourself on the official site below. If the site shows \"No record\" or nothing at all, do not pay for that visa.",
        "rowcards": True, "search": "Find country: Saudi, Qatar…",
        "head": ["Country", "Where to check", "What you need"],
        "rows": [["🇸🇦 Saudi Arabia", "visa.mofa.gov.sa/visaservices/searchvisa — Saudi Ministry of Foreign Affairs. Also scan the QR code on the e-visa", "Any two of: visa number, passport number, application number. Plus nationality and the picture code"],
                 ["🇶🇦 Qatar", "portal.moi.gov.qa → Visa Services → Visa Inquiry and Printing", "Visa number or passport number + nationality"],
                 ["🇦🇪 Dubai", "gdrfad.gov.ae → visa status / file validity", "Passport number or application/file number"],
                 ["🇦🇪 Abu Dhabi, Sharjah and other emirates", "smartservices.icp.gov.ae → File Validity", "Passport number, expiry, nationality"],
                 ["🇴🇲 Oman", "evisa.rop.gov.om (Royal Oman Police)", "Application number + passport number + nationality"],
                 ["🇰🇼 Kuwait", "rnt.moi.gov.kw (visa status) / kuwaitvisa.moi.gov.kw (visit e-visa). For a domestic worker visa, the employer can check in the Sahel app", "Visa or reference number + passport number"],
                 ["🇧🇭 Bahrain", "www.evisa.gov.bh → visa application status. Already in Bahrain: work permit validity in the Expatriate Portal on www.lmra.gov.bh", "Visa: passport number, nationality, date of birth, application reference number. Permit: personal number (CPR) + passport expiry date"],
                 ["🇯🇴 Jordan", "eservices.moi.gov.jo/MOI_EVISA (Ministry of Interior, also an app)", "Application details; if your employer applied, ask them for the application number"],
                 ["🇮🇶 Iraq", "evisa.iq (Iraqi Ministry of Interior e-visa)", "Application number + passport number"],
                 ["🇲🇾 Malaysia", "www.imi.gov.my → Online Inquiry (foreign worker application / e-visa)", "Passport number + visa or application number"],
                 ["🇸🇬 Singapore", "mom.gov.sg/check-wp (Check work pass and application status)", "Date of birth + passport number"],
                 ["🇰🇷 South Korea", "www.visa.go.kr → ENGLISH → Check Application Status & Print → Diplomatic Office", "Passport number + full name as in the passport + date of birth"],
                 ["🇷🇴 Romania", "eviza.mae.ro/CheckVisaSticker (checks the visa sticker in your passport)", "Sticker number (9 digits after ROU) + passport number"],
                 ["🇮🇹 Italy", "Ask the embassy where you applied (Dhaka: ambdhaka.esteri.it). A work visa is issued only after the office in Italy verifies the work authorisation (Nulla Osta)", "Your own application receipt + a copy of the Nulla Osta"],
                 ["🇭🇷 Croatia and other European countries", "That country's embassy or its appointed visa centre (e.g. VFS). Croatia's rules: mvep.gov.hr", "An application receipt in your own name. Croatia needs a stay and work permit before the work visa"]],
        "groups": [
          ("📋 How to check", ["Get the visa or application number and a copy of the visa from the agent", "Open your country's official site from the list above. If the page is in Arabic, switch it to English or use your browser's Translate",
                              "Enter the number, your nationality and the picture code, then search", "Compare the name, passport number, job title, company or sponsor and validity with your own papers", "Keep a screenshot of the result"]),
          ("🗂️ Type of visa", ["Work visa: the job title and company must match your contract", "Visit, family or tourist visa: you cannot work on it. Don't accept \"we'll change it to a work visa after you arrive\"",
                              "Saudi Umrah and Hajj visa: the same visa.mofa.gov.sa page also searches by the Ministry of Hajj reference number", "Re-entry or final exit visa for workers in Saudi Arabia: check it in Absher (guide linked below)"]),
          ("🔤 What the site says", ["Under process / Under review: the application is in, there is no visa yet. Don't buy a ticket", "Approved / Issued: the visa is ready, check its validity", "Rejected / Denied: the application was refused",
                                    "Expired / Cancelled: you cannot travel on this visa", "For a Saudi family visit, a \"visa document\" (مستند تأشيرة) is only an approval paper, not the visa"]),
          ("📞 Easy way from Bangladesh: Ami Probashi 16768", ["Workers going to Oman, Qatar and Saudi Arabia can call 16768 with their visa details and get an SMS saying whether the visa is valid (small service fee)",
                                                               "If the visa isn't found you are told to contact that country's embassy. Don't pay"]),
          ("🚩 Signs of a fake visa", ["The visa isn't on the official site, or the name, passport number or date of birth don't match",
                                      "The job title or company on the visa doesn't match the job the agent promised",
                                      "Only a photo or PDF on WhatsApp, no original and no office", "\"Pay today or the visa is cancelled\": pressure to hurry",
                                      "For Europe, \"I know someone at the embassy\" for extra money. Embassies don't issue visas through agents"]),
          ("✅ Before you pay", ["Check it yourself on the official site above. Don't trust a link or screenshot from the agent",
                                 "Don't enter your passport number on unknown commercial \"visa check\" sites from Google",
                                 "Check the agency's licence. Bangladesh: status Active on oep.gov.bd/agencies. India: emigrate.gov.in. Pakistan: beoe.gov.pk", "Get a written job contract: salary, job, company name",
                                 "Get your own country's emigration clearance: BMET in Bangladesh, eMigrate in India (ECR passport), Protector of Emigrants in Pakistan",
                                 "Get a receipt for every payment and pay through a bank, not cash"]),
          ("⚠️ If you were scammed", ["Complain quickly: BMET in Bangladesh, eMigrate in India, the Bureau of Emigration (BEOE) in Pakistan. File a case with the police too",
                                      "Keep the agent's name, number, payment receipts and message screenshots"])],
        "note": "List updated: 27 December 2026. Site addresses and rules can change. If in doubt, ask that country's embassy directly. Checking a visa never needs a password or OTP.",
        "links": [("guide:check-exit-reentry-visa", "✈️ Check exit re-entry / final exit visa"), ("guide:saudi-job-search-guide", "💼 Safe job search and spotting scams"), ("guide:apply-jobs-online-cv", "📝 Apply for jobs online, no agent"), ("guide:bmet-card-check", "🪪 BMET card check")]},
 "hi": {"title": "ऑनलाइन वीज़ा चेक: सऊदी, क़तर, दुबई, ओमान, कुवैत, बहरीन, मलेशिया, सिंगापुर और यूरोप का वीज़ा असली है या नक़ली",
        "summary": "एजेंट को पैसे देने से पहले सरकारी वेबसाइट पर ख़ुद वीज़ा चेक करें: 14 देशों के लिंक, क्या चाहिए, और नक़ली वीज़ा की पहचान।",
        "intro": "एजेंट का दिया वीज़ा असली जैसा दिखकर भी नक़ली हो सकता है। पैसे देने से पहले नीचे की सरकारी साइट पर ख़ुद चेक करें। साइट पर \"No record\" आए या कुछ न मिले, तो उस वीज़ा के लिए पैसे न दें।",
        "rowcards": True, "search": "देश खोजें: सऊदी, क़तर…",
        "head": ["देश", "कहाँ चेक करें", "क्या चाहिए"],
        "rows": [["🇸🇦 सऊदी अरब", "visa.mofa.gov.sa/visaservices/searchvisa — सऊदी विदेश मंत्रालय की साइट। ई-वीज़ा का QR कोड भी स्कैन करें", "कोई दो: वीज़ा नंबर, पासपोर्ट नंबर या आवेदन नंबर। साथ में राष्ट्रीयता और तस्वीर वाला कोड"],
                 ["🇶🇦 क़तर", "portal.moi.gov.qa → Visa Services → Visa Inquiry and Printing", "वीज़ा नंबर या पासपोर्ट नंबर + राष्ट्रीयता"],
                 ["🇦🇪 दुबई", "gdrfad.gov.ae → वीज़ा स्टेटस / फ़ाइल वैलिडिटी", "पासपोर्ट नंबर या आवेदन/फ़ाइल नंबर"],
                 ["🇦🇪 अबू धाबी, शारजाह और बाक़ी अमीरात", "smartservices.icp.gov.ae → File Validity", "पासपोर्ट नंबर, उसकी आख़िरी तारीख़, राष्ट्रीयता"],
                 ["🇴🇲 ओमान", "evisa.rop.gov.om (Royal Oman Police)", "आवेदन नंबर + पासपोर्ट नंबर + राष्ट्रीयता"],
                 ["🇰🇼 कुवैत", "rnt.moi.gov.kw (वीज़ा स्टेटस) / kuwaitvisa.moi.gov.kw (विज़िट ई-वीज़ा)। घरेलू कामगार का वीज़ा मालिक Sahel ऐप में चेक कर सकता है", "वीज़ा या रेफ़रेंस नंबर + पासपोर्ट नंबर"],
                 ["🇧🇭 बहरीन", "www.evisa.gov.bh → वीज़ा आवेदन की स्थिति। बहरीन में हों तो वर्क परमिट की वैधता www.lmra.gov.bh के Expatriate Portal में", "वीज़ा: पासपोर्ट नंबर, राष्ट्रीयता, जन्म तारीख़, आवेदन का रेफ़रेंस नंबर। परमिट: पर्सनल नंबर (CPR) + पासपोर्ट की आख़िरी तारीख़"],
                 ["🇯🇴 जॉर्डन", "eservices.moi.gov.jo/MOI_EVISA (गृह मंत्रालय, ऐप भी है)", "आवेदन की जानकारी; मालिक ने आवेदन किया हो तो उससे आवेदन नंबर लें"],
                 ["🇮🇶 इराक़", "evisa.iq (इराक़ के गृह मंत्रालय का ई-वीज़ा)", "आवेदन नंबर + पासपोर्ट नंबर"],
                 ["🇲🇾 मलेशिया", "www.imi.gov.my → Online Inquiry (विदेशी कामगार का आवेदन / ई-वीज़ा)", "पासपोर्ट नंबर + वीज़ा या आवेदन नंबर"],
                 ["🇸🇬 सिंगापुर", "mom.gov.sg/check-wp (Check work pass and application status)", "जन्म तारीख़ + पासपोर्ट नंबर"],
                 ["🇰🇷 दक्षिण कोरिया", "www.visa.go.kr → ENGLISH → Check Application Status & Print → Diplomatic Office", "पासपोर्ट नंबर + पासपोर्ट जैसा पूरा नाम + जन्म तारीख़"],
                 ["🇷🇴 रोमानिया", "eviza.mae.ro/CheckVisaSticker (पासपोर्ट में लगे वीज़ा स्टिकर की जाँच)", "स्टिकर नंबर (ROU के बाद 9 अंक) + पासपोर्ट नंबर"],
                 ["🇮🇹 इटली", "जिस दूतावास में आवेदन किया, वहीं पूछें। काम की अनुमति (Nulla Osta) को इटली का दफ़्तर जाँच ले, तभी वीज़ा मिलता है", "अपने आवेदन की रसीद + Nulla Osta की कॉपी"],
                 ["🇭🇷 क्रोएशिया और यूरोप के दूसरे देश", "उस देश का दूतावास या उसका तय किया वीज़ा सेंटर (जैसे VFS)। क्रोएशिया के नियम: mvep.gov.hr", "अपने नाम की आवेदन रसीद। क्रोएशिया के वर्क वीज़ा से पहले रहने और काम का परमिट चाहिए"]],
        "groups": [
          ("📋 चेक करने का आसान तरीक़ा", ["एजेंट से वीज़ा या आवेदन नंबर और वीज़ा की कॉपी लें", "ऊपर की सूची से अपने देश की सरकारी साइट खोलें। पेज अरबी में हो तो भाषा English करें या ब्राउज़र में Translate दबाएँ",
                                      "नंबर, राष्ट्रीयता (India) और तस्वीर वाला कोड डालकर खोजें", "नाम, पासपोर्ट नंबर, पेशा, कंपनी या स्पॉन्सर और वैधता अपने काग़ज़ों से मिलाएँ", "नतीजे का स्क्रीनशॉट रख लें"]),
          ("🗂️ किस तरह का वीज़ा", ["वर्क वीज़ा: पेशा और कंपनी का नाम आपके कॉन्ट्रैक्ट से मिलना चाहिए", "विज़िट, फ़ैमिली या टूरिस्ट वीज़ा: इस पर काम नहीं कर सकते। \"पहुँचकर वर्क वीज़ा बनवा देंगे\" पर भरोसा न करें",
                                 "सऊदी उमरा और हज वीज़ा: उसी visa.mofa.gov.sa पेज पर हज मंत्रालय के रेफ़रेंस नंबर से भी खोज सकते हैं", "सऊदी में काम करने वालों का छुट्टी या फ़ाइनल एग्ज़िट वीज़ा: Absher में देखें (गाइड का लिंक नीचे है)"]),
          ("🔤 साइट पर क्या लिखा आता है", ["Under process / Under review: आवेदन जमा है, वीज़ा अभी नहीं बना। टिकट न ख़रीदें", "Approved / Issued: वीज़ा बन गया, वैधता देख लें", "Rejected / Denied: आवेदन नामंज़ूर हुआ", "Expired / Cancelled: इस वीज़ा पर नहीं जा सकते"]),
          ("🚩 नक़ली वीज़ा के निशान", ["सरकारी साइट पर वीज़ा नहीं मिलता, या नाम, पासपोर्ट नंबर, जन्म तारीख़ मेल नहीं खाते", "वीज़ा पर पेशा या कंपनी एजेंट के बताए काम से अलग है",
                                    "सिर्फ़ WhatsApp पर फ़ोटो या PDF भेजता है, दफ़्तर या असली काग़ज़ नहीं दिखाता", "\"आज ही पैसे दो, नहीं तो वीज़ा रद्द\" कहकर जल्दी कराता है"]),
          ("✅ पैसे देने से पहले", ["ख़ुद ऊपर की सरकारी साइट पर चेक करें। एजेंट के भेजे लिंक या स्क्रीनशॉट पर भरोसा न करें", "अनजान \"visa check\" साइटों पर पासपोर्ट नंबर न डालें",
                                  "एजेंट रजिस्टर्ड है या नहीं, emigrate.gov.in पर देखें", "ECR पासपोर्ट है तो काम पर जाने से पहले इमिग्रेशन क्लियरेंस ज़रूरी है", "लिखित कॉन्ट्रैक्ट लें: वेतन, काम, कंपनी का नाम", "हर भुगतान की रसीद लें और बैंक से दें, नक़द नहीं"]),
          ("⚠️ ठगी हो जाए तो", ["देर न करें: emigrate.gov.in पर शिकायत करें और पुलिस में रिपोर्ट लिखवाएँ", "एजेंट का नाम, नंबर, रसीदें और मैसेज के स्क्रीनशॉट सँभालकर रखें"])],
        "note": "सूची अपडेट: 27 दिसंबर 2026। साइट के पते और नियम बदल सकते हैं। शक हो तो उस देश के दूतावास से सीधे पूछें। वीज़ा चेक करने के लिए पासवर्ड या OTP कभी नहीं लगता।",
        "links": [("guide:check-exit-reentry-visa", "✈️ एग्ज़िट री-एंट्री / फ़ाइनल एग्ज़िट वीज़ा चेक"), ("guide:india-emigrate-ecr", "🇮🇳 eMigrate और ECR पासपोर्ट")]},
 "ur": {"title": "آن لائن ویزا چیک: سعودی، قطر، دبئی، عمان، کویت، بحرین، ملائیشیا، سنگاپور اور یورپ کا ویزا اصلی ہے یا جعلی",
        "summary": "ایجنٹ کو پیسے دینے سے پہلے سرکاری ویب سائٹ پر خود ویزا چیک کریں: 14 ملکوں کے لنک، کیا چاہیے، اور جعلی ویزے کی پہچان۔",
        "intro": "ایجنٹ کا دیا ہوا ویزا اصلی جیسا دکھ کر بھی جعلی ہو سکتا ہے۔ پیسے دینے سے پہلے نیچے دی گئی سرکاری سائٹ پر خود چیک کریں۔ اگر سائٹ پر \"No record\" آئے یا کچھ نہ ملے تو اس ویزے کے پیسے نہ دیں۔",
        "rowcards": True, "search": "ملک تلاش کریں: سعودی، قطر…",
        "head": ["ملک", "کہاں چیک کریں", "کیا چاہیے"],
        "rows": [["🇸🇦 سعودی عرب", "visa.mofa.gov.sa/visaservices/searchvisa — سعودی وزارت خارجہ کی سائٹ۔ ای ویزا کا QR کوڈ بھی اسکین کریں", "کوئی دو: ویزا نمبر، پاسپورٹ نمبر یا درخواست نمبر۔ ساتھ قومیت اور تصویر والا کوڈ"],
                 ["🇶🇦 قطر", "portal.moi.gov.qa → Visa Services → Visa Inquiry and Printing", "ویزا نمبر یا پاسپورٹ نمبر + قومیت"],
                 ["🇦🇪 دبئی", "gdrfad.gov.ae → ویزا اسٹیٹس / فائل ویلیڈیٹی", "پاسپورٹ نمبر یا درخواست/فائل نمبر"],
                 ["🇦🇪 ابوظہبی، شارجہ اور باقی امارات", "smartservices.icp.gov.ae → File Validity", "پاسپورٹ نمبر، اس کی میعاد، قومیت"],
                 ["🇴🇲 عمان", "evisa.rop.gov.om (Royal Oman Police)", "درخواست نمبر + پاسپورٹ نمبر + قومیت"],
                 ["🇰🇼 کویت", "rnt.moi.gov.kw (ویزا اسٹیٹس) / kuwaitvisa.moi.gov.kw (وزٹ ای ویزا)۔ گھریلو ملازم کا ویزا مالک Sahel ایپ میں چیک کر سکتا ہے", "ویزا یا ریفرنس نمبر + پاسپورٹ نمبر"],
                 ["🇧🇭 بحرین", "www.evisa.gov.bh → ویزا درخواست کی صورتحال۔ بحرین میں ہوں تو ورک پرمٹ کی میعاد www.lmra.gov.bh کے Expatriate Portal میں", "ویزا: پاسپورٹ نمبر، قومیت، تاریخ پیدائش، درخواست کا ریفرنس نمبر۔ پرمٹ: پرسنل نمبر (CPR) + پاسپورٹ کی میعاد"],
                 ["🇯🇴 اردن", "eservices.moi.gov.jo/MOI_EVISA (وزارت داخلہ، ایپ بھی ہے)", "درخواست کی معلومات؛ اگر مالک نے درخواست دی ہے تو اس سے درخواست نمبر لیں"],
                 ["🇮🇶 عراق", "evisa.iq (عراقی وزارت داخلہ کا ای ویزا)", "درخواست نمبر + پاسپورٹ نمبر"],
                 ["🇲🇾 ملائیشیا", "www.imi.gov.my → Online Inquiry (غیر ملکی کارکن کی درخواست / ای ویزا)", "پاسپورٹ نمبر + ویزا یا درخواست نمبر"],
                 ["🇸🇬 سنگاپور", "mom.gov.sg/check-wp (Check work pass and application status)", "تاریخ پیدائش + پاسپورٹ نمبر"],
                 ["🇰🇷 جنوبی کوریا", "www.visa.go.kr → ENGLISH → Check Application Status & Print → Diplomatic Office", "پاسپورٹ نمبر + پاسپورٹ جیسا پورا نام + تاریخ پیدائش"],
                 ["🇷🇴 رومانیہ", "eviza.mae.ro/CheckVisaSticker (پاسپورٹ میں لگے ویزا اسٹیکر کی جانچ)", "اسٹیکر نمبر (ROU کے بعد 9 ہندسے) + پاسپورٹ نمبر"],
                 ["🇮🇹 اٹلی", "جس سفارت خانے میں درخواست دی، وہیں پوچھیں۔ کام کی اجازت (Nulla Osta) کی اٹلی کا دفتر تصدیق کرے، تب ہی ویزا ملتا ہے", "اپنی درخواست کی رسید + Nulla Osta کی کاپی"],
                 ["🇭🇷 کروشیا اور یورپ کے دوسرے ملک", "اس ملک کا سفارت خانہ یا اس کا مقرر کردہ ویزا سینٹر (جیسے VFS)۔ کروشیا کے قواعد: mvep.gov.hr", "اپنے نام کی درخواست کی رسید۔ کروشیا کے ورک ویزے سے پہلے رہائش اور کام کا پرمٹ چاہیے"]],
        "groups": [
          ("📋 چیک کرنے کا آسان طریقہ", ["ایجنٹ سے ویزا یا درخواست نمبر اور ویزے کی کاپی لیں", "اوپر کی فہرست سے اپنے ملک کی سرکاری سائٹ کھولیں۔ صفحہ عربی میں ہو تو زبان English کریں یا براؤزر میں Translate دبائیں",
                                     "نمبر، قومیت (Pakistan) اور تصویر والا کوڈ ڈال کر تلاش کریں", "نام، پاسپورٹ نمبر، پیشہ، کمپنی یا اسپانسر اور میعاد اپنے کاغذات سے ملائیں", "نتیجے کا اسکرین شاٹ رکھ لیں"]),
          ("🗂️ کس قسم کا ویزا", ["ورک ویزا: پیشہ اور کمپنی کا نام آپ کے معاہدے سے ملنا چاہیے", "وزٹ، فیملی یا ٹورسٹ ویزا: اس پر کام نہیں کر سکتے۔ \"پہنچ کر ورک ویزا بنوا دیں گے\" پر بھروسہ نہ کریں",
                                "سعودی عمرہ اور حج ویزا: اسی visa.mofa.gov.sa صفحے پر وزارت حج کے ریفرنس نمبر سے بھی تلاش کر سکتے ہیں", "سعودی میں کام کرنے والوں کا چھٹی یا فائنل ایگزٹ ویزا: Absher میں دیکھیں (گائیڈ کا لنک نیچے ہے)"]),
          ("🔤 سائٹ پر کیا لکھا آتا ہے", ["Under process / Under review: درخواست جمع ہے، ویزا ابھی نہیں بنا۔ ٹکٹ نہ خریدیں", "Approved / Issued: ویزا بن گیا، میعاد دیکھ لیں", "Rejected / Denied: درخواست مسترد ہوئی", "Expired / Cancelled: اس ویزے پر نہیں جا سکتے"]),
          ("🚩 جعلی ویزے کی نشانیاں", ["سرکاری سائٹ پر ویزا نہیں ملتا، یا نام، پاسپورٹ نمبر، تاریخ پیدائش نہیں ملتے", "ویزے پر پیشہ یا کمپنی ایجنٹ کے بتائے کام سے الگ ہے",
                                    "صرف WhatsApp پر تصویر یا PDF بھیجتا ہے، دفتر یا اصل کاغذ نہیں دکھاتا", "\"آج ہی پیسے دو، ورنہ ویزا منسوخ\" کہہ کر جلدی کراتا ہے"]),
          ("✅ پیسے دینے سے پہلے", ["خود اوپر کی سرکاری سائٹ پر چیک کریں۔ ایجنٹ کے بھیجے لنک یا اسکرین شاٹ پر بھروسہ نہ کریں", "انجان \"visa check\" سائٹوں پر پاسپورٹ نمبر نہ ڈالیں",
                                 "ایجنسی (OEP) کا لائسنس beoe.gov.pk پر دیکھیں؛ منسوخ یا معطل لائسنس والے سے دور رہیں", "نوکری کا اشتہار ہو تو اس کا Permission نمبر beoe.gov.pk/foreign-jobs پر تلاش کریں", "جانے سے پہلے پروٹیکٹر آف ایمیگرنٹس کی رجسٹریشن کرائیں",
                                 "تحریری معاہدہ لیں: تنخواہ، کام، کمپنی کا نام", "ہر ادائیگی کی رسید لیں اور بینک سے دیں، نقد نہیں"]),
          ("⚠️ دھوکہ ہو جائے تو", ["دیر نہ کریں: بیورو آف ایمیگریشن (beoe.gov.pk) میں شکایت کریں اور پولیس میں رپورٹ درج کرائیں", "ایجنٹ کا نام، نمبر، رسیدیں اور پیغامات کے اسکرین شاٹ سنبھال کر رکھیں"])],
        "note": "فہرست اپ ڈیٹ: 27 دسمبر 2026۔ سائٹ کے پتے اور قواعد بدل سکتے ہیں۔ شک ہو تو اس ملک کے سفارت خانے سے براہ راست پوچھیں۔ ویزا چیک کرنے کے لیے پاس ورڈ یا OTP کبھی نہیں لگتا۔",
        "links": [("guide:check-exit-reentry-visa", "✈️ ایگزٹ ری انٹری / فائنل ایگزٹ ویزا چیک")]},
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


P["worker-rights"] = {
 "icon": "⚖️",
 "bn": {"title": "সৌদিতে শ্রমিকের অধিকার: প্রশ্ন ও উত্তর (কাজের সময়, ছুটি, বেতন, পাসপোর্ট)",
        "summary": "দিনে কত ঘণ্টা কাজ, ওভারটাইম, ঈদ আর অসুস্থতার ছুটি, পাসপোর্ট কে রাখবে, ইকামার খরচ কে দেবে, চাকরি গেলে কী পাবেন, সহজ ভাষায়।",
        "intro": "সৌদি শ্রম আইন আর মানবসম্পদ মন্ত্রণালয়ের (HRSD) সচেতনতা গাইড দেখে লেখা। প্রশ্নে চাপ দিলে উত্তর খুলবে। আপনার চুক্তিতে এর চেয়ে ভালো সুবিধা লেখা থাকলে সেটাই চলবে।",
        "faq": [
          ("⏰ কাজের সময় ও ছুটি", [
            ("দিনে কত ঘণ্টা কাজ করাতে পারে?", "দিনে ৮ ঘণ্টা, সপ্তাহে ৪৮ ঘণ্টা। রমজানে মুসলিম কর্মীদের দিনে ৬ ঘণ্টা, সপ্তাহে ৩৬ ঘণ্টা। একটানা ৫ ঘণ্টা কাজের পর অন্তত ৩০ মিনিট বিরতি পাওয়ার কথা।"),
            ("ওভারটাইমে কত টাকা পাওয়ার কথা?", "বাড়তি প্রতি ঘণ্টার জন্য সেই ঘণ্টার বেতন, সাথে মূল বেতনের হিসাবে ঘণ্টাপ্রতি বেতনের আরও ৫০%। Iqamly-র ওভারটাইম হিসাব টুলে নিজের অঙ্ক দেখে নিতে পারেন।"),
            ("সাপ্তাহিক ছুটি কবে?", "সাধারণত শুক্রবার, পুরো একদিন বেতনসহ। এই ছুটির বদলে টাকা দিয়ে কাজ করানো যায় না।"),
            ("বছরে কত দিন ছুটি পাব?", "বেতনসহ ২১ দিন। একই কোম্পানিতে ৫ বছর পূর্ণ হলে ৩০ দিন।"),
            ("ঈদ আর জাতীয় দিবসে ছুটি আছে?", "হ্যাঁ, বেতনসহ: ঈদুল ফিতরে ৪ দিন, ঈদুল আযহায় ৪ দিন, প্রতিষ্ঠা দিবস (২২ ফেব্রুয়ারি) আর জাতীয় দিবস (২৩ সেপ্টেম্বর)।"),
            ("অসুস্থ হলে বেতন কাটবে?", "ডাক্তারের সার্টিফিকেট থাকলে বছরে প্রথম ৩০ দিন পুরো বেতন, পরের ৬০ দিন বেতনের তিন ভাগের চার ভাগ (৭৫%), তার পরের ৩০ দিন বিনা বেতনে ছুটি।"),
            ("বিয়ে বা হজের জন্য ছুটি আছে?", "বিয়েতে ৫ দিন বেতনসহ ছুটি। একই কোম্পানিতে টানা ২ বছর কাজের পর জীবনে একবার হজের ছুটি পাওয়া যায়।")]),
          ("💰 বেতন, পাসপোর্ট ও খরচ", [
            ("বেতন কীভাবে দিতে হবে?", "মজুরি সুরক্ষা ব্যবস্থা (WPS) অনুযায়ী ব্যাংক বা অনুমোদিত ওয়ালেটে, নির্দিষ্ট সময়ে। বেতন না পেলে বা দেরি হলে Qiwa-তে অভিযোগ করা যায়।"),
            ("কোম্পানি কি আমার পাসপোর্ট বা ইকামা রেখে দিতে পারে?", "না। আইন অনুযায়ী কোম্পানি কর্মীর পাসপোর্ট বা ইকামা নিজের কাছে রাখতে পারে না। এগুলো আপনার কাছেই থাকার কথা।"),
            ("ইকামা, লেভি আর এক্সিট রি-এন্ট্রির খরচ কে দেবে?", "কোম্পানি। রিক্রুটমেন্ট খরচ, ইকামা ও ওয়ার্ক পারমিট ফি আর নবায়ন, পেশা পরিবর্তন, এক্সিট রি-এন্ট্রি আর চুক্তি শেষে দেশে ফেরার টিকিট কোম্পানির দেওয়ার কথা। বেতন থেকে এগুলো কাটা বেআইনি। ফ্যামিলির ফি সাধারণত আপনার।"),
            ("প্রবেশন (পরীক্ষামূলক সময়) কত দিন হতে পারে?", "লিখিত চুক্তিতে থাকলে সর্বোচ্চ ১৮০ দিন।")]),
          ("📤 চাকরি শেষ হলে", [
            ("চাকরি শেষে কত টাকা পাব (সার্ভিস বেনিফিট)?", "প্রথম ৫ বছরের প্রতি বছরের জন্য অর্ধেক মাসের বেতন, তার পরের প্রতি বছরের জন্য পুরো এক মাসের বেতন। শেষ মাসের বেতন ধরে হিসাব হয়।"),
            ("নিজে চাকরি ছাড়লে কি সার্ভিস বেনিফিট পাব?", "২ থেকে ৫ বছর কাজ করলে তিন ভাগের এক ভাগ, ৫ থেকে ১০ বছরে তিন ভাগের দুই ভাগ, ১০ বছর বা বেশি হলে পুরোটা। ২ বছরের কম হলে সাধারণত পাওয়া যায় না।"),
            ("কারণ ছাড়া চাকরি থেকে বের করে দিলে?", "অনির্দিষ্ট মেয়াদের চুক্তিতে প্রতি বছরের জন্য ১৫ দিনের বেতন ক্ষতিপূরণ। নির্দিষ্ট মেয়াদের চুক্তিতে বাকি মেয়াদের বেতন। কোনো ক্ষেত্রেই ২ মাসের বেতনের কম নয়। এটা সার্ভিস বেনিফিটের বাইরে আলাদা পাওনা।")]),
          ("📢 অভিযোগ কোথায় করবেন", [
            ("বেতন বা পাওনা না পেলে কী করব?", "প্রথমে Qiwa-র Wady সেবায় আপস-মীমাংসার জন্য অভিযোগ করুন। সমাধান না হলে মামলা শ্রম আদালতে যায়, যা Najiz-এ দেখা যায়। মন্ত্রণালয়ের হেল্পলাইন ১৯৯১১।"),
            ("দূতাবাস কি সাহায্য করে?", "হ্যাঁ, বাংলাদেশ দূতাবাসের শ্রম উইং শ্রমিকদের সমস্যায় পরামর্শ ও সাহায্য করে। টোল-ফ্রি নম্বর ৮০০১০০০১২৫।")])],
        "note": "সূত্র: সৌদি মানবসম্পদ মন্ত্রণালয়ের (HRSD) শ্রমিক সচেতনতা গাইড, ডিসেম্বর ২০২৫। আইন বদলাতে পারে, তাই বড় সিদ্ধান্তের আগে hrsd.gov.sa বা Qiwa-তে মিলিয়ে নিন। এটা আইনি পরামর্শ নয়।",
        "links": [("guide:labor-complaint", "📢 শ্রম অভিযোগ কীভাবে করবেন"), ("guide:claim-end-of-service", "🧾 চাকরি শেষের পাওনা কীভাবে বুঝে নেবেন"), ("tool:end-of-service", "🧮 সার্ভিস বেনিফিট হিসাব"), ("tool:overtime", "⏱️ ওভারটাইম হিসাব"),
                  ("tool:visa-iqama-cost", "🧾 ইকামা ও লেভি খরচ হিসাব"), ("guide:check-huroob", "🚫 হুরুব আছে কিনা দেখুন"), ("url:https://www.hrsd.gov.sa", "🏛️ মানবসম্পদ মন্ত্রণালয় (HRSD)")]},
 "en": {"title": "Worker rights in Saudi Arabia: questions and answers (hours, leave, salary, passport)",
        "summary": "Working hours, overtime, Eid and sick leave, who keeps your passport, who pays iqama costs, and what you get when a job ends, in plain words.",
        "intro": "Written from Saudi labour law and the Ministry of Human Resources (HRSD) awareness guide. Tap a question to open the answer. If your contract gives you better terms, those apply.",
        "faq": [
          ("⏰ Working hours and leave", [
            ("How many hours a day can I be made to work?", "8 hours a day and 48 hours a week. In Ramadan, Muslim workers work 6 hours a day and 36 hours a week. After 5 hours in a row you should get a break of at least 30 minutes."),
            ("How much should I get for overtime?", "For each extra hour, that hour's wage plus 50% of your hourly basic wage. You can check your own figure with Iqamly's overtime calculator."),
            ("When is the weekly day off?", "Usually Friday, a full day with pay. It cannot be swapped for cash."),
            ("How many days of annual leave do I get?", "21 days with pay, and 30 days once you complete 5 years with the same employer."),
            ("Are Eid and national holidays paid?", "Yes: 4 days for Eid al-Fitr, 4 days for Eid al-Adha, Founding Day (22 February) and National Day (23 September), all with pay."),
            ("Will my pay be cut if I am sick?", "With a medical certificate, the first 30 days a year are on full pay, the next 60 days on three quarters (75%) pay, and the next 30 days unpaid."),
            ("Is there leave for marriage or Hajj?", "5 days of paid leave for marriage. After 2 years in a row with the same employer you can take Hajj leave once.")]),
          ("💰 Salary, passport and costs", [
            ("How must my salary be paid?", "By bank or an approved wallet, on time, under the Wage Protection System (WPS). If salary is late or unpaid you can complain on Qiwa."),
            ("Can my employer keep my passport or iqama?", "No. By law the employer may not keep a worker's passport or iqama. They should stay with you."),
            ("Who pays for the iqama, levy and exit re-entry?", "The employer. Recruitment costs, iqama and work permit fees and their renewal, profession change, exit re-entry and the ticket home at the end of the contract are the employer's to pay. Deducting them from salary is illegal. The dependent fee is usually yours."),
            ("How long can probation be?", "At most 180 days, if it is written in the contract.")]),
          ("📤 When a job ends", [
            ("How much end-of-service benefit do I get?", "Half a month's wage for each of the first 5 years, and a full month's wage for each year after that, based on your last wage."),
            ("Do I get the benefit if I resign?", "One third after 2 to 5 years, two thirds after 5 to 10 years, and the full amount after 10 years or more. Under 2 years, usually nothing."),
            ("What if I am dismissed without a valid reason?", "On an open-ended contract, 15 days' wage for each year of service. On a fixed-term contract, the wages for the rest of the term. Never less than 2 months' wage. This is on top of the end-of-service benefit.")]),
          ("📢 Where to complain", [
            ("What do I do if my salary or dues are not paid?", "First file a complaint through Qiwa's Wady service for amicable settlement. If it is not settled, the case goes to the labour court, which you can follow on Najiz. The ministry helpline is 19911."),
            ("Can the embassy help?", "Yes. The Bangladesh Embassy's labour wing advises and helps workers. Toll-free number 8001000125.")])],
        "note": "Source: HRSD worker awareness guide, December 2025. Laws can change, so check hrsd.gov.sa or Qiwa before a big decision. This is not legal advice.",
        "links": [("guide:labor-complaint", "📢 How to file a labour complaint"), ("guide:claim-end-of-service", "🧾 How to collect your end-of-service pay"), ("tool:end-of-service", "🧮 End-of-service calculator"), ("tool:overtime", "⏱️ Overtime calculator"),
                  ("tool:visa-iqama-cost", "🧾 Iqama and levy cost calculator"), ("guide:check-huroob", "🚫 Check for huroob"), ("url:https://www.hrsd.gov.sa", "🏛️ Ministry of Human Resources (HRSD)")]},
}

P["welfare-board-benefits"] = {
 "icon": "🤝",
 "bn": {"title": "প্রবাসী কল্যাণ বোর্ডের সুবিধা: মৃত্যু অনুদান ৩ লাখ টাকা, লাশ পরিবহন, বৃত্তি, ঋণ",
        "summary": "ওয়েজ আর্নার্স কল্যাণ বোর্ডের সদস্য হলে আপনি আর আপনার পরিবার কী সাহায্য পান, কোন কাগজ লাগে, আর অক্টোবর ২০২৬ থেকে নতুন ফি কত।",
        "intro": "বৈধভাবে বিদেশে কাজে যাওয়া কর্মীরা ওয়েজ আর্নার্স কল্যাণ বোর্ডের (WEWB) সদস্য হন। এই তথ্যগুলো পরিবারকেও জানিয়ে রাখুন, কারণ বিপদের সময় আবেদন সাধারণত পরিবারকেই করতে হয়।",
        "groups": [
          ("✅ যে সাহায্যগুলো পাওয়া যায়", ["প্রবাসে কর্মী মারা গেলে পরিবার ৩ লাখ টাকা আর্থিক অনুদান পায়। ছুটিতে দেশে এসে মারা গেলেও পাওয়া যায়।",
                                          "লাশ দেশে এলে পরিবহন ও দাফনের জন্য ৩৫,০০০ টাকার চেক দেওয়া হয়, ঢাকা, চট্টগ্রাম আর সিলেট বিমানবন্দরের কল্যাণ ডেস্ক থেকে।",
                                          "অসুস্থ বা আহত কর্মীর চিকিৎসা সহায়তা।", "কর্মীর সন্তানদের শিক্ষাবৃত্তি।"]),
          ("📄 মৃত্যু অনুদানের জন্য যে কাগজ লাগে", ["ওয়ারিশ সনদ: ইউপি চেয়ারম্যান, পৌরসভার মেয়র বা কাউন্সিলরের দেওয়া, ইউএনও বা এডিএম-এর প্রতিস্বাক্ষরসহ",
                                          "৪০০ টাকার স্ট্যাম্পে অঙ্গীকারনামা, হলফনামা ও ক্ষমতাপত্র", "মৃত কর্মীর পাসপোর্টের কপি আর মৃত্যু সনদ",
                                          "যে ওয়ারিশ টাকা নেবেন তার ব্যাংক হিসাবের সনদ", "ওয়ারিশদের ছবি আর জাতীয় পরিচয়পত্রের কপি"]),
          ("💳 সদস্য ফি (১ অক্টোবর ২০২৬ থেকে)", ["কল্যাণ ফি ৫,৫০০ টাকা (আগে ছিল ৩,৫০০ টাকা)", "সাথে ১,০০০ টাকা বিমা ফি", "BMET স্মার্ট কার্ড এখন ফ্রি",
                                          "বিদেশে থাকা অবস্থায় সদস্য হতে বা নবায়ন করতে দূতাবাসের শ্রম উইং বা অনলাইনে যোগাযোগ করুন"]),
          ("🏦 দেশে ফেরার পর: প্রবাসী কল্যাণ ব্যাংক", ["বিদেশে যাওয়ার জন্য অভিবাসন ঋণ", "ফেরত আসা কর্মীদের ব্যবসা বা কাজ শুরু করতে পুনর্বাসন ঋণ",
                                          "ঋণের পরিমাণ আর শর্ত বদলায়, তাই pkb.gov.bd বা কাছের শাখায় জেনে নিন"])],
        "tips_h": "জরুরি টিপস",
        "tips": ["BMET স্মার্ট কার্ড, পাসপোর্ট আর চুক্তির কপি পরিবারকে দিয়ে রাখুন, আর ফোনেও ছবি তুলে রাখুন।",
                 "এই অনুদান পেতে কাউকে টাকা দেবেন না। আবেদনের নিয়ম জানতে জেলা কর্মসংস্থান ও জনশক্তি অফিস (DEMO) বা wewb.gov.bd দেখুন।",
                 "সৌদিতে কেউ মারা গেলে লাশ দেশে পাঠানোর জন্য দূতাবাসের মৃত্যু-সংক্রান্ত হটলাইনে যোগাযোগ করুন: +966570212180।"],
        "note": "সূত্র: ওয়েজ আর্নার্স কল্যাণ বোর্ডের ঘোষণা নিয়ে ফাইন্যান্সিয়াল এক্সপ্রেসের খবর (২২ সেপ্টেম্বর ২০২৬) আর কল্যাণ বোর্ডের অনুদান নির্দেশিকা। চিকিৎসা সহায়তা আর বৃত্তির পরিমাণ সময়ে সময়ে বদলায়, তাই wewb.gov.bd-তে মিলিয়ে নিন।",
        "links": [("url:https://www.wewb.gov.bd", "🏛️ ওয়েজ আর্নার্স কল্যাণ বোর্ড"), ("guide:probashi-kallyan-bank-loan", "🏦 প্রবাসী কল্যাণ ব্যাংকের লোন কীভাবে নেবেন"), ("url:https://www.pkb.gov.bd", "🏦 প্রবাসী কল্যাণ ব্যাংক"), ("guide:bmet-card-check", "🪪 BMET কার্ড চেক"),
                  ("guide:helplines-directory", "☎️ দূতাবাসের নম্বর"), ("guide:worker-rights", "⚖️ শ্রমিকের অধিকার")]},
 "en": {"title": "Wage Earners' Welfare Board benefits: Tk 3 lakh death grant, body transport, scholarships, loans",
        "summary": "What you and your family get as a member of the Wage Earners' Welfare Board, which papers are needed, and the new fees from October 2026.",
        "intro": "Workers who go abroad legally become members of the Wage Earners' Welfare Board (WEWB). Share this with your family too, because in an emergency they usually have to apply.",
        "groups": [
          ("✅ Help you can get", ["If a worker dies abroad, the family gets a grant of Tk 3 lakh. It is also paid if the worker dies in Bangladesh while on leave.",
                                  "When the body arrives, a cheque of Tk 35,000 for transport and burial is given at the welfare desks of Dhaka, Chattogram and Sylhet airports.",
                                  "Medical help for sick or injured workers.", "Scholarships for workers' children."]),
          ("📄 Papers for the death grant", ["Family (heirship) certificate from the UP chairman, pourashava mayor or councillor, countersigned by the UNO or ADM",
                                  "Undertaking, affidavit and power of attorney on Tk 400 stamp paper", "Copy of the worker's passport and the death certificate",
                                  "Bank account certificate of the heir who will receive the money", "Photos and national ID copies of the heirs"]),
          ("💳 Membership fees (from 1 October 2026)", ["Welfare fee Tk 5,500 (was Tk 3,500)", "Plus a Tk 1,000 insurance fee", "The BMET smart card is now free",
                                  "To join or renew from abroad, contact the embassy labour wing or apply online"]),
          ("🏦 After you return: Probashi Kallyan Bank", ["Migration loan for going abroad", "Rehabilitation loan for returnees to start a business or work",
                                  "Loan amounts and terms change, so check pkb.gov.bd or the nearest branch"])],
        "tips_h": "Important tips",
        "tips": ["Give your family copies of your BMET smart card, passport and contract, and keep photos on your phone too.",
                 "Do not pay anyone to get this grant. To learn how to apply, check the District Employment and Manpower Office (DEMO) or wewb.gov.bd.",
                 "If someone dies in Saudi Arabia, contact the embassy's death-related hotline to send the body home: +966570212180."],
        "note": "Sources: Financial Express report on the Wage Earners' Welfare Board announcement (22 September 2026) and the board's grant guidelines. Medical help and scholarship amounts change from time to time, so check wewb.gov.bd.",
        "links": [("url:https://www.wewb.gov.bd", "🏛️ Wage Earners' Welfare Board"), ("guide:probashi-kallyan-bank-loan", "🏦 How to get a Probashi Kallyan Bank loan"), ("url:https://www.pkb.gov.bd", "🏦 Probashi Kallyan Bank"), ("guide:bmet-card-check", "🪪 BMET card check"),
                  ("guide:helplines-directory", "☎️ Embassy numbers"), ("guide:worker-rights", "⚖️ Worker rights")]},
}

# Hindi and Urdu: the emergency guide and the numbers page (no Bangladesh-only numbers)
EM = {
 "hi": {"title": "सऊदी अरब में मुसीबत में क्या करें: हादसा, बीमारी, आग, इक़ामा खोना — इमरजेंसी गाइड",
        "summary": "हादसा, अचानक बीमारी, आग, काग़ज़ खोना या किसी की मौत — किस नंबर पर फ़ोन करें और क़दम-दर-क़दम क्या करें।",
        "intro": "मुसीबत में घबराएँ नहीं। पहले ख़ुद सुरक्षित हों, फिर फ़ोन करें। रियाद, मक्का, मदीना और पूर्वी प्रांत में सभी इमरजेंसी सेवाओं का एक ही नंबर है: 911। दूसरे इलाक़ों में पुलिस 999, एम्बुलेंस 997, आग 998। ये कॉल मुफ़्त हैं — बैलेंस न हो तब भी लगती हैं।",
        "groups": [
          ("📍 सबसे पहले: बताएँ आप कहाँ हैं", ["DailyPdfLife का Emergency numbers पेज देश और शहर के हिसाब से इमरजेंसी नंबर, और पास का अस्पताल, थाना, फ़ार्मेसी और दूतावास मैप पर दिखाता है — एक टैप में फ़ोन",
                                              "उसी पेज से अपनी लोकेशन WhatsApp पर परिवार या दोस्त को भेज सकते हैं", "फ़ोन पर बताएँ: क्या हुआ, कहाँ (शहर, सड़क, पास की मस्जिद/दुकान), कितने लोग घायल हैं",
                                              "अरबी न आए तो धीरे-धीरे अंग्रेज़ी में बोलें, या पास के किसी व्यक्ति को फ़ोन दें", "जब तक वे न कहें, फ़ोन न काटें"]),
          ("🚗 गाड़ी का हादसा", ["कोई घायल हो तो: 911 / 997 (एम्बुलेंस) और 993 (ट्रैफ़िक पुलिस)", "कोई घायल न हो तो: गाड़ियों की फ़ोटो लें, उन्हें सड़क के किनारे करें, फिर नज्म 920000560 पर फ़ोन करें या नज्म ऐप में रिपोर्ट करें",
                                 "दूसरी गाड़ी की नंबर प्लेट और ड्राइवर की जानकारी लें", "ख़ुद आपस में फ़ैसला न करें — नज्म/पुलिस रिपोर्ट के बिना बीमा नहीं मिलता"]),
          ("🏥 अचानक बीमारी या काम पर चोट", ["गंभीर हो तो 911 / 997 — एम्बुलेंस आने तक मरीज़ के पास रहें", "हल्का हो तो पास के अस्पताल की Emergency में जाएँ; इक़ामा और बीमा कार्ड (या Absher/Tawakkalna का डिजिटल कार्ड) साथ रखें",
                                            "साइट पर चोट लगे तो तुरंत सुपरवाइज़र/सेफ़्टी ऑफ़िसर को बताएँ और लिखित रिपोर्ट बनवाएँ — GOSI मुआवज़े के लिए यह ज़रूरी है",
                                            "सेहत की सलाह के लिए 937 (स्वास्थ्य मंत्रालय) पर फ़ोन कर सकते हैं"]),
          ("🔥 आग, गैस लीक, बाढ़", ["सबको लेकर बाहर निकलें, लिफ़्ट का इस्तेमाल न करें", "बाहर आकर 911 / 998 (सिविल डिफ़ेंस) पर फ़ोन करें",
                                   "गैस की बू आए तो लाइट, लाइटर या चार्जर चालू न करें; खिड़कियाँ खोलकर बाहर निकलें", "बारिश या बाढ़ में पानी भरी सड़क पर गाड़ी न ले जाएँ"]),
          ("🪪 इक़ामा, पासपोर्ट या मोबाइल खो जाए", ["इक़ामा खोए तो Absher में खोने की रिपोर्ट करें", "पासपोर्ट खोए तो पास के थाने में रिपोर्ट करें, फिर नए पासपोर्ट के लिए अपने देश के दूतावास से संपर्क करें",
                                                "मोबाइल खोए तो सिम बंद कराने के लिए ऑपरेटर को फ़ोन करें और बैंक ऐप के पासवर्ड बदलें", "पहले से ही इक़ामा और पासपोर्ट की कॉपी फ़ोन और ईमेल में रखें"]),
          ("👷 कंपनी तनख़्वाह नहीं दे रही या आप मुसीबत में हैं", ["मानव संसाधन मंत्रालय (HRSD): 19911 — शिकायत और श्रम से जुड़ी मदद",
                                                              "अपने देश के दूतावास की श्रम शाखा से संपर्क करें — नंबर दूतावास की आधिकारिक वेबसाइट पर है",
                                                              "ज़ुल्म या मानव तस्करी का शिकार हों तो देर किए बिना 911 / 999 और अपने दूतावास को बताएँ"]),
          ("🕊️ किसी की मौत हो जाए", ["पहले 911 / 997 और पुलिस को बताएँ", "तुरंत अपने देश के दूतावास को बताएँ",
                                     "शव देश भेजने या दफ़न के काग़ज़ और मुआवज़े के लिए कंपनी और दूतावास से संपर्क में रहें"]),
          ("✅ अभी कर लें", ["इमरजेंसी नंबर फ़ोन में सेव करें", "DailyPdfLife का Emergency numbers पेज फ़ोन की होम स्क्रीन पर जोड़ें — बिना इंटरनेट भी खुलता है",
                             "परिवार के किसी सदस्य को फ़ोन की लॉक स्क्रीन पर Emergency contact बनाएँ", "ब्लड ग्रुप और कोई दवा/एलर्जी हो तो फ़ोन के Medical ID में लिखें"])],
        "note": "जान का ख़तरा हो तो पहले 911 या 997 पर फ़ोन करें, गाइड बाद में पढ़ें। नंबर बदल सकते हैं — ग़लत मिले तो हमें बताएँ।",
        "links": [("url:https://dailypdflife.com/emergency-numbers", "🚨 इमरजेंसी नंबर, पास का अस्पताल और लोकेशन भेजें (DailyPdfLife)"), ("guide:helplines-directory", "☎️ सभी इमरजेंसी नंबर")]},
 "ur": {"title": "سعودی عرب میں مصیبت میں کیا کریں: حادثہ، بیماری، آگ، اقامہ گم ہونا — ایمرجنسی گائیڈ",
        "summary": "حادثہ، اچانک بیماری، آگ، کاغذات گم ہونا یا کسی کی موت — کس نمبر پر فون کریں اور قدم بہ قدم کیا کریں۔",
        "intro": "مصیبت میں گھبرائیں نہیں۔ پہلے خود محفوظ ہوں، پھر فون کریں۔ ریاض، مکہ، مدینہ اور مشرقی صوبے میں تمام ایمرجنسی سروسز کا ایک ہی نمبر ہے: 911۔ دوسرے علاقوں میں پولیس 999، ایمبولینس 997، آگ 998۔ یہ کالیں مفت ہیں — بیلنس نہ ہو تب بھی لگتی ہیں۔",
        "groups": [
          ("📍 سب سے پہلے: بتائیں آپ کہاں ہیں", ["DailyPdfLife کا Emergency numbers صفحہ ملک اور شہر کے حساب سے ایمرجنسی نمبر، اور قریبی ہسپتال، تھانہ، فارمیسی اور سفارت خانہ نقشے پر دکھاتا ہے — ایک ٹیپ میں فون",
                                                "اسی صفحے سے اپنی لوکیشن WhatsApp پر گھر والوں یا دوست کو بھیج سکتے ہیں", "فون پر بتائیں: کیا ہوا، کہاں (شہر، سڑک، قریبی مسجد/دکان)، کتنے لوگ زخمی ہیں",
                                                "عربی نہ آئے تو آہستہ انگریزی میں بولیں، یا قریب کسی کو فون دے دیں", "جب تک وہ نہ کہیں، فون نہ کاٹیں"]),
          ("🚗 گاڑی کا حادثہ", ["کوئی زخمی ہو تو: 911 / 997 (ایمبولینس) اور 993 (ٹریفک پولیس)", "کوئی زخمی نہ ہو تو: گاڑیوں کی تصویر لیں، انہیں سڑک کے کنارے کریں، پھر نجم 920000560 پر فون کریں یا نجم ایپ میں رپورٹ کریں",
                                "دوسری گاڑی کی نمبر پلیٹ اور ڈرائیور کی معلومات لیں", "خود آپس میں فیصلہ نہ کریں — نجم/پولیس رپورٹ کے بغیر انشورنس نہیں ملتی"]),
          ("🏥 اچانک بیماری یا کام پر چوٹ", ["سنگین ہو تو 911 / 997 — ایمبولینس آنے تک مریض کے پاس رہیں", "معمولی ہو تو قریبی ہسپتال کی Emergency میں جائیں؛ اقامہ اور انشورنس کارڈ (یا Absher/Tawakkalna کا ڈیجیٹل کارڈ) ساتھ رکھیں",
                                            "سائٹ پر چوٹ لگے تو فوراً سپروائزر/سیفٹی آفیسر کو بتائیں اور تحریری رپورٹ بنوائیں — GOSI معاوضے کے لیے یہ ضروری ہے",
                                            "صحت کے مشورے کے لیے 937 (وزارت صحت) پر فون کر سکتے ہیں"]),
          ("🔥 آگ، گیس لیک، سیلاب", ["سب کو لے کر باہر نکلیں، لفٹ استعمال نہ کریں", "باہر آ کر 911 / 998 (سول ڈیفنس) پر فون کریں",
                                    "گیس کی بو آئے تو لائٹ، لائٹر یا چارجر آن نہ کریں؛ کھڑکیاں کھول کر باہر نکلیں", "بارش یا سیلاب میں پانی بھری سڑک پر گاڑی نہ لے جائیں"]),
          ("🪪 اقامہ، پاسپورٹ یا موبائل گم ہو جائے", ["اقامہ گم ہو تو Absher میں گمشدگی کی رپورٹ کریں", "پاسپورٹ گم ہو تو قریبی تھانے میں رپورٹ کریں، پھر نئے پاسپورٹ کے لیے اپنے ملک کے سفارت خانے سے رابطہ کریں",
                                                   "موبائل گم ہو تو سم بند کرانے کے لیے آپریٹر کو فون کریں اور بینک ایپ کے پاس ورڈ بدلیں", "پہلے سے ہی اقامہ اور پاسپورٹ کی کاپی فون اور ای میل میں رکھیں"]),
          ("👷 کمپنی تنخواہ نہیں دے رہی یا آپ مصیبت میں ہیں", ["وزارت انسانی وسائل (HRSD): 19911 — شکایت اور مزدوری سے متعلق مدد",
                                                             "اپنے ملک کے سفارت خانے کے لیبر ونگ سے رابطہ کریں — نمبر سفارت خانے کی سرکاری ویب سائٹ پر ہے",
                                                             "ظلم یا انسانی اسمگلنگ کا شکار ہوں تو دیر کیے بغیر 911 / 999 اور اپنے سفارت خانے کو بتائیں"]),
          ("🕊️ کسی کی موت ہو جائے", ["پہلے 911 / 997 اور پولیس کو بتائیں", "فوراً اپنے ملک کے سفارت خانے کو بتائیں",
                                     "میت وطن بھیجنے یا تدفین کے کاغذات اور معاوضے کے لیے کمپنی اور سفارت خانے سے رابطے میں رہیں"]),
          ("✅ ابھی کر لیں", ["ایمرجنسی نمبر فون میں محفوظ کریں", "DailyPdfLife کا Emergency numbers صفحہ فون کی ہوم اسکرین پر شامل کریں — بغیر انٹرنیٹ بھی کھلتا ہے",
                              "گھر کے کسی فرد کو فون کی لاک اسکرین پر Emergency contact بنائیں", "بلڈ گروپ اور کوئی دوا/الرجی ہو تو فون کے Medical ID میں لکھیں"])],
        "note": "جان کا خطرہ ہو تو پہلے 911 یا 997 پر فون کریں، گائیڈ بعد میں پڑھیں۔ نمبر بدل سکتے ہیں — غلط ملے تو ہمیں بتائیں۔",
        "links": [("url:https://dailypdflife.com/emergency-numbers", "🚨 ایمرجنسی نمبر، قریبی ہسپتال اور لوکیشن بھیجیں (DailyPdfLife)"), ("guide:helplines-directory", "☎️ تمام ایمرجنسی نمبر")]},
}
HL = {
 "hi": {"title": "इमरजेंसी नंबर: सऊदी हेल्पलाइन, गाड़ी, सरकारी सेवाएँ और बैंक",
        "summary": "एक टैप में फ़ोन: पुलिस, एम्बुलेंस, आग, ट्रैफ़िक, नज्म, सरकारी सेवाएँ और बैंक।",
        "intro": "नंबर पर टैप करते ही फ़ोन लगेगा। ज़रूरी नंबर अभी फ़ोन में सेव कर लें — मुसीबत में ढूँढने का समय नहीं होगा।",
        "groups": [
          ("🚑 इमरजेंसी (मुफ़्त)", [("911", "एक इमरजेंसी नंबर — रियाद, मक्का, मदीना और पूर्वी प्रांत"), ("999", "पुलिस (दूसरे इलाक़ों में)"), ("997", "एम्बुलेंस (सऊदी रेड क्रेसेंट)"),
                                  ("998", "सिविल डिफ़ेंस — आग, बाढ़, बचाव"), ("993", "ट्रैफ़िक पुलिस — हादसे में कोई घायल हो"), ("996", "हाईवे / रोड सिक्योरिटी")]),
          ("🚗 गाड़ी और सरकारी सेवाएँ", [("920000560", "नज्म — छोटे हादसे (कोई घायल नहीं, बीमे के लिए)"), ("992", "जवाज़ात (पासपोर्ट विभाग)"), ("940", "बलदी / नगरपालिका"), ("933", "सऊदी बिजली — इमरजेंसी"), ("19911", "मानव संसाधन मंत्रालय (HRSD) — श्रम शिकायत")]),
          ("🏦 बैंक और वॉलेट", [("920003344", "Al Rajhi Bank"), ("8001180008", "STC Bank (पहले STC Pay)")])],
        "note": "अपने देश के दूतावास का नंबर दूतावास की आधिकारिक वेबसाइट पर देखें और फ़ोन में सेव करें। दूसरे बैंक या वॉलेट का नंबर उनके आधिकारिक ऐप या वेबसाइट पर देखें। नंबर बदल सकते हैं — ग़लत मिले तो हमें बताएँ।",
        "links": [("guide:emergency-what-to-do", "🚨 मुसीबत में क्या करें"), ("url:https://dailypdflife.com/emergency-numbers", "📍 पास का अस्पताल और लोकेशन भेजें (DailyPdfLife)")]},
 "ur": {"title": "ایمرجنسی نمبر: سعودی ہیلپ لائنز، گاڑی، سرکاری خدمات اور بینک",
        "summary": "ایک ٹیپ میں فون: پولیس، ایمبولینس، آگ، ٹریفک، نجم، سرکاری خدمات اور بینک۔",
        "intro": "نمبر پر ٹیپ کرتے ہی فون لگے گا۔ ضروری نمبر ابھی فون میں محفوظ کر لیں — مصیبت میں ڈھونڈنے کا وقت نہیں ہوگا۔",
        "groups": [
          ("🚑 ایمرجنسی (مفت)", [("911", "ایک ایمرجنسی نمبر — ریاض، مکہ، مدینہ اور مشرقی صوبہ"), ("999", "پولیس (دوسرے علاقوں میں)"), ("997", "ایمبولینس (سعودی ہلال احمر)"),
                                ("998", "سول ڈیفنس — آگ، سیلاب، ریسکیو"), ("993", "ٹریفک پولیس — حادثے میں کوئی زخمی ہو"), ("996", "ہائی وے / روڈ سیکیورٹی")]),
          ("🚗 گاڑی اور سرکاری خدمات", [("920000560", "نجم — چھوٹے حادثے (کوئی زخمی نہیں، انشورنس کے لیے)"), ("992", "جوازات (پاسپورٹ محکمہ)"), ("940", "بلدی / بلدیہ"), ("933", "سعودی بجلی — ایمرجنسی"), ("19911", "وزارت انسانی وسائل (HRSD) — مزدوری کی شکایت")]),
          ("🏦 بینک اور والیٹ", [("920003344", "Al Rajhi Bank"), ("8001180008", "STC Bank (پہلے STC Pay)")])],
        "note": "اپنے ملک کے سفارت خانے کا نمبر سفارت خانے کی سرکاری ویب سائٹ پر دیکھیں اور فون میں محفوظ کریں۔ دوسرے بینک یا والیٹ کا نمبر ان کی سرکاری ایپ یا ویب سائٹ پر دیکھیں۔ نمبر بدل سکتے ہیں — غلط ملے تو ہمیں بتائیں۔",
        "links": [("guide:emergency-what-to-do", "🚨 مصیبت میں کیا کریں"), ("url:https://dailypdflife.com/emergency-numbers", "📍 قریبی ہسپتال اور لوکیشن بھیجیں (DailyPdfLife)")]},
}
P['emergency-what-to-do'].update(EM)
P['helplines-directory'].update(HL)
LIGHT_REF = ('emergency-what-to-do', 'helplines-directory', 'visa-check-fake-visa')


def build_refpages(t, lang, base, pages, layout, e, write, DOMAIN, by, tool_names):
    out = []
    for slug, d in sorted(P.items(), key=lambda x: x[0] != "visa-check-fake-visa"):   # visa check first: many people look for it
        if lang not in d: continue
        L = d[lang]; icon = d["icon"]; url = f"{DOMAIN}/{lang}/guides/{slug}/"; parts = []
        if L.get("rowcards"):   # one card per row; official domains become links
            def linkify(txt):
                return re.sub(r'\b((?:(?:[a-z0-9-]+\.)+gov\.(?:sa|qa|ae|om|kw|my|sg|bh|jo|hr|bd|in|pk)|evisa\.iq|www\.visa\.go\.kr|eviza\.mae\.ro|ambdhaka\.esteri\.it)(?:/[A-Za-z0-9/_-]*)?)',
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
                parts.append(f"<h2>{e(h)}</h2><ul>" + "".join(f"<li>{linkify(x) if L.get('rowcards') else e(x)}</li>" for x in items) + "</ul>")
        for h, qa in L.get("faq", []):   # questions and answers, each opens on tap
            parts.append(f'<h2>{e(h)}</h2><div class="rrfaq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(x)}</p></details>" for q, x in qa) + "</div>")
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
        if L.get("faq"):
            ld.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for h, qa in L["faq"] for q, x in qa]})
        path = f"guides/{slug}/"
        write(base / path / "index.html", layout(t, lang, L["title"], body, path, "guides", L["summary"], "", ld))
        pages.append(path); out.append((slug, icon, L["title"], L["summary"]))
    return out
