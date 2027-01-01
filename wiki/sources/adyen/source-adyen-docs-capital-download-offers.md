---
title: "Adyen Capital: Download financing offers for eligible users"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/download-offers"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/download-offers/2026-12-27.md"
  - "adyen/docs/capital/download-offers/2026-09-15.md"
tags: [adyen, capital, offers, csv, customer-area]
---

## Overview

The 2026-12-27 Adyen Capital guide describes how to download a Customer Area CSV of offers for all eligible account holders on the selected balance platform. The list can support analysis and marketing. Downloading it does not establish offer acceptance or funding (lines 19–25, 40–43).

## Key takeaways

The platform needs an Adyen for Platforms integration that supports Capital. The Customer Area operator needs the Capital base role. Follow Capital guidelines for interfaces, marketing materials and other processes (lines 33–36). In Financial products > Capital, select Download Capital Offers CSV in the top banner to save the file locally. The guide links to the test Customer Area (lines 40–43).

Adyen generates offer data daily at midnight CET. An active loan or advance does not preclude a new offer, which can sometimes indicate eligibility for subsequent financing. Filter as needed before scheduling campaigns. An absent account holder has no active offers in that list (line 23).

Processing history determines personalized ranges. The exact offer can vary within the range. Each offer lasts seven days. After expiry, Adyen generates another offer if the account holder still qualifies, and the amount may change (lines 21, 35). Lines 45–69 show sample rows and define the columns, including amounts in major units and validity timestamps with time zones.

> [!info] Documentation changes
> The 2026-09-15 guide required an Adyen for Platforms integration and explicitly required the user to operate in a supported country or region (lines 33–35). The 2026-12-27 guide specifies that the integration must support Capital and omits the geographic condition from its requirements (lines 33–36). That omission does not establish wider availability. The September guide described financing offers, grant amounts and active or subsequent grants (lines 19–23, 66–67). December uses capital offers, offer amounts and active or subsequent loans or advances (lines 19–23, 65–66). The wording does not establish a change in eligibility rules. Daily generation, possible new offers during active financing, the Capital base role, conditional renewal after seven days, compliance guidance, the download steps and the sample data remain consistent (2026-09-15 lines 23, 34, 36–37, 41–56 and 2026-12-27 lines 23, 34–36, 40–55).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-modified [[adyen]] Capital guide describes a Customer Area CSV export of financing-offer information for eligible account holders across a selected balance platform. It supports analysis and potential marketing selection, subject to Adyen's Capital guidelines. Downloading or inspecting this dated offer list does not select, accept or sign an offer, create a grant, or prove disbursement or repayment. [[adyen-capital]]

### Key takeaways · 2026-09-15

- Each account holder's offer is personalized from processing history and has its own expiration date. The CSV contains eligible **minimum and maximum grant amounts**, not a committed exact amount; the later actual offer may vary within the range (raw lines 19–21). Offer data is described as generated daily at midnight CET. A new offer can appear even with an active grant, in some cases reflecting subsequent-grant eligibility; absence from the file means no active offers available for that account holder in the guide's snapshot (raw line 23).
- The requirements name an Adyen for Platforms integration, the Customer Area **Capital base role**, a user operating in a linked supported country/region, and Capital UI/marketing guideline compliance. The guide says an offer remains valid for seven days and a new one is generated after expiry only if qualification continues; the amount can change (raw lines 27–37). The linked country list and guidelines are separate sources; this page does not itself establish current regional eligibility or campaign approval.
- In Customer Area for the **selected balance platform**, go to Financial products > Capital and choose Download Capital Offers CSV; the action generates a local CSV of eligible account holders and offer details (raw lines 39–44). The file schema lists balance-platform name, account-holder ID, min/max amount (strings in major units), currency code, and validity start/expiry timestamps with timezone (raw lines 48–70). The sample rows and filename are examples, not current offers for those IDs or proof a file was downloaded in a real account.
- The page points to a separate API offer route (raw lines 72–74). It does not describe authentication beyond Customer Area role prerequisites, API request bodies, grant request or funding outcome. Do not conflate this export with an accepted formal grant offer or live financing event.

### Detail locators · 2026-09-15

- Personalization, range, daily generation and active-grant/subsequent-offer nuance: raw lines 19–25.
- Requirements, Capital base role, seven-day validity and supported-region link: raw lines 27–37.
- Customer Area download path: raw lines 39–44.
- Sample filename/rows and CSV column types: raw lines 46–70.
- Separate API navigation: raw lines 72–74.

### Related · 2026-09-15

- [[adyen-capital]]
- [[source-adyen-docs-capital-get-grant-offers-static-offers]] — account-holder-specific offer route.
- [[source-adyen-docs-capital-get-grant-offers-dynamic-offers]] — dynamic range/formal offer distinction.
- [[source-adyen-docs-capital-make-grant-request]] — separate grant request.
- [[source-adyen-docs-capital-compliance-guidelines]] — linked compliance guidance.

## Raw Sources

- [[raw/adyen/docs/capital/download-offers/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/download-offers/2026-09-15|Captured Capital offer-download guide]]
