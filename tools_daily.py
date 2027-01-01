"""Batch 2 daily-use tools for Iqamly: SAR→BDT rate, prayer times, dependent fee, leave salary, Arabic phrases.
Imported by build.py: build_daily_tools(t, lang, base, pages, layout, e, write)."""
import json

TX = {
 "bn": {
  "rr_title": "আজকের টাকার রেট ও সোনার দাম (সৌদি আরব)", "rr_seo": "আজকের টাকার রেট সৌদি আরব: ১ রিয়াল কত টাকা, সোনার দাম আজ", "rr_desc": "আজ সৌদি রিয়ালে কত টাকা (SAR to BDT), রুপি পাওয়া যাচ্ছে: বাজার রেট আর STC Bank, urpay, Al Rajhi, Enjaz সহ সৌদি অ্যাপের রেট। সাথে সৌদি আরবে আজকের সোনার (স্বর্ণের) দাম, ২৪, ২২, ২১, ১৮ ক্যারেট প্রতি গ্রাম।",
  "rr_intro": "দেশ বেছে নিন। ওপরে আজকের বাজার রেট, নিচে সৌদি অ্যাপগুলোর রেট, যেগুলো Iqamly অ্যাপ খুলে দেখে বসিয়েছে।",
  "rr_tabs": {"BDT": "🇧🇩 বাংলাদেশ", "INR": "🇮🇳 ভারত", "PKR": "🇵🇰 পাকিস্তান", "NPR": "🇳🇵 নেপাল"},
  "rr_market": "আজকের বাজার রেট", "rr_market_help": "ব্যাংকগুলোর মধ্যে লেনদেনের রেট। অ্যাপের রেট সাধারণত এর চেয়ে একটু কম হয়।",
  "rr_apps": "অ্যাপের রেট", "rr_app": "অ্যাপ", "rr_rate": "১ রিয়াল =", "rr_fee": "ফি", "rr_get": "পাবেন", "rr_best": "সেরা",
  "rr_amount": "কত রিয়াল পাঠাবেন (SAR)", "rr_checked": "দেখা হয়েছে", "rr_none": "এই দেশের অ্যাপ রেট আজ এখনো বসানো হয়নি। বাজার রেট দেখে নিন, আর পাঠানোর আগে অ্যাপে মিলিয়ে নিন।",
  "rr_offline": "লাইভ রেট আনা যায়নি, শেষবার দেখা রেট দেখানো হচ্ছে।", "rr_updated": "আপডেট", "rr_free": "ফ্রি",
  "rr_note": "অ্যাপের রেট দিনে কয়েকবার বদলায়। এখানের রেট শুধু ধারণার জন্য, যে সময়ে দেখা হয়েছে সেটা পাশে লেখা। পাঠানোর আগে অ্যাপে যে রেট আর ফি দেখায় সেটাই চূড়ান্ত। Iqamly কোনো অ্যাপের অংশ নয়।",
  "rr_gold": "আজকের সোনার (স্বর্ণের) দাম সৌদি আরবে, প্রতি গ্রাম", "rr_gold_k": "ক্যারেট", "rr_gold_help": "আন্তর্জাতিক বাজারের দাম থেকে হিসাব করা, বাজার খোলা থাকলে প্রায় ১০ মিনিট পর পর নতুন হয় (শনি-রবিবার বাজার বন্ধ)। দোকানে মজুরি আর ভ্যাট যোগ হয়, তাই গয়নার দাম এর চেয়ে বেশি হয়।", "rr_gh": "সারাদিনে সোনার দাম কত উঠল-নামল", "rr_gh_time": "সময়", "rr_gh_chg": "ওঠানামা", "rr_gh_sum": "২৪K, দিনের শুরু থেকে", "rr_gh_help": "সকাল ৮টা থেকে রাত ১০টা পর্যন্ত প্রতি ঘণ্টার দাম, প্রতি গ্রাম রিয়ালে। ওঠানামা ২৪K-এর, আগের দামের তুলনায়। শনি-রবিবার শেষ খোলা দিনের দাম থাকে।", "rr_gold_off": "সোনার দাম এখন আনা যায়নি, পরে আবার দেখুন।",
  "rr_calc": "টাকা পৌঁছানোর হিসাব (২.৫% প্রণোদনাসহ)", "rr_home": "আজকের টাকার রেট ও সোনার দাম", "rr_home_more": "সব অ্যাপের রেট, হিসাব আর সোনার দাম দেখুন", "rr_home_gold": "সোনা (প্রতি গ্রাম)", "rr_about": "এই পেজে প্রতিদিন দেখা যায় ১ সৌদি রিয়াল সমান কত বাংলাদেশি টাকা (SAR to BDT), কত ভারতীয় রুপি (INR), কত পাকিস্তানি রুপি (PKR) আর কত নেপালি রুপি (NPR)। বাজার রেট আর সোনার দাম নিজে থেকেই আপডেট হয়। সৌদির রেমিট্যান্স অ্যাপগুলোর রেট আমরা অ্যাপ খুলে দেখে বসাই।", "rr_faq_t": "সাধারণ প্রশ্ন", "rr_faq": [["আজ ১ সৌদি রিয়াল সমান কত টাকা?", "এই পেজের ওপরে বাংলাদেশ বেছে নিলে আজকের বাজার রেট দেখাবে, যা দিনে কয়েকবার নিজে আপডেট হয়। অ্যাপে টাকা পাঠালে রেট সাধারণত এর চেয়ে একটু কম হয়, তাই নিচের অ্যাপের রেটও দেখুন।"], ["সৌদি আরবে আজ সোনার দাম কত?", "পেজের সোনার অংশে ২৪, ২২, ২১ ও ১৮ ক্যারেট সোনার প্রতি গ্রামের দাম রিয়ালে দেখানো হয়। এটা আন্তর্জাতিক বাজারের দাম থেকে হিসাব করা। দোকানে মজুরি আর ভ্যাট যোগ হয়, তাই গয়নার দাম বেশি পড়ে।"], ["কোন অ্যাপে টাকা পাঠালে বেশি টাকা পাওয়া যায়?", "অ্যাপের তালিকায় যে অ্যাপের পাশে সেরা লেখা, সেই সময়ে সেটাতে সবচেয়ে বেশি পাওয়া যাচ্ছিল। রেট দিনে কয়েকবার বদলায়, পাঠানোর আগে অ্যাপে রেট আর ফি মিলিয়ে নিন।"], ["বাংলাদেশে টাকা পাঠালে প্রণোদনা কত?", "বৈধ পথে, মানে ব্যাংক বা লাইসেন্সধারী অ্যাপে পাঠালে বাংলাদেশ সরকার ২.৫% প্রণোদনা দেয়। রিয়াল থেকে টাকার হিসাবের পেজে প্রণোদনাসহ কত টাকা পৌঁছাবে দেখতে পারবেন।"]], "rr_cmp": "কোন অ্যাপে কী সুবিধা: তুলনা দেখুন",
  "rate_title": "রিয়াল থেকে টাকা রেট ও রেমিট্যান্স হিসাব", "rate_desc": "আজকের SAR→BDT রেট দেখে দেশে কত টাকা পৌঁছাবে হিসাব করুন — ২.৫% সরকারি প্রণোদনাসহ।",
  "rate_intro": "কত রিয়াল পাঠাবেন লিখুন। আজকের বাজার রেট আর ২.৫% সরকারি প্রণোদনা (বৈধ পথে পাঠালে) যোগ করে মোট টাকা দেখাবে।",
  "rate_amount": "কত রিয়াল পাঠাবেন (SAR)", "rate_rate": "রেট: ১ রিয়াল = কত টাকা", "rate_rate_help": "আপনার অ্যাপ/ব্যাংকের রেট আলাদা হলে এখানে বদলে দিন।",
  "rate_fee": "পাঠানোর ফি (SAR, ঐচ্ছিক)", "rate_inc": "২.৫% সরকারি প্রণোদনা যোগ করুন", "rate_calc": "হিসাব করুন",
  "rate_base": "রেট অনুযায়ী টাকা", "rate_incentive": "২.৫% প্রণোদনা", "rate_total": "মোট পৌঁছাবে (প্রায়)",
  "rate_live": "আজকের বাজার রেট", "rate_updated": "আপডেট", "rate_offline": "লাইভ রেট আনা যায়নি — শেষ জানা রেট বা নিজের রেট দিন।",
  "rate_note": "বাজার রেট শুধু ধারণার জন্য — STC Pay, Urpay, ব্যাংক বা এক্সচেঞ্জের রেট একটু আলাদা হয়। প্রণোদনা শুধু বৈধ পথে (ব্যাংক/লাইসেন্সধারী অ্যাপ) পাঠালে পাওয়া যায়।",
  "rate_guide": "প্রণোদনা কীভাবে পাবেন — গাইড দেখুন",
  "pr_title": "সৌদি শহরের নামাজের সময়", "pr_desc": "রিয়াদ, জেদ্দা, মক্কা, মদিনা, দাম্মাম ও খামিস মুশাইতের আজকের নামাজের সময় আর হিজরি তারিখ।",
  "pr_intro": "শহর বেছে নিন। উম্মুল কুরা পদ্ধতিতে আজকের ফজর, যোহর, আসর, মাগরিব আর এশার সময় দেখাবে।",
  "pr_city": "শহর", "pr_next": "পরের নামাজ", "pr_hijri": "হিজরি তারিখ", "pr_loading": "সময় আনা হচ্ছে…",
  "pr_offline": "ইন্টারনেট নেই — শেষবার দেখা সময় দেখানো হচ্ছে (না থাকলে পরে আবার চেষ্টা করুন)।",
  "pr_note": "সময় Aladhan থেকে, উম্মুল কুরা পদ্ধতিতে। স্থানীয় মসজিদের সময় এক-দুই মিনিট আলাদা হতে পারে।",
  "pr_names": ["ফজর", "সূর্যোদয়", "যোহর", "আসর", "মাগরিব", "এশা"],
  "cities": ["রিয়াদ", "জেদ্দা", "মক্কা", "মদিনা", "দাম্মাম", "খামিস মুশাইত"],
  "df_title": "ডিপেনডেন্ট ফি ক্যালকুলেটর", "df_desc": "পরিবারের সদস্যদের মাসিক ৪০০ রিয়াল ফি — কতজন, কত মাস হিসাব করুন।",
  "df_intro": "ইকামায় থাকা পরিবারের প্রতিজনের জন্য মাসে ৪০০ রিয়াল ফি দিতে হয়। সংখ্যা আর মাস দিন।",
  "df_n": "কতজন পরিবারের সদস্য (স্ত্রী, সন্তান…)", "df_m": "কত মাসের জন্য", "df_calc": "হিসাব করুন",
  "df_total": "মোট ফি", "df_month": "প্রতি মাসে", "df_year": "বছরে (১২ মাস)",
  "df_note": "রেট: প্রতিজন মাসে ৪০০ রিয়াল। আসল টাকার পরিমাণ পেমেন্টের সময় Absher/SADAD-এ যা দেখায় সেটাই চূড়ান্ত। নতুন আসা সদস্যদের জন্য শুরুতে ছাড় থাকতে পারে — Absher-এ দেখে নিন।",
  "df_guide": "ডিপেনডেন্ট ফি কীভাবে দেবেন — গাইড",
  "lv_title": "বার্ষিক ছুটির বেতন ক্যালকুলেটর", "lv_desc": "সৌদি শ্রম আইন অনুযায়ী ২১ বা ৩০ দিনের ছুটিতে কত বেতন পাবেন হিসাব করুন।",
  "lv_intro": "সৌদি শ্রম আইনের ১০৯ ধারা: ৫ বছরের কম চাকরিতে বছরে কমপক্ষে ২১ দিন, একই কোম্পানিতে টানা ৫ বছর হলে কমপক্ষে ৩০ দিন ছুটি — পুরো বেতনসহ, আগে দিতে হয়।",
  "lv_wage": "মাসিক বেতন (বেসিক + ভাতা, SAR)", "lv_years": "এই কোম্পানিতে কত বছর", "lv_days": "ছুটির দিন", "lv_days_help": "খালি রাখলে আইনের ন্যূনতম (২১ বা ৩০) ধরা হবে।",
  "lv_calc": "হিসাব করুন", "lv_daily": "দৈনিক বেতন", "lv_pay": "ছুটির বেতন", "lv_for": "দিনের জন্য",
  "lv_note": "হিসাব: মাসিক বেতন ÷ ৩০ × ছুটির দিন। আপনার চুক্তিতে বেশি দিন থাকলে সেটাই প্রযোজ্য। চাকরি শেষে না-নেওয়া ছুটির টাকাও পাওনা হয়।",
  "lv_guide": "সার্ভিস বেনিফিট হিসাব করুন",
  "ar_title": "প্রবাসীদের দরকারি আরবি বাক্য", "ar_desc": "কাজ, হাসপাতাল, দোকান আর ট্রাফিক পুলিশের সাথে কথা বলার আরবি — বাংলা অর্থ, উচ্চারণ আর শোনার সুবিধা।",
  "ar_intro": "প্রতিটা বাক্যের পাশে 🔊 চাপলে আরবি উচ্চারণ শুনবেন (ফোনে আরবি ভয়েস থাকলে)।",
  "ar_search": "খুঁজুন: বেতন, ডাক্তার, দাম…", "ar_all": "সব", "ar_novoice": "এই ফোনে আরবি ভয়েস নেই — উচ্চারণ দেখে পড়ুন।", "ar_none": "কিছু পাওয়া যায়নি।",
  "ar_cats": {"basic": "প্রতিদিন", "work": "কাজ ও কফিল", "hosp": "হাসপাতাল", "shop": "দোকান", "traffic": "ট্রাফিক ও পুলিশ"},
 },
 "en": {
  "rr_title": "Today's riyal exchange rate and gold price in Saudi Arabia", "rr_seo": "SAR exchange rate today & gold price in Saudi Arabia: riyal to taka, rupee", "rr_desc": "Today's Saudi riyal rate to Bangladeshi taka (SAR to BDT), Indian, Pakistani and Nepali rupee: market rate plus Saudi remittance apps like STC Bank, urpay, Al Rajhi and Enjaz. Also today's gold price in Saudi Arabia per gram, 24K, 22K, 21K and 18K.",
  "rr_intro": "Pick a country. At the top is today's market rate; below are the Saudi apps' rates, which Iqamly checked in each app.",
  "rr_tabs": {"BDT": "🇧🇩 Bangladesh", "INR": "🇮🇳 India", "PKR": "🇵🇰 Pakistan", "NPR": "🇳🇵 Nepal"},
  "rr_market": "Today's market rate", "rr_market_help": "The rate banks trade at. App rates are usually a little lower.",
  "rr_apps": "App rates", "rr_app": "App", "rr_rate": "1 SAR =", "rr_fee": "Fee", "rr_get": "You get", "rr_best": "Best",
  "rr_amount": "How many riyals you send (SAR)", "rr_checked": "Checked", "rr_none": "No app rates for this country yet today. See the market rate, and check in your app before you send.",
  "rr_offline": "Couldn't load live rates; showing the last ones seen.", "rr_updated": "Updated", "rr_free": "free",
  "rr_note": "App rates change several times a day. These are a guide only, with the time each was checked. The rate and fee your app shows before you send are final. Iqamly is not part of any app.",
  "rr_gold": "Today's gold price in Saudi Arabia, per gram", "rr_gold_k": "Karat", "rr_gold_help": "Worked out from the world market price, renewed about every 10 minutes while the market is open (closed Saturday and Sunday). Shops add making charges and VAT, so jewellery costs more.", "rr_gh": "How the gold price moved through the day", "rr_gh_time": "Time", "rr_gh_chg": "Change", "rr_gh_sum": "24K since the start of the day", "rr_gh_help": "The price of every hour from 8 am to 10 pm, riyals per gram. The change is for 24K, against the price before it. On Saturday and Sunday the last open day stays.", "rr_gold_off": "Couldn't load the gold price right now; try again later.",
  "rr_calc": "How much reaches home (with the 2.5% incentive)", "rr_home": "Today's riyal rate and gold price", "rr_home_more": "See every app's rate, the calculator and gold prices", "rr_home_gold": "Gold (per gram)", "rr_about": "This page shows every day how much 1 Saudi riyal is worth in Bangladeshi taka (SAR to BDT), Indian rupees (INR), Pakistani rupees (PKR) and Nepali rupees (NPR). The market rate and gold price update by themselves. Saudi remittance app rates are checked in each app and added by hand.", "rr_faq_t": "Common questions", "rr_faq": [["How many taka is 1 Saudi riyal today?", "Pick Bangladesh at the top of this page to see today's market rate, which updates by itself several times a day. Apps usually pay a little less, so also check the app rates below."], ["What is the gold price in Saudi Arabia today?", "The gold section shows the price per gram in riyals for 24, 22, 21 and 18 karat gold, worked out from the world market price. Shops add making charges and VAT, so jewellery costs more."], ["Which app gives the most money for remittance?", "In the app list, the app marked Best was paying the most when it was checked. Rates change several times a day, so check the rate and fee in the app before you send."], ["What is the remittance incentive for Bangladesh?", "When you send through a bank or a licensed app, the Bangladesh government adds a 2.5% incentive. The riyal to taka calculator shows how much reaches home with it."]], "rr_cmp": "What each app offers: comparison",
  "rate_title": "SAR to BDT rate & remittance calculator", "rate_desc": "Today's riyal-to-taka rate and how much reaches home — with the 2.5% Bangladesh incentive.",
  "rate_intro": "Enter how many riyals you send. It adds today's market rate and the 2.5% government incentive (for legal channels) and shows the total in taka.",
  "rate_amount": "Amount to send (SAR)", "rate_rate": "Rate: 1 SAR = how many BDT", "rate_rate_help": "Change it if your app or bank gives a different rate.",
  "rate_fee": "Transfer fee (SAR, optional)", "rate_inc": "Add the 2.5% government incentive", "rate_calc": "Calculate",
  "rate_base": "Taka at this rate", "rate_incentive": "2.5% incentive", "rate_total": "Total received (approx.)",
  "rate_live": "Today's market rate", "rate_updated": "Updated", "rate_offline": "Could not load the live rate — using the last known rate, or enter your own.",
  "rate_note": "The market rate is a guide only — STC Pay, Urpay, banks and exchange houses give slightly different rates. The incentive is paid only for money sent through legal channels (banks, licensed apps).",
  "rate_guide": "How to get the incentive — guide",
  "pr_title": "Prayer times in Saudi cities", "pr_desc": "Today's prayer times and Hijri date for Riyadh, Jeddah, Makkah, Madinah, Dammam and Khamis Mushait.",
  "pr_intro": "Choose a city to see today's Fajr, Dhuhr, Asr, Maghrib and Isha times (Umm al-Qura method).",
  "pr_city": "City", "pr_next": "Next prayer", "pr_hijri": "Hijri date", "pr_loading": "Loading times…",
  "pr_offline": "No internet — showing the last saved times (if any). Try again later.",
  "pr_note": "Times from Aladhan, Umm al-Qura method. Your local mosque may differ by a minute or two.",
  "pr_names": ["Fajr", "Sunrise", "Dhuhr", "Asr", "Maghrib", "Isha"],
  "cities": ["Riyadh", "Jeddah", "Makkah", "Madinah", "Dammam", "Khamis Mushait"],
  "df_title": "Dependent fee calculator", "df_desc": "The SAR 400 monthly fee for each family member — calculate by people and months.",
  "df_intro": "Each family member on your iqama costs SAR 400 a month. Enter how many and for how many months.",
  "df_n": "Number of dependents (wife, children…)", "df_m": "Number of months", "df_calc": "Calculate",
  "df_total": "Total fee", "df_month": "Per month", "df_year": "Per year (12 months)",
  "df_note": "Rate: SAR 400 per person per month. The amount shown in Absher/SADAD when you pay is final. Newly arrived dependents may get an initial exemption — check Absher.",
  "df_guide": "How to pay the dependent fee — guide",
  "lv_title": "Annual leave salary calculator", "lv_desc": "How much leave pay you get for 21 or 30 days under Saudi Labor Law.",
  "lv_intro": "Saudi Labor Law, Article 109: at least 21 days of paid leave a year, rising to at least 30 days after 5 consecutive years with the same employer — on full pay, paid in advance.",
  "lv_wage": "Monthly wage (basic + allowances, SAR)", "lv_years": "Years with this employer", "lv_days": "Leave days", "lv_days_help": "Leave empty to use the legal minimum (21 or 30).",
  "lv_calc": "Calculate", "lv_daily": "Daily wage", "lv_pay": "Leave pay", "lv_for": "days",
  "lv_note": "Formula: monthly wage ÷ 30 × leave days. If your contract gives more days, that applies. Unused leave is also paid at the end of service.",
  "lv_guide": "Calculate your end-of-service benefit",
  "ar_title": "Everyday Arabic phrases for expats", "ar_desc": "Arabic for work, hospital, shops and traffic police — with Bangla meaning, pronunciation and audio.",
  "ar_intro": "Tap 🔊 next to a phrase to hear it in Arabic (if your phone has an Arabic voice).",
  "ar_search": "Search: salary, doctor, price…", "ar_all": "All", "ar_novoice": "No Arabic voice on this phone — read the pronunciation.", "ar_none": "Nothing found.",
  "ar_cats": {"basic": "Everyday", "work": "Work & kafeel", "hosp": "Hospital", "shop": "Shopping", "traffic": "Traffic & police"},
 },
}

