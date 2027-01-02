"""Emergency numbers by country and city, nearest places on the map, and "send my location" (moved here from DailyPdfLife, Jan 2027).

Every text is (en, bn, hi, ur). Life-saving page: no ads, and the first number is in the HTML, so it can be called before any script runs.
CHECKED is the day the numbers were compared with official or foreign-ministry pages: Saudi Press Agency (911 regions), cst.gov.sa and stc.com.sa
(Saudi short numbers), u.ae, gov.uk travel advice, india.gov.in, BSS (Bangladesh legal aid 16699). Change the date only after checking again.
"""
import json

SLUG = "emergency-numbers"
CHECKED = ("2 January 2027", "২ জানুয়ারি ২০২৭", "2 जनवरी 2027", "2 جنوری 2027")
LI = {"en": 0, "bn": 1, "hi": 2, "ur": 3}

X = {
 "title": ("Emergency numbers: police, ambulance and fire by country and city", "জরুরি নম্বর: দেশ ও শহর অনুযায়ী পুলিশ, অ্যাম্বুলেন্স, ফায়ার সার্ভিস",
           "इमरजेंसी नंबर: देश और शहर के हिसाब से पुलिस, एम्बुलेंस, फ़ायर", "ایمرجنسی نمبر: ملک اور شہر کے حساب سے پولیس، ایمبولینس، فائر"),
 "short": ("Emergency numbers & nearest hospital", "জরুরি নম্বর ও কাছের হাসপাতাল", "इमरजेंसी नंबर और पास का अस्पताल", "ایمرجنسی نمبر اور قریبی ہسپتال"),
 "desc": ("Tap to call police, ambulance or fire in Saudi Arabia and 16 other countries, find the nearest hospital, and send your location on WhatsApp.",
          "সৌদি আরবসহ ১৭ দেশের পুলিশ, অ্যাম্বুলেন্স ও ফায়ার সার্ভিসে এক চাপে কল, কাছের হাসপাতাল খোঁজা আর হোয়াটসঅ্যাপে লোকেশন পাঠানো।",
          "सऊदी अरब समेत 17 देशों में पुलिस, एम्बुलेंस और फ़ायर को एक टैप में कॉल, पास का अस्पताल और WhatsApp पर लोकेशन भेजना।",
          "سعودی عرب سمیت 17 ملکوں میں پولیس، ایمبولینس اور فائر کو ایک ٹیپ میں کال، قریبی ہسپتال اور WhatsApp پر لوکیشن بھیجنا۔"),
 "country": ("Country", "দেশ", "देश", "ملک"), "city": ("City", "শহর", "शहर", "شہر"),
 "call": ("Call", "কল করুন", "कॉल करें", "کال کریں"), "tap": ("Tap to call", "চাপ দিলে কল যাবে", "कॉल के लिए दबाएँ", "کال کے لیے دبائیں"),
 "near": ("Find the nearest", "কাছে কোথায় আছে", "सबसे नज़दीक खोजें", "سب سے قریب تلاش کریں"),
 "share": ("Send my location on WhatsApp", "হোয়াটসঅ্যাপে আমার লোকেশন পাঠান", "WhatsApp पर मेरी लोकेशन भेजें", "WhatsApp پر میری لوکیشن بھیجیں"),
 "msg": ("I need help. My location:", "আমার সাহায্য দরকার। আমার লোকেশন:", "मुझे मदद चाहिए। मेरी लोकेशन:", "مجھے مدد چاہیے۔ میری لوکیشن:"),
 "loc": ("Your location is used only on your phone, to open the map or the message. It is not sent to Iqamly.",
         "আপনার লোকেশন শুধু আপনার ফোনে ম্যাপ বা মেসেজ খুলতে লাগে। ইকামলির কাছে যায় না।",
         "आपकी लोकेशन सिर्फ़ आपके फ़ोन पर मैप या मैसेज खोलने के काम आती है। Iqamly को नहीं भेजी जाती।",
         "آپ کی لوکیشن صرف آپ کے فون پر نقشہ یا میسج کھولنے کے کام آتی ہے۔ Iqamly کو نہیں بھیجی جاتی۔"),
 "finding": ("Finding your location…", "আপনার লোকেশন খোঁজা হচ্ছে…", "आपकी लोकेशन खोजी जा रही है…", "آپ کی لوکیشن تلاش ہو رہی ہے…"),
 "noloc": ("Your exact location is not available, so the city you chose is used.", "আপনার ঠিক লোকেশন পাওয়া যায়নি, তাই আপনার বাছা শহর ধরা হয়েছে।",
           "आपकी सही लोकेशन नहीं मिली, इसलिए आपका चुना हुआ शहर लिया गया।", "آپ کی درست لوکیشن نہیں ملی، اس لیے آپ کا چنا ہوا شہر لیا گیا۔"),
 "when": ("When you call", "কল করার সময়", "कॉल करते समय", "کال کرتے وقت"),
 "tips": (["Stay calm and say what happened: fire, accident, someone is unconscious, a crime.", "Give the exact place: city, district, street, a nearby mosque or shop.",
           "Say how many people are hurt, and if anyone is not breathing or is bleeding heavily.", "Don't hang up until the operator tells you to. Keep your phone free for their call back.",
           "Emergency numbers usually work even with no credit."],
          ["শান্ত থাকুন, কী হয়েছে বলুন: আগুন, দুর্ঘটনা, কেউ অজ্ঞান, অপরাধ।", "ঠিক জায়গা বলুন: শহর, এলাকা, রাস্তা, কাছের মসজিদ বা দোকান।",
           "কতজন আহত, কেউ শ্বাস নিচ্ছে না বা বেশি রক্ত পড়ছে কিনা বলুন।", "অপারেটর না বলা পর্যন্ত ফোন রাখবেন না। তারা আবার কল করতে পারে, ফোন খালি রাখুন।",
           "জরুরি নম্বরে সাধারণত ব্যালেন্স না থাকলেও কল যায়।"],
          ["शांत रहें और बताएँ क्या हुआ: आग, दुर्घटना, कोई बेहोश है, कोई अपराध।", "सही जगह बताएँ: शहर, इलाक़ा, सड़क, पास की मस्जिद या दुकान।",
           "बताएँ कितने लोग घायल हैं, और कोई साँस नहीं ले रहा या बहुत ख़ून बह रहा है क्या।", "ऑपरेटर के कहने तक फ़ोन न काटें। वे वापस कॉल कर सकते हैं, फ़ोन ख़ाली रखें।",
           "इमरजेंसी नंबर आम तौर पर बिना बैलेंस के भी लगते हैं।"],
          ["پرسکون رہیں اور بتائیں کیا ہوا: آگ، حادثہ، کوئی بے ہوش ہے، کوئی جرم۔", "درست جگہ بتائیں: شہر، علاقہ، سڑک، قریبی مسجد یا دکان۔",
           "بتائیں کتنے لوگ زخمی ہیں، اور کوئی سانس نہیں لے رہا یا بہت خون بہہ رہا ہے کیا۔", "آپریٹر کے کہنے تک فون بند نہ کریں۔ وہ دوبارہ کال کر سکتے ہیں، فون فارغ رکھیں۔",
           "ایمرجنسی نمبر عام طور پر بیلنس کے بغیر بھی لگتے ہیں۔"]),
 "checked": ("Numbers checked on {d} against official and foreign-ministry pages. Numbers can change: confirm on the country's government website, and tell us if one does not connect.",
             "নম্বরগুলো {d} তারিখে সরকারি ও পররাষ্ট্র মন্ত্রণালয়ের পেজের সাথে মিলিয়ে দেখা। নম্বর বদলাতে পারে: ওই দেশের সরকারি ওয়েবসাইটে মিলিয়ে নিন, আর কোনোটা না লাগলে আমাদের জানান।",
             "नंबर {d} को सरकारी और विदेश मंत्रालय के पेजों से मिलाए गए। नंबर बदल सकते हैं: उस देश की सरकारी वेबसाइट पर जाँच लें, और कोई न लगे तो हमें बताएँ।",
             "نمبر {d} کو سرکاری اور وزارتِ خارجہ کے صفحات سے ملائے گئے۔ نمبر بدل سکتے ہیں: اس ملک کی سرکاری ویب سائٹ پر دیکھ لیں، اور کوئی نہ لگے تو ہمیں بتائیں۔"),
 "note_sa": ("911 works in the Riyadh, Makkah, Madinah and Eastern Province regions. In this city call 999 (police), 997 (ambulance) or 998 (fire).",
             "911 চলে রিয়াদ, মক্কা, মদিনা ও পূর্বাঞ্চলে। এই শহরে কল করুন: 999 (পুলিশ), 997 (অ্যাম্বুলেন্স) বা 998 (আগুন)।",
             "911 रियाद, मक्का, मदीना और पूर्वी प्रांत में चलता है। इस शहर में कॉल करें: 999 (पुलिस), 997 (एम्बुलेंस) या 998 (आग)।",
             "911 ریاض، مکہ، مدینہ اور مشرقی صوبے میں چلتا ہے۔ اس شہر میں کال کریں: 999 (پولیس)، 997 (ایمبولینس) یا 998 (آگ)۔"),
 "guide": ("What to do in an emergency", "বিপদে পড়লে কী করবেন", "मुसीबत में क्या करें", "مصیبت میں کیا کریں"),
 "dir": ("All Saudi helplines and embassies", "সৌদির সব হেল্পলাইন ও দূতাবাস", "सऊदी की सभी हेल्पलाइन", "سعودی کی تمام ہیلپ لائنیں"),
}
# label: (icon, en, bn, hi, ur)
S = {
 "all": ("🆘", "Police, ambulance, fire", "পুলিশ, অ্যাম্বুলেন্স, আগুন", "पुलिस, एम्बुलेंस, आग", "پولیس، ایمبولینس، آگ"),
 "police": ("🚓", "Police", "পুলিশ", "पुलिस", "پولیس"),
 "police2": ("🚓", "Police, not urgent", "পুলিশ, জরুরি নয় এমন", "पुलिस, जो ज़रूरी न हो", "پولیس، جو فوری نہ ہو"),
 "amb": ("🚑", "Ambulance", "অ্যাম্বুলেন্স", "एम्बुलेंस", "ایمبولینس"),
 "amb_sa": ("🚑", "Ambulance (Red Crescent)", "অ্যাম্বুলেন্স (রেড ক্রিসেন্ট)", "एम्बुलेंस (रेड क्रिसेंट)", "ایمبولینس (ہلالِ احمر)"),
 "amb_most": ("🚑", "Ambulance (most states)", "অ্যাম্বুলেন্স (বেশিরভাগ রাজ্যে)", "एम्बुलेंस (ज़्यादातर राज्य)", "ایمبولینس (زیادہ تر ریاستیں)"),
 "amb_mother": ("🚑", "Ambulance, mother and child", "অ্যাম্বুলেন্স, মা ও শিশু", "एम्बुलेंस, माँ और बच्चा", "ایمبولینس، ماں اور بچہ"),
 "edhi": ("🚑", "Edhi ambulance", "এধি অ্যাম্বুলেন্স", "एधी एम्बुलेंस", "ایدھی ایمبولینس"),
 "rescue1122": ("🚑", "Rescue 1122: ambulance, fire, rescue", "রেসকিউ ১১২২: অ্যাম্বুলেন্স, আগুন, উদ্ধার", "रेस्क्यू 1122: एम्बुलेंस, आग, बचाव", "ریسکیو 1122: ایمبولینس، آگ، بچاؤ"),
 "fire": ("🚒", "Fire", "ফায়ার সার্ভিস", "फ़ायर ब्रिगेड", "فائر بریگیڈ"),
 "fire_sa": ("🚒", "Civil Defence: fire, flood, rescue", "সিভিল ডিফেন্স: আগুন, বন্যা, উদ্ধার", "सिविल डिफ़ेंस: आग, बाढ़, बचाव", "سول ڈیفنس: آگ، سیلاب، بچاؤ"),
 "traffic": ("🚦", "Traffic police, road accidents", "ট্রাফিক পুলিশ, সড়ক দুর্ঘটনা", "ट्रैफ़िक पुलिस, सड़क हादसा", "ٹریفک پولیس، سڑک حادثہ"),
 "road": ("🛣️", "Highway police, roads between cities", "হাইওয়ে পুলিশ, শহরের বাইরের রাস্তা", "हाईवे पुलिस, शहरों के बीच की सड़कें", "ہائی وے پولیس، شہروں کے بیچ کی سڑکیں"),
 "najm": ("🚗", "Najm: small accident, nobody hurt", "নাজম: ছোট দুর্ঘটনা, কেউ আহত নয়", "नजम: छोटा हादसा, कोई घायल नहीं", "نجم: چھوٹا حادثہ، کوئی زخمی نہیں"),
 "health_sa": ("🩺", "Ministry of Health: medical advice", "স্বাস্থ্য মন্ত্রণালয়: চিকিৎসা পরামর্শ", "स्वास्थ्य मंत्रालय: मेडिकल सलाह", "وزارتِ صحت: طبی مشورہ"),
 "abuse_sa": ("🛡️", "Abuse or violence at home", "পারিবারিক নির্যাতন", "घर में हिंसा या ज़ुल्म", "گھر میں تشدد یا ظلم"),
 "nosim": ("📱", "From a phone with no Saudi SIM", "সৌদি সিম না থাকলে", "सऊदी SIM न हो तो", "سعودی SIM نہ ہو تو"),
 "jawazat": ("🛂", "Passports (Jawazat)", "জাওয়াজাত (পাসপোর্ট অফিস)", "जवाज़ात (पासपोर्ट दफ़्तर)", "جوازات (پاسپورٹ دفتر)"),
 "balady": ("🏛️", "Balady: city services", "বালাদি: পৌর সেবা", "बलदी: नगर सेवा", "بلدی: شہری خدمات"),
 "coast": ("⚓", "Coastguard", "কোস্টগার্ড", "कोस्टगार्ड", "کوسٹ گارڈ"),
 "sar": ("⛑️", "Search and rescue", "খোঁজ ও উদ্ধার", "खोज और बचाव", "تلاش اور بچاؤ"),
 "power": ("⚡", "Electricity failure", "বিদ্যুৎ চলে গেলে", "बिजली गुल होने पर", "بجلی جانے پر"),
 "women_bd": ("🛡️", "Violence against women and children", "নারী ও শিশু নির্যাতন", "महिलाओं और बच्चों पर हिंसा", "خواتین اور بچوں پر تشدد"),
 "women": ("🛡️", "Women's helpline", "নারী হেল্পলাইন", "महिला हेल्पलाइन", "خواتین ہیلپ لائن"),
 "child": ("🧒", "Child helpline", "শিশু হেল্পলাইন", "बाल हेल्पलाइन", "بچوں کی ہیلپ لائن"),
 "info": ("ℹ️", "Government information and services", "সরকারি তথ্য ও সেবা", "सरकारी जानकारी और सेवा", "سرکاری معلومات اور خدمات"),
 "health_bd": ("🩺", "Shastho Batayon: advice from doctors", "স্বাস্থ্য বাতায়ন: ডাক্তারের পরামর্শ", "स्वास्थ्य बातायन: डॉक्टर की सलाह", "صحت باتایون: ڈاکٹر کا مشورہ"),
 "legal": ("⚖️", "Government legal aid", "সরকারি আইনি সহায়তা", "सरकारी क़ानूनी मदद", "سرکاری قانونی مدد"),
 "acc": ("⚖️", "Anti-Corruption Commission", "দুর্নীতি দমন কমিশন (দুদক)", "भ्रष्टाचार निरोधक आयोग", "انسدادِ بدعنوانی کمیشن"),
 "mobile": ("📱", "From a mobile phone", "মোবাইল থেকে", "मोबाइल से", "موبائل سے"),
 "nhs": ("🩺", "NHS: medical help, not urgent (not Northern Ireland)", "NHS: জরুরি নয় এমন চিকিৎসা (উত্তর আয়ারল্যান্ড বাদে)", "NHS: मेडिकल मदद, जो ज़रूरी न हो (उत्तरी आयरलैंड नहीं)", "NHS: طبی مدد، جو فوری نہ ہو (شمالی آئرلینڈ نہیں)"),
 "crisis": ("💬", "Mental health crisis line", "মানসিক সংকটে সহায়তা", "मानसिक संकट हेल्पलाइन", "ذہنی بحران ہیلپ لائن"),
}
P5 = {  # nearest places: map search word -> label
 "hospital": ("🏥", "Hospital", "হাসপাতাল", "अस्पताल", "ہسپتال"), "police station": ("🚓", "Police station", "থানা", "थाना", "تھانہ"),
 "pharmacy": ("💊", "Pharmacy", "ফার্মেসি", "फ़ार्मेसी", "فارمیسی"), "fire station": ("🚒", "Fire station", "ফায়ার স্টেশন", "फ़ायर स्टेशन", "فائر اسٹیشن"),
 "embassy": ("🏛️", "Embassy", "দূতাবাস", "दूतावास", "سفارت خانہ"), "petrol station": ("⛽", "Petrol station", "পেট্রোল পাম্প", "पेट्रोल पंप", "پیٹرول پمپ"),
}
# city: "en|bn|hi|ur"
_ = lambda s: [tuple(c.split("|")) for c in s.split(";")]
C911 = _("Riyadh|রিয়াদ|रियाद|ریاض;Jeddah|জেদ্দা|जेद्दा|جدہ;Makkah|মক্কা|मक्का|مکہ;Taif|তায়েফ|ताइफ़|طائف;Madinah|মদিনা|मदीना|مدینہ;Yanbu|ইয়ানবু|यनबू|ینبع;Dammam|দাম্মাম|दम्माम|دمام;Khobar|খোবার|ख़ोबर|الخبر;Jubail|জুবাইল|जुबैल|الجبیل;Al Ahsa|আল আহসা|अल अहसा|الاحساء")
COLD = _("Abha|আবহা|अबहा|ابہا;Khamis Mushait|খামিস মুশাইত|ख़मीस मुशैत|خمیس مشیط;Tabuk|তাবুক|तबूक|تبوک;Buraidah|বুরাইদাহ|बुरैदा|بریدہ;Hail|হাইল|हाइल|حائل;Jazan|জাজান|जाज़ान|جازان;Najran|নাজরান|नजरान|نجران;Al Baha|আল বাহা|अल बाहा|الباحہ;Arar|আরার|अरार|عرعر;Sakaka|সাকাকা|सकाका|سکاکا")
# key: names, cities, main number (first) and the others, as (number, label)
D = [
 ("sa", ("Saudi Arabia", "সৌদি আরব", "सऊदी अरब", "سعودی عرب"), C911 + COLD, [("911", "all"), ("999", "police"), ("997", "amb_sa"), ("998", "fire_sa"), ("993", "traffic"), ("996", "road"), ("920000560", "najm"), ("937", "health_sa"), ("1919", "abuse_sa"), ("112", "nosim"), ("992", "jawazat"), ("940", "balady")]),
 ("ae", ("United Arab Emirates", "সংযুক্ত আরব আমিরাত", "संयुक्त अरब अमीरात", "متحدہ عرب امارات"), _("Dubai|দুবাই|दुबई|دبئی;Abu Dhabi|আবুধাবি|अबू धाबी|ابوظہبی;Sharjah|শারজাহ|शारजाह|شارجہ;Ajman|আজমান|अजमान|عجمان;Ras Al Khaimah|রাস আল খাইমাহ|रास अल ख़ैमा|راس الخیمہ;Fujairah|ফুজাইরাহ|फ़ुजैरा|فجیرہ;Umm Al Quwain|উম্ম আল কুয়াইন|उम्म अल क़ुवैन|ام القیوین;Al Ain|আল আইন|अल ऐन|العین"), [("999", "police"), ("998", "amb"), ("997", "fire"), ("996", "coast"), ("995", "sar"), ("991", "power"), ("901", "police2")]),
 ("qa", ("Qatar", "কাতার", "क़तर", "قطر"), _("Doha|দোহা|दोहा|دوحہ;Al Rayyan|আল রাইয়ান|अल रय्यान|الریان;Al Wakrah|আল ওয়াকরাহ|अल वकरा|الوکرہ;Al Khor|আল খোর|अल ख़ोर|الخور"), [("999", "all")]),
 ("kw", ("Kuwait", "কুয়েত", "कुवैत", "کویت"), _("Kuwait City|কুয়েত সিটি|कुवैत सिटी|کویت سٹی;Hawalli|হাওয়ালি|हवल्ली|حولی;Farwaniya|ফারওয়ানিয়া|फ़रवानिया|فروانیہ;Jahra|জাহরা|जहरा|جہراء;Ahmadi|আহমাদি|अहमदी|احمدی"), [("112", "all")]),
 ("om", ("Oman", "ওমান", "ओमान", "عمان"), _("Muscat|মাস্কাট|मस्कट|مسقط;Salalah|সালালাহ|सलालाह|صلالہ;Sohar|সোহার|सोहार|صحار;Nizwa|নিজওয়া|निज़वा|نزوی;Sur|সুর|सूर|صور"), [("9999", "all")]),
 ("bh", ("Bahrain", "বাহরাইন", "बहरीन", "بحرین"), _("Manama|মানামা|मनामा|منامہ;Muharraq|মুহাররাক|मुहर्रक़|محرق;Riffa|রিফা|रिफ़ा|رفاع;Hamad Town|হামাদ টাউন|हमद टाउन|حمد ٹاؤن"), [("999", "all")]),
 ("bd", ("Bangladesh", "বাংলাদেশ", "बांग्लादेश", "بنگلہ دیش"), _("Dhaka|ঢাকা|ढाका|ڈھاکہ;Chattogram|চট্টগ্রাম|चटगाँव|چٹاگانگ;Sylhet|সিলেট|सिलहट|سلہٹ;Khulna|খুলনা|खुलना|کھلنا;Rajshahi|রাজশাহী|राजशाही|راجشاہی;Barishal|বরিশাল|बरिशाल|باریسال;Rangpur|রংপুর|रंगपुर|رنگ پور;Mymensingh|ময়মনসিংহ|मैमनसिंह|میمن سنگھ;Cumilla|কুমিল্লা|कुमिल्ला|کومیلا;Noakhali|নোয়াখালী|नोआखाली|نواکھالی;Feni|ফেনী|फेनी|فینی;Gazipur|গাজীপুর|गाज़ीपुर|غازی پور;Narayanganj|নারায়ণগঞ্জ|नारायणगंज|نارائن گنج;Cox's Bazar|কক্সবাজার|कॉक्स बाज़ार|کاکس بازار"), [("999", "all"), ("109", "women_bd"), ("1098", "child"), ("16263", "health_bd"), ("333", "info"), ("16699", "legal"), ("106", "acc")]),
 ("in", ("India", "ভারত", "भारत", "بھارت"), _("Delhi|দিল্লি|दिल्ली|دہلی;Mumbai|মুম্বাই|मुंबई|ممبئی;Kolkata|কলকাতা|कोलकाता|کولکاتا;Chennai|চেন্নাই|चेन्नई|چنئی;Bengaluru|বেঙ্গালুরু|बेंगलुरु|بنگلورو;Hyderabad|হায়দরাবাদ|हैदराबाद|حیدرآباد;Lucknow|লখনউ|लखनऊ|لکھنؤ;Patna|পাটনা|पटना|پٹنہ;Kerala|কেরালা|केरल|کیرالہ"), [("112", "all"), ("100", "police"), ("101", "fire"), ("108", "amb_most"), ("102", "amb_mother"), ("181", "women"), ("1098", "child")]),
 ("pk", ("Pakistan", "পাকিস্তান", "पाकिस्तान", "پاکستان"), _("Karachi|করাচি|कराची|کراچی;Lahore|লাহোর|लाहौर|لاہور;Islamabad|ইসলামাবাদ|इस्लामाबाद|اسلام آباد;Rawalpindi|রাওয়ালপিন্ডি|रावलपिंडी|راولپنڈی;Faisalabad|ফয়সালাবাদ|फ़ैसलाबाद|فیصل آباد;Peshawar|পেশোয়ার|पेशावर|پشاور;Multan|মুলতান|मुल्तान|ملتان;Quetta|কোয়েটা|क्वेटा|کوئٹہ"), [("15", "police"), ("1122", "rescue1122"), ("115", "edhi"), ("16", "fire")]),
 ("np", ("Nepal", "নেপাল", "नेपाल", "نیپال"), _("Kathmandu|কাঠমান্ডু|काठमांडू|کھٹمنڈو;Pokhara|পোখারা|पोखरा|پوکھرا;Lalitpur|ললিতপুর|ललितपुर|للت پور"), [("100", "police"), ("102", "amb"), ("101", "fire")]),
 ("lk", ("Sri Lanka", "শ্রীলঙ্কা", "श्रीलंका", "سری لنکا"), _("Colombo|কলম্বো|कोलंबो|کولمبو;Kandy|ক্যান্ডি|कैंडी|کینڈی;Galle|গল|गॉल|گال"), [("119", "police"), ("1990", "amb"), ("110", "fire")]),
 ("my", ("Malaysia", "মালয়েশিয়া", "मलेशिया", "ملائیشیا"), _("Kuala Lumpur|কুয়ালালামপুর|कुआलालंपुर|کوالالمپور;Johor Bahru|জোহর বাহরু|जोहोर बाहरू|جوہر بارو;Penang|পেনাং|पेनांग|پینانگ"), [("999", "all"), ("112", "mobile")]),
 ("eg", ("Egypt", "মিশর", "मिस्र", "مصر"), _("Cairo|কায়রো|क़ाहिरा|قاہرہ;Alexandria|আলেকজান্দ্রিয়া|अलेक्ज़ेंड्रिया|اسکندریہ;Giza|গিজা|गीज़ा|جیزہ"), [("122", "police"), ("123", "amb"), ("180", "fire")]),
 ("jo", ("Jordan", "জর্ডান", "जॉर्डन", "اردن"), _("Amman|আম্মান|अम्मान|عمّان;Irbid|ইরবিদ|इरबिद|اربد;Zarqa|জারকা|ज़रक़ा|زرقاء;Aqaba|আকাবা|अक़ाबा|عقبہ"), [("911", "all")]),
 ("tr", ("Turkey", "তুরস্ক", "तुर्की", "ترکی"), _("Istanbul|ইস্তাম্বুল|इस्तांबुल|استنبول;Ankara|আঙ্কারা|अंकारा|انقرہ;Izmir|ইজমির|इज़मिर|ازمیر;Antalya|আন্তালিয়া|अंताल्या|انطالیہ"), [("112", "all")]),
 ("gb", ("United Kingdom", "যুক্তরাজ্য", "यूनाइटेड किंगडम", "برطانیہ"), _("London|লন্ডন|लंदन|لندن;Manchester|ম্যানচেস্টার|मैनचेस्टर|مانچسٹر;Birmingham|বার্মিংহাম|बर्मिंघम|برمنگھم;Glasgow|গ্লাসগো|ग्लासगो|گلاسگو"), [("999", "all"), ("111", "nhs"), ("101", "police2")]),
 ("us", ("United States", "যুক্তরাষ্ট্র", "अमेरिका", "امریکہ"), _("New York|নিউ ইয়র্ক|न्यूयॉर्क|نیویارک;Los Angeles|লস অ্যাঞ্জেলেস|लॉस एंजेलिस|لاس اینجلس;Chicago|শিকাগো|शिकागो|شکاگو;Houston|হিউস্টন|ह्यूस्टन|ہیوسٹن;Dallas|ডালাস|डलास|ڈیلس"), [("911", "all"), ("988", "crisis")]),
]
TX = {l: {"emn_title": X["short"][i], "emn_desc": X["desc"][i]} for l, i in LI.items()}

