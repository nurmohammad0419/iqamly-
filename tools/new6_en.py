"""Six new guides (English). Run from the repo root."""
import json

def save(g):
    base = {"verified": False, "last_checked": "2026-12-09", "order": 0}
    base.update(g)
    json.dump(base, open(f"src/guides/en/{g['slug']}.json", "w"), indent=2, ensure_ascii=False)

save({
 "slug": "vehicle-driving-authorization", "icon": "🔑",
 "title": "How to let someone else drive your car (Absher driving authorization)",
 "summary": "Give a friend or family member permission to drive your car through Absher, so the police do not stop them for driving a car that is not theirs.",
 "where": "Absher app or absher.sa → Vehicles", "time": 5,
 "fee": "Free inside Saudi Arabia (driving abroad needs a separate international authorization)",
 "channels": ["app", "web"], "source": "https://www.absher.sa",
 "needs": [
  "You are the car's owner (or main user) and have an Absher login",
  "The driver's Iqama or ID number and date of birth",
  "The driver has a valid Saudi driving license and an Absher account",
  "Car registration (Istimara), insurance and Fahas valid; no unpaid traffic fines on the car"],
 "steps": [
  "Log in to Absher — see [how to log in to Absher](/en/guides/login-absher/).",
  "Open **Vehicles** (My Vehicles) and tap the car you want to lend.",
  "Tap **Issue Driver Authorization** (also shown as *Vehicle Authorization* / *Add Vehicle User*).",
  "Type the driver's **Iqama or ID number** and **date of birth**.",
  "Choose the start and end date of the permission, then confirm.",
  "The driver must now open **their own Absher** → driving authorization requests → **Accept**. Until they accept, the permission is not active.",
  "To check, print or cancel it later: Absher → Vehicles → the car → authorizations."],
 "problems": [
  {"q": "Absher says there are unpaid fines.", "a": "Pay the car's traffic fines first — see [how to pay traffic fines](/en/guides/pay-traffic-fines/) — then try again."},
  {"q": "The insurance or Istimara has expired.", "a": "Renew them first: [car insurance](/en/guides/check-vehicle-insurance/), [Istimara](/en/guides/renew-istimara/)."},
  {"q": "The driver's license type does not match the car.", "a": "A private license only covers private cars. Heavy or public vehicles need the right license type."},
  {"q": "Can my friend drive the car outside Saudi Arabia?", "a": "Not with this permission. Driving abroad needs a separate international driving authorization, which has a fee."}]
})

save({
 "slug": "pay-dependent-fee", "icon": "👨‍👩‍👧",
 "title": "How to check and pay the dependent (family) fee",
 "summary": "See how much dependent fee is due for your wife and children on your Iqama, and pay it through your bank app — without it Absher will not renew their Iqama or issue their visas.",
 "where": "Your bank app (SADAD → MOI) + Absher", "time": 10,
 "fee": "SAR 400 per month for each dependent (SAR 4,800 a year)",
 "channels": ["app", "web"], "source": "https://www.absher.sa",
 "needs": [
  "Your Absher login (as the family's sponsor)",
  "Each family member's Iqama or border number",
  "A Saudi bank account with SADAD payments"],
 "steps": [
  "Know the rule: the fee is **SAR 400 a month for every dependent** on your Iqama (wife, children…). It is paid **separately for each person**.",
  "Find the exact amount: Absher → **Family Members** → choose the person → try the service you need (renew Iqama, exit re-entry or final exit). If money is missing, Absher shows **insufficient balance** and the amount needed.",
  "Open your bank app → **Payments** → **SADAD** / **Government payments** → **Ministry of Interior (Passports / Jawazat)**.",
  "Choose the service **Dependent fees** (also called *Associate fees* / *Companions*).",
  "Enter **your Iqama number** as the sponsor and the **family member's Iqama or border number**, choose the months, and pay.",
  "Repeat for each family member. Wait a few minutes, then go back to Absher and finish the service (renew, visa…).",
  "Paid too much, or the family left on final exit? The unused balance can be refunded through your bank's SADAD **refund** option."],
 "problems": [
  {"q": "I paid but Absher still says insufficient balance.", "a": "Make sure you paid under the right family member's number and the right service. Payments can take a short time to show. Pay one person at a time so mistakes are small."},
  {"q": "Who pays this fee — me or the company?", "a": "Usually the worker pays it, unless your contract says the company will. It is not the same as the work permit levy, which the company pays."},
  {"q": "Can I pay for a few months only?", "a": "Yes, you can pay in parts (for example every 3 months), but the months must cover the period of the Iqama or visa you want."}]
})