# cat, Arabic, Bangla pronunciation, Bangla meaning, English pronunciation, English meaning
PHRASES = [
 ("basic", "السلام عليكم", "আসসালামু আলাইকুম", "সালাম", "as-salamu alaykum", "Peace be upon you (hello)"),
 ("basic", "وعليكم السلام", "ওয়া আলাইকুমুস সালাম", "সালামের উত্তর", "wa alaykum as-salam", "Reply to the greeting"),
 ("basic", "شكراً", "শুকরান", "ধন্যবাদ", "shukran", "Thank you"),
 ("basic", "عفواً", "আফওয়ান", "কিছু না / স্বাগতম", "afwan", "You're welcome"),
 ("basic", "لو سمحت", "লাও সামাহত", "দয়া করে / শুনুন", "law samaht", "Please / excuse me"),
 ("basic", "نعم", "নাআম", "হ্যাঁ", "na'am", "Yes"),
 ("basic", "لا", "লা", "না", "la", "No"),
 ("basic", "ما أفهم عربي", "মা আফহাম আরাবি", "আমি আরবি বুঝি না", "ma afham arabi", "I don't understand Arabic"),
 ("basic", "تتكلم إنجليزي؟", "তাতাকাল্লাম ইংলিজি?", "আপনি কি ইংরেজি বলেন?", "tatakallam ingleezi?", "Do you speak English?"),
 ("basic", "شوي شوي", "শুওয়াই শুওয়াই", "আস্তে আস্তে বলুন", "shway shway", "Slowly, please"),
 ("basic", "كم؟", "কাম?", "কত?", "kam?", "How much / how many?"),
 ("basic", "وين؟", "ওয়েন?", "কোথায়?", "wein?", "Where?"),
 ("basic", "متى؟", "মাতা?", "কখন?", "mata?", "When?"),
 ("basic", "مع السلامة", "মাআস সালামা", "বিদায়", "ma'a as-salama", "Goodbye"),
 ("work", "متى الراتب؟", "মাতা আর-রাতিব?", "বেতন কবে দেবেন?", "mata ar-ratib?", "When is the salary?"),
 ("work", "ما استلمت راتبي", "মা ইস্তালামতু রাতিবি", "আমি বেতন পাইনি", "ma istalamtu ratibi", "I have not received my salary"),
 ("work", "أبغى إجازة", "আবগা ইজাযা", "আমি ছুটি চাই", "abgha ijaza", "I want leave"),
 ("work", "أبغى خروج وعودة", "আবগা খুরুজ ওয়া আওদা", "আমি এক্সিট-রিএন্ট্রি ভিসা চাই", "abgha khuruj wa awda", "I want an exit/re-entry visa"),
 ("work", "الإقامة انتهت", "আল-ইকামা ইনতাহাত", "ইকামার মেয়াদ শেষ", "al-iqama intahat", "The iqama has expired"),
 ("work", "متى تجدد الإقامة؟", "মাতা তুজাদ্দিদ আল-ইকামা?", "ইকামা কবে নবায়ন করবেন?", "mata tujaddid al-iqama?", "When will you renew the iqama?"),
 ("work", "أبغى عقد مكتوب", "আবগা আকদ মাকতুব", "আমি লিখিত চুক্তি চাই", "abgha aqd maktub", "I want a written contract"),
 ("work", "الدوام كم ساعة؟", "আদ-দাওয়াম কাম সাআ?", "ডিউটি কত ঘণ্টা?", "ad-dawam kam sa'a?", "How many hours is the shift?"),
 ("work", "أنا تعبان اليوم", "আনা তাবান আল-ইয়াওম", "আজ আমি অসুস্থ / ক্লান্ত", "ana ta'ban al-yawm", "I am unwell / tired today"),
 ("work", "وين المدير؟", "ওয়েন আল-মুদির?", "ম্যানেজার কোথায়?", "wein al-mudir?", "Where is the manager?"),
 ("work", "خلصت الشغل", "খাল্লাসতুশ শুগল", "কাজ শেষ করেছি", "khallast ash-shughl", "I have finished the work"),
 ("hosp", "أبغى دكتور", "আবগা দুকতুর", "আমি ডাক্তার দেখাতে চাই", "abgha duktur", "I need a doctor"),
 ("hosp", "عندي ألم هنا", "ইনদি আলাম হুনা", "এখানে ব্যথা", "indi alam huna", "I have pain here"),
 ("hosp", "عندي حرارة", "ইনদি হারারা", "আমার জ্বর", "indi harara", "I have a fever"),
 ("hosp", "عندي تأمين", "ইনদি তা'মীন", "আমার ইন্স্যুরেন্স আছে", "indi ta'meen", "I have insurance"),
 ("hosp", "طوارئ", "তাওয়ারি", "জরুরি বিভাগ (ইমার্জেন্সি)", "tawari'", "Emergency"),
 ("hosp", "وين الصيدلية؟", "ওয়েন আস-সাইদালিয়্যা?", "ফার্মেসি কোথায়?", "wein as-saydaliyya?", "Where is the pharmacy?"),
 ("hosp", "عندي حساسية", "ইনদি হাসাসিয়্যা", "আমার এলার্জি আছে", "indi hasasiyya", "I have an allergy"),
 ("hosp", "كم مرة في اليوم؟", "কাম মাররা ফিল ইয়াওম?", "(ওষুধ) দিনে কতবার?", "kam marra fil-yawm?", "How many times a day?"),
 ("shop", "بكم هذا؟", "বিকাম হাযা?", "এটার দাম কত?", "bikam hatha?", "How much is this?"),
 ("shop", "غالي", "গালি", "দাম বেশি", "ghali", "Expensive"),
 ("shop", "فيه خصم؟", "ফি খাসম?", "ছাড় আছে?", "fih khasm?", "Is there a discount?"),
 ("shop", "أبغى فاتورة", "আবগা ফাতুরা", "রসিদ / বিল দিন", "abgha fatura", "I want a receipt"),
 ("shop", "أدفع بالشبكة", "আদফা বিশ-শাবাকা", "কার্ডে (মাদা) দেব", "adfa' bish-shabaka", "I'll pay by card"),
 ("shop", "كاش", "কাশ", "নগদ", "cash", "Cash"),
 ("shop", "عندك فكة؟", "ইনদাক ফাক্কা?", "ভাংতি আছে?", "indak fakka?", "Do you have change?"),
 ("shop", "أبغى أرجع هذا", "আবগা আরাজ্জিআ হাযা", "এটা ফেরত দিতে চাই", "abgha arajji' hatha", "I want to return this"),
 ("traffic", "رخصة القيادة", "রুখসাত আল-কিয়াদা", "ড্রাইভিং লাইসেন্স", "rukhsat al-qiyada", "Driving licence"),
 ("traffic", "الاستمارة", "আল-ইস্তিমারা", "গাড়ির রেজিস্ট্রেশন কার্ড", "al-istimara", "Vehicle registration card"),
 ("traffic", "تفضل الإقامة", "তাফাদ্দাল আল-ইকামা", "এই যে ইকামা, দেখুন", "tafaddal al-iqama", "Here is my iqama"),
 ("traffic", "صار حادث", "সার হাদিস", "একটা দুর্ঘটনা হয়েছে", "sar hadith", "There has been an accident"),
 ("traffic", "اتصل بنجم", "ইত্তাসিল বি নাজম", "নাজম (দুর্ঘটনা সেবা)-কে ফোন করুন", "ittasil bi Najm", "Call Najm (accident service)"),
 ("traffic", "وش المخالفة؟", "ওশ আল-মুখালাফা?", "আমার কী ভুল (আইন ভঙ্গ) হয়েছে?", "wesh al-mukhalafa?", "What is the violation?"),
 ("traffic", "ما أعرف الطريق", "মা আরিফ আত-তারিক", "আমি রাস্তা চিনি না", "ma a'rif at-tariq", "I don't know the way"),
 ("traffic", "ممنوع الوقوف", "মামনু আল-উকুফ", "এখানে পার্কিং নিষেধ", "mamnu' al-wuquf", "No parking"),
]

