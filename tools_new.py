"""Batch 3 tools for Iqamly: CV maker, visa/iqama cost calculator, zakat calculator.
Imported by build.py: build_new_tools(t, lang, base, pages, layout, e, write)."""
import json

TX = {
 "bn": {
  "cv_title": "ফ্রি সিভি (CV) বানান: সৌদি চাকরির জন্য ইংরেজি সিভি", "cv_desc": "ফোনেই কয়েক মিনিটে ইংরেজি সিভি বানান, তারপর PDF করে সেভ বা শেয়ার করুন। কোনো অ্যাকাউন্ট লাগে না, তথ্য আপনার ফোনেই থাকে।",
  "cv_seo": "ফ্রি সিভি মেকার: সৌদি আরবে চাকরির জন্য ইংরেজি CV বানান, PDF ডাউনলোড",
  "cv_intro": "ঘরগুলো ইংরেজিতে পূরণ করুন। নিচে সাথে সাথে সিভি তৈরি হবে। শেষে \"PDF সেভ করুন\" চাপুন।",
  "cv_priv": "আপনার তথ্য শুধু এই ফোনে থাকে, কোথাও পাঠানো হয় না। সিভিতে পাসপোর্ট বা ইকামা নম্বর দেবেন না।",
  "cv_s_me": "১. আপনার তথ্য", "cv_s_job": "২. কাজের অভিজ্ঞতা", "cv_s_edu": "৩. পড়াশোনা ও ট্রেনিং", "cv_s_more": "৪. দক্ষতা ও ভাষা",
  "cv_name": "পুরো নাম (পাসপোর্টের মতো)", "cv_role": "কোন কাজ চান (যেমন Electrician, Driver)", "cv_phone": "মোবাইল নম্বর", "cv_email": "ইমেইল (ঐচ্ছিক)",
  "cv_nat": "দেশ (Nationality)", "cv_city": "এখন কোন শহরে আছেন", "cv_iqama": "ইকামা ট্রান্সফার করা যাবে (Transferable iqama)", "cv_lic": "সৌদি ড্রাইভিং লাইসেন্স আছে",
  "cv_sum": "নিজের সম্পর্কে ২-৩ লাইন (ঐচ্ছিক)", "cv_sum_ph": "e.g. Electrician with 6 years of experience in Saudi Arabia, safe and on time.",
  "cv_jt": "পদ", "cv_jc": "কোম্পানি", "cv_jp": "দেশ / শহর", "cv_jf": "শুরু (যেমন 2019)", "cv_jto": "শেষ (এখনো করলে Present)", "cv_jd": "কী কাজ করতেন (প্রতি লাইনে একটা)",
  "cv_et": "ডিগ্রি / কোর্স", "cv_ei": "প্রতিষ্ঠান", "cv_ey": "সাল",
  "cv_skills": "দক্ষতা (কমা দিয়ে লিখুন)", "cv_skills_ph": "e.g. Wiring, Panel board, AC repair, MS Office", "cv_langs": "ভাষা (কমা দিয়ে লিখুন)", "cv_langs_ph": "Bengali, English, Arabic (basic), Hindi",
  "cv_add_job": "+ আরেকটা চাকরি যোগ করুন", "cv_add_edu": "+ আরেকটা যোগ করুন", "cv_del": "মুছুন",
  "cv_print": "🖨️ PDF সেভ করুন", "cv_copy": "📋 টেক্সট কপি (WhatsApp)", "cv_copied": "কপি হয়েছে", "cv_clear": "সব মুছে নতুন করুন", "cv_sure": "সব তথ্য মুছে যাবে। নিশ্চিত?",
  "cv_prev": "আপনার সিভি", "cv_tip": "PDF সেভ করতে: \"PDF সেভ করুন\" চাপার পর প্রিন্টারের জায়গায় \"Save as PDF\" বেছে নিন।",
  "cv_more": "সিভি লেখার টিপস আর অনলাইনে আবেদন",
  "vc_title": "ইকামা, লেভি ও এক্সিট রি-এন্ট্রি খরচ হিসাব", "vc_desc": "ইকামা নবায়ন, লেভি (মাক্তাব আমল), ফ্যামিলি ফি আর এক্সিট রি-এন্ট্রি ভিসায় মোট কত রিয়াল লাগবে, আর আইন অনুযায়ী কোনটা কোম্পানির খরচ, এক নজরে দেখুন।",
  "vc_seo": "ইকামা নবায়ন খরচ কত? লেভি, ফ্যামিলি ফি, এক্সিট রি-এন্ট্রি ভিসার খরচ হিসাব",
  "vc_intro": "নিচের ঘরগুলো বেছে নিন। মোট খরচ আর কে দেবে, সেটা সাথে সাথে দেখাবে।",
  "vc_months": "ইকামা কত মাসের জন্য নবায়ন", "vc_none": "নবায়ন নয়", "vc_m": "মাস",
  "vc_levy": "কোম্পানিতে বিদেশি কর্মী বেশি না সৌদি বেশি?", "vc_levy8": "বিদেশি বেশি: লেভি মাসে ৮০০ রিয়াল", "vc_levy7": "সৌদি বেশি বা সমান: লেভি মাসে ৭০০ রিয়াল",
  "vc_dep": "সাথে কতজন ফ্যামিলি (ডিপেন্ডেন্ট) আছে", "vc_er": "এক্সিট রি-এন্ট্রি ভিসা", "vc_er0": "লাগবে না", "vc_er1": "সিঙ্গেল (একবার যাওয়া-আসা)", "vc_er2": "মাল্টিপল (বারবার যাওয়া-আসা)",
  "vc_erm": "ভিসা কত মাসের", "vc_erf": "ফ্যামিলির কতজন সাথে যাবে",
  "vc_tot": "মোট খরচ", "vc_emp": "কোম্পানির খরচ (আইন অনুযায়ী)", "vc_you": "আপনার খরচ",
  "vc_r_iq": "ইকামা ফি", "vc_r_levy": "লেভি (মাক্তাব আমল)", "vc_r_dep": "ফ্যামিলি ফি (ডিপেন্ডেন্ট ফি)", "vc_r_er": "আপনার এক্সিট রি-এন্ট্রি", "vc_r_erf": "ফ্যামিলির এক্সিট রি-এন্ট্রি",
  "vc_law": "সৌদি শ্রম আইনে ইকামা, ওয়ার্ক পারমিট (লেভি), এক্সিট রি-এন্ট্রি আর পেশা পরিবর্তনের খরচ কোম্পানির দেওয়ার কথা। বেতন থেকে লেভি কেটে নেওয়া বেআইনি। ফ্যামিলির ফি সাধারণত আপনাকেই দিতে হয়।",
  "vc_late": "দেরিতে ইকামা নবায়ন করলে জরিমানা: প্রথমবার ৫০০ রিয়াল, দ্বিতীয়বার ১,০০০ রিয়াল, তৃতীয়বার দেশে ফেরত পাঠানো হতে পারে।",
  "vc_out": "দেশের বাইরে থেকে ভিসা বাড়ালে মাসপ্রতি বেশি লাগে: সিঙ্গেলে ২০০, মাল্টিপলে ৪০০ রিয়াল।",
  "vc_note": "এই হিসাব প্রকাশিত সরকারি ফি থেকে করা, শুধু ধারণার জন্য। ফি বদলাতে পারে। Absher বা Qiwa-তে পেমেন্টের সময় যে অঙ্ক দেখায় সেটাই চূড়ান্ত। কোম্পানি খরচ না দিলে বা বেতন থেকে কাটলে Qiwa-র Wady সেবায় অভিযোগ করতে পারেন।",
  "vc_more": "শ্রমিকের অধিকার: প্রশ্ন ও উত্তর", "vc_pay": "ইকামা নবায়ন ফি কীভাবে দেবেন", "vc_payd": "ফ্যামিলি ফি কীভাবে দেবেন",
  "zk_title": "যাকাত হিসাব (রিয়ালে)", "zk_desc": "নগদ টাকা, ব্যাংক, সোনা, রুপা আর ব্যবসার মাল মিলিয়ে আপনার ওপর যাকাত ফরজ কিনা আর কত দিতে হবে, আজকের সোনা-রুপার দাম দিয়ে হিসাব করুন।",
  "zk_seo": "যাকাত ক্যালকুলেটর: সোনা, রুপা, টাকার যাকাত কত দিতে হবে (সৌদি রিয়াল)",
  "zk_intro": "যা আছে রিয়ালে লিখুন (না থাকলে খালি রাখুন)। সোনা-রুপার আজকের দাম নিজে থেকে বসে যাবে, চাইলে বদলাতে পারেন।",
  "zk_s_cash": "টাকা-পয়সা", "zk_cash": "হাতে নগদ (SAR)", "zk_bank": "ব্যাংক ও ওয়ালেটে (SAR)", "zk_home": "দেশে জমা রাখা টাকা, রিয়ালে (SAR)", "zk_recv": "অন্যের কাছে পাওনা, যা ফেরত পাবেন (SAR)", "zk_goods": "ব্যবসার মাল, বিক্রির দামে (SAR)",
  "zk_s_gold": "সোনা ও রুপা (গ্রাম)", "zk_g": "ক্যারেট সোনা (গ্রাম)", "zk_ag": "রুপা (গ্রাম)", "zk_pg": "২৪ ক্যারেট সোনার দাম, প্রতি গ্রাম (SAR)", "zk_pa": "রুপার দাম, প্রতি গ্রাম (SAR)",
  "zk_s_debt": "বাদ যাবে", "zk_debt": "এখন শোধ করতে হবে এমন ঋণ (SAR)",
  "zk_nis": "নিসাব কোনটা ধরবেন", "zk_nis_ag": "রুপা (৫৯৫ গ্রাম), বেশি মানুষ যাকাত দেন", "zk_nis_au": "সোনা (৮৫ গ্রাম)",
  "zk_net": "যাকাতযোগ্য মোট সম্পদ", "zk_nisab": "নিসাব", "zk_due": "যাকাত দিতে হবে (২.৫%)", "zk_no": "আপনার সম্পদ নিসাবের কম, এ বছর যাকাত ফরজ নয়।", "zk_bdt": "টাকায় প্রায়",
  "zk_live": "আজকের দাম বসানো হয়েছে", "zk_off": "আজকের দাম আনা যায়নি, দাম নিজে লিখুন।",
  "zk_rules": "মনে রাখুন: নিসাব পরিমাণ সম্পদ পুরো এক চান্দ্র বছর (হিজরি বছর) হাতে থাকলে তবেই যাকাত ফরজ হয়। ব্যবহারের গয়নায় যাকাত লাগবে কিনা, আর নিসাব সোনা না রুপা ধরবেন, এ নিয়ে আলেমদের মত আলাদা। নিশ্চিত হতে আপনার এলাকার আলেমকে জিজ্ঞেস করুন।",
  "zk_note": "এই হিসাব শুধু সাহায্যের জন্য। সোনা-রুপার দাম আন্তর্জাতিক বাজার থেকে নেওয়া, দোকানের দাম আলাদা হতে পারে। আপনার তথ্য কোথাও পাঠানো হয় না।",
  "zk_rate": "আজকের টাকার রেট ও সোনার দাম",
 },
 "en": {
  "cv_title": "Free CV maker for Saudi jobs", "cv_desc": "Make an English CV on your phone in a few minutes, then save it as PDF or share it. No account needed, and your details stay on your phone.",
  "cv_seo": "Free CV maker for jobs in Saudi Arabia: English CV, PDF download",
  "cv_intro": "Fill in the boxes in English. Your CV appears below as you type. When you finish, tap \"Save as PDF\".",
  "cv_priv": "Your details stay only on this phone and are never sent anywhere. Do not put your passport or iqama number on a CV.",
  "cv_s_me": "1. About you", "cv_s_job": "2. Work experience", "cv_s_edu": "3. Education and training", "cv_s_more": "4. Skills and languages",
  "cv_name": "Full name (as in passport)", "cv_role": "Job you want (e.g. Electrician, Driver)", "cv_phone": "Mobile number", "cv_email": "Email (optional)",
  "cv_nat": "Nationality", "cv_city": "City you live in now", "cv_iqama": "Transferable iqama", "cv_lic": "I have a Saudi driving licence",
  "cv_sum": "2-3 lines about you (optional)", "cv_sum_ph": "e.g. Electrician with 6 years of experience in Saudi Arabia, safe and on time.",
  "cv_jt": "Job title", "cv_jc": "Company", "cv_jp": "Country / city", "cv_jf": "From (e.g. 2019)", "cv_jto": "To (or Present)", "cv_jd": "What you did (one per line)",
  "cv_et": "Degree / course", "cv_ei": "Institute", "cv_ey": "Year",
  "cv_skills": "Skills (separate with commas)", "cv_skills_ph": "e.g. Wiring, Panel board, AC repair, MS Office", "cv_langs": "Languages (separate with commas)", "cv_langs_ph": "Bengali, English, Arabic (basic), Hindi",
  "cv_add_job": "+ Add another job", "cv_add_edu": "+ Add another", "cv_del": "Remove",
  "cv_print": "🖨️ Save as PDF", "cv_copy": "📋 Copy text (WhatsApp)", "cv_copied": "Copied", "cv_clear": "Clear all and start again", "cv_sure": "All your details will be deleted. Are you sure?",
  "cv_prev": "Your CV", "cv_tip": "To save a PDF: tap \"Save as PDF\", then choose \"Save as PDF\" as the printer.",
  "cv_more": "CV tips and applying online",
  "vc_title": "Iqama, levy and exit re-entry cost calculator", "vc_desc": "See how many riyals the iqama renewal, levy (work permit fee), dependent fee and exit re-entry visa cost in total, and which of them the employer must pay by law.",
  "vc_seo": "How much does iqama renewal cost? Levy, dependent fee and exit re-entry visa calculator",
  "vc_intro": "Choose the options below. The total and who pays it show at once.",
  "vc_months": "Renew iqama for how many months", "vc_none": "No renewal", "vc_m": "months",
  "vc_levy": "Does the company have more expats or more Saudis?", "vc_levy8": "More expats: levy SAR 800 a month", "vc_levy7": "Saudis equal or more: levy SAR 700 a month",
  "vc_dep": "How many dependents (family) live with you", "vc_er": "Exit re-entry visa", "vc_er0": "Not needed", "vc_er1": "Single (one trip)", "vc_er2": "Multiple (many trips)",
  "vc_erm": "Visa for how many months", "vc_erf": "How many family members travel with you",
  "vc_tot": "Total cost", "vc_emp": "Employer's cost (by law)", "vc_you": "Your cost",
  "vc_r_iq": "Iqama fee", "vc_r_levy": "Levy (work permit fee)", "vc_r_dep": "Dependent fee", "vc_r_er": "Your exit re-entry", "vc_r_erf": "Family exit re-entry",
  "vc_law": "Under Saudi labour law the employer pays for the iqama, the work permit (levy), exit re-entry and profession change. Deducting the levy from salary is illegal. The dependent fee is usually yours to pay.",
  "vc_late": "Late iqama renewal fines: SAR 500 the first time, SAR 1,000 the second time, and deportation is possible the third time.",
  "vc_out": "Extending the visa from outside Saudi Arabia costs more per month: SAR 200 for single, SAR 400 for multiple.",
  "vc_note": "This estimate uses published government fees and is only a guide. Fees can change. The amount Absher or Qiwa shows when you pay is final. If your employer does not pay or deducts it from salary, you can complain through Qiwa's Wady service.",
  "vc_more": "Worker rights: questions and answers", "vc_pay": "How to pay the iqama renewal fee", "vc_payd": "How to pay the dependent fee",
  "zk_title": "Zakat calculator (in riyals)", "zk_desc": "Add up cash, bank, gold, silver and business goods to see whether zakat is due and how much, using today's gold and silver prices.",
  "zk_seo": "Zakat calculator: zakat on gold, silver and money in Saudi riyals",
  "zk_intro": "Enter what you have in riyals (leave a box empty if none). Today's gold and silver prices fill in by themselves, and you can change them.",
  "zk_s_cash": "Money", "zk_cash": "Cash in hand (SAR)", "zk_bank": "In bank and wallets (SAR)", "zk_home": "Savings back home, in riyals (SAR)", "zk_recv": "Money others owe you that you will get back (SAR)", "zk_goods": "Business goods, at selling price (SAR)",
  "zk_s_gold": "Gold and silver (grams)", "zk_g": "carat gold (grams)", "zk_ag": "Silver (grams)", "zk_pg": "24 carat gold price per gram (SAR)", "zk_pa": "Silver price per gram (SAR)",
  "zk_s_debt": "Take away", "zk_debt": "Debts you must pay now (SAR)",
  "zk_nis": "Which nisab to use", "zk_nis_ag": "Silver (595 g), more people pay zakat", "zk_nis_au": "Gold (85 g)",
  "zk_net": "Total zakatable wealth", "zk_nisab": "Nisab", "zk_due": "Zakat due (2.5%)", "zk_no": "Your wealth is below the nisab, so zakat is not due this year.", "zk_bdt": "About, in taka",
  "zk_live": "Today's prices filled in", "zk_off": "Could not get today's prices. Please type them in.",
  "zk_rules": "Remember: zakat is due only when wealth at or above the nisab has been held for one full lunar (Hijri) year. Scholars differ on zakat on jewellery you wear, and on whether to use the gold or silver nisab. Ask a local scholar to be sure.",
  "zk_note": "This calculator is only a help. Gold and silver prices come from the international market, and shop prices can differ. Your details are not sent anywhere.",
  "zk_rate": "Today's money rates and gold price",
 },
}

