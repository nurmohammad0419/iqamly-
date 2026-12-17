# Guide fact-check, December 2026 — batch A (accounts, identity, work)

Checked: 2026-12-17. Scope: 15 English guides in `src/guides/en/` (Saudi government accounts, identity and work), all still `"verified": false`.
No guide file was edited. This is a desk check against published sources. A person still has to walk every step in the real app before any guide is marked verified.

## How this was checked, and its limits

- **Primary sources first:** absher.sa, my.gov.sa, moi.gov.sa, hrsd.gov.sa, qiwa.sa, gosi.gov.sa, cst.gov.sa, sdaia.gov.sa (Nafath, Tawakkalna), svp-international.qiwa.sa, spa.gov.sa.
- **Network limit (worse than expected):** from this session no official site could be opened directly.
  - `my.gov.sa` answered, but every page redirected (HTTP 302) to `maintenance.dga.gov.sa`, i.e. the portal was in maintenance mode when checked.
  - `moi.gov.sa` failed twice (second try after 30 seconds): the tunnel closed before the page loaded.
  - `absher.sa`, `hrsd.gov.sa`, `es.hrsd.gov.sa`, `qiwa.sa`, `svp.qiwa.sa`, `knowledge-center.qiwa.sa`, `gosi.gov.sa`, `cst.gov.sa`, `ta.sdaia.gov.sa` and `apps.apple.com` were refused by this session's network settings.
  - So, as in the first batch, the evidence for official pages comes from the search engine's index excerpts of those pages ("index excerpt"), not from a full page load. Before changing a fee or a rule in a guide, open the page yourself.
- **Secondary sources:** news (Saudi Gazette, Okaz, Gulf News, ARY) and law-firm notes (DLA Piper, Pinsent Masons) are cited only when no primary page was found, and are marked **[secondary]**. Expat blogs (ksaexpats, saudilifeguide, lifeinsaudiarabia) were used only to find where to look, and are not cited as evidence.
- **Official pages disagree with each other in places** (old and new Absher cards, old FAQ answers). Where that happens, both are listed and the suggestion is to tell readers to follow what the app shows.

---

## 1. Summary

| Guide | Status | Most important issue |
|---|---|---|
| absher-appointment | OK (minor) | Flow, offices (Passports, Traffic, Civil Affairs, Expatriate Affairs), free, change/cancel all match. "New slots open early in the morning" is not supported. `source` is only the Absher homepage. |
| change-absher-mobile-number | OK (minor) | No-login route, own-name SIM and kiosk all match. The official Nafath/Absher pages describe the biometric step as a **fingerprint captured with the phone camera**, not only a face scan. Add the "age 75 or under" condition. 10-minute wait is unconfirmed. |
| check-company-nitaqat | could not confirm | The es.hrsd.gov.sa iqama page could not be opened, and HRSD's official Nitaqat service is for the establishment (via Qiwa), not a worker. S5's list of "transfer without approval" triggers is only partly supported and mostly from news. Low Green cannot get new visas. |
| check-gosi | OK (minor) | 2% occupational-hazards contribution paid only by the employer: confirmed. The claim that the app works in Bengali, Urdu, Hindi, Nepali could not be confirmed. `source` is the homepage. |
| check-professional-verification | could not confirm | svp.qiwa.sa labels, iqama-number search and "valid 5 years" not found on any official page. The official SVP check found asks for **passport number + certificate number**. The title mixes SVP (skill test) with "Professional Verification" (qualification check). |
| check-salary-wage-protection | needs fix | The "3 days to accept or reject the company's explanation" rule comes only from news/law-firm notes. Missing the 2025 change: a documented Qiwa contract can be enforced through Najiz for unpaid wages. `source` is the HRSD homepage. |
| check-sims-on-iqama | needs fix | `source` URL is misspelled (`nquire-about-my-numbers`, missing "i"). The official service asks for the ID number and an optional mobile number; **date of birth is not mentioned**. mutasil.cst.gov.sa/individuals could not be confirmed. Add CST's complaint route (provider first, then CST after 5 working days). |
| open-absher-account | needs fix | Problem 1 says registering "moves" a number from another account. Absher only says one mobile number can belong to one digital identity. This answer could push readers into taking over someone else's number; rewrite. |
| reset-absher-password | needs fix | S4 tells readers to use symbols. Absher's own reset and registration pages say special symbols are **not allowed** (8+ characters, upper and lower case, a number). Absher FAQ also has a secret-question step. |
| setup-nafath | OK (minor) | Steps match the Absher/SDAIA Nafath guides (Absher ID + password, SMS code, 6-digit PIN, biometric). The official guide adds a validation question and describes a fingerprint camera capture. "Log in with your face — no password" is too simple. |
| tawakkalna-app | OK (minor) | ID + date of birth, code to the Absher-registered number: confirmed (SDAIA). The "Citizen / Resident vs Visitor" screen and the cards list could not be confirmed. Users must be 15 or older. |
| update-passport-info | needs fix | Missing conditions from Absher: only once every 5 years; the old passport must have less than 12 months left; iqama valid; resident inside Saudi. SAR 69 is reported by news (Apr 2025) citing Absher, but an older my.gov.sa card says "Free". `source` is a news article, which breaks the site rule. |
| qiwa-contract | OK (minor) | Approve/reject matches. Add the third option, **request an amendment**, and the 2025 rule that an approved contract is a documented, enforceable contract. Qiwa also accepts login without Nafath. |
| qiwa-employment-certificate | OK (minor) | Path "Services → Employment Certificates (under Manage employment)", free and immediate: confirmed. Service certificate after a job ends: confirmed (HRSD, Nov 2023). The "choose the entity that asked for it" step could not be confirmed. |
| newborn-birth-registration-iqama | needs fix | 30-day rule, MOH birth notice and delivery fee: confirmed. Absher says the iqama is **delivered by Saudi Post** to the national address, not always collected at Jawazat (S6). Health insurance is a condition for the iqama. The "30 days under mother's insurance" answer could not be confirmed. |