save({
 "slug": "family-exit-reentry-visa", "icon": "🧳",
 "title": "How to issue an exit re-entry visa for your wife and children",
 "summary": "Issue the vacation (exit re-entry) visa for your family members yourself in Absher, without an agent.",
 "where": "Absher app or absher.sa → Family Members", "time": 10,
 "fee": "Single visa: SAR 200 for up to 2 months + SAR 100 per extra month · Multiple: SAR 500 for up to 3 months + SAR 200 per extra month",
 "channels": ["app", "web"], "source": "https://www.absher.sa",
 "needs": [
  "Your Absher login (you are the family's sponsor)",
  "Family member's Iqama and passport valid for the whole trip",
  "Dependent fee paid up — see [dependent fee](/en/guides/pay-dependent-fee/)",
  "Visa fee paid first through SADAD on the family member's number; no unpaid traffic fines"],
 "steps": [
  "Pay the visa fee first: bank app → SADAD → **Ministry of Interior (Passports)** → **Exit re-entry visa**, with the **family member's Iqama number** and the number of months.",
  "Log in to Absher — see [how to log in to Absher](/en/guides/login-absher/).",
  "Open **Family Members** (My Dependents) → **Visa Services**.",
  "Choose the family member who will travel.",
  "Tap **Issue Exit Re-entry Visa**, choose **single** or **multiple**, and set the duration or the **return before** date.",
  "Confirm. The visa number shows on the screen — open it and save or print the visa paper.",
  "Repeat for each person. Check it any time — see [how to check an exit re-entry visa](/en/guides/check-exit-reentry-visa/)."],
 "problems": [
  {"q": "Absher says insufficient balance.", "a": "Either the visa fee or the dependent fee is missing for that person. Absher usually shows how much is needed — pay it on that person's number and try again."},
  {"q": "The Iqama expires during the trip.", "a": "Renew the family member's Iqama first. The visa cannot go past the Iqama's validity."},
  {"q": "I cancelled the visa. Will I get the money back?", "a": "No — the fee of an issued visa is not refunded after you cancel it."}]
})

save({
 "slug": "check-professional-verification", "icon": "🧰",
 "title": "How to check your skill test (Professional Verification / SVP) result",
 "summary": "See if you have passed the Saudi skill test for your profession on the official Qiwa SVP site, with only your Iqama or passport number.",
 "where": "svp.qiwa.sa (website)", "time": 2,
 "fee": "Free to check (the test itself is booked and paid by the employer)",
 "channels": ["web"], "source": "https://svp.qiwa.sa",
 "needs": ["Your Iqama number (or passport number if you are outside Saudi Arabia)"],
 "steps": [
  "Open the official site **svp.qiwa.sa** (search Google for *Qiwa professional verification check*).",
  "Find the check part: **Check labor eligibility** / **Check worker's result**.",
  "Choose **Iqama number** — or **Passport number** if you have no Iqama yet.",
  "Type the number, tick **I'm not a robot**, and tap **Check**.",
  "Read the result: *passed the exam in occupation …* = you passed. *did not pass* = a new test is needed. No record = no test has been done yet.",
  "Need a test? Your employer books and pays for it on the SVP portal. The result is valid for **5 years**."],
 "problems": [
  {"q": "The profession shown is wrong.", "a": "The test follows the profession on your Iqama/Qiwa. Ask your company HR to correct it in Qiwa before booking a test."},
  {"q": "Do I have to pay for the test myself?", "a": "Normally the employer books and pays. Be careful of agents who ask for money to 'pass' you — results come only from the official test centers."}]
})

