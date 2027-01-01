---
title: "PayPal · Klarna · Handle payment failures and approval reversals"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/handle-errors"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/handle-errors-2027-01-01.md"
tags: [paypal, apm, klarna, webhooks, errors]
---

## Overview

The limited-release Klarna error guide identifies three webhook paths. Each describes a different failure stage (lines 16–21).

## Key takeaways

- `PAYMENT.CAPTURE.DENIED` signals a failed capture following buyer approval. `CHECKOUT.ORDER.DECLINED` concerns processing of the order itself (lines 19–20).
- `CHECKOUT.PAYMENT-APPROVAL.REVERSED` signals a problem after buyer approval. Notify the buyer of the reversal (line 21).

## Details

Read the payload for the reason, show a localized error and give the buyer a next step (lines 22–24). Line 21 directs implementers to the uncaptured-payments instructions for further actions. The page supplies no retry schedule or guarantee that another attempt will succeed.

> [!warning] Contradiction · Capture timing, January 1, 2027
> The error guide describes reversal before “auto-capture” (line 21). The [[source-paypal-portal-klarna-create-order-auto-authorization|automatic authorization procedure]] and [[source-paypal-portal-klarna-capture-payment|capture guide]] still call for a separate capture by authorization ID. The error description alone cannot establish an automatic capture flow.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]
- [[source-paypal-portal-klarna-track-payment-status|Verifying capture events]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/handle-errors-2027-01-01|Klarna · Handle payment failures and approval reversals · January 1, 2027]] — PayPal Developer, limited release