---

## 2. Guide by guide

### absher-appointment

| Claim in guide | What the source says | Source | Verdict |
|---|---|---|---|
| Book via Absher → Appointments; choose Passports, Traffic, Civil Affairs or Expatriate Affairs | my.gov.sa lists "Appointments Service" (Absher) and "Book an Appointment". Absher cards: Traffic: My Services → Appointments → Traffic → Book an Appointment; Passports: E-Services → Appointments → Passports; Civil Affairs booking; Expatriate Affairs appointments under "My Appointments". | https://my.gov.sa/en/services/538565 ; https://my.gov.sa/en/services/538463 ; Absher "Appointments Service" and "Booking an Appointment" cards (absher.sa/wps/portal/individuals/static/guide/service-contents/…) (index excerpts) | OK |
| S4: choose service, region, branch | Absher traffic card: select the service, region and branch, then date and time, confirm and view the ticket. | same | OK |
| S5: save or print the appointment | Absher: keep/print the confirmation and show it on arrival. A pre-booked appointment is required to receive the service. | same | OK |
| S6: view, change or cancel | Absher: an appointment can be changed or cancelled before its time. | same | OK |
| Fee: Free | my.gov.sa (traffic appointments): Free. No fee found for the other offices. | my.gov.sa 538565 (index excerpt) | OK |
| Problem 1: "check early in the morning when new slots open" | No official source says when slots open. | — | Could not confirm |
| Problem 2: Jawazat asks people to visit only when a service cannot be done online | Not found on an official page in this session. | — | Could not confirm; soften |
| `source` = Absher homepage | — | — | Use the specific service page |

**Suggested corrections**
- Problem 1 answer → "Try another branch in your region, or check again later. New times are added from time to time."
- Problem 2 answer → "Many services can now be done fully online in Absher. Book a visit only if the service you need cannot be finished online."
- `source` → "https://my.gov.sa/en/services/538565"

### change-absher-mobile-number

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Can change the number without logging in to Absher | Absher "Change Mobile Number" page: a no-login service exists. Conditions: an active Absher account, the new number registered under the ID holder's own ID by the mobile company, and the ID holder aged **75 or under**. | absher.sa/wps/portal/individuals/static/changemobilenumber/ (index excerpt) | OK; add the age condition |
| New SIM must be in your own name | Same page. | same | OK |
| S2–S4: Absher app (before login) → Digital Identity → Update Mobile Number → iqama + new number | Absher describes the no-login service but the excerpt does not give the app menu names. my.gov.sa describes the same change through the **Nafath app**: Settings → update the mobile number of the Absher digital identity → ID number and Absher password → new number → code → biometric. | Absher page above; my.gov.sa servicedetails/b01031008 (Nafath services, index excerpt) | Menu labels could not be confirmed; mention the Nafath route |
| S6: face scan | my.gov.sa (Nafath) says the last step is a **fingerprint captured with the phone camera**. SDAIA's biometric service covers fingerprint and face. | my.gov.sa b01031008; my.gov.sa servicedetails/nj-1B72EA12-F09A-4909-1CEA-08DCBA90FB09 (index excerpts) | Partly wrong: say "biometric check (face or fingerprint with the camera)" |
| S7: wait about 10 minutes | Only in blogs. | — | Could not confirm |
| S8: kiosk with fingerprint ("Update Mobile") | Absher awareness page: the number can also be changed at self-service kiosks or at registration and activation offices. The "Update Mobile" label comes only from blogs. | https://www.absher.sa/wps/portal/individuals/static/awareness (index excerpt) | OK; label unconfirmed |
| Free | No fee found on Absher or my.gov.sa. | same | OK |
| Logged-in route | Absher: logged-in users can change the number from their account, but this needs both the old and the new number. | Absher guide card (index excerpt) | Could add for people who still have the old SIM |

**Suggested corrections**
- `needs` add: "You are 75 or younger (Absher's rule for this service)"
- S6 → "Finish the **biometric check** the app asks for (face or fingerprint with the camera). Use good light, no glasses or cap."
- S7 → "If login with the new number does not work at once, wait a few minutes and try again."
- Add after S8: "You can also change it in the **Nafath app**: Settings → update the Absher digital identity mobile number, with your iqama number and Absher password."

