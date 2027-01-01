---
title: "Adyen Affirm payment-method overview"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/affirm"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/affirm/2026-12-27.md"
  - "adyen/docs/payment-methods/affirm/2026-09-15.md"
tags: [adyen, affirm, bnpl, installments, redirect, financing]
---

## Overview

The December 27, 2026 overview describes Affirm buy now, pay later payments in Canada, the UK and the US. Shoppers select Affirm at checkout and are redirected to its portal for a real-time eligibility check that the guide says does not affect their credit score. If approved, the merchant can capture the full amount minus fees upfront. Affirm assumes credit risk and collects subsequent payments from the shopper (lines 17–25 and 57–62).

## Key takeaways

Merchants who want to show Affirm promotional messaging should obtain their Affirm public API key (line 27).

The matrix lists CAD, GBP and USD, supports full and partial refunds including multiple partial refunds, and marks recurring payments unsupported. It marks separate, partial and multiple partial captures supported and chargebacks unsupported. Multiple partial captures and chargebacks carry unexplained “See note” markers (lines 29–31).

All three plans list US carts of USD 35–30,000 and Canadian carts of CAD 50–30,000. No UK range is given. Core offers interest-bearing monthly installments over 3–24 months. Standard adds four interest-free biweekly payments. Signature also offers 0% APR at three and six months. The table lists 10%–36% APR for interest-bearing installments. Without a pricePlan selection, the merchant ID defaults to Core (lines 39–53).

Integration routes cover prebuilt Web and iOS interfaces and API-only custom interfaces for websites, iOS and Android (lines 64–82).

> [!info] Documentation changes
> On 2026-09-15, lines 23–29 went directly from the Affirm introduction to the capability matrix. On 2026-12-27, line 27 adds an instruction to obtain an Affirm public API key for promotional messaging. Neither capture establishes that this key is required to accept payments. The 2026-09-15 matrix marked multiple partial captures supported without a note and chargebacks unsupported with “See note” (lines 27–29). The 2026-12-27 matrix retains both marks and adds “See note” to multiple partial captures (lines 29–31). Neither capture explains its markers. The added marker leaves the earlier reported discrepancy with Web Drop-in’s full-capture-then-refund instruction unresolved. The overview alone cannot establish when partial capture is appropriate for that integration. Markets, financing terms, the Core default and conditional capture remain unchanged (2026-09-15 lines 17–25 and 37–60, 2026-12-27 lines 17–25 and 39–62).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Affirm method overview was captured on 2026-09-15 and carries a 2022-12-05 last-modified marker. It describes a shopper redirect to Affirm for BNPL eligibility and installment choice, followed by merchant capture if approved. Its geography, cart-size, APR, conversion and audience figures are historical page claims, not evidence of current merchant eligibility, shopper approval, financing offers or payment execution. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- The page presents Affirm for shoppers in Canada, the UK and the US, with a redirect payment flow and CAD, GBP and USD in its capability table. It states US cart sizes USD 35–30,000 and Canada CAD 50–30,000, with terms up to 24 months; it does not give a UK cart-size range. The table marks recurring unsupported, refunds and separate/partial/multiple-partial captures supported, and chargebacks unsupported with an unresolved 'See note' marker. These marks do not establish current account-level features or a definitive chargeback process.
- Three financing packages are described: Core offers interest-bearing monthly installments from three to 24 months; Standard adds interest-free biweekly Pay in 4 to interest-bearing monthly plans; Signature adds stated 0% APR three- and six-month terms alongside Pay in 4 and interest-bearing options. The table shows 10%–36% APR for interest-bearing installments. If `pricePlan` is not selected, the page says the MID defaults to Core. The package table's generic '35-30K' cart-size cells must be read with the explicit US/Canada currency ranges, not generalized to the UK.
- The stated flow is shopper selects Affirm, is redirected to the Affirm portal, undergoes a real-time eligibility check said not to affect credit score, and, if approved, the merchant can capture the full amount minus fees upfront. Affirm then manages the shopper's future repayments and the page says it bears credit risk. Approval and capture are conditional; the description does not prove that all shoppers qualify or that funds were actually captured/settled.
- The page routes to Web, iOS and API-only integration guides. It gives no method-specific request fields, SDK versions, action payloads, capture timing or refund implementation. Marketing claims about AOV, conversion and network size appear on this historical page but are not independently verified outcomes for any merchant.

> [!warning] Contradiction
> The [[source-adyen-docs-payment-methods-affirm|Affirm overview]] feature matrix marks partial and multiple partial captures supported (overview raw lines 27–29), while the [[source-adyen-docs-payment-methods-affirm-web-drop-in|Web Drop-in guide]] instructs full capture followed by a refund for a lesser fulfilled amount (guide raw line 1373). These snapshots do not explain when partial capture can replace that instruction; verify the applicable method and account flow before implementation.

### Detail locators · 2026-09-15

- Scope, coverage, cart sizes, term claim, credit-risk positioning and feature matrix: pinned raw lines 15–29. The matrix's chargeback 'See note' has no explanatory note in this 80-line capture.
- Historical marketing claims: pinned raw lines 31–35. Financing packages, APR/term descriptions and `pricePlan` Core default: lines 37–53.
- Redirect, eligibility, conditional capture and repayment handoff: pinned raw lines 55–60. Web/iOS/API-only navigation: lines 62–80.

### Related · 2026-09-15

- [[adyen-online-payments]] — main provider payment integration concept

## Raw Sources

- [[raw/adyen/docs/payment-methods/affirm/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/affirm/2026-09-15|Affirm overview, captured 2026-09-15]]