NEW_TOOLS = [("cv-maker", "📝", "cv_title", "cv_desc"), ("visa-iqama-cost", "🧾", "vc_title", "vc_desc"), ("zakat", "🤲", "zk_title", "zk_desc")]

CV_JS = r"""var T=__T__,$=function(i){return document.getElementById(i)},K='iq-cv';
var D={me:{},jobs:[{}],edu:[{}]};try{var s=JSON.parse(localStorage.getItem(K)||'null');if(s&&s.me)D=s;}catch(_){}
if(!D.jobs.length)D.jobs=[{}];if(!D.edu.length)D.edu=[{}];
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return '&#'+c.charCodeAt(0)+';'})}
function v(x){return String(x==null?'':x).trim()}
function save(){try{localStorage.setItem(K,JSON.stringify(D))}catch(_){}}
function fld(k,lab,o,ph,ta){return '<label>'+lab+(ta?'<textarea rows="3" data-k="'+k+'" placeholder="'+esc(ph||'')+'">'+esc(o[k])+'</textarea>':'<input data-k="'+k+'" value="'+esc(o[k])+'" placeholder="'+esc(ph||'')+'">')+'</label>'}
function rows(list,id,f){$(id).innerHTML=list.map(function(o,i){return '<div class="cvbox" data-i="'+i+'">'+f(o)+(list.length>1?'<button type="button" class="btn cvdel" data-i="'+i+'">'+T.cv_del+'</button>':'')+'</div>'}).join('');
 [].forEach.call($(id).querySelectorAll('[data-k]'),function(el){el.addEventListener('input',function(){list[+el.closest('.cvbox').dataset.i][el.dataset.k]=el.value;save();draw();})});
 [].forEach.call($(id).querySelectorAll('.cvdel'),function(b){b.onclick=function(){list.splice(+b.dataset.i,1);save();build();}})}
function build(){rows(D.jobs,'jobs',function(o){return fld('t',T.cv_jt,o)+fld('c',T.cv_jc,o)+fld('p',T.cv_jp,o)+'<div class="cv2">'+fld('f',T.cv_jf,o)+fld('to',T.cv_jto,o)+'</div>'+fld('d',T.cv_jd,o,'',1)});
 rows(D.edu,'edu',function(o){return fld('t',T.cv_et,o)+fld('i',T.cv_ei,o)+fld('y',T.cv_ey,o)});draw();}
function list(s){return v(s).split(/\s*,\s*/).filter(Boolean)}
function lines(s){return v(s).split(/\n+/).map(function(x){return x.replace(/^[\-\u2022*]\s*/,'').trim()}).filter(Boolean)}
function draw(){var m=D.me,h='',txt=[];
 h+='<h2>'+esc(v(m.name)||'Your Name')+'</h2>'+(v(m.role)?'<p class="cvrole">'+esc(m.role)+'</p>':'');
 var c=[v(m.phone),v(m.email),v(m.city)].filter(Boolean);if(c.length)h+='<p class="cvc">'+c.map(esc).join(' | ')+'</p>';
 txt.push((v(m.name)||'').toUpperCase());if(v(m.role))txt.push(m.role);if(c.length)txt.push(c.join(' | '));
 var pd=[];if(v(m.nat))pd.push(['Nationality',m.nat]);if(m.iq)pd.push(['Iqama','Transferable']);if(m.lic)pd.push(['Driving licence','Saudi licence (valid)']);
 if(pd.length){h+='<h3>Personal details</h3><table>'+pd.map(function(r){return '<tr><td>'+r[0]+'</td><td>'+esc(r[1])+'</td></tr>'}).join('')+'</table>';txt.push('');pd.forEach(function(r){txt.push(r[0]+': '+r[1])});}
 if(v(m.sum)){h+='<h3>Profile</h3><p>'+esc(m.sum)+'</p>';txt.push('','PROFILE',v(m.sum));}
 var J=D.jobs.filter(function(o){return v(o.t)||v(o.c)});
 if(J.length){h+='<h3>Work experience</h3>';txt.push('','WORK EXPERIENCE');J.forEach(function(o){var d=[v(o.f),v(o.to)].filter(Boolean).join(' - '),at=[v(o.c),v(o.p)].filter(Boolean).join(', ');
  h+='<div class="cvjob"><p><b>'+esc(o.t)+'</b>'+(d?'<span>'+esc(d)+'</span>':'')+'</p>'+(at?'<p class="cvat">'+esc(at)+'</p>':'');
  var L=lines(o.d);if(L.length)h+='<ul>'+L.map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ul>';h+='</div>';
  txt.push(v(o.t)+(at?', '+at:'')+(d?' ('+d+')':''));L.forEach(function(x){txt.push('- '+x)});});}
 var S=list(m.skills);if(S.length){h+='<h3>Skills</h3><ul class="cvtags">'+S.map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ul>';txt.push('','SKILLS',S.join(', '));}
 var E=D.edu.filter(function(o){return v(o.t)||v(o.i)});
 if(E.length){h+='<h3>Education and training</h3>';txt.push('','EDUCATION');E.forEach(function(o){var r=[v(o.t),v(o.i),v(o.y)].filter(Boolean).join(', ');h+='<p>'+esc(r)+'</p>';txt.push(r);});}
 var G=list(m.langs);if(G.length){h+='<h3>Languages</h3><p>'+esc(G.join(', '))+'</p>';txt.push('','LANGUAGES',G.join(', '));}
 $('cvdoc').innerHTML=h;$('cvdoc').dataset.txt=txt.join('\n');}
[].forEach.call(document.querySelectorAll('#me [data-k]'),function(el){var k=el.dataset.k;if(el.type==='checkbox')el.checked=!!D.me[k];else el.value=D.me[k]||'';
 el.addEventListener('input',function(){D.me[k]=el.type==='checkbox'?el.checked:el.value;save();draw();});el.addEventListener('change',function(){D.me[k]=el.type==='checkbox'?el.checked:el.value;save();draw();});});
$('addjob').onclick=function(){D.jobs.push({});save();build();};$('addedu').onclick=function(){D.edu.push({});save();build();};
$('pr').onclick=function(){window.print();};
$('cp').onclick=function(){var t=$('cvdoc').dataset.txt||'';function ok(){$('cp').textContent=T.cv_copied+' ✓';setTimeout(function(){$('cp').textContent=T.cv_copy},1500)}
 if(navigator.clipboard)navigator.clipboard.writeText(t).then(ok).catch(function(){});else{var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');ok()}catch(_){}a.remove();}};
$('clr').onclick=function(){if(!confirm(T.cv_sure))return;D={me:{},jobs:[{}],edu:[{}]};try{localStorage.removeItem(K)}catch(_){}
 [].forEach.call(document.querySelectorAll('#me [data-k]'),function(el){if(el.type==='checkbox')el.checked=false;else el.value='';});build();};
build();"""