### check-company-nitaqat

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| S1–S3: es.hrsd.gov.sa NonSaudiEmpInquiry shows the company's Nitaqat colour from an iqama number | The page could not be opened (host refused). An HRSD server listing shows legacy inquiry pages exist, but not what they show today. | es.hrsd.gov.sa/services/inquiry/ (listing only) | Could not confirm the page or what it shows |
| `source`: HRSD "Query the scope of an establishment" | HRSD describes it as a service for establishments, reached through Qiwa → Establishments → Establishment Assessment. It is not a worker self-check by iqama number. The page still uses older band names (Excellent, Green, Yellow, Red). | https://www.hrsd.gov.sa/en/ministry-services/services/الاستعلام-عن-نطاق-المنشأة (index excerpt) | `source` does not support the steps |
| Bands: Platinum, High/Mid/Low Green, Red | Qiwa: Platinum, High Green, Mid Green, Low Green, Red. | https://www.qiwa.sa/en/business-owners/manage-establishment/what-nitaqat-and-how-it-calculated (index excerpt) | OK |
| S4: "Platinum and Green companies can normally renew iqamas and hire" | HRSD Nitaqat update: Low Green can renew work permits but cannot get new visas; Platinum and High Green get new visas. Visa issuance needs at least Mid Green. Red loses renewals, new visas and transfers. A 2026 HRSD work-permit guide says a firm must not have been Red for 8 consecutive weeks to issue/renew permits. | HRSD PDF https://www.hrsd.gov.sa/sites/default/files/2023-06/E20210523.pdf ; HRSD work-permit user guide https://www.hrsd.gov.sa/sites/default/files/2026-09/issue-or-renew-work-permits---user-guide_sep08-1.1.pdf ; HRSD Visa Issuance service (index excerpts) | Too broad: Low Green cannot hire from abroad |
| S5: Red company / salary 3 months late / contract not documented / iqama expired → transfer without employer approval | HRSD has a "Transfer of services from another employer (Freedom of movement)" service: the new employer sends an offer in Qiwa, the worker accepts, the current employer is only notified. The HRSD page excerpt lists no worker-side triggers. The 3-month-wages trigger is official for **domestic** workers (Saudi Gazette quoting HRSD). For other workers the triggers (unpaid wages, iqama expired 3+ months) come only from news. No source was found for "contract not documented" or "Red company" as a trigger. | HRSD freedom-of-movement service https://www.hrsd.gov.sa/en/ministry-services/services/نقل-خدمات-من-صاحب-عمل-آخر-حرية-التنقل (index excerpt); Saudi Gazette **[secondary]** https://saudigazette.com.sa/article/629797 ; ARY **[secondary]** https://arynews.tv/saudi-arabia-how-to-transfer-iqama-without-sponsor-approval | Could not confirm the list; soften |
| Problem 2: Nitaqat recalculated regularly | Qiwa explainer: calculated on a rolling basis. | Qiwa explainer | OK |

**Suggested corrections**
- S4 → "What it means: Platinum and Green companies can normally renew work permits. Only Mid Green and above can bring new workers from abroad. A Red company has most services stopped."
- S5 → "If your company is Red, or your salary is months late, you may be able to move to a new employer without your current employer's approval through Qiwa's freedom-of-movement service. The rules change; check the conditions in Qiwa or call 19911 before you act — see [How to accept a job transfer in Qiwa](/en/guides/qiwa-accept-transfer/)."
- Before publishing, a person must open es.hrsd.gov.sa with an iqama number and confirm that the Nitaqat colour is really shown. If it is not, the guide's method does not work and the guide should say "ask HR" or be withdrawn.

### check-gosi

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Official GOSI app / "Taminaty", log in with iqama + Nafath | GOSI pages: "Download the new Taminaty application". App Store listing "GOSI" (id6467094116). Login by Nafath appears in GOSI's service guides. | https://www.gosi.gov.sa/ss/GOSIOnline/E-Services_Channels&locale=en_US ; https://apps.apple.com/sa/app/id6467094116 (index excerpts) | OK |
| App works in Bengali, Urdu, Hindi, Nepali | Not found on GOSI pages or the store listing. | — | Could not confirm |
| S3: see employer, start date, registered wage | GOSI e-certificate guide: contributor can issue a wage certificate and an employment-history certificate. | GOSI "Issue Wage e-certificate Service" https://cdn.gosi.gov.sa/Services/files/Issue%20Wage%20e-certificate%20Service.pdf (index excerpt) | OK |
| S5: certificates menu (salary certificate, employment history) | Same document: start the service, log in, choose "certificates". | same | OK; exact menu items unconfirmed |
| Problem 1: employer pays ~2% occupational hazards, nothing from salary | GOSI: occupational hazards contribution is 2% of the contributory wage, paid by the employer alone; covers Saudi and non-Saudi workers. Non-Saudis are covered only by this branch. (One old GOSI page shows a legacy 1.5% figure.) | https://www.gosi.gov.sa/GOSIOnline/FAQ_OH&locale=en_US ; https://www.gosi.gov.sa/GOSIOnline/Occupational_Hazard&locale=en_US (index excerpts) | OK; "about 2%" can become "2%" |
| 2024 Social Insurance Law | The new law (from July 2024) changes pensions for Saudis; no change found for expat contributions. | beta.gosi.gov.sa (index excerpt) | No change |

**Suggested corrections**
- S1 → "Install the official GOSI app (التأمينات / Taminaty) from the App Store or Google Play." (drop the language list until someone checks the app settings).
- Problem 1 answer → "No. For expat workers the employer pays the occupational hazards contribution (2% of your registered wage). Nothing should be cut from your salary for GOSI."
- `source` → "https://www.gosi.gov.sa/GOSIOnline/FAQ_OH&locale=en_US"

