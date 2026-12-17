# Guide fact-check, December 2026 (batch B: daily life, vehicles, bills, health, religion, safety)

Checked: 2026-12-17. Scope: 15 English guides in `src/guides/en/`, all still `"verified": false`.
No guide file was edited. This is a desk check against published sources. A person still has to walk every step in the real app before any guide is marked verified.
Method and format follow `docs/research/guide-check-2026-12.md` (batch A).

## How this was checked, and its limits

- **Primary sources first:** balady.gov.sa / momah.gov.sa, ejar.sa / rega.gov.sa, cst.gov.sa, haj.gov.sa / spa.gov.sa, hrsd.gov.sa, moh.gov.sa, sama.gov.sa, absher.sa, the official App Store listings.
- **Network limit (important):** from this session, `my.gov.sa` answered but redirected every page to `maintenance.dga.gov.sa` (tried twice, 30 seconds apart), and `moi.gov.sa` did not answer at all. Every other official host listed above (balady, ejar, rega, najm, nusuk, haj, se.com.sa, cst, sama, moh, momah, hrsd, spa, absher, musaned, apps.apple.com) was refused by the session's network settings. **No official page could be opened in full.** All evidence for official pages comes from the search engine's index excerpts of those pages ("index excerpt"). Before changing a fee in a guide, open the page yourself.
- **Secondary sources** (Saudi Gazette, Arab News, Gulf News, Argaam, Khaleej Times, expat blogs) are cited only where no official excerpt was found, and are marked **[secondary]**.
- Where a fact changed in 2025-2026, the row says so.

---

## 1. Summary

| Guide | Status | Most important issue |
|---|---|---|
| balady-health-certificate | OK (minor) | Steps match Balady. Fee can now be stated (Balady lists a service cost of 60), processing takes 4-10 days (guide says 30 min), and Apple Pay is not a listed payment method. |
| check-vehicle-insurance | OK (minor) | Flow matches every description found. Add the fine (SAR 100-150, monitored automatically every 15 days since Oct 2023) [secondary]. `source` is only the Absher homepage. |
| ejar-rent-contract | needs fix | Since 15 Jan 2024 residential rent **must** be paid through Ejar (mada or SADAD biller 153); cash receipts are not accepted. The guide says Ejar "can" show bills. Riyadh rent freeze (Sept 2025) is missing. Ejar fee is the landlord's [secondary]. "7 days to approve" not confirmed. |
| get-sim-card | OK (minor) | Fingerprint rule and CST check service match. The CST service is called "Inquire about my numbers" (Arqami), not "My Number". Expats are limited to 2 prepaid SIMs [secondary]. |
| hajj-for-residents | needs fix | The 1447 facts are right (registration 6 Ramadan 1447, priority to first-timers, SADAD, 1966) but the guide misses the age 15 minimum, the payment deadline rules and the 1447 permit enforcement (SAR 20,000 fine, deportation and 10-year ban for residents). The 23 Feb date is reported as 23 or 24 Feb. |
| musaned-domestic-worker | needs fix | Since 1 Jan 2026 employers **must** pay every domestic worker's salary through Musaned (bank or digital wallet). The guide says "can". |
| najm-accident-report | OK | Numbers 199033 (call) and 920000560 (WhatsApp), 911/997/993 and the app flow all match. Only the `source` (App Store link) should be najm.sa. |
| nusuk-umrah-permit | needs fix | Missing: Umrah permits are not issued from 1 Dhu al-Qa'dah to 14 Dhu al-Hijjah (1447 rule). Rawdah: one permit per 365 days (except "Instant Track" near the mosque), and a missed booking blocks you for a year. Makkah-entry answer is confusing. |
| open-bank-wallet-account | OK (minor) | General and safe. `source` should be the SAMA licensed-entities list, so readers can check a wallet is licensed. |
| pay-electricity-bill | needs fix | Saudi Electricity Company renamed itself **Saudi Energy (SE)** in Feb 2026; bank apps may list it under the new name. `last_checked` missing, `source` is the homepage. SADAD biller code 002 [secondary]. |
| pay-mobile-internet-bill | OK (minor) | Steps are generic and correct. `source` is the my.gov.sa homepage (wrong agency) and `last_checked` is missing. Add CST escalation (after 5 days, call 19966). |
| renew-istimara | OK (minor) | SAR 100/year for a private car and the Fahas/insurance/fines checks match all sources [secondary]. Newer cars also pay a fuel-efficiency fee (since Oct 2023), so "Absher shows the exact fee" must stay. Renewal can be for more than one year. |
| report-scam-kollona-amn | OK (minor) | Absher label is "Financial Fraud Reports" (Public Security), first described for mada-card fraud. Kollona Amn login method not confirmed. |
| sehhaty-appointment | OK | MOH pages match: residents eligible, book → centre → service → date/time, change/cancel, 937. |
| vehicle-driving-authorization | could not confirm | Flow matches guides. "Free" conflicts with one source (SAR 1.75 + VAT), and the maximum length (6 or 12 months) is unclear. No official page reached. |

