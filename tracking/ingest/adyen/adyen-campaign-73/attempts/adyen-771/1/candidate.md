---
title: "Afterpay | Adyen Docs"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/afterpaytouch"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/afterpaytouch/2026-12-27.md"
  - "adyen/docs/payment-methods/afterpaytouch/2026-09-15.md"
tags: [adyen, afterpay, buy-now-pay-later, redirect, chargebacks]
---

## Overview

Adyen’s Afterpay overview covers buy now, pay later payments by redirect in Australia, Canada and New Zealand. The table lists AUD, CAD and NZD. Shoppers can pay in four installments. Afterpay checks the shopper’s risk before approval. If successful, Afterpay assumes the full fraud risk for the payment and pays the merchant up front. The US and UK brand names do not expand the table’s market scope (2026-12-27, lines 23–31).

## Key takeaways

Merchants adding Afterpay through the Management API must set afterpayTouch.supportEmail to a real, monitored customer support address. Placeholder, no-reply, internal and personal addresses are excluded (line 33).

The shopper selects Afterpay and enters their details. The merchant includes item information in the payment request, the existing integration handles the redirect and the merchant captures the payment. The overview gives no capture deadline (lines 35–41). The recurring and refund checkmarks refer to notes absent from the capture (lines 29–31).

Shoppers can initiate chargebacks directly with Afterpay up to 120 days after payment, cancellation or expected receipt of goods or services. Once Afterpay opens a dispute, the merchant has 13 days to defend or accept it. Acceptance or failure to respond within 13 days loses the dispute and debits the merchant’s account for the chargeback amount. If defended, Afterpay has 30 days to decide (lines 43–47). Integration options appear in lines 49–91.

> [!info] Documentation changes
> On 2026-09-15, the overview went from the product table and regional names straight to the payment flow without specifying a support email (lines 27–39). On 2026-12-27, it instructs merchants adding Afterpay through the Management API to set afterpayTouch.supportEmail to a real, monitored customer support address and excludes placeholder, no-reply, internal and personal addresses (lines 27–35). The added guidance establishes neither when enforcement began nor a requirement for other setup channels. Shopper selection remains the first payment step (2026-09-15, line 35 and 2026-12-27, line 37). The markets, feature table, remaining payment steps and dispute windows are unchanged (2026-09-15, lines 23–31 and 36–45, compared with 2026-12-27, lines 23–31 and 38–47).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured [[adyen]] overview describes **Afterpay** as a buy now, pay later redirect method for Australia, Canada and New Zealand, with AUD, CAD and NZD in its product table (raw lines 23–29). It says shoppers can pay in four installments. Afterpay performs risk checks before approval; **if successful**, the page says Afterpay takes full fraud risk for that payment and pays the merchant up front (raw line 25). The page identifies Cash App Afterpay/`$Afterpay` in the US and Clearpay in the UK as regional names; those names do not extend this overview's AU/CA/NZ product table or prove equivalent account eligibility (raw line 31). See [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- **Method and lifecycle:** The table labels Afterpay a buy now, pay later redirect method. It shows checkmarks for recurring, refunds, partial and multiple partial refunds, separate and partial captures, multiple partial captures, and chargebacks; recurring and refunds each say “See note,” but this captured page does not include the note text (raw lines 27–29). Treat the table as a feature directory, and use the selected integration and modification guides for actual conditions, request shapes and operational support.
- **Principal flow:** The numbered outline has the shopper select Afterpay and enter details, the merchant include item information in the payment request, the existing integration handle the redirect, and the merchant capture the payment (raw lines 33–39). It does not specify result finality, capture timing, or all required fields; the linked child and API-only guides carry implementation detail.
- **Disputes:** The page says shoppers may initiate chargebacks directly with Afterpay up to 120 days after payment, cancellation or expected receipt. Once Afterpay opens a dispute, it gives the merchant 13 days to defend or accept; no response or acceptance loses the dispute and debits the account. If defended, Afterpay has 30 days for its decision (raw lines 41–45). These are the captured page's stated windows, not proof of the current terms for a particular account.
- **Integration routes:** This overview routes to Web, iOS, Android, React Native, Flutter, API only, and Pay by Link (raw lines 47–89). The platform labels are navigation; each route's own prerequisites and version scope must be checked.

### Detail locators · 2026-09-15

- Product scope, conditional risk/fraud statement and table qualifications: pinned raw lines 23–31.
- Numbered redirect/capture outline: `## How it works`, pinned raw lines 33–39.
- Dispute timing and result: `## Chargebacks`, pinned raw lines 41–45.
- Platform and API-only routes: `## How do you want to integrate?`, pinned raw lines 47–89.

### Related · 2026-09-15

- [[adyen-online-payments]] — online checkout context.
- [[adyen]] — provider.

## Raw Sources

- [[raw/adyen/docs/payment-methods/afterpaytouch/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/afterpaytouch/2026-09-15|Afterpay overview, captured 2026-09-15]]