### check-professional-verification

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Title/name: "Professional Verification / SVP" | HRSD uses "Professional Verification" for two programs: the 2021 skill test (الفحص المهني, Skills Verification Program, svp.qiwa.sa, occupation groups 4–8 and some of 9) and the 2023 qualification check (التحقق المهني, for jobs needing a degree, run with MOFA). | HRSD news https://www.hrsd.gov.sa/en/media-center/news/809649 ; HRSD news "completes first phase of Professional Verification" https://www.hrsd.gov.sa/en/media-center/news/080720241 (index excerpts) | Confusing; name the skill test |
| S1–S4: svp.qiwa.sa → "Check labor eligibility / Check worker's result" → iqama or passport number → captcha | The official SVP result/certificate pages found are on **svp-international.qiwa.sa**: "Verify Applicant Result" (passport number) and "check certificate" (certificate number + passport number). No official page with an iqama-number search or these labels was found. | https://svp-international.qiwa.sa/applicant-result ; https://svp-international.qiwa.sa/check-certificate (index excerpts) | Could not confirm |
| S5: result wording | Not found. | — | Could not confirm |
| S6: employer books and pays; result valid 5 years | Inside Saudi, the establishment registers workers on SVP (HRSD news). No official page gives a 5-year validity. Abroad, workers book at accredited centres (e.g. NAVTTC in Pakistan). | HRSD 809649; svp-international home (index excerpts) | Fee payer plausible; 5 years unconfirmed |
| Fee "free to check" | No fee shown on the result pages. | svp-international (index excerpt) | OK |

**Suggested corrections**
- Title → "How to check your skill test (SVP) result"
- S1 → "Open the official Skill Verification (SVP) site from Qiwa: [svp-international.qiwa.sa](https://svp-international.qiwa.sa/applicant-result)."
- S3–S4 → "Enter your **passport number** (and certificate number if you have one) and tap check."
- S6 → "Need a test? Your employer registers you for it. Ask HR how long the result is valid for your job." (remove "5 years" until confirmed)
- Status stays "could not confirm" until someone runs the check on the real site.

### check-salary-wage-protection

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Companies report salary every month in Mudad (WPS) | HRSD Wage Protection: employers must pay through the wage protection system and file wage data monthly. | HRSD WPS file spec (hrsd.gov.sa/sites/default/files/2017-06/…); SPA https://www.spa.gov.sa/en/N2273390 (index excerpts) | OK |
| Salary must go to bank/wallet, not cash | Consistent with WPS. | same | OK |
| S4: Mudad flags late pay; worker has ~3 days to accept/reject the company's reason; silence = accepted | Reported: employer gets 10 days to justify a delay, worker 3 days to respond, otherwise the justification is processed automatically. No official Mudad/Qiwa page was found for it. | Saudi Gazette **[secondary]** https://saudigazette.com.sa/article/654131 ; DLA Piper **[secondary]** https://knowledge.dlapiper.com/dlapiperknowledge/globalemploymentlatestdevelopments/2025/new-wage-monitoring-system-to-crack-down-on-salary-violations ; Pinsent Masons **[secondary]** https://www.pinsentmasons.com/out-law/news/saudi-arabia-strengthens-salary-laws | Could not confirm from a primary source; keep as "reported" |
| S5: complain / 19911 | 19911 confirmed in the first batch. | HRSD contact page (first batch) | OK |
| Problem 2: complaint within 12 months | Confirmed in the first batch (Labor Law). | first batch | OK |
| Missing (2025): documented contract can be enforced | HRSD guideline "Documented Employment Contract as an Executive Instrument" (Oct 2025): an approved Qiwa contract is documented and enforceable; for unpaid wages the worker can file an enforcement request, the employer is notified and has 5 days to object or pay. The worker needs an active documented Qiwa contract. | https://www.hrsd.gov.sa/sites/default/files/2025-10/aldlyl-ala-rshady-lmbadrt--qd-al-ml-almwthq-sndana-tnfydhyana---en.pdf (index excerpt) | Add |
| `source` = HRSD homepage | — | — | Use a specific page |

**Suggested corrections**
- S4 → "If the company pays late, Mudad flags it and asks the company for a reason. You may get a notice in Qiwa to accept or reject the company's explanation. Answer quickly (reported: within 3 days); if you do nothing, the explanation may be accepted. Keep Qiwa and bank notifications on."
- Add S6: "Since 2025, an approved contract in Qiwa counts as a documented, enforceable contract. For unpaid salary you can ask for enforcement through Qiwa/Najiz; the company then has 5 days to object or pay."
- `source` → the HRSD guideline PDF above.

### check-sims-on-iqama

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| `source` https://www.cst.gov.sa/en/services/nquire-about-my-numbers | The official URL is `…/inquire-about-my-numbers`. | https://www.cst.gov.sa/en/services/inquire-about-my-numbers | **Broken link** |
| S1: mutasil.cst.gov.sa/individuals, or CST app with Nafath | "Mutasil" is CST's unified services portal (CST app listing). No index entry was found for mutasil.cst.gov.sa/individuals. | CST app listing (index excerpt) | Could not confirm the URL |
| S3: iqama number **and date of birth** | CST: choose the query type, enter the ID (or CR) number, and optionally a mobile number. Date of birth is not mentioned. | CST service page; my.gov.sa/en/services/25757 (index excerpts) | Probably wrong; check on site |
| S4: with a mobile number → full list; without → count per company | CST launch news: without a mobile number, the ID alone shows which providers have subscriptions under the ID. | https://www.cst.gov.sa/en/media-center/news/CITC-Launches-My-Numbers-Service (index excerpt) | OK |
| S5: shows number, company, type | CST: shows numbers and data SIMs under the ID and their verification status. Only active, authenticated numbers are shown. | CST service page | OK; add "only active numbers" |
| S6: unknown number → go to the company to cancel | CST: complain to the provider's customer care; if not solved within **5 working days**, escalate to CST. | CST service page | OK; add the escalation |
| Problem 3: free, immediate | my.gov.sa: Free. CST SLA: immediate. | my.gov.sa 25757; https://www.cst.gov.sa/en/about/service-level-agreement | OK |