---

## 2. Guide by guide

### balady-health-certificate

| Claim in guide | What the source says | Source | Verdict |
|---|---|---|---|
| Service "Issuance of Health Certificate" on Balady app / balady.gov.sa | Service exists, electronic only (portal and app). Separate services exist for renewal, status inquiry, cancellation, digital certificate display and seasonal certificate. | https://balady.gov.sa/en/services/issuance-health-certificate (index excerpt); https://momah.gov.sa/en/node/7069 (index excerpt) | OK |
| Shop's authorised person can apply | "Submit the health certificate request on the Balady platform by the worker or an authorized representative of the establishment." | Balady beneficiary user guide (Nov 2026) https://balady.gov.sa/sites/default/files/guide-2026-11/Health%20Certificate%20Issuance%20Service%20User%20Guide%20-%20Beneficiary.pdf (index excerpt) | OK |
| Steps: licence and profession check → MOH medical exam → health-education course if required → pay → print | Renewal card lists the same sequence: verify licence and profession, medical exam at MOH, health education program "if applicable", pay, print. | https://www.balady.gov.sa/en/services/renewal-health-certificate (index excerpt) | OK |
| Menu "Health certificates → Issuance of Health Certificate" | User guide: Services menu → search "Health Certificates" → choose issuance → "Start Service". | User guide PDF above | OK (add "Start Service") |
| Fee "per Balady's fee rules (shown when you apply)" | Service page shows "Service Cost 60" with a fee calculator. Currency is not in the excerpt (SAR implied). | Balady service page (index excerpt) | Could be more specific |
| Payment: SADAD, mada, Visa/Mastercard **or Apple Pay** | Page lists Sadad, Visa, Mastercard, Mada. Apple Pay not listed. | same | Apple Pay not confirmed |
| `time`: 30 | "Execution time of service is 4-10 Days" (MOMAH: 10 days). | same; momah.gov.sa/en/node/7069 | The 30 min is only the filing time; say the wait |
| Seasonal health certificate exists | Service "Issuance of seasonal health certificate" exists. | https://www.balady.gov.sa/en/services/issuance-seasonal-health-certificate (index excerpt) | OK |
| Digital certificate shown to inspectors | "Digital health certificate display" service; certificate has a QR code verified through Balady. | https://balady.gov.sa/en/services/digital-health-certificate-display (index excerpt) | OK |
| Shop fined if worker has no certificate | Not found on Balady excerpts (MOMAH says the *service* itself has no fines). The penalty is in the municipal violations schedule, not reached. | — | Could not confirm |

**Suggested corrections**
- `fee` → "Balady service fee (the service page lists 60, checked Dec 2026; the app shows the exact amount) + the medical check fee"
- S6 → "Pay the service fee in the app (SADAD, mada, Visa or Mastercard)."
- Add to S7: "Balady says issuing takes about 4 to 10 days."
- S2 → "Go to **Services**, search **Health Certificates**, choose **Issuance of Health Certificate** (or *Renewal* if you already have one) and tap **Start Service**. Your shop's authorised person can also apply for you."

