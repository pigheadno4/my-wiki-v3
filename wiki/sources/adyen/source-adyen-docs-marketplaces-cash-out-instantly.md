---
title: "Adyen Marketplace CashOut overview"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/marketplaces/cash-out-instantly"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/marketplaces/cash-out-instantly/2026-12-27.md"
  - "adyen/docs/marketplaces/cash-out-instantly/2026-09-15.md"
tags: [adyen, marketplaces, platforms, cashout, pending-balance]
---

## Overview

At a user's request, a marketplace can ask Adyen to make pending available funds accessible before settlement. Adyen credits the user's balance account on the request day and debits the cashout amount when the captured payments settle. Instant payout requires the marketplace to specify the user's transfer instrument in the request (December 27, lines 19–23, 33–46).

## Key takeaways

The amount plus any optional fee must fit the pending available balance. Adyen transfers the fee from the user's balance account to the marketplace's liable balance account. Pass-through settlement payments, including Affirm, are excluded (lines 33–35, 45, 69).

The guide lists Australia/AUD, EEA/EUR, US/USD and UK/GBP. If the receiving bank cannot accept instant payouts, the funds return to the source account's pending available balance. ANZ rate limiting may delay Australian payouts (lines 48–59).

> [!warning] Contradiction
> **CashOut minimum.** The overview lists 0.01 (December 27, line 65). The request guide gives a minimum of 1 for EUR, USD, GBP and AUD (September 15, line 306 and December 27, line 934). The enforced minimum is unresolved. See [[source-adyen-docs-marketplaces-cash-out-instantly-cashout-request]].

The rolling 24-hour maximum per balance account requires Adyen approval at platform level. Daily counts are unlimited, but after a successful request the same account must await processing, usually about one minute and up to ten (lines 65–68).

The Statement report runs daily. A full cashout leaves no scheduled payout or Payout report for that account that day. Transfer webhooks track transfers in real time. Use the specified test bank details only in TEST (lines 75–98).

> [!warning] Contradiction
> Conflict in the 2026-09-15 example. Lines 29–33 place sales on January 1, pending visibility after the sales day ends, the request on January 2 and normal availability on January 3 after a two-day delay. Line 46 nevertheless places settlement and repayment on January 1, before funding on January 2 (line 43). The 2026-12-27 example places sales and the request on January 2, shows pending funds immediately after capture and gives a one-business-day delay, with normal availability, settlement and repayment on January 3 (lines 29–33, 43–46). This resolves the example's chronology without establishing a universal settlement schedule or an effective date for a change in processing. Both captures retain the pending-balance ceiling including any fee, conditional instrument payout, repayment at settlement, bank-return conditions and cashout limits. Line 69 in both still excludes pass-through settlement payments such as Affirm (both captures, lines 33–35, 41–46, 50–69).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2020-modified Marketplace-path [[adyen]] CashOut overview, captured 2026-09-15, describes a user-requested cashout of funds in a user's **pending available** balance before normal settlement makes them available. A cashout can credit the user's balance account; an instant payout to the user's transfer instrument is a separate, conditional leg when specified. This belongs to the modern [[adyen-platforms]] balance-account model (raw lines 15–25, 41–46).

### Key takeaways · 2026-09-15

- **Amount and money movement:** The cashout amount must be no more than the user's pending available balance; if a fee is charged, the amount plus fee must fit that balance (raw lines 29–35). The four *possible* legs are Cashout Funding credit to the user's balance account, Cashout Instant Payout to the user's transfer instrument only if specified, optional Cashout Fee debit from the user account to the marketplace's liable balance account, and later Cashout Repayment debit when the captured payments settle (lines 41–46). The example's January 1 sale and two-day delay would make funds available January 3 (lines 29–31), but its repayment sentence calls January 1 the settlement date (line 46). Treat that as a source inconsistency, not an exact repayment schedule.
- **Availability and bank return:** The snapshot lists Australia/AUD, EEA/EUR, US/USD and UK/GBP, but support also depends on the receiving bank's ability to accept instant payouts (raw lines 48–57). If the bank cannot, the funds are returned and the cashout amount is restored to the source balance account's pending available balance. Australian instant payouts may be delayed by ANZ rail rate limiting (lines 50–59). This is regional snapshot guidance, not live eligibility or guaranteed receipt.
- **Limits and timing:** The listed minimum is 0.01; a rolling 24-hour maximum per balance account is configured at balance-platform level with Adyen approval. The page lists no maximum count per day, yet successful requests on the same balance account have a cooldown until the previous request finishes processing—usually about one minute, up to ten (raw lines 61–68). Pass-through-settlement payment methods, such as the example Affirm, do not contribute to pending available and cannot be cashed out (line 69).
- **Reconciliation and tests:** The daily Statement report tracks balance movements. The Payout report is generated when scheduled payouts occur; after a full cashout, no scheduled payout may occur for that balance account that day and no Payout report is generated for it (raw lines 71–83). Transfer webhooks provide real-time transfer tracking (lines 85–87). The page instructs TEST-only cashout-priority bank details, with insufficient funds and missing `sendToTransferInstrument` capability as failure tests (lines 89–99); they do not establish a live outcome.

### Detail locators · 2026-09-15

- Pending-available context, example amount/fee conditions and conditional funding/payout/fee/repayment legs: raw lines 15–46.
- Snapshot countries/currencies, receiving-bank return and Australia delay: raw lines 48–59.
- Amount, rolling maximum, cooldown, count and pass-through limits: raw lines 61–69.
- Statement/Payout reports, webhooks and TEST scenarios: raw lines 71–99.

### Evidence boundary · 2026-09-15

CashOut makes pending balance available in the platform ledger; the optional instant bank payout, later settlement repayment, transfer status and beneficiary bank receipt are distinct events. The illustrative sales timeline conflicts internally on the settlement date (raw lines 29–31, 46), so it cannot prove a specific repayment date. A request, funding entry, report row or test result does not prove bank receipt. This modern Marketplace flow is separate from Classic Platforms and ordinary payout scheduling.

### Related · 2026-09-15

- [[adyen-platforms]] — current platform and marketplace context.
- [[source-adyen-docs-marketplaces-cash-out-instantly-cashout-request]] — request details and conditions.
- [[source-adyen-docs-marketplaces-cash-out-instantly-cashout-webhooks]] — transfer-leg event tracking.

## Raw Sources

- [[raw/adyen/docs/marketplaces/cash-out-instantly/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/marketplaces/cash-out-instantly/2026-09-15|Pinned Marketplace CashOut overview, captured 2026-09-15]]