VC_JS = r"""var T=__T__,$=function(i){return document.getElementById(i)};
function fee(type,m){if(type==1)return 200+Math.max(0,m-2)*100;if(type==2)return 500+Math.max(0,m-3)*200;return 0}
function calc(){var m=+$('mo').value,lv=+$('lv').value,dp=Math.max(0,Math.floor(+$('dp').value||0)),er=+$('er').value,em=Math.max(1,Math.floor(+$('em').value||1)),ef=Math.max(0,Math.floor(+$('ef').value||0));
 $('erbox').style.display=er?'':'none';
 var iq=Math.round(650*m/12),levy=lv*m,dep=400*dp*m,e1=fee(er,em),e2=e1*ef,emp=iq+levy+e1,you=dep+e2,R=[];
 if(iq)R.push([T.vc_r_iq,iq,0]);if(levy)R.push([T.vc_r_levy,levy,0]);if(e1)R.push([T.vc_r_er,e1,0]);if(dep)R.push([T.vc_r_dep,dep,1]);if(e2)R.push([T.vc_r_erf,e2,1]);
 var o=$('out');o.style.display='block';
 o.innerHTML='<div>'+T.vc_tot+'</div><div class="big">'+NF.format(emp+you)+' SAR</div>'+
  (R.length?'<table class="rrt">'+R.map(function(r){return '<tr><td>'+r[0]+'</td><td><b>'+NF.format(r[1])+'</b></td><td><small>'+(r[2]?T.vc_you:T.vc_emp)+'</small></td></tr>'}).join('')+'</table>':'')+
  '<div class="vcsplit"><div><small>'+T.vc_emp+'</small><b>'+NF.format(emp)+' SAR</b></div><div><small>'+T.vc_you+'</small><b>'+NF.format(you)+' SAR</b></div></div>';}
['mo','lv','dp','er','em','ef'].forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc)});calc();"""

