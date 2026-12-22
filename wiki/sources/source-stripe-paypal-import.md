---
title: "Stripe: Import Saved PayPal Payment Methods"
type: source
date_ingested: 2026-05-07
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/paypal/import-saved-payment-method"
raw_files:
  - "stripe-payments-paypal-import-saved-payment-method-2026-11-07.md"
  - "stripe-paypal-import-2025.md"
tags: [stripe, wallets, paypal, billing-agreement, import, migration, setup-intent, mandate]
date_updated: 2026-12-21
---

## November 2026 · payments/paypal/import-saved-payment-method

The November 7, 2026 guide described importing an active PayPal billing agreement created outside Stripe through a server-side SetupIntent. With recurring payments enabled, the resulting PaymentMethod allowed merchants to charge the existing customer’s PayPal account without requiring renewed authorization of the agreement.

- **Cancellation risk.** Stripe warned that deleting the Customer or detaching the imported PaymentMethod canceled the associated agreement at PayPal. Merchants who needed the agreement outside Stripe were advised to avoid both actions. PayPal sent cancellation webhooks only for agreements created through Stripe, so imported agreements lacked that notification coverage (L19–21).
- **Customer association.** The guide instructed merchants to create a Stripe Customer and associate its ID with their internal customer record for later retrieval and reuse. Merchants could create the Customer before account registration and associate it later (L23–30).
- **Server-side import.** The cURL example enabled automatic payment methods and supplied the PayPal type, `payment_method_options[paypal][billing_agreement_id]`, Customer ID, `confirm=true`, `usage=off_session`, offline mandate acceptance and a `return_url` in the SetupIntent request body (L32–46).
- **Charging later.** The guide linked to the web, Stripe-hosted charge-later instructions. The query parameters selected that documentation variant (L49–51).

> [!warning] Contradiction
> The earlier summary inferred that offline acceptance eliminated redirects. The November example included a `return_url` alongside offline acceptance. The guide established that the customer did not need to reauthorize the agreement, but gave no universal rule about redirects (L17, L42–45).

See [[stripe-paypal]].

- [[stripe]]

## Summary

Short guide for importing existing PayPal billing agreements (created outside Stripe) into Stripe, allowing merchants to reuse them without requiring customer reauthorization.

## Key Details

**Prerequisite**: recurring payments must be enabled (see set-up-future-payments guide).

**Mechanism**: create a SetupIntent with:
- `payment_method_options.paypal.billing_agreement_id`: the existing BAID (e.g., `B-1234556789`)
- `confirm: true`
- `usage: 'off_session'`
- `mandate_data.customer_acceptance.type: 'offline'` — indicates offline acceptance (no redirect needed, customer already authorized elsewhere)

**Cancellation webhooks**: PayPal only sends billing agreement cancellation webhooks for agreements **created through Stripe**. Imported agreements do not trigger cancellation webhooks.

**After import**: use the resulting PaymentMethod the same way as any normally set-up PayPal PM (off-session charging via PaymentIntent).

## Raw Sources

- [[raw/stripe-payments-paypal-import-saved-payment-method-2026-11-07|payments/paypal/import-saved-payment-method · 2026-11-07]]

- [[stripe-paypal-import-2025]] — verbatim import guide (65 lines); no fixes needed
