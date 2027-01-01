---
title: "Adyen Giving peak-season guide"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/industries/peak-season/giving"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/industries/peak-season/giving/2026-12-27.md"
  - "adyen/docs/industries/peak-season/giving/2026-09-15.md"
tags: [adyen, giving, donations, peak-season, nonprofit]
---

## Overview

The 2026-12-27 Adyen Giving peak-season guide describes how merchants can offer shoppers fixed-amount or round-up donations to a nonprofit after an in-store or online purchase. It identifies the final two months of the year as peak giving season without restricting donations to those months (lines 23–27). Adyen says it covers all fees, settles the full donation directly to the nonprofit’s bank account and matches all donations made through its platform in 2026 (lines 19 and 29).

## Key takeaways

Merchants can choose a nonprofit and manage campaigns under Giving > Campaigns in the Customer Area. Giving > Nonprofit library in the live Customer Area lists nonprofits available to the merchant’s account (line 31).

After campaign setup, the in-person terminal automatically displays a donation prompt without integration work. Merchants can also trigger the prompt through a Terminal API payment request (line 35). In the online flow described here, the merchant’s integration displays a checkout form and sends a separate `/donations` request if the shopper opts in (line 45).

Before starting or reviewing a campaign, check channel-specific geographic, currency and payment method support. For in-person payments, also check interaction flows, terminals and donation options. The guide links to separate platform guidance (lines 37–41 and 47–56).

> [!info] Documentation changes
> The 2026-09-15 banner emphasized fee coverage and the full donation reaching charity (line 19). The 2026-12-27 banner highlights Adyen’s matching of all donations made through its platform in 2026 (line 19). The December body adds matching while retaining fee coverage and full direct settlement to the nonprofit (2026-09-15 line 29, 2026-12-27 line 29). December adds the Giving > Campaigns path and directs merchants to Giving > Nonprofit library in the live Customer Area for account-specific nonprofit availability (2026-09-15 line 31, 2026-12-27 line 31). Donation choices, terminal and online instructions, and support checks remain materially unchanged (2026-09-15 lines 27 and 33–50, 2026-12-27 lines 27 and 33–50). The new wording establishes neither when matching began nor whether it continues beyond 2026.

## Related

- [[adyen]] · [[adyen-giving]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Giving page sits under the peak-season guidance and introduces shopper donations to a nonprofit associated with a purchase. It routes merchants to in-person, online, and platform Giving documentation. Its year-end framing is seasonal advice, not an eligibility window or a claim that a particular campaign, donation, or nonprofit bank transfer occurred. See [[adyen-giving]] for the Giving product route and [[adyen-peak-season-readiness]] for the seasonal hub.

### Key takeaways · 2026-09-15

- The page describes a shopper option to donate to a selected nonprofit after a physical-store or online purchase, through a fixed amount or a round-up amount. It says Adyen covers donation fees and transfers the full donated amount directly to the nonprofit’s bank account. This is the guide’s product description, not proof of a specific raised amount, settlement or bank receipt.
- A merchant can use the Customer Area **Campaigns** interface to set up and manage a campaign and choose a nonprofit. For in-person payments, the guide says a configured campaign can automatically present a donation prompt on the terminal without integration work, or the merchant can trigger that prompt through a Terminal API payment request.
- For online payments, the guide says the merchant’s integration displays a donation form after campaign setup and sends a separate `/donations` API request in addition to its payment request if the shopper opts in. The in-person terminal prompt and online integration/API request are different implementation paths; the page provides no full request schema or donation-outcome verification.
- Before starting or reviewing a campaign, the page directs readers to channel-specific supported countries, regions, currencies, methods, interaction flows, terminal models and donation options. Those linked lists are navigation, not verified support matrices in this raw snapshot. Platform donations are linked as a further route without implementation detail here.
- The seasonal framing names the final two months of the year and mentions tax-deduction deadlines in some regions. It does not limit Giving to those months, specify current nonprofit or merchant eligibility, grant Customer Area permissions, or prove that a merchant campaign was activated.

### Detail locators · 2026-09-15

- Page metadata, seasonal description and full-fee claim: pinned raw lines 5–23.
- Donation option, nonprofit settlement claim, campaign interface and channel scope: pinned raw lines 25–31.
- In-person campaign/prompt and supported-feature navigation: pinned raw lines 33–41.
- Online campaign/form/API path and supported-feature navigation: pinned raw lines 43–50.
- Linked POS, online and platform guides: pinned raw lines 52–56.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-giving]]
- [[adyen-peak-season-readiness]]
- [[adyen-index]]

## Raw Sources

- [[raw/adyen/docs/industries/peak-season/giving/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/industries/peak-season/giving/2026-09-15|Adyen Giving seasonal page snapshot (2026-09-15)]]