**Suggested corrections**
- `source` → "https://www.cst.gov.sa/en/services/inquire-about-my-numbers"
- S1 → "Open the official CST service page [Inquire about my numbers](https://www.cst.gov.sa/en/services/inquire-about-my-numbers), or the official CST app."
- S3 → "Enter your iqama number (and any other details the page asks for)." Remove "date of birth" from `needs` unless the live page asks for it.
- S6 → "If a number is not yours, complain to that company (store, app or customer care) and ask them to cancel it. If they don't solve it within 5 working days, complain to CST."

### open-absher-account

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Register with iqama number, mobile, email; SMS code | Absher registration pages: valid iqama or national ID, valid email and mobile; an activation code is sent to the phone. Using someone else's ID is illegal. The user must hold an independent iqama. | https://www.absher.sa/wps/portal/individuals/static/register ; Absher "Registration and activation" content page; MOI FAQ (index excerpts) | OK |
| Date of birth | Not in the excerpts. | — | Could not confirm (likely asked) |
| Activation: kiosk, bank app, Jawazat office | Absher: activate through a registration and activation office, a bank (app/ATM) or a self-service machine; Absher's subscription page also lists Nafath. | Absher "Locations for Registration and Activation Offices" https://www.absher.sa/wps/portal/individuals/static/footer/aoffices ; Absher Subscription_EN (index excerpts) | OK; offices are "registration and activation offices", not only Jawazat |
| Problem 1: "registering moves the number to your account" | Absher: "A mobile number can be associated with only one digital identity." No page says registration moves it. | Absher register page (index excerpt) | **Unconfirmed and risky** |
| Free | No fee found. | — | OK |

**Suggested corrections**
- S5 → "Activate the account: at an Absher self-service machine, through your bank's app or ATM (many Saudi banks have \"Absher activation\"), or at an Absher registration and activation office."
- Problem 1 answer → "One mobile number can belong to only one Absher account. Use a SIM that is registered in your own name. If your number is on someone else's Absher, ask them to change it, or go to an activation office or Absher machine with your iqama. Never use a number that a friend or colleague uses for their Absher."