save({
 "slug": "bmet-card-check", "icon": "🪪",
 "title": "How to check and download your BMET card (Bangladesh manpower card)",
 "summary": "Check your BMET registration or emigration clearance and download the QR card from the government OEP portal — Ami Probashi no longer handles new clearances.",
 "where": "oep.gov.bd (BMET's official portal)", "time": 5,
 "fee": "Free to check and download",
 "channels": ["web"], "source": "https://oep.gov.bd",
 "needs": ["Your passport number and BMET registration number", "Mobile number used at registration (for OTP)"],
 "steps": [
  "Open the official portal **oep.gov.bd** (Overseas Employment Platform — BMET links to it from its own website).",
  "To download an existing card: menu **Download** → **Employee Card** (oep.gov.bd/employee-card).",
  "Enter your **BMET registration number** / passport number as asked, then download the QR card (PDF) and save it on your phone.",
  "New visa or new job abroad? You need a **new clearance**: register or log in at **employee.oep.gov.bd** (or self.oep.gov.bd for self-arranged visas) and apply — or ask your licensed recruiting agency.",
  "Going home on leave with an exit re-entry visa to the **same employer**? A new clearance is usually not needed — carry your old BMET card, Iqama and re-entry visa. Rules can change: confirm with the OEP hotline **09614445271** before you fly.",
  "Be careful: pay fees only on the official portal. Ami Probashi stopped processing new clearances in April 2025."],
 "problems": [
  {"q": "I lost my BMET card.", "a": "Download it again from oep.gov.bd/employee-card with your BMET number — you do not need a new card."},
  {"q": "The portal does not find my card.", "a": "Cards made long ago may only be on the old system. Call the OEP hotline 09614445271 or visit the nearest DEMO / BMET office with your passport."}]
})

save({
 "slug": "remittance-incentive", "icon": "💸",
 "title": "How to get the 2.5% government bonus when you send money to Bangladesh",
 "summary": "Money sent home through a bank or licensed money-transfer app gets an extra 2.5% from the Bangladesh government — automatically. Hundi gets nothing and is illegal.",
 "where": "Your bank or a licensed money-transfer app in Saudi Arabia", "time": 5,
 "fee": "Free — the 2.5% is added on top of what your family receives",
 "channels": ["app", "store"], "source": "https://www.bb.org.bd",
 "needs": [
  "A licensed channel: a Saudi bank or a licensed transfer company / app",
  "Your family's bank account, mobile wallet (bKash, Nagad…) or cash pick-up details",
  "Your Iqama (for registering with the transfer service)"],
 "steps": [
  "Send through a **legal channel**: your Saudi bank's transfer service, or a licensed money-transfer company or app. Never through hundi.",
  "Choose Bangladesh, and the payout type: **bank account**, **mobile wallet** or **cash pick-up**.",
  "Type the receiver's name exactly as on their NID / bank account to avoid delays.",
  "Send the money as usual. You do **not** apply for the bonus — the 2.5% is added **automatically** in Bangladesh.",
  "Your family receives the amount **plus 2.5%** (for example, Tk 50,000 sent → about Tk 1,250 extra).",
  "Up to **Tk 5 lakh** per transfer needs no papers. Above that, the bank may ask your family for documents (for example a salary paper) within a few working days."],
 "problems": [
  {"q": "My family did not get the 2.5%.", "a": "Ask the receiving bank or wallet to check the 'remittance incentive'. Sometimes it is paid a little later or as a separate credit."},
  {"q": "Hundi gives a better rate — why not use it?", "a": "Hundi is illegal, has no protection if the money is lost, and gets no government bonus. Legal transfers also build a record that helps for loans and other benefits."}]
})
print("ok")