JS = r"""var $=function(i){return document.getElementById(i)},K='iq-em',TZ={'Asia/Riyadh':'sa','Asia/Dubai':'ae','Asia/Qatar':'qa','Asia/Kuwait':'kw','Asia/Muscat':'om','Asia/Bahrain':'bh','Asia/Dhaka':'bd','Asia/Kolkata':'in','Asia/Calcutta':'in','Asia/Karachi':'pk','Asia/Kathmandu':'np','Asia/Katmandu':'np','Asia/Colombo':'lk','Asia/Kuala_Lumpur':'my','Africa/Cairo':'eg','Asia/Amman':'jo','Europe/Istanbul':'tr','Europe/London':'gb'},here=null;
function by(k){return D.filter(function(d){return d.k===k})[0]}
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return '&#'+c.charCodeAt(0)+';'})}
function cities(d){$('city').innerHTML=d.c.map(function(c,i){return '<option value="'+esc(c[0])+'">'+esc(c[1])+'</option>'}).join('')}
function row(x){return '<a class="emrow" href="tel:'+x[0]+'"><span class="i">'+x[1]+'</span><span class="t"><b>'+esc(x[2])+'</b><small>'+esc(T.tap)+'</small></span><b class="n" dir="ltr">'+x[0]+'</b></a>'}
function draw(){var d=by($('country').value),L=d.n.slice(),old=d.k==='sa'&&OLD.indexOf($('city').value)>-1;
 if(old)L=L.filter(function(x){return x[0]!=='911'});
 var m=L.shift();$('main').href='tel:'+m[0];$('mn').textContent=m[0];$('mt').textContent=m[2];$('cn').hidden=!old;$('list').innerHTML=L.map(row).join('');
 try{localStorage.setItem(K,JSON.stringify({c:d.k,t:$('city').value}))}catch(_){}}
function locate(cb){if(here)return cb(here);if(!navigator.geolocation){$('ln').textContent=T.noloc;return cb(null)}
 $('ln').textContent=T.finding;var done=false,end=function(p){if(done)return;done=true;here=p;$('ln').textContent=p?'✓ '+p:T.noloc;cb(p)};
 setTimeout(function(){end(null)},10000);
 navigator.geolocation.getCurrentPosition(function(p){end(p.coords.latitude.toFixed(5)+','+p.coords.longitude.toFixed(5))},function(){end(null)},{enableHighAccuracy:true,timeout:9000,maximumAge:60000})}
function place(){var d=by($('country').value);return $('city').value+', '+d.en}
$('near').addEventListener('click',function(ev){var a=ev.target.closest('a');if(!a)return;ev.preventDefault();var q=a.getAttribute('data-q');
 locate(function(p){location.href='https://www.google.com/maps/search/'+(p?encodeURIComponent(q)+'/@'+p+',15z':encodeURIComponent(q+' near '+place()))})});
$('share').addEventListener('click',function(){locate(function(p){location.href='https://wa.me/?text='+encodeURIComponent(T.msg+' '+(p?'https://maps.google.com/?q='+p:place()))})});
$('country').addEventListener('change',function(){cities(by(this.value));draw()});$('city').addEventListener('change',draw);
var s=null;try{s=JSON.parse(localStorage.getItem(K)||'null')}catch(_){}
var z='';try{z=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(_){}
var k=s&&by(s.c)?s.c:TZ[z]||'sa';$('country').value=k;cities(by(k));if(s&&s.t&&by(k).c.some(function(c){return c[0]===s.t}))$('city').value=s.t;draw();"""


