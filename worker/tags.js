// The words people really type on YouTube to find Iqamly (Nur's YouTube Studio screenshots, 26 Nov - 23 Dec 2026), most searched first.
// Shown in Studio's 🏷️ tab and under every video whose topic matches. The bot keeps the same lists for new videos in
// recbot/search_terms.py: change both together. Tags that do not fit a video's topic break YouTube's rules, so there is no "all" list.
export const TAGS = [
 {
  "key": "remit",
  "name": "💸 রিয়াল রেট",
  "tags": [
   "সৌদি রিয়াল আজকের রেট",
   "আজকের টাকার রেট সৌদি রিয়াল",
   "আজকে সৌদি রিয়ালের রেট",
   "saudi riyal rate",
   "সৌদি আরবের ১ রিয়াল বাংলাদেশের কত টাকা",
   "সৌদি টাকার রেট কত আজকে",
   "আজকের টাকার রেট",
   "আজকের টাকার রেট কত",
   "এক রিয়াল বাংলাদেশের কত টাকা",
   "আজকে সৌদি আরবের টাকার রেট কত",
   "টাকার রেট সৌদি রিয়াল",
   "সৌদি আরবের টাকা",
   "সৌদি রিয়াল",
   "saudi riyal",
   "saudi riyal to bdt",
   "Iqamly"
  ]
 },
 {
  "key": "gold",
  "name": "🪙 স্বর্ণের দাম",
  "tags": [
   "সৌদি আরবে স্বর্ণের দাম কত আজকের খবর",
   "সৌদি আরবে আজকের স্বর্ণের দাম",
   "স্বর্ণের বর্তমান দাম ২০২৬",
   "সরনের বর্তমান দাম ২০২৬",
   "সরনের বর্তমান দাম",
   "aaj ke sona bazar",
   "আজকের স্বর্ণের দাম",
   "সৌদি স্বর্ণের দাম",
   "২২ ক্যারেট স্বর্ণের দাম সৌদি আরব",
   "২১ ক্যারেট স্বর্ণের দাম",
   "saudi gold price today",
   "gold rate in saudi arabia today",
   "sonar dam saudi arabia",
   "Iqamly"
  ]
 },
 {
  "key": "case",
  "name": "⚖️ মামলা চেক",
  "tags": [
   "সৌদি আরবে মামলা চেক করার নিয়ম",
   "সৌদিতে মামলা চেক করার নিয়ম",
   "সৌদি আরবে আমার নামে কোন মামলা আছে কিনা",
   "মামলা চেক করার নিয়ম সৌদি আরব",
   "মামলা আছে কিনা কিভাবে চেক করব",
   "মামলা চেক করার নিয়ম",
   "আমার নামে মামলা আছে কিনা কিভাবে চেক করব",
   "সৌদি আরব মামলা চেক",
   "আবসার মামলা চেক",
   "আমার নামে কোনো মামলা আছে কিনা",
   "saudi mamla check",
   "absher case check",
   "najiz case check",
   "Iqamly"
  ]
 },
 {
  "key": "licence",
  "name": "🚗 ড্রাইভিং লাইসেন্স পরীক্ষা",
  "tags": [
   "driving licence exam questions",
   "saudi driving licence exam questions",
   "সৌদি ড্রাইভিং লাইসেন্স পরীক্ষার প্রশ্ন",
   "saudi driving licence computer test",
   "সৌদি ড্রাইভিং লাইসেন্স কম্পিউটার টেস্ট",
   "saudi driving license bangla",
   "saudi dallah exam questions",
   "Iqamly"
  ]
 }
];

const list = (k) => TAGS.find((t) => t.key === k).tags;
const nfc = (s) => String(s || "").normalize("NFC").toLowerCase();
const TOPICS = [["case", ["মামলা", "najiz", "নাজিজ"]], ["licence", ["লাইসেন্স পরীক্ষা", "কম্পিউটার টেস্ট", "ড্রাইভিং টেস্ট", "licence exam", "license exam"]]];
const cost = (t) => t.length + (t.includes(" ") ? 2 : 0) + 1;   // YouTube: 500 characters, tags with a space cost two more

export function join(...lists) {
  const seen = new Set(), out = [];
  let n = 0;
  for (const raw of lists.flatMap((l) => (typeof l === "string" ? l.split(",") : l))) {
    const t = raw.trim(), k = nfc(t);
    if (!t || seen.has(k) || n + cost(t) > 480) continue;
    seen.add(k); out.push(t); n += cost(t);
  }
  return out.join(", ");
}

// a guide video's own tags, with the real search terms of its topic first
export function withTopic(title, tags) {
  const hit = TOPICS.find(([, words]) => words.some((w) => nfc(title).includes(nfc(w))));
  return hit ? join(list(hit[0]), tags) : tags;
}

// title, description and tags for rate videos made before the bot wrote them itself (25 Dec 2026); numbers only from the video's own post text
export function rateText(postText, jobTitle, files) {
  const date = (jobTitle.match(/[০-৯]+ \S+ [০-৯]{4}/) || [""])[0], out = {};
  const posts = Object.fromEntries([...String(postText).matchAll(/^## (\w+)\n([\s\S]*?)(?=^## |$(?![\s\S]))/gm)].map((m) => [m[1], m[2].trim()]));
  const add = (k, title, lead, tags) => { if (files[`rate-${k}.mp4`]) out[k] = { title: title + (date ? " | " + date : ""), description: (lead + "\n\n" + (posts[k] || "")).trim(), tags }; };
  const r = ((posts.remit || "").match(/রিয়াল = ([০-৯.]+) টাকা/) || [])[1], g = ((posts.gold || "").match(/২২ ক্যারেট ([০-৯.]+)/) || [])[1];
  add("remit", "সৌদি রিয়াল আজকের রেট | আজকের টাকার রেট সৌদি রিয়াল", "সৌদি আরবের ১ রিয়াল বাংলাদেশের কত টাকা?" + (r ? ` আজ ১ রিয়াল = ${r} টাকা।` : ""), join(list("remit")));
  add("gold", "সৌদি আরবে আজকের স্বর্ণের দাম কত | Saudi Gold Price", "সৌদি আরবে স্বর্ণের দাম কত আজকের খবর" + (g ? `: ২২ ক্যারেট প্রতি গ্রাম ${g} রিয়াল।` : "।"), join(list("gold")));
  add("week", "সৌদি রিয়াল রেট ও স্বর্ণের দাম: ৭ দিনের হিসাব", "এই সপ্তাহে সৌদি রিয়ালের রেট আর সৌদি আরবে স্বর্ণের দাম কত বাড়ল বা কমল।", join(list("remit").slice(0, 6), list("gold").slice(0, 5), list("remit"), list("gold")));
  return out;
}
