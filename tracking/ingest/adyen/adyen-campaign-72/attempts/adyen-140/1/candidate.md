---
title: "Capital repayment | Adyen"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/repayment"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/repayment/2026-12-27.md"
  - "adyen/docs/capital/repayment/2026-09-15.md"
tags: [adyen, capital, repayment, scheduled, unscheduled, platforms]
---

## Overview

Adyen Capital distinguishes business loan repayment from merchant cash advance fulfillment. Both support automatic daily deductions and manual transfers through UI components or API-only integrations, subject to product-specific transfer restrictions (December 27, lines 19–26, 43–49).

## Key takeaways

Adyen withholds the offer percentage at capture on captured funds less refunds, chargebacks and transaction fees. At sales-day end it deducts the withheld funds from the user's balance account toward principal or advance and fee. Negative net volume releases that day's withholding without deduction. Only loans have the stated 30-day minimum repayment threshold. Adyen may act on a shortfall (lines 19, 30–39).

Loan users in the US or supported European countries and regions, including the UK, can pay early or cover missed payments. UK advance users can request a buy-back by transfer. Adyen must accept before applying funds. Only an accepted full remaining buy-back completes the advance early. The fee and deduction percentage stay fixed (lines 43–57).

Declined amounts and excess funds return to the balance account for configured payout. Returned transfers appear only in Transfer webhooks (lines 58–60). Platforms retrieve and share dedicated account details by API, or users copy them for active products in components from version 1.4.0. A verified sending account is recommended. All accounts are subject to financial-crime checks (lines 62–67).

> [!warning] Contradiction
> Conflict between the net-volume formulas affects the deduction base. The 2026-09-15 guide subtracts refunds and chargebacks from captured funds (line 27). The 2026-12-27 guide also subtracts transaction fees and says each deduction covers part of the principal or advance and part of the fee (lines 30–35). Immediate withholding, sales-day-end deduction and release without deduction on negative days remain consistent (2026-09-15 lines 27–29, 2026-12-27 lines 30–37). The earlier grant-level 30-day threshold and possible follow-up now appear specifically under business loans (2026-09-15 line 31, 2026-12-27 line 39).
> 
> The 2026-09-15 guide describes unscheduled grant repayment in Europe, the UK and the US using a dedicated account per disbursement and identifies a verified sending account (lines 19–21, 35–44). The 2026-12-27 guide distinguishes loans in the US and supported European markets including the UK from UK-only advance buy-back requests, which Adyen can decline. It describes dedicated accounts per loan or advance and expressly recommends a verified account while accepting transfers from any account subject to financial-crime checks (lines 43–58, 67). Both integration paths and the component version 1.4.0 minimum for viewing and copying details remain (2026-09-15 lines 41–42, 2026-12-27 lines 64–65). The December guide also explains returns and their exclusive visibility in Transfer webhooks (lines 58–60).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Capital guide, captured 2026-09-15, distinguishes default sale-volume-linked **scheduled** repayment from optional user-initiated **unscheduled** repayment toward an outstanding grant. Both modes are described for component and API-only integrations, subject to the unscheduled region and component-version conditions below. The page describes mechanisms, not any particular grant's terms, actual repayment or final debt state. See [[adyen-capital]].

### Key takeaways · 2026-09-15

- Scheduled repayment reserves a fixed percentage of **net captured volume** immediately on capture; the page defines net captured volume as captured funds minus refunded or charged-back funds. At the end of each sales day, Adyen deducts the reserved amount from the user's balance account. A day with negative net captured volume instead releases that day's reserved amount and triggers no repayment from that release. The exact percentage and grant terms are not supplied here. [Raw: lines 19, 25–29]
- Adyen calculates a threshold amount as the minimum expected repayment per 30-day period for the maximum repayment term. If a period's repayment is below that threshold, Adyen **may** take additional steps to secure timely repayment; this page neither specifies those steps nor proves a particular user is delinquent. [Raw: line 31]
- The captured page limits unscheduled repayments to users operating in **Europe, the United Kingdom and the United States**. A user can make one by transferring funds to the **dedicated bank account assigned to each disbursement**, from the user's verified bank account/transfer instrument. API-only platforms retrieve and share those dedicated details; component users can view/copy details for an active grant from component library version **1.4.0**. A visible account detail or initiated bank transfer is not evidence of a booked Capital repayment. [Raw: lines 33–44]
- Unscheduled repayment can support early payoff or covering missed payments and requires additional platform steps. The guide does not itself show bank-credit confirmation, allocation to principal/fee, a `Repaid` grant status or the live user-specific amount owed; follow the linked reporting and grant-status guides for those separate evidence questions. [Raw: lines 19–23, 46–50]

### Detail locators · 2026-09-15

- Repayment modes and implementation-method scope: raw lines 17–23.
- Scheduled reservation, negative-volume release and 30-day threshold: raw lines 25–31.
- Unscheduled region restriction, per-disbursement bank details, API-only/component paths, version and verified source account: raw lines 33–44.
- Related reconciliation/status/webhook guide routes: raw lines 46–50.

### Related · 2026-09-15

- [[adyen-capital]] — Capital financing context and evidence boundary
- [Reporting and reconciliation](https://docs.adyen.com/capital/reporting-and-reconciliation) — linked booking/report route
- [Grant lifecycle and status](https://docs.adyen.com/capital/grant-lifecycle-and-status) — linked grant-state route
- [Manage disbursements](https://docs.adyen.com/capital/manage-disbursements) — linked dedicated-account detail route

## Raw Sources

- [[raw/adyen/docs/capital/repayment/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/repayment/2026-09-15|Adyen Capital repayment — collected 2026-09-15]]