ZK_JS = r"""var T=__T__,$=function(i){return document.getElementById(i)},F=['cash','bank','home','recv','goods','g24','g22','g21','g18','ag','debt'],K='iq-zakat',BD=0;
function n(i){var x=parseFloat($(i).value);return x>0?x:0}
var s={};try{s=JSON.parse(localStorage.getItem(K)||'{}')}catch(_){}
F.forEach(function(i){if(s[i])$(i).value=s[i]});if(s.nis)$('nis').value=s.nis;
function calc(){var o={};F.forEach(function(i){o[i]=$(i).value});o.nis=$('nis').value;try{localStorage.setItem(K,JSON.stringify(o))}catch(_){}
 var pg=n('pg'),pa=n('pa'),gold=(n('g24')+n('g22')*22/24+n('g21')*21/24+n('g18')*18/24)*pg,silv=n('ag')*pa;
 var net=n('cash')+n('bank')+n('home')+n('recv')+n('goods')+gold+silv-n('debt'),nis=$('nis').value==='au'?85*pg:595*pa,out=$('out');
 out.style.display='block';
 if(!(nis>0)){out.innerHTML=T.zk_off;return;}
 var h='<div>'+T.zk_net+': <b>'+NF.format(Math.max(0,net))+' SAR</b></div><div>'+T.zk_nisab+': <b>'+NF.format(nis)+' SAR</b></div>';
 if(net>=nis){var z=net*0.025;h+='<div>'+T.zk_due+'</div><div class="big">'+NF.format(z)+' SAR</div>'+(BD?'<div class="meta">'+T.zk_bdt+': '+NF.format(z*BD)+' ৳</div>':'');}
 else h+='<p><b>'+T.zk_no+'</b></p>';
 out.innerHTML=h;}
F.concat(['pg','pa','nis']).forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc)});
var GK='iq-metal',c=null;try{c=JSON.parse(localStorage.getItem(GK)||'null')}catch(_){}
function put(g,a,live){if(g>0)$('pg').value=(Math.round(g*100)/100);if(a>0)$('pa').value=(Math.round(a*100)/100);$('pmsg').textContent=live?'✓ '+T.zk_live:'';calc();}
if(c)put(c.g,c.a,false);else calc();
fetch('https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/sar.json').then(function(x){return x.json()}).then(function(d){
 var x=d&&d.sar;if(!x||!(x.xau>0))throw 0;var g=1/x.xau/31.1034768,a=x.xag>0?1/x.xag/31.1034768:0;BD=x.bdt||0;
 try{localStorage.setItem(GK,JSON.stringify({g:g,a:a}))}catch(_){}put(g,a,true);}).catch(function(){if(!c){$('pmsg').textContent='⚠️ '+T.zk_off;calc();}});"""


