---
title: "Cash App Afterpay | Adyen Docs"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cash-app-afterpay"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cash-app-afterpay/2026-12-27.md"
  - "adyen/docs/payment-methods/cash-app-afterpay/2026-09-15.md"
tags: [adyen, cash-app-afterpay, buy-now-pay-later, redirect, chargebacks]
---

## Overview

The December 27, 2026 capture describes Cash App Afterpay as a US/USD buy now, pay later redirect method for US merchants. Shoppers can pay in four installments. Cash App Afterpay checks shopper risk before approval. If successful, it assumes full fraud risk for the payment and pays the merchant up front (lines 23–29).

## Key takeaways

Merchants adding Cash App Afterpay through the Management API must set afterpayTouch.supportEmail to a real customer support address they monitor. Placeholder, no-reply, internal and personal addresses are excluded (line 33).

The table marks recurring payments unavailable. It marks refunds, partial and multiple partial refunds, separate captures, partial and multiple partial captures, and chargebacks available. Refunds and multiple partial captures carry “See note” qualifiers, but the captured guide supplies neither explanation (lines 27–29).

Shoppers can initiate chargebacks directly with Cash App Afterpay up to 120 days after payment, cancellation or expected receipt of goods or services. Merchants have 13 days from dispute opening to defend or accept. Acceptance or failure to respond within 13 days loses the dispute and debits the merchant account for the chargeback amount. If defended, Cash App Afterpay has 30 days to decide (lines 35–39).

Integration routes cover Web, iOS, Android, API-only and Pay by Link (lines 41–71).

> [!info] Documentation changes
> The 2026-09-15 capture goes directly from regional names to chargebacks (lines 31–35). The 2026-12-27 capture includes an instruction for merchants adding Cash App Afterpay through the Management API to set afterpayTouch.supportEmail to a real, monitored customer support address, excluding placeholder, no-reply, internal and personal addresses (lines 31–37). December 27 was the retrieval date and December 24 the reported last modification date (2026-12-27 lines 2 and 11). Neither capture establishes when the instruction appeared or took effect. Both tables mark multiple partial captures available, but only December flags them with “See note”. Refunds carry that qualifier in both captures. Neither supplies the note text, so the applicable conditions remain unclear (2026-09-15 lines 27–29 and 2026-12-27 lines 27–29). The US/USD redirect flow, four-installment option, conditional fraud-risk assumption, dispute windows and integration choices remain unchanged. Both guides tell merchants using Pay by Link to add Cash App Afterpay to their payment methods and use the Pay by Link API to create payment links (2026-09-15 lines 23–29, 35 and 39–69 and 2026-12-27 lines 23–29, 37 and 41–71).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured [[adyen]] overview describes **Cash App Afterpay** as a US/USD buy now, pay later **redirect** method for US merchants. It says the shopper may pay in four installments and that Cash App Afterpay checks shopper risk before approval. **If successful**, the page says it takes full fraud risk for the payment and pays the merchant up front (raw lines 23–29). These statements do not prove a particular merchant's current eligibility, a shopper's approval, guaranteed settlement or a completed payment. See [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- **Regional product identity:** The page also calls the US service `$Afterpay`. It points to Afterpay in Australia and New Zealand and Clearpay in the UK as regional names (raw line 31). Its own US/USD table should not be applied unchanged to those regional products.
- **Captured feature matrix:** The table marks recurring unavailable. It marks refunds, partial and multiple partial refunds, separate captures, partial and multiple partial captures, and chargebacks available. The refunds checkmark says **“See note”**, but this captured page does not include note text; do not treat it as an unconditional refund rule. These marks are method-level indicators, not an account entitlement or transaction procedure (raw lines 27–29).
- **Chargeback windows:** The page says shoppers may initiate chargebacks directly with Cash App Afterpay up to **120 days** after payment, cancellation or expected receipt of goods or services. Once Cash App Afterpay opens a dispute, the merchant has **13 days** to defend or accept. No response or acceptance loses the dispute and debits the account; if defended, Cash App Afterpay has **30 days** to decide (raw lines 33–37). These are captured source statements, not proof of current account terms.
- **Integration navigation:** The overview links Web, iOS, Android, API-only and Pay by Link routes (raw lines 39–69). The API-only label describes building one's own UI for a website or iOS/Android app; Pay by Link points to a payment-link API route. Read the selected route for request fields, redirect/return, capture, refund and version conditions. The overview itself does not define those implementation steps.

### Detail locators · 2026-09-15

- US merchant, four-installment, conditional risk/fraud statement and US/USD feature matrix: pinned raw lines 15–29.
- Regional names and chargeback timing/consequence: pinned raw lines 31–37.
- Web, iOS, Android, API-only and Pay by Link routes: pinned raw `## How do you want to integrate?`, lines 39–69.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider online checkout context.
- [[source-adyen-docs-payment-methods-afterpaytouch]] — separate AU/CA/NZ Afterpay overview.
- [[source-adyen-docs-payment-methods-clearpay]] — separate GB/GBP Clearpay overview.

## Raw Sources

- [[raw/adyen/docs/payment-methods/cash-app-afterpay/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cash-app-afterpay/2026-09-15|Cash App Afterpay overview, captured 2026-09-15]]