CITIES = [("Riyadh", "Saudi Arabia"), ("Jeddah", "Saudi Arabia"), ("Makkah", "Saudi Arabia"), ("Madinah", "Saudi Arabia"),
          ("Dammam", "Saudi Arabia"), ("Khamis Mushait", "Saudi Arabia")]


# light languages (hi, ur): only the rate page and the home box, their own country first
TX['hi'] = {'rr_title': 'आज का रियाल रेट और सोने का भाव (सऊदी अरब)', 'rr_seo': 'आज का रियाल रेट: 1 सऊदी रियाल कितने रुपये, सोने का भाव आज', 'rr_desc': 'आज 1 सऊदी रियाल के कितने भारतीय रुपये (SAR to INR) मिल रहे हैं: बाज़ार रेट और Western Union, Barq, urpay, Al Rajhi जैसे ऐप के रेट। साथ में सऊदी में आज सोने का भाव, 24K, 22K, 21K, 18K, प्रति ग्राम।', 'rr_intro': 'अपना देश चुनें। ऊपर आज का बाज़ार रेट है, नीचे सऊदी ऐप के रेट हैं जो Iqamly ने हर ऐप में देखकर लिखे हैं।', 'rr_tabs': {'INR': '🇮🇳 भारत', 'NPR': '🇳🇵 नेपाल', 'PKR': '🇵🇰 पाकिस्तान', 'BDT': '🇧🇩 बांग्लादेश'}, 'rr_market': 'आज का बाज़ार रेट', 'rr_market_help': 'इस रेट पर बैंक आपस में लेनदेन करते हैं। ऐप का रेट आमतौर पर थोड़ा कम होता है।', 'rr_apps': 'ऐप के रेट', 'rr_app': 'ऐप', 'rr_rate': '1 SAR =', 'rr_fee': 'फ़ीस', 'rr_get': 'मिलेंगे', 'rr_best': 'सबसे ज़्यादा', 'rr_amount': 'कितने रियाल भेजने हैं (SAR)', 'rr_checked': 'देखा गया', 'rr_none': 'इस देश के लिए आज अभी ऐप के रेट नहीं हैं। बाज़ार रेट देखें, और भेजने से पहले अपने ऐप में देख लें।', 'rr_offline': 'ताज़ा रेट नहीं आ पाया; पिछली बार का रेट दिख रहा है।', 'rr_updated': 'अपडेट', 'rr_free': 'मुफ़्त', 'rr_note': 'ऐप के रेट दिन में कई बार बदलते हैं। ये सिर्फ़ अंदाज़े के लिए हैं, साथ में देखने का समय लिखा है। भेजने से पहले ऐप जो रेट और फ़ीस दिखाए, वही आख़िरी है। Iqamly किसी ऐप का हिस्सा नहीं है।', 'rr_gold': 'सऊदी अरब में आज सोने का भाव, प्रति ग्राम', 'rr_gold_k': 'कैरेट', 'rr_gold_help': 'विश्व बाज़ार के भाव से हिसाब किया गया, बाज़ार खुला हो तो लगभग हर 10 मिनट में नया होता है (शनिवार-रविवार बाज़ार बंद)। दुकान में मेकिंग चार्ज और वैट जुड़ता है, इसलिए गहने इससे महँगे पड़ते हैं।', 'rr_gh': 'दिन भर में सोने का भाव कितना बदला', 'rr_gh_time': 'समय', 'rr_gh_chg': 'बदलाव', 'rr_gh_sum': '24K, दिन की शुरुआत से', 'rr_gh_help': 'सुबह 8 बजे से रात 10 बजे तक हर घंटे का भाव, प्रति ग्राम रियाल में। बदलाव 24K का है, पिछले भाव के मुक़ाबले। शनिवार-रविवार को आख़िरी खुले दिन का भाव रहता है।', 'rr_gold_off': 'सोने का भाव अभी नहीं आ पाया, थोड़ी देर बाद देखें।', 'rr_home': 'आज का रियाल रेट और सोने का भाव', 'rr_home_more': 'सभी ऐप के रेट और सोने का भाव देखें', 'rr_home_gold': 'सोना (प्रति ग्राम)', 'rr_about': 'इस पेज पर हर दिन दिखता है कि 1 सऊदी रियाल कितने भारतीय रुपये (SAR to INR), नेपाली रुपये (NPR), पाकिस्तानी रुपये (PKR) और बांग्लादेशी टका (BDT) के बराबर है। बाज़ार रेट और सोने का भाव अपने आप अपडेट होते हैं। ऐप के रेट हम ऐप खोलकर देखते हैं और लिखते हैं।', 'rr_faq_t': 'आम सवाल', 'rr_faq': [['आज 1 सऊदी रियाल कितने भारतीय रुपये का है?', 'ऊपर भारत चुनें, आज का बाज़ार रेट दिख जाएगा। ऐप आमतौर पर इससे थोड़ा कम देते हैं, इसलिए नीचे ऐप के रेट भी देखें।'], ['सऊदी अरब में आज सोने का भाव क्या है?', 'सोने वाले हिस्से में 24, 22, 21 और 18 कैरेट का प्रति ग्राम भाव रियाल में है। यह विश्व बाज़ार के भाव से निकाला गया है। दुकान में मेकिंग चार्ज और वैट अलग से जुड़ता है।'], ['पैसे भेजने के लिए किस ऐप में सबसे ज़्यादा मिलता है?', 'जिस ऐप पर “सबसे ज़्यादा” लिखा है, देखने के समय उसका रेट सबसे ऊपर था। फ़ीस हर ऐप की अलग है, इसलिए भेजने से पहले रेट और फ़ीस दोनों देखें।']], 'rr_send': 'सऊदी से भारत पैसे भेजने की गाइड'}
TX['ur'] = {'rr_title': 'آج کا ریال ریٹ اور سونے کی قیمت (سعودی عرب)', 'rr_seo': 'آج کا ریال ریٹ: 1 سعودی ریال کتنے پاکستانی روپے، سونے کی قیمت آج', 'rr_desc': 'آج 1 سعودی ریال کے کتنے پاکستانی روپے (SAR to PKR) مل رہے ہیں: مارکیٹ ریٹ اور Western Union، Barq، urpay، Al Rajhi جیسی ایپس کے ریٹ۔ ساتھ میں سعودی عرب میں آج سونے کی قیمت، 24K، 22K، 21K، 18K، فی گرام۔', 'rr_intro': 'اپنا ملک چنیں۔ اوپر آج کا مارکیٹ ریٹ ہے، نیچے سعودی ایپس کے ریٹ ہیں جو Iqamly نے ہر ایپ میں دیکھ کر لکھے ہیں۔', 'rr_tabs': {'PKR': '🇵🇰 پاکستان', 'INR': '🇮🇳 بھارت', 'NPR': '🇳🇵 نیپال', 'BDT': '🇧🇩 بنگلہ دیش'}, 'rr_market': 'آج کا مارکیٹ ریٹ', 'rr_market_help': 'اس ریٹ پر بینک آپس میں لین دین کرتے ہیں۔ ایپ کا ریٹ عام طور پر تھوڑا کم ہوتا ہے۔', 'rr_apps': 'ایپس کے ریٹ', 'rr_app': 'ایپ', 'rr_rate': 'ایک ریال', 'rr_fee': 'فیس', 'rr_get': 'ملیں گے', 'rr_best': 'سب سے زیادہ', 'rr_amount': 'کتنے ریال بھیجنے ہیں (SAR)', 'rr_checked': 'دیکھا گیا', 'rr_none': 'اس ملک کے لیے آج ابھی ایپس کے ریٹ نہیں ہیں۔ مارکیٹ ریٹ دیکھیں، اور بھیجنے سے پہلے اپنی ایپ میں دیکھ لیں۔', 'rr_offline': 'تازہ ریٹ نہیں آ سکا؛ پچھلی بار کا ریٹ دکھایا جا رہا ہے۔', 'rr_updated': 'اپڈیٹ', 'rr_free': 'مفت', 'rr_note': 'ایپس کے ریٹ دن میں کئی بار بدلتے ہیں۔ یہ صرف اندازے کے لیے ہیں، ساتھ میں دیکھنے کا وقت لکھا ہے۔ بھیجنے سے پہلے ایپ جو ریٹ اور فیس دکھائے، وہی حتمی ہے۔ Iqamly کسی ایپ کا حصہ نہیں ہے۔', 'rr_gold': 'سعودی عرب میں آج سونے کی قیمت، فی گرام', 'rr_gold_k': 'قیراط', 'rr_gold_help': 'عالمی مارکیٹ کی قیمت سے حساب کیا گیا، مارکیٹ کھلی ہو تو تقریباً ہر 10 منٹ میں نئی ہوتی ہے (ہفتہ اور اتوار مارکیٹ بند)۔ دکان میں میکنگ چارج اور ویٹ شامل ہوتا ہے، اس لیے زیور اس سے مہنگا پڑتا ہے۔', 'rr_gh': 'دن بھر میں سونے کی قیمت کتنی بدلی', 'rr_gh_time': 'وقت', 'rr_gh_chg': 'تبدیلی', 'rr_gh_sum': '24K، دن کے آغاز سے', 'rr_gh_help': 'صبح 8 بجے سے رات 10 بجے تک ہر گھنٹے کی قیمت، فی گرام ریال میں۔ تبدیلی 24K کی ہے، پچھلی قیمت کے مقابلے میں۔ ہفتہ اور اتوار کو آخری کھلے دن کی قیمت رہتی ہے۔', 'rr_gold_off': 'سونے کی قیمت ابھی نہیں آ سکی، تھوڑی دیر بعد دیکھیں۔', 'rr_home': 'آج کا ریال ریٹ اور سونے کی قیمت', 'rr_home_more': 'تمام ایپس کے ریٹ اور سونے کی قیمت دیکھیں', 'rr_home_gold': 'سونا (فی گرام)', 'rr_about': 'اس صفحے پر ہر روز نظر آتا ہے کہ 1 سعودی ریال کتنے پاکستانی روپے (SAR to PKR)، بھارتی روپے (INR)، نیپالی روپے (NPR) اور بنگلہ دیشی ٹکا (BDT) کے برابر ہے۔ مارکیٹ ریٹ اور سونے کی قیمت خود بخود اپڈیٹ ہوتی ہے۔ ایپس کے ریٹ ہم ایپ کھول کر دیکھتے اور لکھتے ہیں۔', 'rr_faq_t': 'عام سوالات', 'rr_faq': [['آج 1 سعودی ریال کتنے پاکستانی روپے کا ہے؟', 'اوپر پاکستان چنیں، آج کا مارکیٹ ریٹ نظر آ جائے گا۔ ایپس عام طور پر اس سے تھوڑا کم دیتی ہیں، اس لیے نیچے ایپس کے ریٹ بھی دیکھیں۔'], ['سعودی عرب میں آج سونے کی قیمت کیا ہے؟', 'سونے والے حصے میں 24، 22، 21 اور 18 قیراط کی فی گرام قیمت ریال میں ہے۔ یہ عالمی مارکیٹ کی قیمت سے نکالی گئی ہے۔ دکان میں میکنگ چارج اور ویٹ الگ سے شامل ہوتا ہے۔'], ['پیسے بھیجنے کے لیے کس ایپ میں سب سے زیادہ ملتا ہے؟', 'جس ایپ پر “سب سے زیادہ” لکھا ہے، دیکھنے کے وقت اس کا ریٹ سب سے اوپر تھا۔ ہر ایپ کی فیس الگ ہے، اس لیے بھیجنے سے پہلے ریٹ اور فیس دونوں دیکھیں۔']], 'rr_send': 'سعودی عرب سے پاکستان پیسے بھیجنے کی گائیڈ'}
SEND = {"hi": "send-money-india", "ur": "send-money-pakistan"}
LOCALE = {"bn": "bn-BD", "en": "en-GB", "hi": "hi-IN", "ur": "ur-PK"}   # dates and times; numbers: NF