### check-vehicle-insurance

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Absher → Vehicles → car → insurance company, status, expiry | Guides describe the insurer name and expiry shown in Absher vehicle details. No official Absher page reached. | Gonsure blog **[secondary]** https://www.gonsure.com/en/blog/article/117/vehicle-insurance-inquiries ; Sayarabay **[secondary]** https://www.sayarabay.com/car-news/how-to-check-car-insurance-validity-in-saudi-arabia | Plausible; could not confirm from a primary source |
| Najm app → My Vehicles (add car by plate) | Two guides describe "My Vehicles" → "+" → enter plate → insurer, policy no., validity date. | same **[secondary]** | Plausible; could not confirm |
| Tawakkalna → vehicles | Not checked (no source found). | — | Could not confirm |
| "Driving without valid insurance can bring a fine" | Traffic Law amendment: no valid insurance = fine SAR 100-150. Since Oct 2023 the Traffic Department monitors it electronically, once every 15 days while the car is uninsured. | Saudi Gazette **[secondary]** https://saudigazette.com.sa/article/636349 | OK; add the amount and the automatic check |
| New policy takes time to show | Consistent with insurer upload to Najm. | — | OK |
| `source` = absher.sa homepage | — | — | Use a specific page |

**Suggested corrections**
- `summary` → "See your car's insurance company and expiry date in Absher or the Najm app. Driving without valid insurance is fined (reported SAR 100-150), and cameras check it automatically."
- Add to S6: "Since 2023 an uninsured car is checked by the system again every 15 days, and each check can bring a new fine."

### ejar-rent-contract

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Every home rental must be registered on Ejar | REGA/Ejar rules require registration; the Sept 2025 Riyadh provisions state all contracts must be registered through Ejar. | REGA news https://rega.gov.sa/en/media-center/news-announcements/in-line-with-hrh-crown-prince-s-directive-to-take-several-measures-to-achieve-balance-in-the-real-estate-sector-in-riyadh-approval-has-been-issued-for-regulatory-provisions-aimed-at-regulating-the-relationship-between-landlords-and-tenants/ (index excerpt) | OK |
| Landlord or licensed agent creates the contract | Consistent with Ejar practice. | Ejar | OK |
| Tenant reviews and approves through Nafath | Consistent. Exact button names (Approve / Reject with reason) not confirmed from Ejar. | — | Labels need a person to check |
| "Both sides must approve within about 7 days, or the contract goes back to draft" | No Ejar page or FAQ found that gives a deadline. | — | **Could not confirm** |
| Notice in Absher | Not found. | — | Could not confirm |
| `fee`: "agree with the landlord who pays it" | Ejar clarified (Oct 2025) that the residential fee (SAR 125/year) is the **landlord's** responsibility, and late payment by the landlord does not affect the tenant's contract. | KSA Expats **[secondary]** https://ksaexpats.com/?p=48578 ; Amlak **[secondary]** https://amlak.net.sa/en/87506/ | Out of date / misleading |
| Q3: "Ejar can show rent bills that you pay by mada or SADAD" | REGA: from **15 Jan 2024**, rent for new residential contracts is paid only through Ejar's digital channels (mada, or SADAD biller **153**); receipts issued outside these channels are no longer accepted. Money reaches the landlord within 5 business days. | REGA https://rega.gov.sa/en/media-center/news-announcements/restricting-rent-payment-for-residential-contracts-through-digital-channels-starting-15-january/ (index excerpt); Saudi Gazette **[secondary]** https://saudigazette.com.sa/article/639276 | **Too weak: it is mandatory** |
| Missing (2025 change) | From 25 Sept 2025, inside Riyadh's urban boundary: no rent increase for 5 years (existing and new contracts); a landlord cannot refuse renewal except for non-payment, safety defects, or own/first-degree-relative use; contract data counts as correct if no one objects within 60 days of registration; fines up to 12 months' rent. Other cities may follow by REGA decision. | REGA news above (index excerpt); Saudi Gazette **[secondary]** https://saudigazette.com.sa/article/655270 ; Argaam **[secondary]** https://www.argaam.com/en/article/articledetail/id/1853870 | Add |
| `source` = ejar.sa homepage | — | — | Use the REGA payment notice |

