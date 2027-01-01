---
title: "Multibanco"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/multibanco"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/multibanco/2026-12-27.md"
  - "adyen/docs/payment-methods/multibanco/2026-09-15.md"
tags: [adyen, multibanco, portugal, payments]
---

## Overview

Adyen’s December 27, 2026 overview describes Multibanco online payments in Portugal. The shopper receives a voucher at checkout and then pays at an ATM with a debit card or through online banking. Issuing the voucher does not establish that the shopper has paid (lines 17–23).

## Key takeaways

The voucher contains a payment reference, entity number, payable amount and expiry date. Merchants can contact Adyen Support to set the expiry date according to their business needs (December 27, 2026, lines 25–32).

The capability table classifies Multibanco as Cash and ATM with a Direct flow for PT and EUR. It supports refunds, partial refunds and multiple partial refunds. It marks recurring payments, separate captures, partial captures, multiple partial captures and chargebacks as unsupported (lines 34–36).

The integration chooser links to prebuilt interfaces for Web, iOS, Android, React Native and Flutter, an API-only option for a custom website, iOS or Android interface, and Pay by Link (lines 38–80).

> [!info] Documentation changes
> On 2026-09-15, the integration chooser included an In-person payments entry after Pay by Link (lines 76–86). On 2026-12-27, Pay by Link is the last choice before See also (lines 76–82). The overview no longer directs readers to the in-person guide. This omission does not establish that Adyen withdrew in-person Multibanco support. The voucher payment sequence, expiry arrangements, capability table and other integration choices remain unchanged (2026-09-15, lines 23–80 and 2026-12-27, lines 23–80).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen method overview describes Multibanco for online payments in Portugal. At checkout the shopper receives a payment voucher, then pays using a debit card at an ATM or through online banking. It is a method overview and integration router, not a complete API or SDK implementation guide. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- The voucher includes a payment reference, entity number, payable amount, and expiry date. The guide says merchants can ask Adyen Support to set voucher expiry according to business needs. See raw lines 23–32.
- The capability table labels Multibanco as **Cash and ATM**, **Direct**, **PT**, and **EUR**. It marks recurring and all listed capture variants unsupported; refunds, partial refunds, and multiple partial refunds supported; and chargebacks unsupported. These are the table's method-level labels, not evidence that payment is completed at checkout. The shopper still needs to redeem the voucher. See raw lines 23 and 34–36.
- This page routes to Web, iOS, Android, React Native, Flutter, API-only, Pay by Link, and in-person guidance. The API-only link is described as a way to build your own UI; the platform links are navigation, not behavioral evidence for those unread child guides. See raw **How do you want to integrate?**, lines 38–86.

> [!warning] Contradiction — API-only fulfillment wording
> [[source-adyen-docs-payment-methods-multibanco-api-only|The API-only child guide]] lists fulfillment immediately after the payment-request step (child raw lines 31–36), while this overview describes later voucher redemption at an ATM or through online banking (overview raw lines 23–32). The child also treats test payments as pending offers until promotion (child raw lines 93–104). Preserve the conflict; a request or issued voucher is not proof that payment was made. Use the applicable result and reconciliation guidance before fulfillment.

### Detail locators · 2026-09-15

- Voucher lifecycle and fields: raw lines 23–32.
- Method capability matrix: raw lines 34–36.
- Integration choices and child-guide links: raw lines 38–86.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/multibanco/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/multibanco/2026-09-15|Multibanco overview, captured 2026-09-15]]