def build_new_tools(t, lang, base, pages, layout, e, write):
    X = TX[lang]; J = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    fmt_js = "var NF=new Intl.NumberFormat('" + ("bn-BD" if lang == "bn" else "en-US") + "',{maximumFractionDigits:2});"
    TT = lambda p: J({k: X[k] for k in X if k.startswith(p)})

    def page(slug, icon, title, desc, inner, script, seo_title=None):
        body = f'<div class="wrap"><div class="page"><h1>{icon} {e(title)}</h1>{inner}</div></div><script>(function(){{{script}}})();</script>'
        write(base / "tools" / slug / "index.html", layout(t, lang, title, body, f"tools/{slug}/", "tools", desc, seo_title=seo_title))
        pages.append(f"tools/{slug}/")

    # 1) CV maker
    inp = lambda k, ph="", typ="text": f'<label>{e(X["cv_" + k])}<input data-k="{k}" type="{typ}" placeholder="{e(ph)}" autocomplete="off"></label>'
    page("cv-maker", "📝", X["cv_title"], X["cv_desc"], f"""<p class="lead">{e(X['cv_intro'])}</p><p class="meta">🔒 {e(X['cv_priv'])}</p>
<div class="cvwrap"><div class="cvform">
<h2>{e(X['cv_s_me'])}</h2><div class="form" id="me">{inp('name', 'MD RAHIM UDDIN')}{inp('role', 'Electrician')}{inp('phone', '+966 5X XXX XXXX', 'tel')}{inp('email', '', 'email')}{inp('nat', 'Bangladeshi')}{inp('city', 'Riyadh, Saudi Arabia')}
<label class="chk"><input data-k="iq" type="checkbox"> {e(X['cv_iqama'])}</label><label class="chk"><input data-k="lic" type="checkbox"> {e(X['cv_lic'])}</label>
<label>{e(X['cv_sum'])}<textarea data-k="sum" rows="3" placeholder="{e(X['cv_sum_ph'])}"></textarea></label></div>
<h2>{e(X['cv_s_job'])}</h2><div class="form" id="jobs"></div><button type="button" class="btn" id="addjob">{e(X['cv_add_job'])}</button>
<h2>{e(X['cv_s_edu'])}</h2><div class="form" id="edu"></div><button type="button" class="btn" id="addedu">{e(X['cv_add_edu'])}</button>
<h2>{e(X['cv_s_more'])}</h2><div class="form" id="me2"><label>{e(X['cv_skills'])}<input data-k="skills" placeholder="{e(X['cv_skills_ph'])}"></label><label>{e(X['cv_langs'])}<input data-k="langs" placeholder="{e(X['cv_langs_ph'])}"></label></div>
</div>
<h2>{e(X['cv_prev'])}</h2><div id="cvdoc" class="cvdoc" lang="en" dir="ltr"></div>
<p class="cvbtns"><button type="button" class="btn btn-main" id="pr">{e(X['cv_print'])}</button> <button type="button" class="btn" id="cp">{e(X['cv_copy'])}</button></p>
<p class="meta">{e(X['cv_tip'])}</p><p><button type="button" class="btn cvclr" id="clr">{e(X['cv_clear'])}</button></p></div>
<p><a href="/{lang}/guides/apply-jobs-online-cv/">💼 {e(X['cv_more'])} →</a></p>""",
         CV_JS.replace("__T__", TT("cv_")).replace("document.querySelectorAll('#me [data-k]')", "document.querySelectorAll('#me [data-k],#me2 [data-k]')"), seo_title=X["cv_seo"])

    # 2) visa / iqama cost
    dg = (lambda n: str(n).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯"))) if lang == "bn" else str
    mo = f'<option value="0">{e(X["vc_none"])}</option>' + "".join(f'<option value="{m}"{" selected" if m == 12 else ""}>{dg(m)} {e(X["vc_m"])}</option>' for m in (3, 6, 9, 12))
    page("visa-iqama-cost", "🧾", X["vc_title"], X["vc_desc"], f"""<p class="lead">{e(X['vc_intro'])}</p>
<form class="form" onsubmit="return false">
<label>{e(X['vc_months'])}<select id="mo">{mo}</select></label>
<label>{e(X['vc_levy'])}<select id="lv"><option value="800">{e(X['vc_levy8'])}</option><option value="700">{e(X['vc_levy7'])}</option></select></label>
<label>{e(X['vc_dep'])}<input id="dp" type="number" min="0" step="1" inputmode="numeric" value="0"></label>
<label>{e(X['vc_er'])}<select id="er"><option value="0">{e(X['vc_er0'])}</option><option value="1">{e(X['vc_er1'])}</option><option value="2">{e(X['vc_er2'])}</option></select></label>
<div id="erbox" class="form"><label>{e(X['vc_erm'])}<input id="em" type="number" min="1" max="24" step="1" inputmode="numeric" value="2"></label>
<label>{e(X['vc_erf'])}<input id="ef" type="number" min="0" step="1" inputmode="numeric" value="0"></label></div>
</form><div class="result" id="out"></div>
<p class="note">⚖️ {e(X['vc_law'])}</p><p class="meta">{e(X['vc_late'])} {e(X['vc_out'])}</p><p class="meta">{e(X['vc_note'])}</p>
<p><a href="/{lang}/guides/worker-rights/">⚖️ {e(X['vc_more'])} →</a><br><a href="/{lang}/guides/pay-iqama-renewal-fee/">🪪 {e(X['vc_pay'])} →</a><br><a href="/{lang}/guides/pay-dependent-fee/">👨‍👩‍👧 {e(X['vc_payd'])} →</a></p>""",
         fmt_js + VC_JS.replace("__T__", TT("vc_")), seo_title=X["vc_seo"])

    # 3) zakat
    num = lambda i, lab: f'<label>{lab}<input id="{i}" type="number" min="0" step="any" inputmode="decimal"></label>'
    dg = (lambda n: str(n).translate(str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯"))) if lang == "bn" else str
    golds = "".join(num(f"g{k}", f"{dg(k)} {e(X['zk_g'])}") for k in (24, 22, 21, 18))
    page("zakat", "🤲", X["zk_title"], X["zk_desc"], f"""<p class="lead">{e(X['zk_intro'])}</p>
<form class="form" onsubmit="return false">
<h2>{e(X['zk_s_cash'])}</h2>{num('cash', e(X['zk_cash']))}{num('bank', e(X['zk_bank']))}{num('home', e(X['zk_home']))}{num('recv', e(X['zk_recv']))}{num('goods', e(X['zk_goods']))}
<h2>{e(X['zk_s_gold'])}</h2>{golds}{num('ag', e(X['zk_ag']))}{num('pg', e(X['zk_pg']))}{num('pa', e(X['zk_pa']))}<p class="meta" id="pmsg"></p>
<h2>{e(X['zk_s_debt'])}</h2>{num('debt', e(X['zk_debt']))}
<label>{e(X['zk_nis'])}<select id="nis"><option value="ag">{e(X['zk_nis_ag'])}</option><option value="au">{e(X['zk_nis_au'])}</option></select></label>
</form><div class="result" id="out"></div>
<p class="note">ℹ️ {e(X['zk_rules'])}</p><p class="meta">{e(X['zk_note'])}</p>
<p><a href="/{lang}/tools/remit-rates/">💸 {e(X['zk_rate'])} →</a></p>""",
         fmt_js + ZK_JS.replace("__T__", TT("zk_")), seo_title=X["zk_seo"])
