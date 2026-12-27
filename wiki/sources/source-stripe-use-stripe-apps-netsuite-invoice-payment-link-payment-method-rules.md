---
title: "Stripe — Payment method rules for NetSuite invoice payment links"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/invoice-payment-link/payment-method-rules"
raw_files:
  - "stripe-use-stripe-apps-netsuite-invoice-payment-link-payment-method-rules-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## Overview

The November 7, 2026 guide described how Stripe Connector for NetSuite users could control which payment methods appeared on the invoice payment link page based on order amount, customer country or currency (L7–L14).

## Key takeaways and detail locators

- Conditional rules applied to most payment methods except cards. Users could turn off cards separately, which also turned off wallets (L16).
- The guide linked to the [Payment methods tab in Stripe Dashboard test settings](https://dashboard.stripe.com/test/settings/payment_methods) under **Settings** > **Payments**. It directed users to locate their NetSuite configuration in the dropdown and select **Default** under **Stripe Connector for NetSuite configurations** (L20–L22).
- Users could open the payment method’s overflow menu, create a custom rule and click **Save rules**. Minimum and maximum transaction amounts were an example (L23–L24).

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-invoice-payment-link-payment-method-rules-2026-11-07|use-stripe-apps/netsuite/invoice-payment-link/payment-method-rules · 2026-11-07]]
