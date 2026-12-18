# Research notes: send-money-india and send-money-pakistan

Checked: 2026-12-17 (finished 2026-12-18). Guides written: `src/guides/en/send-money-india.json`, `src/guides/hi/send-money-india.json`, `src/guides/en/send-money-pakistan.json`, `src/guides/ur/send-money-pakistan.json`. All are `"verified": false`.

## How this was checked, and its limits

- **Every official site was blocked from this session.** The network settings refused sbp.org.pk, rbi.org.in, incometax.gov.in, npci.org.in, mea.gov.in, eoiriyadh.gov.in, pri.gov.pk, fbr.gov.pk, sama.gov.sa, 1link.net.pk, pasbanremittance.com and news sites. No page was opened in full.
- All evidence below comes from **search-engine excerpts**. Where the excerpt was of an official page, it is marked **[official, excerpt]**. Where only news carried it, it is marked **[secondary]**.
- **How the guides use this:**
  - Facts that are new, about a specific programme, or that carry an amount or date, and rest only on excerpts, go in as a caution ("⚠️ Reported (not yet confirmed on an official page): ").
  - Long-standing basic facts are stated plainly. These are: use licensed channels, what NRE and NRO accounts are, NRE interest being tax-free, and that unlicensed transfers are illegal. They have been stable for years and the official excerpts confirm them. A person should still open each page before marking the guides verified.
- No amount was put in a guide unless an excerpt of an official page gave it.

---

## Saudi side (both guides)

| Fact | Evidence | Source |
|---|---|---|
| SAMA publishes registers of licensed entities: local banks, payment service providers, and money exchange centers. Some Class (A) exchange centers may transfer money abroad; Class (B)/(C) may not. | [official, excerpt] | https://www.sama.gov.sa/en-US/Supervision/LicenseEntities/Pages/default.aspx · https://www.sama.gov.sa/en-US/Supervision/LicenseEntities/Pages/Licensed-Money-Exchangers-Centers.aspx · https://www.sama.gov.sa/en-US/Supervision/LicenseEntities/Pages/LocalBanks.aspx · https://www.sama.gov.sa/en-US/Supervision/LicenseEntities/Pages/Licensed_Payment_Service_Providers_companies.aspx |
| Banking activity without a licence is prohibited (Banking Control Law Art. 2); SAMA warns against unlicensed firms. | [official, excerpt] | https://rulebook.sama.gov.sa/en/node/5486 |
| Illegal transfers outside the banking system are treated as money laundering, with arrests reported. | [secondary] Not used as a specific penalty in the guides. | https://gulfnews.com/amp/world/gulf/saudi/saudi-arabia-nabs-expats-over-illegals-money-transfers-1.82324650 · https://raseef22.com/article/1069897-inside-saudi-arabias-covert-expat-money-laundering-schemes (2017; penalty figures there are old, not used) |

The guides link to the SAMA licensed-entities index and name no private company.

---

## India

