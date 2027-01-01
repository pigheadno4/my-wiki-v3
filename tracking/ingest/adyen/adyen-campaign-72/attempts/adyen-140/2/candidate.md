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

Adyen Capital distinguishes business loan repayment from merchant cash advance fulfillment. Both support automatic deductions and manual transfers through UI components or API-only integrations, subject to regional limits on transfers (December 27, lines 19–26, 43–49).

## Key takeaways

At capture, Adyen withholds the offer percentage of captured funds less refunds, chargebacks and transaction fees. At sales-day end, it deducts the withholding from the user's balance account toward principal or advance and fee. Negative net volume triggers release without deduction. For loans, Adyen may act if repayments fall below the expected 30-day minimum (lines 19, 30–39).

Loan users in the US or supported European markets including the UK can repay early or cover missed payments. For UK advances only, a transfer requests a buy-back up to the remaining advance. Adyen reviews it on arrival. Only an accepted buy-back covering the full remainder completes the advance early. The fee and deduction percentage stay fixed (lines 43–57).

On decline, Adyen returns all or part of the transfer depending on the reason. If the remaining advance falls below the transfer by acceptance, Adyen applies only the remainder and releases the excess. Both returns go to the user's balance account for configured payout. Returned transfers appear only in Transfer webhooks (lines 58–60).

API-only platforms retrieve and share dedicated account details per loan or advance. Component users can copy active-product details from library version 1.4.0. Adyen recommends the user's verified sending account and accepts transfers from any bank account subject to its financial-crime checks (lines 46, 62–67).

> [!warning] Contradiction
> Conflict in the deduction base affects how readers calculate net captured volume. The 2026-09-15 guide subtracts refunds and chargebacks from captured funds (line 27). The 2026-12-27 guide also subtracts transaction fees and explains that each deduction covers part of the loan principal or advance amount and part of the fee (lines 30–35). Capture-time withholding, sales-day-end deduction and release without deduction on negative days remain consistent (2026-09-15 lines 27–29, 2026-12-27 lines 30–37). December distinguishes loan repayment from advance fulfillment and describes the earlier grant-level 30-day threshold and possible follow-up specifically for business loans (2026-09-15 lines 19, 31, 2026-12-27 lines 19–22, 39).
> 
> The 2026-09-15 guide describes unscheduled grant repayments in Europe, the UK and the US using a dedicated account per disbursement and identifies a verified sending account (lines 35–44). The 2026-12-27 guide specifies a dedicated account per loan or advance, limits manual loan repayments to the US and supported European markets including the UK, and describes UK-only advance buy-back requests that Adyen may decline (lines 43–54). December recommends a verified sending account and expressly accepts transfers from any bank account subject to Adyen's financial-crime checks (line 67). API sharing and component access to active-product details from library version 1.4.0 remain (2026-09-15 lines 41–42, 2026-12-27 lines 64–65).
> 
> The 2026-09-15 early-payoff example concerns grants generally (line 19). Under the 2026-12-27 advance rules, only an accepted full remaining buy-back completes an advance early. Partial buy-backs leave deductions running without a fee discount or percentage change. Adyen returns declined transfers in full or in part depending on the reason and releases any excess over the remaining advance at acceptance. These funds go to the user's balance account for configured payout. Returned transfers appear only in Transfer webhooks (lines 53–60).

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