**Suggested corrections**
- `fee` → "The Ejar registration fee for a home is the landlord's to pay (Ejar, 2025). Agent's commission, if any, is agreed separately."
- S5 → "If all is correct, approve. If something is wrong, reject and write the reason; the agent corrects it and sends it again. Check the details within 60 days: in Riyadh the contract details count as accepted if nobody objects in that time."
- Q3 answer → "Pay rent only through Ejar: by mada, or by SADAD (biller 153) with the bill number Ejar gives. Since January 2024, cash or a transfer outside Ejar is not accepted as proof that you paid."
- New Q: "I live in Riyadh. Can my landlord raise the rent?" → "From September 2025, rents inside Riyadh city are frozen for five years, and the landlord cannot refuse to renew except in a few cases (for example unpaid rent). Check the latest rules on Ejar."
- Remove "within about 7 days, or the contract goes back to draft" unless a person confirms it in Ejar.

### get-sim-card

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Fingerprint required to buy a SIM | Biometric (fingerprint) registration for SIM buyers started in 2016; data checked with the National Information Center. | Saudi Gazette **[secondary]** https://saudigazette.com.sa/article/174628 ; BiometricUpdate **[secondary]** https://www.biometricupdate.com/201601/biometrics-registration-for-sim-cards-begins-in-saudi-arabia | OK (no CST page reached) |
| New arrival buys on passport/border number, then moves to iqama | Consistent. Zain also authenticates visitor SIMs via Absher ("Yaqoot"). | Zain https://sa.zain.com/about/?p=6937 (index excerpt) | OK |
| Airport counters STC, Mobily, Zain | Consistent with operators; no official list. | — | OK |
| Operators: STC, Mobily, Zain, Virgin, Lebara, Salam | All are CST-licensed operators/MVNOs. | — | OK |
| Q5: CST "My Number" service | CST service is **"Inquire about my numbers"** (Arqami / أرقامي), free, immediate; shows numbers and data SIMs registered to your ID. Lines under a company CR do not show. | https://www.cst.gov.sa/en/services/nquire-about-my-numbers (index excerpt); CST service level agreement https://www.cst.gov.sa/en/about/service-level-agreement | Name wrong |
| Missing | Expats may hold at most 2 prepaid SIMs (voice or data). | Saudi Gazette 2017 **[secondary]** https://saudigazette.com.sa/article/501325 | Could not confirm it is still current |
| `source` = cst.gov.sa homepage | — | — | Use the CST service page |

**Suggested corrections**
- Q5 answer → "Use CST's free service **Inquire about my numbers** (Arqami) on cst.gov.sa or the CST app. It lists every number and data SIM registered to your iqama."
- `source` → `https://www.cst.gov.sa/en/services/nquire-about-my-numbers`