| Fact | Evidence | Used as | Source |
|---|---|---|---|
| NRE account: for NRIs/PIOs, funded by money remitted from abroad, fully repatriable. NRO account: any person resident outside India, for bona fide rupee transactions. Current income in an NRO account is repatriable; principal can be sent out up to USD 1 million per financial year. | [official, excerpt] RBI FAQ "Accounts in India by Non-residents", as on 16 Jan 2025 | plain | https://rbidocs.rbi.org.in/rdocs/faqs/PDFs/ACCOUNTRESIDENTS16012025.PDF (guide `source`) · https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/Accountresidents16012025.pdf · https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10198 |
| NRE interest is tax-free. It was Sec. 10(4)(ii) of the 1961 Act, and the exemption is kept in Schedule IV of the Income-tax Act, 2025 (in force from 1 Apr 2026). | [official, excerpt] incometax.gov.in Non-Resident FAQ | plain (no section number given in the guide) | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/non%20resident%20-faq |
| NRO interest is taxable. | [official, excerpt] RBI FAQ table ("Taxable"); excerpt text was ambiguous | plain | same RBI FAQ |
| Inward remittances from Gulf exchange houses reach Indian banks under the RBI-approved Rupee Drawing Arrangement (vostro accounts of non-resident exchange houses). It is for personal remittances, including to NRI accounts and NRIs' families. | [official, excerpt]; the documents seen were 2010–2016 versions | plain (general wording only) | https://www.rbi.org.in/commonperson/english/scripts/FAQs.aspx?Id=1692 · https://www.rbi.org.in/commonman/Upload/English/Notification/PDFs/10MIVA010710.pdf · https://www.rbi.org.in/commonman/Upload/English/Notification/PDFs/14MCM0102014F.pdf |
| MTSS (cash pick-up): USD 2,500 cap per remittance; 30 remittances per beneficiary per calendar year; cash up to ₹50,000, more goes to the bank account. The Master Direction was updated 29 Sep 2026, and that text was not seen. | [official, excerpt], but of older versions | **caution** | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10868 · https://rbidocs.rbi.org.in/rdocs/notification/PDFs/36647.pdf · https://www.rbi.org.in/commonman/Upload/English/Notification/PDFs/13MTSS010714FL.pdf |
| UPI for NRE/NRO accounts with an international mobile number (NPCI circular, Jan 2023). Whether Saudi Arabia is on the country list: bank and news sources conflict, and the NPCI excerpt gave no list. | [official, excerpt] for the product; [secondary] for Saudi Arabia | **caution** | https://npci.org.in/what-we-do/upi-global/upi-for-nris/product-overview · https://www.idfcfirst.bank.in/finfirst-blogs/nri/upi-with-international-number · https://gulfnews.com/living-in-uae/ask-us/uae-nris-how-to-send-money-to-india-instantly-with-upi-1.1730986689238 · https://yourstory.com/2023/01/payments-regulator-lists-countries-allow-nre-nro-accounts-upi |
| India pays no government bonus or reward points on inward remittances. | No such scheme found in any search (this is a finding that something is absent). | plain | — |
| RBI Alert List of unauthorised forex entities; using unauthorised channels attracts penal action under FEMA. | [official, excerpt] (about forex platforms, not hawala by name) | supports the "illegal in India" line | https://www.rbi.org.in/scripts/bs_viewcontent.aspx?Id=4235 |

**India — not confirmed or left out:**
- Whether gifts or remittances to family are tax-free for the receiver under the 2025 Act. No official excerpt found, so it was left out.
- Indian Embassy Riyadh or MEA guidance on remittances. Not reached, and nothing used.
- Any UPI-based transfer from Saudi Arabia to India. Not confirmed, and not mentioned.

---

## Pakistan