def build_daily_tools(t, lang, base, pages, layout, e, write, asset_v=""):
    X = TX[lang]; J = lambda o: json.dumps(o, ensure_ascii=False)

    def page(slug, icon, title, desc, inner, script, after="", jsonld=None, seo_title=None):
        body = f'<div class="wrap"><div class="page"><h1>{icon} {e(title)}</h1>{inner}{after}</div></div><script>(function(){{{script}}})();</script>'
        write(base / "tools" / slug / "index.html", layout(t, lang, title, body, f"tools/{slug}/", "tools", desc, jsonld=jsonld, seo_title=seo_title))
        pages.append(f"tools/{slug}/")

    fmt_js = "var NF=new Intl.NumberFormat('" + ("bn-BD" if lang == "bn" else "en-US") + "',{maximumFractionDigits:2});"

    # 0) remittance rates, all four countries: market rate (free API) + app rates typed in daily (/api/rates)
    on = ' class="on"'; first = next(iter(X["rr_tabs"]))
    tabs = "".join(f'<button type="button" data-c="{c}"{on if c == first else ""}>{e(n)}</button>' for c, n in X["rr_tabs"].items())
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in X["rr_faq"])
    faq_ld = [{"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
               "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in X["rr_faq"]]}]
    rr_after = f'<p class="meta">{e(X["rr_about"])}</p><h2>{e(X["rr_faq_t"])}</h2><div class="rrfaq">{faq}</div>'
    more = (f'<p><a href="/{lang}/tools/riyal-rate/">💱 {e(X["rr_calc"])} →</a><br><a href="/{lang}/guides/remittance-apps-comparison/">📊 {e(X["rr_cmp"])} →</a></p>' if "rr_calc" in X
            else f'<p><a href="/{lang}/guides/{SEND[lang]}/">💱 {e(X["rr_send"])} →</a></p>')
    page("remit-rates", "💸", X["rr_title"], X["rr_desc"], f"""<p class="lead">{e(X['rr_intro'])}</p>
<div class="phchips rrtabs" id="tabs">{tabs}</div>
<div class="result rrmk" id="mk" style="display:block">…</div>
<form class="form" onsubmit="return false"><label>{e(X['rr_amount'])}<input id="amt" type="number" min="1" step="any" inputmode="decimal" value="1000"></label></form>
<h2>{e(X['rr_apps'])}</h2><div id="apps" class="rrapps"></div>
<p class="meta">{e(X['rr_note'])}</p>
<h2 id="gold">🥇 {e(X['rr_gold'])}</h2><div id="gd" class="rrgold">…</div><p class="meta">{e(X['rr_gold_help'])}</p>
<div id="gh" hidden><h3>📈 {e(X['rr_gh'])}</h3><div id="ght"></div><p class="meta">{e(X['rr_gh_help'])}</p></div>
{more}""",
         fmt_js + f"""var T={J({k: X[k] for k in X if k.startswith('rr_') and isinstance(X[k], str)})},$=function(i){{return document.getElementById(i)}},cur={J(first)},MK=null,MKW='',AP=[],stale=false,LC={J(LOCALE[lang])};
var SYM={{BDT:'৳',INR:'₹',PKR:'Rs',NPR:'Rs'}},K='iq-remit';
function esc(s){{return String(s).replace(/[&<>"']/g,function(c){{return '&#'+c.charCodeAt(0)+';'}})}}
function when(s){{var d=new Date(String(s).replace(' ','T')+'Z');if(isNaN(d))return '';return new Intl.DateTimeFormat(LC,{{timeZone:'Asia/Riyadh',day:'numeric',month:'short',hour:'numeric',minute:'2-digit'}}).format(d);}}
function draw(){{var a=+$('amt').value||0,s=SYM[cur];
 $('mk').innerHTML=MK&&MK[cur]?((stale?'⚠️ '+T.rr_offline+'<br>':'')+T.rr_market+'<div class="big"><bdi dir="ltr">1 SAR = '+NF.format(MK[cur])+' '+s+'</bdi></div><div class="meta">'+T.rr_market_help+(MKW?' · '+T.rr_updated+': <bdi dir="ltr">'+esc(MKW)+'</bdi>':'')+'</div>'):'⚠️ '+T.rr_offline;
 var L=AP.filter(function(r){{return r.currency===cur}}).sort(function(x,y){{return y.rate-x.rate}});
 if(!L.length){{$('apps').innerHTML='<p class="meta">'+T.rr_none+'</p>';return;}}
 $('apps').innerHTML='<table class="rrt"><tr><th>'+T.rr_app+'</th><th>'+T.rr_rate+'</th><th>'+T.rr_fee+'</th><th>'+T.rr_get+'</th></tr>'+L.map(function(r,i){{
  return '<tr'+(i===0?' class="rrbest"':'')+'><td><b>'+esc(r.provider)+'</b>'+(i===0?' <span class="rrbadge">'+T.rr_best+'</span>':'')+'<small>'+T.rr_checked+': '+when(r.checked_at)+'</small></td><td>'+NF.format(r.rate)+'</td><td>'+(r.fee==null?'–':(+r.fee===0?T.rr_free:'<bdi dir="ltr">'+NF.format(r.fee)+' SAR</bdi>'))+'</td><td><b><bdi dir="ltr">'+NF.format(a*r.rate)+' '+s+'</bdi></b></td></tr>'}}).join('')+'</table>';}}
[].forEach.call(document.querySelectorAll('#tabs button'),function(b){{b.onclick=function(){{cur=b.dataset.c;[].forEach.call(document.querySelectorAll('#tabs button'),function(x){{x.classList.toggle('on',x===b)}});draw();}}}});
$('amt').addEventListener('input',draw);
var c=null;try{{c=JSON.parse(localStorage.getItem(K)||'null')}}catch(_){{}}if(c){{MK=c.m;MKW=c.w;AP=c.a||[];draw();}}
function keep(){{try{{localStorage.setItem(K,JSON.stringify({{m:MK,w:MKW,a:AP}}))}}catch(_){{}}}}
function pick(r){{return {{BDT:r.BDT||r.bdt,INR:r.INR||r.inr,PKR:r.PKR||r.pkr,NPR:r.NPR||r.npr}}}}
fetch('https://open.er-api.com/v6/latest/SAR').then(function(x){{return x.json()}}).then(function(d){{if(!d||!d.rates||!d.rates.BDT)throw 0;MK=pick(d.rates);MKW=(d.time_last_update_utc||'').slice(5,16);}})
 .catch(function(){{return fetch('https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/sar.json').then(function(x){{return x.json()}}).then(function(d){{if(!d||!d.sar)throw 0;MK=pick(d.sar);MKW=d.date||'';}})}})
 .then(function(){{stale=false;keep();draw();}}).catch(function(){{stale=true;draw();}});
fetch('/api/rates').then(function(x){{return x.json()}}).then(function(d){{if(d&&d.ok){{AP=d.rates||[];keep();draw();}}}}).catch(function(){{}});
function gold(g,w){{if(!(g>0)){{$('gd').innerHTML='<p class="meta">⚠️ '+T.rr_gold_off+'</p>';return;}}
 $('gd').innerHTML='<table class="rrt"><tr><th>'+T.rr_gold_k+'</th><th>SAR / g</th></tr>'+[24,22,21,18].map(function(k){{return '<tr><td><b>'+NF.format(k)+'K</b></td><td><b>'+NF.format(Math.round(g*k/24*100)/100)+'</b></td></tr>'}}).join('')+'</table>'+(w?'<p class="meta">'+T.rr_updated+': '+esc(w)+'</p>':'');}}
var GK='iq-gold2',gc=null;try{{gc=JSON.parse(localStorage.getItem(GK)||'null')}}catch(_){{}}if(gc)gold(gc.g,gc.w);
{GOLD_JS}iqGold(LC,function(g,w,src){{if(!(g>0)){{if(!gc)gold(0);return;}}
 gc={{g:g,w:w+(src?' · '+src:'')}};try{{localStorage.setItem(GK,JSON.stringify(gc))}}catch(_){{}}gold(gc.g,gc.w);hours();}});
function chg(d){{var r=Math.round(d*100)/100;return r?'<b class="'+(r>0?'gup">▲ ':'gdn">▼ ')+NF.format(Math.abs(r))+'</b>':'<span class="meta">=</span>';}}
function hours(){{fetch('/api/gold/day').then(function(x){{return x.json()}}).then(function(d){{if(!d||!d.ok||!d.rows.length)return;
 var R=d.rows,L=LC,tm=function(r){{return new Intl.DateTimeFormat(L,{{timeZone:'UTC',hour:'numeric',minute:'2-digit',hour12:true}}).format(new Date(Date.UTC(2026,0,1,r.h,r.m)))}},
 dy=new Intl.DateTimeFormat(L,{{timeZone:'UTC',weekday:'long',day:'numeric',month:'long'}}).format(new Date(d.day+'T12:00:00Z')),
 h=R.map(function(r,i){{var p=i?R[i-1].g24:d.before;return '<tr><td>'+tm(r)+'</td><td><b>'+NF.format(Math.round(r.g24*100)/100)+'</b></td><td>'+NF.format(Math.round(r.g24*22/24*100)/100)+'</td><td>'+(p?chg(r.g24-p):'–')+'</td></tr>'}}).reverse().join('');
 $('ght').innerHTML='<p class="meta">'+esc(dy)+(R.length>1?' · '+T.rr_gh_sum+': '+chg(R[R.length-1].g24-R[0].g24):'')+'</p><table class="rrt ghr"><tr><th>'+T.rr_gh_time+'</th><th>'+NF.format(24)+'K</th><th>'+NF.format(22)+'K</th><th>'+T.rr_gh_chg+'</th></tr>'+h+'</table>';$('gh').hidden=false;}}).catch(function(){{}});}}""", after=rr_after, jsonld=faq_ld, seo_title=X["rr_seo"])
    if "rate_title" not in X: return   # a light language has only this one

    # 1) SAR → BDT
    page("riyal-rate", "💱", X["rate_title"], X["rate_desc"], f"""<p class="lead">{e(X['rate_intro'])}</p>
<p class="rlive" id="rlive">…</p>
<form class="form" id="rf">
<label>{e(X['rate_amount'])}<input id="amt" type="number" min="1" step="any" inputmode="decimal" value="1000" required></label>
<label>{e(X['rate_rate'])}<input id="rate" type="number" min="1" step="any" inputmode="decimal" required><small>{e(X['rate_rate_help'])}</small></label>
<label>{e(X['rate_fee'])}<input id="fee" type="number" min="0" step="any" inputmode="decimal" value="0"></label>
<label class="chk"><input id="inc" type="checkbox" checked> {e(X['rate_inc'])}</label>
<button class="btn btn-main" type="submit">{e(X['rate_calc'])}</button></form>
<div class="result" id="out"></div>
<p class="meta">{e(X['rate_note'])}</p><p><a href="/{lang}/tools/remit-rates/">💸 {e(X['rr_title'])} →</a><br><a href="/{lang}/guides/remittance-incentive/">🎁 {e(X['rate_guide'])} →</a></p>""",
         fmt_js + f"""var T={J({k: X[k] for k in X if k.startswith('rate_')})};
var $=function(i){{return document.getElementById(i)}},K='iq-sarbdt';
function show(r,when,stale){{$('rate').value=(+r).toFixed(2);$('rlive').innerHTML=(stale?'⚠️ '+T.rate_offline+'<br>':'')+'💱 '+T.rate_live+': <b>1 SAR = '+NF.format(r)+' BDT</b>'+(when?' · '+T.rate_updated+': '+when:'');calc();}}
function calc(){{var a=+$('amt').value,r=+$('rate').value,f=+$('fee').value||0,o=$('out');if(!(a>0)||!(r>0))return;
 var bdt=a*r,inc=$('inc').checked?bdt*0.025:0;o.style.display='block';
 o.innerHTML='<div>'+T.rate_base+': <b>'+NF.format(bdt)+' ৳</b></div>'+(inc?'<div>'+T.rate_incentive+': <b>+'+NF.format(inc)+' ৳</b></div>':'')+
 '<div>'+T.rate_total+'</div><div class="big">'+NF.format(bdt+inc)+' ৳</div>'+(f?'<div class="meta">+ fee '+NF.format(f)+' SAR → '+NF.format(a+f)+' SAR</div>':'');}}
var c=null;try{{c=JSON.parse(localStorage.getItem(K)||'null')}}catch(_){{}}
if(c)show(c.r,c.w,false);
function save(r,w){{try{{localStorage.setItem(K,JSON.stringify({{r:r,w:w,t:Date.now()}}))}}catch(_){{}}show(r,w,false);}}
fetch('https://open.er-api.com/v6/latest/SAR').then(function(x){{return x.json()}}).then(function(d){{
 if(d&&d.rates&&d.rates.BDT)save(d.rates.BDT,(d.time_last_update_utc||'').slice(5,16));else throw 0;}}).catch(function(){{
 return fetch('https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/sar.json').then(function(x){{return x.json()}}).then(function(d){{
  if(d&&d.sar&&d.sar.bdt)save(d.sar.bdt,d.date||'');else throw 0;}});}}).catch(function(){{if(c)show(c.r,c.w,true);else $('rlive').textContent='⚠️ '+T.rate_offline;}});
$('rf').addEventListener('submit',function(ev){{ev.preventDefault();calc();}});['amt','rate','fee','inc'].forEach(function(i){{$(i).addEventListener('input',calc)}});""")

    # 2) prayer times
    opts = "".join(f'<option value="{i}">{e(n)}</option>' for i, n in enumerate(X["cities"]))
    page("prayer-times", "🕌", X["pr_title"], X["pr_desc"], f"""<p class="lead">{e(X['pr_intro'])}</p>
<form class="form" onsubmit="return false"><label>{e(X['pr_city'])}<select id="city">{opts}</select></label></form>
<p class="meta" id="hij"></p><div id="pt" class="ptable">{e(X['pr_loading'])}</div><p class="meta" id="pmsg"></p>
<p class="meta">{e(X['pr_note'])}</p>""",
         f"""var C={J(CITIES)},N={J(X['pr_names'])},T={J({k: X[k] for k in X if k.startswith('pr_')})},KEYS=['Fajr','Sunrise','Dhuhr','Asr','Maghrib','Isha'];
var $=function(i){{return document.getElementById(i)}},bn={J(lang == 'bn')};
function dig(s){{return bn?String(s).replace(/[0-9]/g,function(d){{return '০১২৩৪৫৬৭৮৯'[d]}}):s}}
function today(){{var p=new Intl.DateTimeFormat('en-GB',{{timeZone:'Asia/Riyadh',day:'2-digit',month:'2-digit',year:'numeric'}}).formatToParts(new Date()),o={{}};p.forEach(function(x){{o[x.type]=x.value}});return o.day+'-'+o.month+'-'+o.year;}}
function nowMin(){{var p=new Intl.DateTimeFormat('en-GB',{{timeZone:'Asia/Riyadh',hour:'2-digit',minute:'2-digit',hour12:false}}).format(new Date()).split(':');return +p[0]*60+ +p[1];}}
function h12(s){{var a=s.slice(0,5).split(':'),h=+a[0],m=a[1];return dig(((h+11)%12+1)+':'+m)+(h<12?' AM':' PM');}}
function draw(d){{var t=d.timings,now=nowMin(),nx=-1;
 KEYS.forEach(function(k,i){{if(nx<0&&k!=='Sunrise'){{var a=t[k].slice(0,5).split(':');if(+a[0]*60+ +a[1]>now)nx=i;}}}});if(nx<0)nx=0;
 $('pt').innerHTML=KEYS.map(function(k,i){{return '<div class="prow'+(i===nx?' pnext':'')+'"><span>'+N[i]+(i===nx?' <small>('+T.pr_next+')</small>':'')+'</span><b>'+h12(t[k])+'</b></div>'}}).join('');
 var h=d.date&&d.date.hijri;if(h)$('hij').innerHTML='📅 '+T.pr_hijri+': <b>'+dig(h.day)+' '+(bn?h.month.en:h.month.en)+' '+dig(h.year)+'</b> · <span lang="ar">'+h.month.ar+'</span>';}}
function load(){{var i=+$('city').value,day=today(),K='iq-pt-'+i+'-'+day,c=null;try{{localStorage.setItem('iq-pt-city',i);c=JSON.parse(localStorage.getItem(K)||'null')}}catch(_){{}}
 $('pmsg').textContent='';if(c){{draw(c);return;}}$('pt').textContent=T.pr_loading;
 fetch('https://api.aladhan.com/v1/timingsByCity/'+day+'?city='+encodeURIComponent(C[i][0])+'&country='+encodeURIComponent(C[i][1])+'&method=4')
 .then(function(x){{return x.json()}}).then(function(j){{if(!j||!j.data)throw 0;try{{localStorage.setItem(K,JSON.stringify(j.data))}}catch(_){{}}draw(j.data);}})
 .catch(function(){{var last=null;try{{for(var k in localStorage)if(k.indexOf('iq-pt-'+i+'-')===0)last=JSON.parse(localStorage.getItem(k))}}catch(_){{}}
   $('pmsg').textContent='⚠️ '+T.pr_offline;if(last)draw(last);else $('pt').textContent='';}});}}
try{{var sc=localStorage.getItem('iq-pt-city');if(sc!==null)$('city').value=sc}}catch(_){{}}
$('city').addEventListener('change',load);load();""")

    # 3) dependent fee
    page("dependent-fee", "👨‍👩‍👧", X["df_title"], X["df_desc"], f"""<p class="lead">{e(X['df_intro'])}</p>
<form class="form" id="df"><label>{e(X['df_n'])}<input id="n" type="number" min="1" max="20" value="1" inputmode="numeric" required></label>
<label>{e(X['df_m'])}<input id="m" type="number" min="1" max="120" value="12" inputmode="numeric" required></label>
<button class="btn btn-main" type="submit">{e(X['df_calc'])}</button></form><div class="result" id="out"></div>
<p class="meta">{e(X['df_note'])}</p><p><a href="/{lang}/guides/pay-dependent-fee/">👨‍👩‍👧 {e(X['df_guide'])} →</a></p>""",
         fmt_js + f"""var T={J({k: X[k] for k in X if k.startswith('df_')})},$=function(i){{return document.getElementById(i)}};
function calc(){{var n=Math.floor(+$('n').value),m=Math.floor(+$('m').value),o=$('out');if(!(n>0)||!(m>0))return;o.style.display='block';
 o.innerHTML='<div>'+T.df_total+'</div><div class="big">'+NF.format(400*n*m)+' SAR</div><div>'+T.df_month+': '+NF.format(400*n)+' SAR · '+T.df_year+': '+NF.format(4800*n)+' SAR</div>';}}
$('df').addEventListener('submit',function(ev){{ev.preventDefault();calc();}});['n','m'].forEach(function(i){{$(i).addEventListener('input',calc)}});calc();""")

    # 4) annual leave salary
    page("leave-salary", "🏖️", X["lv_title"], X["lv_desc"], f"""<p class="lead">{e(X['lv_intro'])}</p>
<form class="form" id="lv"><label>{e(X['lv_wage'])}<input id="w" type="number" min="1" step="any" inputmode="decimal" required></label>
<label>{e(X['lv_years'])}<input id="y" type="number" min="0" max="50" step="any" value="1" inputmode="decimal" required></label>
<label>{e(X['lv_days'])}<input id="d" type="number" min="1" max="60" inputmode="numeric"><small>{e(X['lv_days_help'])}</small></label>
<button class="btn btn-main" type="submit">{e(X['lv_calc'])}</button></form><div class="result" id="out"></div>
<p class="meta">{e(X['lv_note'])}</p><p><a href="/{lang}/tools/end-of-service/">🧮 {e(X['lv_guide'])} →</a></p><script src="/assets/calc.js?v={asset_v}"></script>""",
         fmt_js + f"""var T={J({k: X[k] for k in X if k.startswith('lv_')})},$=function(i){{return document.getElementById(i)}};
$('lv').addEventListener('submit',function(ev){{ev.preventDefault();var c=IqCalc.leaveSalary({{wage:$('w').value,years:$('y').value,days:$('d').value}}),o=$('out');
 if(!c)return;o.style.display='block';
 o.innerHTML='<div>'+T.lv_pay+' ('+NF.format(c.days)+' '+T.lv_for+')</div><div class="big">'+NF.format(c.pay)+' SAR</div><div>'+T.lv_daily+': '+NF.format(c.daily)+' SAR</div>';}});""")

    # 5) Arabic phrases
    cats = X["ar_cats"]
    chips = f'<button type="button" class="on" data-c="">{e(X["ar_all"])}</button>' + "".join(f'<button type="button" data-c="{k}">{e(v)}</button>' for k, v in cats.items())
    rows = []
    for c, ar, pbn, mbn, pen, men in PHRASES:
        pr, mean = (pbn, mbn) if lang == "bn" else (pen, men)
        sub = f'<small>{e(men)}</small>' if lang == "bn" else f'<small lang="bn">{e(mbn)} · {e(pbn)}</small>'
        rows.append(f'<div class="phr" data-c="{c}" data-s="{e((ar + " " + pbn + " " + mbn + " " + pen + " " + men).lower())}">'
                    f'<button type="button" class="say" data-ar="{e(ar)}" aria-label="🔊">🔊</button>'
                    f'<div><p class="ar" lang="ar" dir="rtl">{e(ar)}</p><p class="pr">🗣️ {e(pr)}</p><p class="mn">{e(mean)} {sub}</p></div></div>')
    page("arabic-phrases", "🗣️", X["ar_title"], X["ar_desc"], f"""<p class="lead">{e(X['ar_intro'])}</p>
<input id="q" class="phq" type="search" placeholder="{e(X['ar_search'])}" aria-label="{e(X['ar_search'])}">
<div class="phchips" id="chips">{chips}</div><div id="list">{''.join(rows)}</div><p class="meta" id="none" hidden>{e(X['ar_none'])}</p><p class="meta" id="nov" hidden>{e(X['ar_novoice'])}</p>""",
         f"""var $=function(i){{return document.getElementById(i)}},cat='',L=[].slice.call(document.querySelectorAll('.phr'));
function f(){{var q=$('q').value.trim().toLowerCase(),n=0;L.forEach(function(r){{var ok=(!cat||r.dataset.c===cat)&&(!q||r.dataset.s.indexOf(q)>-1);r.hidden=!ok;if(ok)n++}});$('none').hidden=n>0;}}
$('q').addEventListener('input',f);
[].forEach.call(document.querySelectorAll('#chips button'),function(b){{b.onclick=function(){{cat=b.dataset.c;[].forEach.call(document.querySelectorAll('#chips button'),function(x){{x.classList.toggle('on',x===b)}});f();}}}});
function voice(){{var v=(window.speechSynthesis&&speechSynthesis.getVoices())||[];return v.filter(function(x){{return /^ar/i.test(x.lang)}})[0];}}
[].forEach.call(document.querySelectorAll('.say'),function(b){{b.onclick=function(){{if(!window.speechSynthesis){{$('nov').hidden=false;return;}}
 var u=new SpeechSynthesisUtterance(b.dataset.ar),v=voice();u.lang='ar-SA';u.rate=0.85;if(v)u.voice=v;else $('nov').hidden=false;speechSynthesis.cancel();speechSynthesis.speak(u);}}}});""")


DAILY_TOOLS = [("remit-rates", "💸", "rr_title", "rr_desc"), ("riyal-rate", "💱", "rate_title", "rate_desc"), ("prayer-times", "🕌", "pr_title", "pr_desc"),
               ("dependent-fee", "👨‍👩‍👧", "df_title", "df_desc"), ("leave-salary", "🏖️", "lv_title", "lv_desc"),
               ("arabic-phrases", "🗣️", "ar_title", "ar_desc")]


# iqGold(cb): the live gold price from our server (/api/gold, new every 10 minutes); when that fails, the once-a-day price.
# cb(SAR per gram of 24K, time or date to show, source name). Asks again every 10 minutes while the page is on screen.
GOLD_JS = """function iqGold(LC,cb){var at=0;
function when(s){return new Intl.DateTimeFormat(LC,{timeZone:'Asia/Riyadh',day:'numeric',month:'short',hour:'numeric',minute:'2-digit',hour12:true}).format(new Date(s))}
function day(s){var d=new Date(s+'T12:00:00Z');return isNaN(d)?'':new Intl.DateTimeFormat(LC,{timeZone:'UTC',day:'numeric',month:'short'}).format(d)}
function ask(){at=Date.now();fetch('/api/gold').then(function(x){return x.json()}).then(function(d){if(!d||!d.ok||!(d.g24>0))throw 0;cb(d.g24,when(d.at),d.source)})
.catch(function(){fetch('https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/sar.json').then(function(x){return x.json()}).then(function(d){
var x=d&&d.sar&&d.sar.xau;if(!(x>0))throw 0;cb(1/x/31.1034768,day(d.date||''),'')}).catch(function(){cb(0)})})}
function due(){if(!document.hidden&&Date.now()-at>6e5)ask()}
ask();setInterval(due,6e4);document.addEventListener('visibilitychange',due)}
"""


HOME_CUR = {"bn": ["BDT"], "hi": ["INR"], "ur": ["PKR"]}   # compact home box: the reader's own country (English shows all)


def home_rates(lang, e, compact=False):
    """Small live box for the home page: today's market rate for 4 countries + gold 22K/24K, linking to the full page.
    compact=True (new home page): only the reader's own country on bn/hi/ur pages."""
    X = TX[lang]
    only = HOME_CUR.get(lang) if compact else None
    cells = "".join(f'<a class="hrc" href="/{lang}/tools/remit-rates/"><span>{e(n)}</span><b id="hr-{c}" dir="ltr">…</b><small dir="ltr">1 SAR</small></a>'
                    for c, n in X["rr_tabs"].items() if not only or c in only)
    gold = "".join(f'<a class="hrc" href="/{lang}/tools/remit-rates/#gold"><span>🥇 {k}K {e(X["rr_home_gold"])}</span><b id="hr-g{k}">…</b><small id="hr-w{k}">SAR</small></a>' for k in (24, 22))
    nf = "bn-BD" if lang == "bn" else "en-US"
    js = ("(function(){var NF=new Intl.NumberFormat('" + nf + "',{maximumFractionDigits:2}),S={BDT:'৳',INR:'₹',PKR:'Rs',NPR:'Rs'},"
          "$=function(i){return document.getElementById(i)};"
          "function show(r){if(!r)return;['BDT','INR','PKR','NPR'].forEach(function(c){var v=r[c]||r[c.toLowerCase()],el=$('hr-'+c);if(v>0&&el)el.textContent=NF.format(v)+' '+S[c];});"
          "}"
          + GOLD_JS + "iqGold(" + json.dumps(LOCALE[lang]) + ",function(g,w){if(!(g>0))return;[24,22].forEach(function(k){$('hr-g'+k).textContent=NF.format(Math.round(g*k/24*100)/100);$('hr-w'+k).textContent='SAR · '+w})});"
          "fetch('https://open.er-api.com/v6/latest/SAR').then(function(x){return x.json()}).then(function(d){if(!d||!d.rates)throw 0;show(d.rates)})"
          ".catch(function(){fetch('https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/sar.json').then(function(x){return x.json()}).then(function(d){show(d&&d.sar)}).catch(function(){})});})();")
    return (f'<section class="hrates{" compact" if compact else ""}"><h2><span class="cic">💸</span><a href="/{lang}/tools/remit-rates/">{e(X["rr_home"])}</a></h2>'
            f'<div class="hrgrid">{cells}{gold}</div><p><a class="btn btn-main" href="/{lang}/tools/remit-rates/">{e(X["rr_home_more"])} →</a></p></section>'
            f'<script>{js}</script>')
