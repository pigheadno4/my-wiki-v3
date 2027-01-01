---
title: "PayPal · Klarna · Accept Klarna payments"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/overview"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/overview-2027-01-01.md"
tags: [paypal, apm, klarna, eligibility, settlement]
---

## Overview

This limited-release integration offers Klarna through PayPal Orders v2. Klarna handles the buyer’s choice of payment schedule while the merchant receives settlement through PayPal (lines 18–23, 33–61).

## Key takeaways

- A verified PayPal Business account and compliance with regional legal and privacy requirements are prerequisites. The broad regional description needs the detailed country table for any eligibility decision (lines 67–71).
- Settlement uses the presentment currency. The merchant can refund in full or in part for up to 365 days. Market and plan determine the transaction minimum (line 23).

## Details

### Checkout sequence

The merchant or partner creates an order with Klarna as the payment source. PayPal returns an order ID and a `payer-action` link. The merchant redirects the buyer to Klarna to authenticate, pick an available plan and approve. PayPal redirects to `return_url` (lines 35–51).

Automatic authorization still leaves a capture step. In the manual flow the merchant must first authorize, then capture. The overview places merchant settlement before fulfillment and buyer notification (lines 53–61).

### Buyer choices

The overview describes paying in full by card, paying within 30 days, three or four interest-free payments, and monthly financing. Availability varies by market. The buyer illustration is an example of a schedule, with no guarantee of eligibility (lines 28, 63–65, 73–80).

> [!warning] Contradiction · Merchant and buyer markets on January 1, 2027
> The overview describes Europe and North America for merchants (line 70). The [[source-paypal-portal-klarna-supported-countries-payment-options|merchant list]] names only European countries (lines 16–44). The US appears as a buyer row with all four options marked NA (line 76). These pages cannot establish US merchant eligibility or a US buyer plan. The overview’s four-installment and card options also lack a matching country column.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/overview-2027-01-01|Klarna · Accept Klarna payments · January 1, 2027]] — PayPal Developer, limited release