def build_emergency(t, lang, base, pages, layout, e, write):
    i = LI[lang]; x = {k: v[i] for k, v in X.items()}
    lab = lambda k: S[k][i + 1]
    data = [{"k": k, "en": n[0], "c": [[c[0], c[i]] for c in cs], "n": [[num, S[s][0], lab(s)] for num, s in nums]} for k, n, cs, nums in D]
    sa = D[0]
    row = lambda num, s: (f'<a class="emrow" href="tel:{num}"><span class="i">{S[s][0]}</span><span class="t"><b>{e(lab(s))}</b><small>{e(x["tap"])}</small></span><b class="n" dir="ltr">{num}</b></a>')
    countries = "".join(f'<option value="{k}">{e(n[i])}</option>' for k, n, _c, _n in D)
    cities = "".join(f'<option value="{e(c[0])}">{e(c[i])}</option>' for c in sa[2])
    near = "".join(f'<a href="https://www.google.com/maps/search/{q.replace(" ", "+")}" data-q="{q}"><span>{v[0]}</span>{e(v[i + 1])}</a>' for q, v in P5.items())
    js = (f'var D={json.dumps(data, ensure_ascii=False, separators=(",", ":"))},OLD={json.dumps([c[0] for c in COLD])},'
          f'T={json.dumps({k: x[k] for k in ("tap", "finding", "noloc", "msg")}, ensure_ascii=False)};{JS}').replace("</", "<\\/")
    body = f"""<div class="wrap"><div class="page emp"><h1>🆘 {e(x['title'])}</h1>
<div class="empick"><label>{e(x['country'])}<select id="country">{countries}</select></label><label>{e(x['city'])}<select id="city">{cities}</select></label></div>
<a class="embig" id="main" href="tel:911"><b class="n" id="mn" dir="ltr">911</b><span id="mt">{e(lab('all'))}</span><span class="c">📞 {e(x['call'])}</span></a>
<p class="emnote" id="cn" hidden>{e(x['note_sa'])}</p>
<div class="emlist" id="list">{"".join(row(n, s) for n, s in sa[3][1:])}</div>
<h2>{e(x['near'])}</h2><div class="emnear" id="near">{near}</div>
<button class="emshare" type="button" id="share">📍 {e(x['share'])}</button><p class="meta" id="ln" role="status">{e(x['loc'])}</p>
<h2>{e(x['when'])}</h2><ol class="emtips">{"".join(f"<li>{e(s)}</li>" for s in x['tips'])}</ol>
<p class="meta">{e(x['checked'].replace('{d}', CHECKED[i]))}</p>
<p><a href="/{lang}/guides/emergency-what-to-do/">🚨 {e(x['guide'])} →</a><br><a href="/{lang}/guides/helplines-directory/">☎️ {e(x['dir'])} →</a></p>
</div></div><script>(function(){{{js}}})();</script>"""
    write(base / "tools" / SLUG / "index.html", layout(t, lang, x["title"], body, f"tools/{SLUG}/", "tools", x["desc"]))
    pages.append(f"tools/{SLUG}/")
