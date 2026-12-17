# Guide fact-check, December 2026

Checked: 2026-12-17. Scope: 15 English guides in `src/guides/en/` that are still `"verified": false`.
No guide file was edited. This is a desk check against published sources. A person still has to walk every step in the real app before any guide is marked verified.

## How this was checked, and its limits

- **Primary sources first:** absher.sa, my.gov.sa, moi.gov.sa, hrsd.gov.sa, laws.boe.gov.sa, qiwa.sa, mofa.gov.sa, ksavisa.sa, musaned.com.sa, mof.gov.sa, rulebook.sama.gov.sa, spa.gov.sa, bb.org.bd.
- **Network limit:** the research session could not open `my.gov.sa` or `moi.gov.sa` directly (the hosts were blocked by the session's network settings). The evidence for those sites comes from the search engine's index excerpts of the official pages, not from a full page load. Each item below says when that is the case ("index excerpt"). Before changing a fee, open the page yourself.
- **Secondary sources:** news (Saudi Gazette, Arab News, Gulf News, TBS, Prothom Alo) are cited only when no primary page could be reached, and are marked **[secondary]**.
- **Official pages disagree with each other in places.** For example, Absher has old and new service cards with different fees or validity windows. Where that happens, both are listed, and the suggestion is to send readers to the amount shown in the app.

---

## 1. Summary

| Guide | Status | Most important issue |
|---|---|---|
| pay-iqama-renewal-fee | needs fix | Say plainly that the law puts the iqama fee on the employer (Labor Law Art. 40). `last_checked` is missing and `source` is only the Absher homepage. |
| pay-dependent-fee | needs fix | The SADAD "refund" step (S7) contradicts the official notice, which says dependent fees cannot be refunded. The SAR 400 amount is right. |
| extend-exit-reentry-visa | needs fix | Two conflicting iqama rules (90 days in `needs` vs. 7 days in S5). Absher says 7 days. The 180-day extension cap is missing. |
| family-exit-reentry-visa | OK (minor) | The fees match. Add the 90-day passport minimum and the "inside the Kingdom" condition. |
| check-final-exit | OK (minor) | The rules match the Jawazat statements. The SAR 1,000 fine and the 30/60-day iqama rule come only from news reports. |
| claim-end-of-service | OK (minor) | The formulas and Art. 88 deadlines match the law. Article numbers follow the pre-2025 text, so note that the law was amended in Feb 2025. |
| labor-complaint | needs fix | HRSD friendly settlement does not take domestic workers (they go through Musaned, which is correct in the guide). "Hearings are held online" is too absolute. The 12-month limit is right. |
| qiwa-accept-transfer | could not confirm | The "about 10 days" deadline and the status labels could not be confirmed. Add the official rule that the new employer has 14 days in Absher/Muqeem after approval. |
| report-lost-iqama | could not confirm | The SAR 1,000/2,000/3,000 fine and the Muqeem menu path come only from news reports. The official 24-hour police-report rule for theft is missing. |
| renew-driving-license | OK (minor) | SAR 40/year and the 180-day window match. One Absher page says 365 days, so tell readers to go by Absher. |
| get-driving-license | needs fix | SAR 40/year is the renewal rate. The issuance fee could not be confirmed. Holders of a recognised foreign license are exempt from the test. |
| pay-traffic-fines | needs fix | The 50% discount campaign ended 18 Apr 2025. Mention the standard 25% early-payment reduction and the Efaa platform. Biller 093 is right. |
| family-visit-visa | needs fix | Since Feb 2025, Bangladesh, India, Pakistan and 11 other nationalities get single-entry visit visas only. The sponsor must hold a work iqama. Processing time is now 1 business day. |
| extend-family-visit-visa | OK (minor) | SAR 100, the 7-day/3-day window, insurance and the 180-day cap all match. The multiple-entry answer should mention the 2025 single-entry rule. |
| remittance-incentive | needs fix | The step "above Tk 5 lakh needs documents" is out of date: Bangladesh Bank removed the document requirement in May 2022. The 2.5% is still in force for FY2026-27. |

---

## 2. Guide by guide

### pay-iqama-renewal-fee

| Claim in guide | What the source says | Source | Verdict |
|---|---|---|---|
| "In most cases the employer pays the iqama fee" (S1, needs) | Labor Law Art. 40: the employer bears "the fees for issuing and renewing residence permit (Iqama) and work permit, and the fines resulting from their delay." | https://www.hrsd.gov.sa/en/knowledge-centre/articles/64434 ; https://laboreducation.hrsd.gov.sa/en/labor-education/293 ; BOE translation https://laws.boe.gov.sa/Files/Download/?attId=704cf56e-eb7a-4ddb-8c28-adbb01244dc6 | Too weak: it is the law, not just "most cases" |
| Fee "Shown in the app" | The Muqeem iqama renewal card lists SAR 650 (index excerpt). Delay is penalised (MOI: double fee if not renewed on time). | https://www.my.gov.sa/wps/portal/snp/servicesDirectory/servicedetails/14785 (index excerpt); MOI "Iqama System Violations & Penalties" (index excerpt) | OK, keep "shown in the app" |
| SADAD → Passports (Jawazat) → iqama renewal | SADAD carries MOI/Jawazat payments. The exact menu label in each bank app could not be confirmed. | https://www.sama.gov.sa/en-US/payment/Pages/SADAD.aspx | Could not confirm the label |
| Renewal done by employer through official systems | The Muqeem renewal card is for establishments, and the renewal is done in Muqeem / Absher Business. | my.gov.sa servicedetails/14785 (index excerpt) | OK |

**Suggested corrections**
- S1 → "Ask your company first. By Saudi Labor Law (Article 40) your employer must pay the iqama and work permit fees, and any late fine. You should not pay this yourself unless you are paying for a family member."
- `needs[2]` → "Check first: by law your company pays this fee (Labor Law Article 40)"
- Add `"last_checked"` and change `source` to the HRSD article above.

### pay-dependent-fee

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| SAR 400/month per dependent, SAR 4,800/year | The General Directorate of Passports (GDP) notice set the fee in stages, reaching SAR 400/month from July 2020. It is charged in advance when an iqama is issued or renewed, or an exit re-entry or final exit visa is issued. No change has been announced through Dec 2026. A Sept 2025 cabinet decision about "work fees for dependents" concerns dependents who take jobs, not this levy. | MOI/GDP notice "GDP begins collection of fees on dependents, companions" (moi.gov.sa, index excerpt). Cabinet decision: Argaam **[secondary]** https://www.argaam.com/en/article/articledetail/id/1845454 | OK |
| Paid by SADAD | GDP notice: paid in advance through SADAD. | same | OK |
| S7: unused balance "can be refunded through your bank's SADAD refund option" | GDP notice: the fees are paid in advance through SADAD "and are unrefundable". No official page was found describing a SADAD refund of dependent fees. | same | **Wrong, or at least unconfirmed** |
| Q: pay in parts (e.g. every 3 months) | Not confirmed. The GDP notice says "annually in advance". Quarterly iqama renewal for workers exists, but no official page was found for dependents. | same | Could not confirm |
| Final exit for a family member needs the fees up to the exit date | GDP notice: a final exit requires paying the fees owed up to the date of application. | same | Supports S2 |

**Suggested corrections**
- S7 → "Before you pay many months ahead, check the period you really need. The official notice says these fees are not refunded. If you think you overpaid, ask Jawazat through Absher (Tawasul) before you pay more."
- Q3 answer → "Absher shows how much is needed for the service you choose. Pay that amount for each person. The months must cover the iqama or visa period you need."

### extend-exit-reentry-visa

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| needs: "Enough iqama validity: at least 90 days after the new return date" | Absher: the return date must be no later than **7 days** before the iqama expires. | Absher card "Extend Exit/Re-Entry Visa for Sponsorees outside Kingdom" https://www.absher.sa/wps/portal/individuals/static/guide/service-contents/ (link in search results); my.gov.sa/en/services/269426 (index excerpt) | **Wrong, and contradicts S5** |
| S5: return date at least 7 days before iqama expiry | Same as above. | same | OK |
| Fee from outside: single SAR 200/month, multiple SAR 400/month | The Absher card (older version) lists SAR 100 single / SAR 200 multiple per month. Saudi Gazette reports that the extra-month fee is doubled when the holder is outside the Kingdom (100→200, 200→400). | Absher card above; Saudi Gazette **[secondary]** https://saudigazette.com.sa/article/628476 | Plausible. The current amount could not be confirmed from a primary source |
| Worker cannot extend own visa; company uses Muqeem / Absher Business | The service is for the sponsor. The beneficiary must be outside the Kingdom. | Absher card; Absher FAQ | OK |
| S3 menu: "My Services → Passports → exit re-entry visa section" | Absher FAQ gives the path as **Family Members / Workers → Visa Services**, then the extend option. | Absher FAQ https://www.absher.sa/wps/wcm/connect/individuals/contents/individuals/FAQs_EN | Menu label probably wrong |
| Missing | Total extension cannot go beyond 180 days. Each dependent is a separate request. No extension if the person is flagged absent (huroob) or deceased. | Absher FAQ; Absher card | Add |
| Expired visa → MOFA service | MOFA "Request for extending a return visa": for a resident outside whose return visa has **expired or is about to expire**. It is filed on the KSA Visa platform and needs a reason and proof. The fee is listed as SAR 79 on one MOFA page and SAR 200 on my.gov.sa. | https://www.mofa.gov.sa/en/eservices/Pages/svc97.aspx ; https://www.mofa.gov.sa/en/eservices/Pages/Extension-of-Return-Visa.aspx | OK. The fee conflicts, so don't print one |

**Suggested corrections**
- `needs[1]` → "Enough iqama validity: the new return date must be at least 7 days before the iqama ends"
- S3 → "…log in to Absher. Go to **Family Members** (or **Workers** for a domestic worker) → **Visa Services**, pick the person and choose **Extend Exit Re-Entry Visa**."
- Add to S4: "The total extension cannot go past 180 days."
- Fee line → "Shown in Absher/Muqeem before you pay (reported: about SAR 200 a month for a single visa and SAR 400 for a multiple visa when extended from outside Saudi)"

### family-exit-reentry-visa

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Single SAR 200 up to 2 months + SAR 100/extra month; multiple SAR 500 up to 3 months + SAR 200/extra month | The my.gov.sa exit re-entry card shows a base price of SAR 200 (index excerpt). The full table appears only in Jawazat statements reported by the press. | https://www.my.gov.sa/wps/portal/snp/servicesDirectory/servicedetails/9143 (index excerpt); Gulf News **[secondary]** https://gulfnews.com/living-in-uae/relocate/moving-to-saudi-arabia-all-you-need-to-know-about-the-exitre-entry-visa-1.1673364074549 | OK (full table secondary) |
| No refund after cancelling | Absher FAQ: "fees are not refunded after visa cancellation." | Absher FAQ | OK |
| Passport "valid for the whole trip" | Absher: passport must be valid at least **90 days** for an exit re-entry visa (60 days for final exit). The person must be inside the Kingdom when the visa is issued. Traffic fines must be paid. | Absher card "Issuance of Exit/Re-Entry or Final Exit Visa" http://absher.sa/wps/vanityurl/en/guide/Issuance-of-exit-reentry-final-exit-visa | Incomplete |
| Visa cannot go past iqama validity | Consistent with the Absher rules. | same | OK |
| Menu: Family Members → Visa Services → Issue Exit Re-entry Visa | Consistent with Absher FAQ wording. | Absher FAQ | OK; confirm the labels in the app |

**Suggested correction:** `needs[1]` → "Family member's iqama valid, and passport valid for at least 90 days (Absher's rule). The person must be inside Saudi when the visa is issued."

### check-final-exit

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Passport valid at least 60 days | The Absher individuals card says 60 days for final exit (90 for exit re-entry). The older Absher Business guide (Oct 2021) says 90 days in one place. | Absher card above; Absher Business guide PDF (v6, Oct 2021) | OK; note that some employer screens may ask for 90 |
| No car registered, traffic fines paid | Absher: the person must have no vehicle registered in his name, and violations must be settled. | Absher card | OK |
| Iqama <30 days → renew; 30–60 days → visa lasts until iqama ends; ≥60 → 60 days | Jawazat statement as reported by Saudi Gazette. The my.gov.sa Muqeem card says the visa must be used within 2 months. | Saudi Gazette **[secondary]** https://saudigazette.com.sa/article/648480 ; my.gov.sa servicedetails/14780 (index excerpt) | Could not confirm from a primary source |
| Not leaving → employer cancels and pays SAR 1,000 | Absher: cancellation must happen within 60 days of issue, otherwise "fines will be applied according to the regulations" (no amount). SAR 1,000 comes from a Jawazat statement reported by Saudi Gazette. | Absher Business e-services guide https://www.absher.sa/wps/wcm/connect/business/business+portal/eservices+user+guide/electronic+services/services_7_en ; Saudi Gazette **[secondary]** https://saudigazette.com.sa/article/583257 | Keep "reported as" |
| HRSD inquiry page es.hrsd.gov.sa/…NonSaudiEmpInquiry.aspx | Not checked in this session (host not opened). | — | Could not confirm the page still works |

No change is required. Optionally add: "A previous unused visa must be cancelled first (Muqeem rule)."

### claim-end-of-service

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| ½ month per year for first 5 years, 1 month after; part years count; last wage | Art. 84 | HRSD "End-of-service award regulations" https://www.hrsd.gov.sa/en/knowledge-centre/articles/317 | OK |
| Resignation: 0 under 2 yrs, ⅓ 2–5, ⅔ 5–10, full ≥10 | Art. 85 | same | OK |
| Women: full award if leaving within 6 months of marriage / 3 months of birth; force majeure | Art. 87 (woman), force majeure same article | same; BOE translation | OK |
| Art. 88: pay within 1 week (employer ends / contract expires), 2 weeks (worker ends) | Art. 88 text matches. HRSD's penalty schedule fines late payment. | BOE translation; HRSD Labor Law PDF https://www.hrsd.gov.sa/sites/default/files/2023-02/Labor.pdf | OK |
| Iqama/levy/exit re-entry costs are the employer's | Art. 40 | HRSD article 64434 | OK |
| Art. 80: no award on proven misconduct | Consistent with Art. 80. | BOE translation | OK |
| 2025–2026 change | The Labor Law amendments (Royal Decree M/44) took effect 19 Feb 2025. They mainly change resignation handling (the employer must answer within 30 days or the resignation is accepted) and the worker's notice period (30 days on an open-ended contract). No change to the Art. 84/85 formulas was found. HRSD has published an amended consolidated text (Nov 2025). | HRSD amendments summary https://www.hrsd.gov.sa/sites/default/files/2025-03/Amendments%20to%20Labor%20Law%20Articles_0.pdf ; amended text https://www.hrsd.gov.sa/sites/default/files/2025-11/labor-law.pdf ; Clyde & Co **[secondary]** https://www.clydeco.com/es/insights/2025/03/ksa-labour-law-amendments-resignations | Check article numbers against the amended text |

**Suggested addition (S3):** "If you resign, give notice in writing. Since February 2025 the notice period for a worker on an open-ended contract is 30 days, and if the employer does not answer a resignation within 30 days it counts as accepted." Before publishing this, confirm the wording against the amended Art. 75/79 text.

### labor-complaint

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Free | The HRSD service page lists no fee. | https://www.hrsd.gov.sa/en/ministry-services/services/269970 | OK |
| File via HRSD / Qiwa / my.gov.sa, choose friendly settlement | The HRSD "Friendly Settlement for Labor Disputes" service is the first stage, filed electronically. Qiwa lists it among its common services. | HRSD 269970; https://www.qiwa.sa/en/services | OK |
| After no agreement → Labor Court; "Hearings are held online through Najiz" | The case goes to the labor court. MOJ runs remote hearings and the Taradhi conciliation platform through Najiz, but the sources do not say that every labor hearing is online. | MOJ Taradhi news https://www.moj.gov.sa/English/MediaCenter/news/Pages/NewsDetails.aspx?itemId=1070 | Too absolute |
| 19911 | HRSD Unified Call Centre is 19911. Hours: Sun–Thu (the contact page and a 2023 news item give different hours). | https://www.hrsd.gov.sa/en/contact-us/communicate-ministry | OK |
| Not heard after 12 months from end of job | Art. 222 (pre-2025 numbering). The same 12-month bar is in the amended text (Art. 234 in HRSD's English translation), unless the court accepts an excuse or the employer acknowledges the debt. The HRSD service page also says a claim must be filed within 12 months. | BOE https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/08381293-6388-48e2-8ad2-a9a700f2aa94/1 ; HRSD 269970 | OK |
| Domestic workers → Musaned or 19911 | The HRSD friendly settlement service excludes domestic labour. Musaned runs its own friendly settlement service. | HRSD 269970; https://musaned.com.sa/en/friendly-settlement | OK |
| Representative | The HRSD page says someone filing for you needs a power of attorney. | HRSD 269970 | Add to the "agent" Q |

**Suggested correction (S6):** "If there is no agreement, the case is sent to the Labor Court (Ministry of Justice). Many sessions can be attended online through Najiz. The court tells you whether you must attend in person."

### qiwa-accept-transfer

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Worker accepts/rejects in Qiwa individual account | Qiwa: the employee transfer service for individuals lets workers "view, accept, or reject employee transfer requests from both your current and new employers." | https://www.qiwa.sa/en/services ; https://knowledge-center.qiwa.sa/en/employees/manage-qiwa-individual-account/managing-your-qiwa-individual-account | OK |
| Free for worker; transfer fees are the employer's | Art. 40: the employer pays transfer fees. | HRSD 64434 | OK |
| Accept within ~10 days | No official page found. | — | Could not confirm |
| Status labels ("Pending Completing Transfer In Absher by New Employer") and button labels | No official page found that quotes them. | — | Could not confirm; check in the app |
| After acceptance the new employer completes in Absher | Qiwa: after the transfer is approved, the new employer must act in Absher or Muqeem **within 14 days**, or the contract expires and is cancelled. | https://qiwa.sa/en/service-overview/business-owners/hire-employees/employee-transfer | Add |
| Freedom-of-movement transfer without current employer's consent | HRSD describes a separate path: the new employer sends a job offer, the worker accepts, and the current employer is notified. | https://www.hrsd.gov.sa/en/ministry-services/services/employee-transfer ; HRSD "Transfer of services from another employer (Freedom of movement)" | OK; could be linked |

**Suggested addition to S6:** "After you accept, the new employer has 14 days to finish the transfer in Absher or Muqeem. If they don't, the request is cancelled and must be sent again."

### report-lost-iqama

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Fine SAR 1,000 first loss, more for repeats | SAR 1,000 / 2,000 / 3,000 is reported by Arab News citing Jawazat. Gulf News reports SAR 500 for the replacement plus a SAR 1,000 fine. No official MOI/Absher page found. | Arab News **[secondary]** https://arabnews.com/node/545131 ; Gulf News **[secondary]** https://gulfnews.com/world/gulf/saudi/saudi-arabia-sr500-for-replacement-of-lost-residence-permit-1.90827534 | Could not confirm from a primary source |
| Theft | The same reports say that reporting a theft to police within 24 hours (with a sponsor letter) avoids the fine. | same **[secondary]** | Missing from guide; add as "reported" |
| Employer reports in Muqeem; head of family in Absher | Not found on official pages (MOI's lost-document pages found were for the Saudi national ID). | — | Could not confirm |
| Digital iqama in Absher | Absher offers digital documents. | Absher | OK |

**Suggested correction (S1):** "If it was stolen, report it to the police at once, ideally within 24 hours, and keep the report. It is reported that a theft reported within 24 hours avoids the lost-iqama fine."

### renew-driving-license

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| About SAR 40/year private license | Absher "Renew Driving License" card: SAR 40 per year for a private license (motorcycle SAR 200 / 10 yrs). Periods are 2, 5 or 10 years. | Absher card (link in search results, "Renew Driving License - Card"); my.gov.sa servicedetails/6013 (index excerpt) | OK |
| Online renewal when <180 days left | my.gov.sa and the Absher user guide say less than 180 days. Another Absher page shows less than 365 days. | same | Conflict; tell readers to go by Absher |
| Medical check at approved centre | Confirmed. | same | OK |
| Fines must be paid | Confirmed as a condition. | same | OK |
| Public (transport) licenses | Absher FAQ: a public license cannot be renewed through Absher. | Absher FAQ | Add |
| Late-renewal fine | Not checked against the traffic violations table. | — | Could not confirm |

**Suggested correction (S1):** "Online renewal opens near the end of the license (Absher currently shows less than 180 days left; if the button appears earlier, you can renew). A public/transport license cannot be renewed in Absher. Book a Muroor appointment."

### get-driving-license

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| License SAR 40/year | The SAR 40/year rate is on the **renewal** card. The issuance card on my.gov.sa shows a "Price 200.0" without explaining it, and another page just says "pay the required fees". | my.gov.sa/en/services/112124 (index excerpt); servicedetails/8174 (index excerpt) | Could not confirm the issuance fee |
| Book driving school through Absher | Confirmed: Traffic → Issue Driving License → choose an appointment at a driving school. | my.gov.sa 112124 (index excerpt) | OK |
| Medical test (eye, blood group) at approved centre | Confirmed. | same | OK |
| Exchange of home license only for approved countries | my.gov.sa: holders of a valid foreign or international license recognised in the Kingdom are exempt from the test. MOI lists requirements: original license + Arabic translation, iqama and passport copy, and a sponsor letter. | my.gov.sa 112124; MOI "KSA license" page (index excerpt) | OK; add the sponsor letter |
| "New residents can usually drive for a short time on a foreign license" | No official rule found for residents. The one-year rule found applies to **visitors**. | Arab News **[secondary]** https://www.arabnews.com/node/1326711/saudi-arabia | Could not confirm; keep vague or remove |
| Age 18+ | my.gov.sa | same | Add to needs |

**Suggested corrections**
- `fee` → "License fee shown in Absher before you pay (renewals are SAR 40 a year), plus medical and driving-school fees"
- S10 → "Pay the license fee by SADAD. Absher shows the exact amount for the years you choose."

### pay-traffic-fines

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Biller "Traffic Violations", code 093 | MOF SADAD page lists "093 · Ministry of Interior – Traffic violations" (old page). The SAMA rulebook names the biller "Ministry of Interior - Traffic Violations", with the ID number as the bill number. | https://www.mof.gov.sa/en/eservices/Pages/SADAD.aspx ; https://rulebook.sama.gov.sa/en/entiresection/4807 | OK |
| Source page | MOF "Payment of government violations registered against individuals": pay through the **Efaa** platform (Nafath login), then SADAD or Mada/credit card. Open to citizens, residents and visitors. | https://www.mof.gov.sa/en/w/payment-of-government-violations-registered-against-individuals | OK; Efaa could be added as a second channel |
| "Watch for discount periods" | The 50% reduction on fines before 18 Apr 2024 ran until 18 Apr 2025 after one extension. No new campaign was found for 2025–2026. Under the amended Traffic Law (Art. 75), a standard 25% reduction applies when paid within the legal period, except for some serious violations. | SPA https://spa.gov.sa/en/N2190905 ; Saudi Gazette **[secondary]** https://saudigazette.com.sa/article/642251 | Update |
| No bank account → friend's app | SAMA rulebook: banks may accept government fees (traffic, passports) from people **without accounts**, at the branch. | rulebook.sama.gov.sa entiresection/4807 | Add a safer option |
| Unpaid fines block services | Absher conditions for visas, final exit, license renewal and iqama renewal all require settled violations. | Absher cards above | OK |

**Suggested corrections**
- Q1 answer → "Yes. Unpaid fines block iqama renewal, exit re-entry and final exit visas, and license renewal. Many fines get a 25% reduction if you pay within the period shown on the violation. The 50% campaign ended in April 2025."
- Q3 answer → "Any bank branch can take a SADAD government payment from someone without an account. Or ask a person you trust to pay with your iqama number, and keep the receipt."

### family-visit-visa

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| Platform visa.mofa.gov.sa | MOFA now runs the service on the **KSA Visa** unified platform (ksavisa.sa), with Nafath or platform login. visa.mofa.gov.sa still exists, and MOFA pages refer to the KSA Visa Platform. | https://www.mofa.gov.sa/en/eservices/Pages/Family-Visit-Visa.aspx ; https://ksavisa.sa/explore-visa-options | Check which URL the app opens today |
| Who can be invited: wife, children, parents; others case by case | MOFA: first-degree relatives (parents, spouse, children). | https://www.mofa.gov.sa/en/eservices/Pages/svc13.aspx | OK |
| Sponsor needs a "valid iqama" | MOFA/my.gov.sa: the resident must hold a **work** iqama, not a dependent iqama. The request may need attestation by the employer or chamber of commerce. | MOFA svc13; my.gov.sa servicedetails/8268 (index excerpt) | **Incomplete** |
| Approval ~3 working days | The newer MOFA page says 1 business day (the older version said 3). | MOFA Family-Visit-Visa.aspx | Out of date |
| Fee shown during application | The MOFA page lists SAR 379 for the service. | same | OK; could mention |
| S4 "choose single or multiple entry" | Since 1 Feb 2025, nationals of 14 countries (Algeria, **Bangladesh**, Egypt, Ethiopia, **India**, Indonesia, Iraq, Jordan, Morocco, Nigeria, **Pakistan**, Sudan, Tunisia, Yemen) get **single-entry** visit visas only, valid 30 days. Issuance of short-term visas to them was paused around Hajj (Apr–Jun 2025). No official notice was found that restores multiple entry. | EY **[secondary]** https://taxnews.ey.com/news/2025-0960 ; Gulf News **[secondary]** https://gulfnews.com/world/gulf/saudi/saudi-arabia-suspends-short-term-visas-for-14-countries-ahead-of-hajj-season-1.500085267 ; Fragomen **[secondary]** https://www.fragomen.com/insights/saudi-arabia-suspension-of-multiple-entry-visa-for-certain-nationals.html | **Out of date for most readers.** No primary MOFA notice found |
| Visitor documents | my.gov.sa: visitor passport valid 6 months; visitors under 18 must come with a guardian. | my.gov.sa/en/services/18563 (index excerpt) | Add |

**Suggested corrections**
- `needs[0]` → "A valid **work** iqama (a dependent's iqama cannot invite) and the Nafath app"
- S4 → "Enter your relative's details exactly as in the passport, choose the visit type and length, and attach the documents. Note: since 2025, relatives from Bangladesh, India, Pakistan and some other countries can usually get only a single-entry visa. The platform shows what is allowed."
- Q2 answer → "MOFA says about 1 working day, sometimes longer."

### extend-family-visit-visa

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| SAR 100 per extension | Absher FAQ and the service card: SAR 100 per extension. | Absher "Extension of Visit Visa - Card" (absher.sa service-contents); Absher FAQ PDF | OK |
| Insurance covering the new period | Absher: insurance must cover the requested extension period. | same; MOI notice "Health insurance is prerequisite for family visit visa extension" | OK |
| ≤7 days left or expired ≤3 days | Absher: "remaining period … seven days or less, and not to exceed the visa expiry of more than three days". The visitor must be inside the Kingdom. | Absher card | OK |
| Total stay 180 days | GDP: max 180 days. A 2019 notice says "180 days from the date of entry". | SPA/MOI notices (index excerpt) | OK |
| Menu "Extend Visit Visa" | The Absher service is named **"Extension of Visit Visa"**, under Family Members / domestic workers services. | Absher card | Use the exact label |
| Jawazat 992 | Not confirmed from a primary page in this session. | — | Could not confirm |
| Multiple-entry Q | The 2025 single-entry rule for 14 nationalities (see family-visit-visa) means most readers' relatives hold single-entry visas. | see above | Update |

**Suggested correction (S4):** "…choose **Extension of Visit Visa**." Add to Q3: "Since 2025, visitors from Bangladesh, India, Pakistan and some other countries usually get a single-entry visa."

### remittance-incentive

| Claim | Source says | Source | Verdict |
|---|---|---|---|
| 2.5% added on legal-channel remittances | Bangladesh Bank: 2% from 1 July 2019, raised to 2.5% from 1 Jan 2022. The FY2026-27 budget (11 June 2026) keeps 2.5%. | BB quarterly remittance report https://www.bb.org.bd/pub/quaterly/remittance_earnings/remittance%20january-march%20fy25.pdf ; budget: Prothom Alo **[secondary]** https://en.prothomalo.com/business/local/mv650guvu4 , BSS **[secondary]** https://www.bssnews.net/national-budget-2026-2027/394791 | OK (budget speech itself on mof.gov.bd not reached) |
| Automatic, no application | Banks pay it on receipt. | BB quarterly report | OK |
| Example Tk 50,000 → Tk 1,250 | 2.5% × 50,000 = 1,250 | arithmetic | OK |
| S6: above Tk 5 lakh the bank may ask for documents | BB FE circular letter No. 15 of 23 May 2022 ("Easing disbursement of cash incentive…") removed the document requirement for remittances above USD 5,000 / Tk 5 lakh, "until further notice". No later reversal was found. | BB circular index https://www.bb.org.bd/en/index.php/mediaroom/circular (title only); TBS **[secondary]** https://www.tbsnews.net/economy/no-document-needed-avail-cash-incentives-remittance-over-tk5-lakh-425290 | **Out of date** |
| Q: incentive paid later | In 2026 banks reported a large unpaid reimbursement backlog from the government (Tk 7,550 crore), which can delay credits. | TBS **[secondary]** https://www.tbsnews.net/economy/banking/banks-hit-tk5000cr-remittance-incentive-backlog-1463311 | Supports the Q |
| source = bb.org.bd homepage | — | — | Use the specific report/circular URL |

A Bangladesh Bank FEPD-2 circular dated 12 Nov 2026 exists (https://www.bb.org.bd/mediaroom/circulars/fepd-2/nov122026fepd-212e.pdf), but its content could not be read. Check it before publishing.

**Suggested correction (S6):** "There is no amount limit for the bonus. Since May 2022, Bangladesh Bank does not require documents even for transfers above Tk 5 lakh. A bank may still ask questions about very large or unusual transfers."

---

## 3. Claims that could not be confirmed from a primary source

1. Lost-iqama fine SAR 1,000 / 2,000 / 3,000, the 24-hour police rule for theft, and the Muqeem "report loss" menu path (report-lost-iqama). Best source is secondary: Arab News.
2. Exit re-entry extension fee from outside Saudi: SAR 200/month single, SAR 400/month multiple (extend-exit-reentry-visa). The Absher card shows the older 100/200. Secondary: Saudi Gazette 628476.
3. Full exit re-entry fee table (500 for 3 months + 200 per month, multiple) (family-exit-reentry-visa). Secondary: Gulf News.
4. Final exit: SAR 1,000 cancellation fine, and the 30/60-day iqama rule (check-final-exit). Secondary: Saudi Gazette 583257, 648480.
5. Whether es.hrsd.gov.sa NonSaudiEmpInquiry page still works (check-final-exit). Not opened.
6. Dependent fee: paying by quarters, and any SADAD refund route (pay-dependent-fee). The official notice says the fees are non-refundable.
7. Qiwa: about 10 days to accept, and the exact status and button labels (qiwa-accept-transfer).
8. Bank-app menu labels for SADAD → Passports → iqama renewal / dependent fees (pay-iqama-renewal-fee, pay-dependent-fee). These differ per bank and need a person to check.
9. Driving license issuance fee (get-driving-license). The my.gov.sa card shows "Price 200.0" without explanation.
10. How long a new resident may drive on a foreign license (get-driving-license).
11. Late-renewal fine for an expired driving license (renew-driving-license).
12. Jawazat phone 992 (extend-family-visit-visa).
13. That labor court hearings are all held online through Najiz (labor-complaint).
14. That the 2025 single-entry-only rule for 14 nationalities is still in force in Dec 2026, and a primary MOFA notice for it (family-visit-visa, extend-family-visit-visa). Secondary: EY, Fragomen, Gulf News.
15. Content of Bangladesh Bank FEPD-2 circular of 12 Nov 2026 (remittance-incentive).
16. Every my.gov.sa and moi.gov.sa figure above came from search-index excerpts, because those hosts could not be opened from this session. Open them once before editing fees.