### hajj-for-residents

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Registration for Hajj 2026 opened 23 Feb 2026 (Ramadan 6) | Ministry/SPA: registration for domestic pilgrims for 1447 opened on **6 Ramadan 1447**. News gives 23 Feb or 24 Feb. | haj.gov.sa https://haj.gov.sa/en/Media-Center/Ministry-News/2026/Ministry-of-Hajj-and-Umrah-Opens-Registration-for-Domestic-Pilgrims-for-the-1447-H-Season (index excerpt); SPA https://www.spa.gov.sa/en/N2528268 (index excerpt) | OK; keep the Hijri date, drop the Gregorian or say "around" |
| Nusuk app / nusuk.sa only official channel | Confirmed; contracts only with licensed companies listed in Nusuk. | same | OK |
| Valid iqama | "Citizens and residents with valid residency permits." Also: minimum age **15**, health requirements. | same | Incomplete |
| Book package when booking opens; pay through SADAD before deadline or cancelled | Booking opened 15 Ramadan 1447. Payment through SADAD; unpaid bookings were cancelled automatically: 72 hours to pay, cut to 6 hours near the end (until 27 Dhu al-Qa'dah). | SPA/haj.gov.sa (index excerpt); Saudi Gazette **[secondary]** https://saudigazette.com.sa/article/659454 | OK; add the short deadline |
| Priority to first-timers | Priority to those who have not performed Hajj, until end of Shawwal. | same | OK |
| Unified number 1966 | "For inquiries… 1966." | same | OK |
| Direct Hajj is for pilgrims from abroad | Direct Hajj 1448 registration opened 1 Dec 2026 on hajj.nusuk.sa for pilgrims from abroad. No domestic 1448 date announced yet (as of 17 Dec 2026). | Saudi Gazette **[secondary]** https://saudigazette.com.sa/article/666672 | OK |
| Missing (1447 enforcement) | From 1 Dhu al-Qa'dah to 14 Dhu al-Hijjah 1447: entering Makkah/holy sites for Hajj only with a permit, residents included. Fine up to SAR 20,000 for Hajj without a permit; expatriates are deported with a 10-year entry ban; up to SAR 100,000 for anyone who transports or shelters violators. Visit-visa holders barred. | MOI announcement as reported by Arab News **[secondary]** https://www.arabnews.com/node/2640010 ; Khaleej Times **[secondary]** https://www.khaleejtimes.com/world/gulf/hajj-2026-rules-saudi-arabia-permit-violations-fine-deportation | Add (primary MOI page not reached) |

**Suggested corrections**
- S1 → "Registration for residents opens once a year. For Hajj 1447 (2026) it opened on 6 Ramadan 1447 (late February 2026). The 1448 (2027) date is not announced yet: follow the Ministry of Hajj and Umrah."
- `needs[0]` → "A valid iqama, and age 15 or over"
- S5 → "Pay through **SADAD** (bank app) before the deadline shown. In 1447 the time to pay was 72 hours, and only 6 hours near the end. Unpaid bookings are cancelled automatically."
- New Q: "Can I go for Hajj without a permit?" → "No. In 1447 a person caught doing Hajj without a permit was fined up to SAR 20,000, and an expatriate was deported and banned from Saudi for 10 years. Helping or driving someone without a permit was fined up to SAR 100,000."

### musaned-domestic-worker

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Worker app "Musaned – domestic labor" | App Store listing "Musaned - domestic labor" (id1659263483) lets workers view contracts and rights. Developer name not confirmed. | https://apps.apple.com/sa/app/id1659263483 (index excerpt); Ajel **[secondary]** https://english.ajel.sa/news/ker2bvoir | OK |
| Contract confirmed by SMS link + iqama + code | Not found in any source. HRSD describes contract and salary documentation, not the worker confirmation flow. | HRSD service page (guide `source`, not reached) | Could not confirm |
| S4: employers **can** pay through approved digital wallets | Mandatory e-wage for domestic workers in phases: Jul 2024 (new arrivals), Jan 2025 (>4 workers), Jul 2025 (3+), Oct 2025 (2+), **1 Jan 2026 all employers without exception**. Paid through Musaned to approved banks and digital wallets; a mada card is issued for cash withdrawal. | HRSD news https://hrsd.gov.sa/en/media-center/news/130520241 (index excerpt); Arab News **[secondary]** https://arabnews.com/node/2627040 ; Khaleej Times **[secondary]** https://www.khaleejtimes.com/world/gulf/saudi-arabia-mandatory-e-salary-domestic-workers-january-1-2026 | **Out of date (2026 change)** |
| Complaint in the app with tracking number | Third-party 2026 guide says workers can file complaints and request transfers in the worker app with a tracking number. No official page reached. | Wego **[secondary]** https://blog.wego.com/musaned-saudi/ | Could not confirm from a primary source |
| Transfer between employers in Musaned | Same secondary source. | same | Could not confirm |

**Suggested corrections**
- S4 → "Check your salary payments. Since January 2026, every employer must pay a domestic worker's salary through Musaned into a bank account or an approved digital wallet, so each payment is recorded. If you are paid in cash only, that is against the rules: keep a note of dates and amounts."
- New Q: "How do I get cash?" → "Your wallet comes with a mada card. Withdraw at any ATM."

### najm-accident-report

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Call 199033, WhatsApp 920000560 | Gulf News: call centre 199033, WhatsApp 920000560, or the Najm app (when at least one party is insured). stc's emergency-numbers page also lists 920000560 for Najm. | Gulf News **[secondary]** https://gulfnews.com/living-in-uae/transport/saudi-arabia-involved-in-a-car-accident-heres-what-you-need-to-do-1.1726060913184 ; stc https://www.stc.com.sa/en/personal/support/support-library/emergency-numbers.html | OK (najm.sa not reached) |
| 911, 997 ambulance, 993 traffic | Consistent with stc emergency list. | stc page above | OK |
| Najm decides fault and sends report to insurer | Consistent with Najm's role. | Gonsure **[secondary]** https://www.gonsure.com/en/blog/article/115/What%20is%20Najm's%20role%20in%20the%20event%20of%20an%20accident | OK |
| No insurance → Muroor | Najm handles cases where at least one car is insured. | Gulf News above | OK |
| App "Najm \| نجم" | App Store id953140409 (title "Najm \| نجم"). | https://apps.apple.com/app/id953140409 (index) | OK |

**Suggested corrections:** none to the text. Change `source` to najm.sa once someone opens it.

### nusuk-umrah-permit

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Permit free in Nusuk; don't pay anyone | No fee found for the permit; no source says there is one. | — | Plausible; could not confirm from a primary source |
| Log in with iqama + phone code | Not confirmed (Nusuk may now use Nafath). | — | Could not confirm |
| Rawdah needs a separate permit | Confirmed. Booking is generally **once every 365 days**; repeat visits possible only through "Instant Track" when near the Prophet's Mosque; a booking you neither use nor cancel blocks you for a year. Entry by barcode. | Saudi Gazette **[secondary]** https://www.saudigazette.com.sa/article/657160 ; Gulf News **[secondary]** https://gulfnews.com/world/gulf/saudi/saudi-arabia-worshippers-close-to-prophets-mosque-can-repeat-visit-to-al-rawda-al-sharifa-1.500012438 | Incomplete |
| Q1: "Outside Hajj season, yes with a permit" | Mixes two permits. A resident needs a Nusuk permit for **Umrah**, not to enter Makkah. In 1447, Umrah permits were not issued from 1 Dhu al-Qa'dah to 14 Dhu al-Hijjah for anyone (citizens, residents, GCC); entering Makkah in that period needed a work/residence permit for Makkah or a Hajj permit. | Gulf News **[secondary]** https://gulfnews.com/world/gulf/saudi/saudi-arabia-all-visit-visas-barred-from-hajj-access-1.500511572 ; Khaleej Times **[secondary]** (above) | Confusing; add the Umrah pause |
| Slots fill in Ramadan | Consistent. | — | OK |

**Suggested corrections**
- Q1 answer → "For Umrah you always need a Nusuk permit. You do not need a permit just to enter Makkah outside the Hajj season. From 1 Dhu al-Qa'dah to about 14 Dhu al-Hijjah, Umrah permits are not issued, and only people with a Hajj permit or a Makkah work/residence permit may enter. Check the latest announcement before you travel."
- Add to S3: "A Rawdah permit can usually be booked once every 365 days. If you cannot go, cancel early: a missed booking blocks you for a year."

### open-bank-wallet-account

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Use a bank or wallet licensed by SAMA | SAMA publishes the list of licensed payment service providers (e-money / payment institutions) and tells consumers to deal only with licensed entities. 32 payment providers licensed by May 2026. | https://sama.gov.sa/en-US/LicenseEntities/Pages/Licensed_Payment_Service_Providers_companies.aspx (index excerpt); https://sama.gov.sa/en-US/News/Pages/news-1063.aspx | OK |
| Nafath approval, selfie, number match with Absher | Standard digital onboarding; bank-specific. | — | Plausible; bank-specific |
| Never share OTP | Consistent with SAMA/MOI warnings. | — | OK |
| `source` = sama.gov.sa homepage | — | — | Use the licensed list |

**Suggested corrections**
- S1 → "Choose a bank or wallet licensed by SAMA (check the name in SAMA's list of licensed entities on sama.gov.sa). Download the app only from its official Google Play or App Store page…"
- `source` → the SAMA licensed-providers page above.

### pay-electricity-bill

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| "Saudi Electricity Company", app "SE" | Shareholders approved renaming to **Saudi Energy** on 25 Feb 2026; new identity launched 26 Feb 2026 ("SE Saudi Energy"). Bank apps may list the biller under the new name. | Argaam **[secondary]** https://www.argaam.com/en/article/articledetail/id/1883292 ; Arab News **[secondary]** https://www.arabnews.com/node/2634637 | **Out of date (2026 change)** |
| Pay via bank app SADAD with account number | SADAD biller code for electricity is 002; the account number is the bill identifier. Guest bill view on se.com.sa. | SAMA SADAD https://www.sama.gov.sa/en-US/payment/Pages/SADAD.aspx ; Life in Saudi Arabia **[secondary]** https://lifeinsaudiarabia.net/sadad-biller-codes-in-saudi-arabia/ | OK; code only secondary |
| `last_checked` | Missing. | — | Add |

**Suggested corrections**
- S1 → "Download the official **SE** app of Saudi Energy (until 2026 called Saudi Electricity Company) from Google Play or the App Store."
- S4 → "To pay, open your bank app, go to SADAD bill payments and add **Saudi Energy** (it may still show as Saudi Electricity Company, biller code 002) with your account number."
- Add `"last_checked": "2026-12-17"` only after a person checks the app.

### pay-mobile-internet-bill

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Pay in provider app or SADAD | Consistent (operators are SADAD billers). | SAMA SADAD page | OK |
| Q: line stopped → contact provider | CST: complain to the provider first; if it is closed without a fix or not solved in **5 days**, escalate to CST with the provider's reference number (CST call centre **19966**, answer within 30 business days). | https://www.cst.gov.sa/en/services/Telecom-Complaints-Escalation (index excerpt); CST SLA | Incomplete |
| `source` = my.gov.sa homepage | Wrong agency for telecom. | — | Change to CST |
| `last_checked` | Missing. | — | Add |

**Suggested corrections**
- Q1 answer → "After paying, the line can take a short time to work again. If not, complain in the provider's official app and keep the reference number. If it is not fixed in 5 days, escalate to the regulator CST (cst.gov.sa or 19966) with that number."
- `source` → `https://www.cst.gov.sa/en/services/Telecom-Complaints-Escalation`

### renew-istimara

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Often SAR 100/year for a private car; Absher shows exact fee | SAR 100/year private car. A fuel-efficiency based fee applies to newer cars since 22 Oct 2023. Renewal can be bought for more than one year. | Yallamotor **[secondary]** https://yallamotor.com/news/comprehensive-car-registration-guide-saudi-arabia-2026-steps-fees-documents-55029 ; CarSwitch **[secondary]** https://ksa.carswitch.com/en/newsroom/renew-istimara-via-absher | OK (no MOI page reached) |
| Needs valid Fahas, insurance, no unpaid fines | All sources agree. | same | OK |
| SADAD → Traffic → vehicle registration renewal, then Absher → My Vehicles → Renew Vehicle Registration | Consistent across sources; bank menu labels vary by bank. | same | OK; labels need a person |
| Q2: driving with expired istimara is fined | Fine exists (amount not confirmed from a primary source). | — | OK as worded |

**Suggested corrections**
- `fee` → "Shown in Absher. About SAR 100 a year for a private car; newer cars may also pay a fuel-efficiency fee. You can renew for more than one year."

### report-scam-kollona-amn

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Kollona Amn is a Public Security app for scams, harassment, cybercrime, trafficking | Consistent with a 2026 law-firm guide. Official app page not reached. | Commoner Law **[secondary]** https://commoner-law.com/saudi/scams-fraud-recovery/reporting-cybercrime-saudi-arabia | Could not confirm from a primary source |
| Login with iqama + phone code | Not confirmed. | — | Could not confirm |
| Absher: My Services → Public Security → Report Financial Fraud | Absher: My Services → Public Security → **"Financial Fraud Reports"** → new report (describe method, give the account the money went to). Launched 2024 for mada-card fraud. | Saudi Gazette **[secondary]** https://www.saudigazette.com.sa/article/642946 | Label slightly different |
| 911 / 999 | 911 unified number; 999 police where 911 is not yet live. | stc emergency list | OK |
| Call bank first | Consistent with Public Prosecution / SAMA advice. | — | OK |

**Suggested corrections**
- S7 → "For money fraud with a mada card you can also report in Absher: **My Services → Public Security → Financial Fraud Reports**. Have the account number the money went to."

### sehhaty-appointment

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Residents can book in Sehhaty | MOH service card: target audience is all individuals, citizens or residents. | https://www.moh.gov.sa/en/eServices/Sehhaty/Pages/Appointment-booking-on-Sehhaty.aspx (index excerpt) | OK |
| Book → centre → clinic/doctor → date/time → confirm; change/cancel later | MOH portal guide and booking PDF give the same order; SMS confirmation; modify/cancel allowed. | https://www.moh.gov.sa/en/Documents/MOH_Portal_User_Guide_EN.pdf ; https://www.moh.gov.sa/en/eServices/cards/Documents/Appointment-Booking-service-EN.pdf | OK |
| MOH line 937 | "Contact MOH's unified line (937) to book an appointment, make a complaint, or ask for help." | MOH pages (index excerpt) | OK |
| Free booking | No fee mentioned. | — | OK |

**Suggested corrections:** none.

### vehicle-driving-authorization

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Absher → Vehicles → car → Issue Driver Authorization | Guides agree; confirmed by SMS code. | Sayarabay **[secondary]** https://www.sayarabay.com/car-news/vehicle-authorization-in-saudi-arabia-everything-you-need-to-know ; Motory **[secondary]** https://ksa.motory.com/en/news/how-to-authorize-someone-to-drive-your-car-via-absher-10378 | Plausible; no Absher page reached |
| Driver must accept in own Absher | Several guides agree. | same | Plausible |
| Requirements: valid istimara, insurance, licence, no fines | Guides agree. | same | Plausible |
| `fee`: free inside Saudi | One guide lists SAR 1.75 + VAT for an inside-Kingdom authorization. Others say free. | Sayarabay **[secondary]** | **Conflict; could not confirm** |
| Start and end date | Max length given as 6 months by one source, 1 year by another. | secondary | Could not confirm the limit |

**Suggested corrections**
- `fee` → "Shown in Absher (free or a very small fee inside Saudi Arabia; driving abroad needs a separate international authorization)"
- Keep the rest until a person walks it in Absher.

---

## 3. Claims that could not be confirmed from a primary source

1. Every official page in this report was read only as a search-index excerpt: my.gov.sa redirected to a maintenance page, moi.gov.sa did not answer, and all other official hosts were blocked by this session's network settings. Open them once before editing fees.
2. Balady: payment by Apple Pay; the fine for a shop whose worker has no certificate; the currency of "Service Cost 60" (balady-health-certificate).
3. Absher and Tawakkalna insurance display, Najm "My Vehicles" flow, and the SAR 100-150 no-insurance fine (check-vehicle-insurance). Secondary: Saudi Gazette 636349.
4. Ejar: the "about 7 days to approve or back to draft" rule, the Absher notice, the exact Approve/Reject labels, and the landlord-pays-the-fee clarification (secondary: KSA Expats, Amlak) (ejar-rent-contract).
5. The current 2-prepaid-SIM limit for expats (secondary, 2017) and a CST page for the fingerprint rule (get-sim-card).
6. Hajj 1447: exact Gregorian opening date (23 or 24 Feb 2026), and the MOI text of the SAR 20,000 fine / 10-year ban (secondary: Arab News, Khaleej Times) (hajj-for-residents).
7. Musaned worker app: SMS contract confirmation, in-app complaint with tracking number, transfer service (secondary: Wego) (musaned-domestic-worker).
8. Nusuk login method (iqama + OTP or Nafath), no fee for the Umrah permit, and the Rawdah 365-day rule (secondary) (nusuk-umrah-permit).
9. SADAD biller code 002 for Saudi Energy, and whether bank apps already show the new name (pay-electricity-bill).
10. Istimara fee SAR 100/year, fuel-efficiency fee, and the expired-istimara fine amount (renew-istimara).
11. Kollona Amn scope and login; Absher "Financial Fraud Reports" label (secondary: Saudi Gazette 642946) (report-scam-kollona-amn).
12. Driving authorization fee (free vs SAR 1.75 + VAT) and maximum length (6 vs 12 months) (vehicle-driving-authorization).
13. Najm numbers 199033 / 920000560 were confirmed only through news and stc, not najm.sa (najm-accident-report).