| Fact | Evidence | Used as | Source |
|---|---|---|---|
| EPD Circular Letter No. 12 of 2026 (2 Jul 2026): TT Charges Incentive Scheme (TTCIS) discontinued from 1 Jul 2026. Authorised dealers continue the scheme's key features, and eligible home remittances "remain free-of-cost for the senders and beneficiaries". Addressed to ADs, microfinance banks and exchange companies. | [official, excerpt] | **caution** | https://www.sbp.org.pk/circulars/epd-circular-letter-no-12-of-2026 |
| EPD Circular Letter No. 04 of 2025 (30 Jun 2025, effective 1 Jul 2025): minimum eligible transaction raised to USD 200, flat SAR 20 rebate to banks, exchange companies included. | [official, excerpt] | **caution** (the USD 200 threshold) | https://www.sbp.org.pk/epd/2025/FECL4.htm · https://www.sbp.org.pk/epd/2025/FECL4-Annex.pdf |
| Sohni Dharti Remittance Program: no new points from 1 Jul 2026; points earned up to 30 Jun 2026 redeemable until 30 Jun 2027; programme non-functional from 1 Jul 2027. No SBP page with this text was found; the SBP SDRP FAQ excerpt lists only the TTCIS circular as its latest update. | [secondary] | **caution** | https://www.brecorder.com/news/40428271/sohni-dharti-remittance-programme-discontinued · https://www.dawn.com/news/2012606/remittance-incentives-to-banks-abolished-as-imf-steps-in · https://www.dawn.com/news/2013058/banks-upset-as-sbp-ends-remittance-incentives · https://propakistani.pk/2026/07/03/sbp-ends-remittance-incentive-schemes-for-banks-after-imf-pressure/ · https://profit.pakistantoday.com.pk/2026/07/02/sbp-phases-out-sohni-dharti-remittance-programme-ends-new-rewards-from-july-1 · SBP pages checked: https://www.sbp.org.pk/sohnidharti/FAQs.html · https://www.sbp.org.pk/our-operations/sohni-dharti-remittance-program |
| SDRP tiers (Green to Diamond, 1.00%–1.75%) and redemption uses (BE&OE fee, FBR duty, PIA, State Life, Utility Stores). | [official, excerpt]; describes the programme before it closed | not used | https://www.sbp.org.pk/our-operations/sohni-dharti-remittance-program · https://www.sbp.org.pk/press/2023/Pr1-22-Sep-2023.pdf |
| Pasban Remittance Reward Scheme (SBP press release, 25 Sep 2026). Run by banks under the Pakistan Banks Association and funded by banks. Rs16bn a year: 2,521 prizes worth Rs4bn each quarter. Eligibility: beneficiary receives ≥ USD 100 each month for 3 consecutive months within a quarter into a bank account; 1 entry per USD 100. Free, and no bank fee. First draw 15 Jan 2027 for 1 Oct–31 Dec 2026; results at 1link.net.pk/pasbanrewards. Also mentions "the remitter incentive banks have funded since July 2026". | [official, excerpt] | **caution** (prize amounts left out) | https://www.sbp.org.pk/assets/documents/press-release/PR-25-September-2026.pdf · https://mofa.gov.pk/press-releases/governor-sbp-unveils-market-based-sustainable-pasban-remittance-reward-scheme-with-rs16-billion-in-annual-prizes · https://1link.net.pk/pasbanrewards |
| Pasban entries are created automatically from bank data; there is a warning against anyone charging a fee to register. Official info site: pasbanremittance.com. Prize breakdown: 1 × Rs100m, 20 × Rs25m, 100 × Rs10m, 2,400 × Rs1m. | [secondary] / scheme FAQ seen only via search summary | the automatic-entry and scam points are used in a caution and a problem; prize breakdown not used | https://pasbanremittance.com/ · https://www.khaleejtimes.com/business/how-pakistanis-in-uae-can-win-dh13-million-by-sending-remittances · https://profit.pakistantoday.com.pk/2026/09/26/sbp-launches-pasban-remittance-scheme-with-rs16-billion-annual-prizes |
| Receiving options: bank account, mobile wallets (SBP M-Wallet scheme 2019; JazzCash and Easypaisa receive international remittances), cash pick-up. | [official, excerpt] for the SBP home remittance page; [secondary] for wallets | plain (general) | https://www.sbp.org.pk/our-operations/home-remittance (guide `source`) · https://thenews.com.pk/print/259391-mobile-wallet-remittances-scheme-launched · https://arabnews.com/node/2607370/pakistan |
| Income Tax Ordinance 2001 s.111(4): source of foreign exchange remitted through the banking channel is not questioned, subject to conditions. FBR Circular 05 of 2021 extended this to MFBs, exchange companies and MTOs (one report says it was later restricted). A Rs5m cap is reported and a 2026 proposal to lift it is under review, not enacted. | [official, excerpt] for the 2021 circular; [secondary] for the rest | **caution** (no cap figure given) | https://download1.fbr.gov.pk/Docs/20218311282133965CircularNO.05ofForeignRemittances.pdf · https://www.dawn.com/news/1643646 · https://propakistani.pk/2026/05/29/next-budget-may-allow-unlimited-dollar-transfers-into-pakistan-without-fbr-checks/ |
| Roshan Digital Account: already covered by its own guide; only linked here. | — | link | https://www.sbp.org.pk/RDA/index.html |

**Pakistan — not confirmed or left out:**
- The SBP's own notice ending SDRP (circular number not found). The dates come from the press only.
- Whether the "free" rule still uses the USD 200 threshold after CL 12/2026. The circular refers back to the earlier criteria, but the full text was not seen.
- pri.gov.pk pages. Not reached.
- Current FBR text of s.111(4), and any Rs5m cap. Not given in the guide.
- The Pasban prize amounts. Left out of the guide on purpose.

## Search-engine queries used (for re-checking)

- "State Bank of Pakistan home remittances TT charges reimbursement scheme 2026 circular"
- "EPD Circular Letter No. 12 of 2026" TTCIS
- Sohni Dharti Remittance Program discontinued July 2026 points redeem June 2027
- Pasban Remittance Reward Scheme State Bank of Pakistan
- RBI Money Transfer Service Scheme master direction USD 2500 30 remittances
- rbi.org.in Rupee Drawing Arrangement exchange houses Gulf
- npci.org.in UPI NRE NRO international mobile number Saudi Arabia
- Income-tax Act 2025 NRE interest Schedule IV
- FBR section 111(4) foreign remittance
- sama.gov.sa licensed money transfer companies