### reset-absher-password

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| S1–S2: Forgot password → iqama number, registered mobile, image code | Absher Reset Password page: ID number, mobile number and image code; a wrong mobile number makes it fail. my.gov.sa lists the same service. | https://www.absher.sa/wps/portal/individuals/static/resetpassword/ ; https://my.gov.sa/en/services/538488 (index excerpts) | OK |
| S3: SMS code | Same. | same | OK |
| Missing step | Absher FAQ: after the image code you choose a secret question and answer it, then get the SMS code. my.gov.sa does not mention this. | Absher FAQ (index excerpt) | Add "answer any question shown" |
| S4: password with "letters, numbers and symbols" | Absher reset page (updated Apr 2024): at least 8 characters, upper case, lower case and a number. Absher force-reset and registration pages: special symbols (such as _ % ! @ #) are **not allowed**; no sequences like 1234/abcd; no long repeats. | Absher reset, force-reset and register pages (index excerpts) | **Wrong: drop "symbols"** |
| Problem 1: no SMS → change number first | Absher FAQ: if the number is not registered or does not match, go to a registration and activation centre to update it (or use the no-login change). | Absher FAQ | OK |
| Problem 2: locked → wait or use Nafath | Not found. | — | Could not confirm |
| Help line | Absher reset page: 920020405 for help and technical support. | Absher reset page | Could add |

**Suggested corrections**
- S3 → "If a question appears, answer it. Then type the code sent to your phone by SMS."
- S4 → "Choose a new password of at least 8 characters with capital letters, small letters and numbers. Follow the rules shown on the screen (Absher may not accept symbols like @ or #). Type it twice and save."
- Problem 2 answer → "Log in with the Nafath app instead of the password, or try again later. Absher support: 920020405."

### setup-nafath

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Official Nafath app, App Store id1598909871 | Store listing "نفاذ | NAFATH", publisher National Information Center, free. | https://apps.apple.com/app/id1598909871 (index excerpt) | OK |
| S2: log in with iqama number and Absher password | Absher "How to activate the digital identity originating from Absher": open Nafath → Settings → activate the digital identity from Absher → Absher ID number and password. | Absher subscribe page (absher.sa/wps/portal/individuals/static/footer/subscribe/…) ; SDAIA Nafath guide https://sdaia.gov.sa/en/Services/ServicesGuidelines/SingleSignontoGovernmentPrivateServices.pdf (index excerpts) | OK; the "Settings" step is missing |
| S3: SMS code | Same. | same | OK |
| Missing | Absher: answer a validation question as an extra check. | same | Add |
| S4: 6-digit PIN | SDAIA guide: the 6-digit personal code (PIN) created at setup. | SDAIA guide | OK |
| S5: face scan | Absher guide: biometric capture, then "automatically scan the fingerprint". SDAIA biometric guide: face capture. | Absher subscribe page; https://sdaia.gov.sa/en/Services/ServicesGuidelines/BiometricVerificationService.pdf | OK if worded "biometric (face or fingerprint)" |
| S6 / summary: "log in with your face — no password" | SDAIA: login requests appear in the app; accept, pick the number that matches the screen, enter the PIN. | SDAIA guide | Too simple |
| `needs`: active Absher account | Third-party services using Nafath need a registered, active Absher account. | my.gov.sa nj-1B72EA12… (index excerpt) | OK |
| `source` = App Store | — | — | Prefer the SDAIA guide |

**Suggested corrections**
- summary → "Nafath lets you log in to Absher, Qiwa, GOSI and banks by approving a request in the app — no password needed."
- S2 → "Open the app, go to Settings and choose to activate your Absher digital identity. Enter your iqama number and Absher password."
- S3 → "Enter the code that comes by SMS, and answer the question shown."
- S5 → "Do the biometric check the app asks for (face, or fingerprint with the camera) in good light, without glasses or a cap."
- S6 → "Done. When a site asks for Nafath, open this app, accept the request, choose the same number shown on the site and enter your PIN."
- `source` → SDAIA Nafath user guide PDF above.

### tawakkalna-app

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Official app, id1613539452 | Store listing "Tawakkalna" id1613539452. | apps.apple.com/gr/app/tawakkalna/id1613539452 (search result title) | OK |
| S3: iqama number + date of birth | Tawakkalna terms: users with an Absher account enter ID/iqama number and date of birth; without Absher also a mobile number. Registration is for citizens and residents **aged 15 and over**. | https://tawakkalna.sdaia.gov.sa/terms.html (index excerpt) | OK; add age |
| S4: code to the Absher-registered number; set a passcode | SDAIA: a verification code is sent to the phone registered in Absher. my.gov.sa lists a "Tawakkalna passcode" service. Without Absher, someone registered in Absher must confirm the number (Absher service "Identify Mobile Number for Tawakkalna App"). | https://sdaia.gov.sa/en/Services/Pages/ServiceDetails.aspx?ServiceID=8 ; https://my.gov.sa/en/services/21533 ; https://my.gov.sa/en/services/538460 (index excerpts) | OK |
| S2: "Citizen / Resident" vs "Visitor" | Not found. | — | Could not confirm labels |
| S5: digital iqama, work card, driving license, national address | Not found on an official page in this session. | — | Could not confirm |
| Problem 1: code goes to old number → update in Absher | Consistent with SDAIA (code goes to the Absher number). | SDAIA | OK |
| 2025 | Reported: since Aug 2025 the app's government services work from abroad without a Saudi SIM. | Arab News PK **[secondary]** https://www.arabnews.pk/saudi-arabia/tawakkalna-app-expands-daily-digital-services-for-more-than-36-million-users-3003000 | Note only |

**Suggested corrections**
- `needs` add: "You are 15 or older"
- S2 → "Open the app and choose to register (pick the option for citizens and residents)."
- Problem 1 answer → "The code goes to the number registered in Absher. Change it first — see [change your Absher mobile number](/en/guides/change-absher-mobile-number/)."

### update-passport-info

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Done online by the employer (Absher Business) | Absher card: the employer or an authorised representative updates the worker's passport. Absher Business: My Business Services → Update passport information for residents; immediate. Domestic workers/dependents: Absher individuals (Labor Services / Family Members Services → Update passport information). | Absher "Update Passport Information" card; Absher Business guide "Electronic Services Update passport information"; my.gov.sa servicedetails/nj-9C673B30-4665-4FD9-88BF-25C7FD853B55 (index excerpts) | OK |
| Fee SAR 69 incl. VAT | Okaz and Saudi Gazette (Apr 2025) report Absher's announcement of SAR 69 incl. VAT. The my.gov.sa card (older) says **Free**. No current official page with SAR 69 found. | Okaz **[secondary]** https://www.okaz.com.sa/news/local/2191524 ; Saudi Gazette **[secondary]** https://www.saudigazette.com.sa/article/650800 ; my.gov.sa nj-9C673B30 | Could not confirm from a primary source; keep "shown in Absher" |
| 18 or older | Okaz/Saudi Gazette. | same **[secondary]** | Secondary only |
| Old passport not lost, no huroob, no traffic violations | Absher card: no traffic violations on the iqama record; not reported absent from work. Okaz: pledge that the previous passport is not lost. | Absher card; Okaz | OK |
| Missing conditions | Absher: only **once every 5 years**; not allowed if the current (old) passport has **more than 12 months** of validity left; iqama must be valid; the resident must be **inside the Kingdom**; the new passport data must match. | Absher card; my.gov.sa card; Okaz | **Add** |
| S3 menu: My Services → Passports → Resident Identity Services → Update passport information | This is the Absher individuals path (Okaz). For a company's Absher Business account the path is My Business Services → Update passport information for residents. | Okaz; Absher Business guide | Partly wrong for companies |
| S4: Absher reads number and expiry from the photo | Okaz: the system reads the passport number and expiry automatically; the photo must be very clear. | Okaz **[secondary]** | OK (secondary) |
| Problem 4: two passports / family on passport → Jawazat | Okaz: another passport, or a lost previous passport → in person at Jawazat. | Okaz | OK |
| Problem 3: "reported: at least 90 days for exit/re-entry, 60 days for final exit" | Confirmed on the Absher visa card in the first batch. | first batch report | Drop "reported" |
| `source` = Saudi Gazette | The site rule requires an official page. | CLAUDE.md | **Fix** |

**Suggested corrections**
- `fee` → "Shown in Absher before paying (reported in 2025 as SAR 69 including VAT)"
- `needs` add: "Your old passport has less than 12 months left", "Your iqama is valid and you are inside Saudi", "Passport not updated online in the last 5 years"
- S3 → "Give your company's PRO/HR a clear photo of the new passport's data page. In Absher Business they open **My Business Services → Update passport information** for residents. (For a domestic worker or family member, the sponsor uses Absher: Workers or Family Members services → Update passport information.)"
- S4 → "…The employer confirms the pledge and pays the fee shown."
- Problem 3 answer → "Exit/re-entry and final exit visas need a valid passport on your record (Absher: at least 90 days for exit/re-entry, 60 days for final exit)."
- `source` → my.gov.sa servicedetails/nj-9C673B30-4665-4FD9-88BF-25C7FD853B55 (or the Absher card URL), once a person has opened it.

### qiwa-contract

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Qiwa Individuals login with Nafath | Qiwa login accepts national ID / iqama number or email; Nafath is offered. | https://sso.qiwa.sa/en-GB/ (index excerpt) | OK; Nafath is not the only way |
| S3–S5: read the contract, approve; if wrong do not approve | HRSD Contract Management: after the employer creates the contract, the employee can **approve, reject or request an amendment** in the Qiwa individuals account. If both approve, the contract is certified by HRSD. | https://www.hrsd.gov.sa/en/ministry-services/services/إدارة-العقود ; HRSD news https://www.hrsd.gov.sa/en/media-center/news/240720241 (index excerpts) | OK; add "request amendment" |
| Problem 1: Qiwa contract is the official record | HRSD 2025 guideline: once both approve, the contract is documented and enforceable through integration with the Ministry of Justice. | HRSD guideline Oct 2025 PDF (see check-salary) | OK |
| Free | No fee for the employee. | HRSD | OK |
| `verified` false and no `last_checked` | — | — | Add `last_checked` |
| Deadline to respond | No official deadline found. | — | — |

**Suggested corrections**
- S5 → "If everything is correct, approve it. If something is wrong, choose **request amendment** (or reject) and talk to your company. Once you approve, the contract becomes a documented contract that can be enforced."
- `needs[1]` → "A Nafath account (or your Qiwa password)"
- `source` → HRSD Contract Management page above.

### qiwa-employment-certificate

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Log in to Qiwa individual account | HRSD/my.gov.sa: apply through the Qiwa individual account. | https://my.gov.sa/en/services/19310 ; HRSD "Request for employment certificate" (index excerpts) | OK |
| S2: Services → Employment Certificates (under Manage employment) | HRSD: log in, open "Services", select "Employment Certificates" under "Manage employment". | HRSD service page (the guide's `source`) | OK |
| Free, immediate | HRSD listing: Immediately, Free, no requirements. | same | OK |
| Salary certificate without company approval | Qiwa services page: issue, view and download salary certificates and experience certificates without business-owner approval. | https://www.qiwa.sa/en/services (index excerpt) | OK |
| Service (experience) certificate after the job ends | HRSD (Nov 2023): workers can get the Service Certificate electronically through Qiwa when the contract ends. | https://www.hrsd.gov.sa/en/media-center/news/151120231 | OK |
| S4: choose the entity that asked for it | Not found. | — | Could not confirm |
| S5: old requests stay in the list | Qiwa knowledge centre: the account shows pending certificates and previously approved or rejected ones. | https://knowledge-center.qiwa.sa/en/employees/manage-qiwa-individual-account/managing-your-qiwa-individual-account (index excerpt) | OK |

**Suggested correction:** S4 → "Select the job and fill in any details the form asks for (some forms ask who the certificate is for, for example a bank or an embassy). Submit the request."

### newborn-birth-registration-iqama

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Hospital records the birth in MOH system first | Absher Register Newborn card: a birth notification must be recorded in the Ministry of Health system; births inside Saudi only. | Absher "Register Newborn Service - Card"; https://my.gov.sa/en/services/21554 ; https://my.gov.sa/en/services/112099 (index excerpts) | OK |
| Register in Absher within 30 days | Absher/my.gov.sa: for a resident's newborn, no more than 30 days from birth (citizens 360). | same | OK |
| S2: My Services → Civil Affairs → Newborn Registration | Absher FAQ: "Civil Affairs Services" → "Newborn Registration Service". | Absher FAQ https://www.absher.sa/wps/wcm/connect/individuals/contents/individuals/FAQs_EN | OK |
| S3: choose national address, pay delivery, certificate delivered | Absher: choose a registered address, complete the request and pay the delivery fee. If the certificate is not printed, the delivery fee can be refunded within 30 days. Civil Affairs fines must be paid first. | Absher card | OK; add "pay any Civil Affairs fines first" |
| Problem 1: >30 days → Civil Affairs appointment, late fine | Absher FAQ: registration after 30 days carries a delay fine. Amount not given. An older Absher FAQ answer says residents cannot use the service (conflicts with the newer cards). | Absher FAQ | OK |
| S5: add the baby as dependent and issue iqama (add-newborn / Tawasul) | Absher: Family Members Services → Iqama Issuance. Conditions: pay the iqama fee and any delay fine; medical insurance for sponsorees; fingerprint/photo only for those over 6. The Tawasul route comes from blogs. | my.gov.sa "Issuing a Residence Permit (Iqama)" servicedetails/14589 ; Absher user guide (index excerpts) | OK; Tawasul unconfirmed; add insurance |
| S6: book Jawazat appointment to collect the iqama | Absher: the iqama is **delivered by Saudi Post** to the Wasel (national) address. Blogs say some cases still need a Jawazat visit to print. | my.gov.sa 14589 (index excerpt) | Partly wrong |
| Monthly dependent fee | SAR 400/month per dependent (first batch, GDP notice). | first batch report | OK |
| Problem 3: first 30 days under mother's insurance | No CHI (Council of Health Insurance) page found. | — | Could not confirm |
| S4: some embassies want MOFA attestation | Not checked (embassy-specific). | — | Could not confirm |
| `source` = Absher homepage | — | — | Use the Register Newborn page |

**Suggested corrections**
- S3 → "…Pick the baby, check the details and choose your national address. Pay any Civil Affairs fines and the delivery fee, then submit. The certificate is delivered to your address."
- S5 → "Once the passport is ready, issue the baby's iqama in Absher (Family Members → Iqama Issuance, or the option Absher shows for a newborn). The baby needs health insurance, and the iqama fee and dependent fee must be paid first."
- S6 → "When approved, the iqama is usually sent by Saudi Post to your national address. If Absher asks you to visit, book a Jawazat appointment — see the [Absher appointment guide](/en/guides/absher-appointment/). Plan for the monthly dependent fee — see the [dependent fee guide](/en/guides/pay-dependent-fee/)."
- Problem 3 answer → "Ask your insurer or HR how long the baby is covered under the mother's policy, and add the baby to a policy quickly. Absher needs valid insurance for the iqama."
- `source` → my.gov.sa/en/services/21554

---

## 3. Claims that could not be confirmed from a primary source

1. When new Absher appointment slots open, and that Jawazat asks people to visit only for services not available online (absher-appointment).
2. Absher app menu names "Digital Identity → Update Mobile Number" before login, the face-only scan, and the 10-minute wait (change-absher-mobile-number). Official pages describe a fingerprint captured with the camera.
3. That es.hrsd.gov.sa NonSaudiEmpInquiry still works and shows the company's Nitaqat colour (check-company-nitaqat). Not opened (also open in the first batch).
4. The list of cases that allow transfer without the employer's approval for non-domestic workers: Red company, unpaid salary 3 months, undocumented contract, expired iqama (check-company-nitaqat). Only the domestic-worker rule is official; the rest is from Saudi Gazette / ARY [secondary].
5. GOSI app language list (Bengali, Urdu, Hindi, Nepali) and its exact certificate menu items (check-gosi).
6. svp.qiwa.sa labels, iqama-number search, result wording and the 5-year validity (check-professional-verification).
7. Mudad: worker has 3 days to accept or reject the employer's explanation; silence = accepted (check-salary-wage-protection). Secondary: Saudi Gazette 654131, DLA Piper, Pinsent Masons.
8. mutasil.cst.gov.sa/individuals URL, and the date-of-birth field (check-sims-on-iqama).
9. That registering a number already used on another Absher account moves it (open-absher-account).
10. Absher account lock behaviour (reset-absher-password).
11. Tawakkalna "Citizen / Resident / Visitor" screen and the list of digital cards on the home screen (tawakkalna-app).
12. Passport-update fee SAR 69 and the 18+ condition (update-passport-info). Secondary: Okaz 2191524, Saudi Gazette 650800. The older my.gov.sa card says Free.
13. Qiwa employment-certificate step "choose the requesting entity" (qiwa-employment-certificate).
14. Newborn iqama via Tawasul, newborn covered by the mother's insurance for 30 days, and embassy MOFA-attestation rules (newborn-birth-registration-iqama).
15. Every official-page figure above comes from search-index excerpts. In this session my.gov.sa redirected to a maintenance page, moi.gov.sa did not load after a retry, and absher.sa, hrsd.gov.sa, qiwa.sa, gosi.gov.sa, cst.gov.sa, sdaia.gov.sa and apps.apple.com were blocked by the session's network settings. Open the pages once before editing fees or rules.

## 4. Changes in 2025–2026 that affect this batch

- **Apr 2025:** residents' passport details can be updated online through Absher / Absher Business (update-passport-info). Fee reported as SAR 69.
- **Feb 2025:** Labor Law amendments in force (see first batch). **Oct 2025:** HRSD guideline makes an approved Qiwa contract a documented, enforceable contract; unpaid wages can go to enforcement with a 5-day employer response window (qiwa-contract, check-salary-wage-protection).
- **2025:** stricter Mudad wage monitoring (late pay, large deductions, wages not recorded for 90+ days) reported [secondary].
- **Sep 2026:** HRSD work-permit guide: an establishment must not have been Red for 8 consecutive weeks to issue or renew work permits (check-company-nitaqat).
- **Aug 2025:** Tawakkalna services usable from abroad without a Saudi SIM, reported [secondary].
