---
title: "Stripe — Terminal ready-made apps for in-person payments"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/ready-made-apps"
raw_files:
  - "stripe-terminal-payments-ready-made-apps-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 guide described two no-code options for in-person payments. Standalone mode was in public preview on Stripe Reader S700/S710 and Verifone V660p. The Stripe Terminal app was in private preview on iPhone and Android devices supporting Tap to Pay. Both required internet access and excluded offline payments.

## Key takeaways and detail locators

- **Standalone setup** required a production reader registered to the Stripe account and assigned to a Location. The merchant enabled standalone mode through a Configuration in the Dashboard and rebooted the reader. Developer kits and readers running an app on device were excluded. Testing required registering a supported production reader in a sandbox and using a test card (L9, L22–35).
- **Mobile access** required a preview request to `terminal-ready-made-apps@stripe.com`. After signing in, the user selected an account and location. Changing locations changed the reader ID, so the same device appeared as separate readers in the Dashboard and reports. Location-specific history settings could also change which payments appeared in the app (L39–50).
- **Payment collection** began with entering an amount and collecting payment by card, digital wallet or another supported method. Both flows showed processed payments in the Dashboard and exposed them as PaymentIntents. Card brands varied by reader. Both supported incremental and extended authorizations and transaction history (L28–30, L44–46, L54–64, L74).
- **Feature limits** differed by device. Standalone supported on-reader tipping and P2PE. The mobile app lacked on-reader tipping and listed P2PE as inapplicable. Neither supported on-receipt tipping, saving payment details for future use, NFC data collection, on-screen input collection or MOTO payments. Swiped data collection was unsupported in standalone mode and inapplicable to the app (L58–72).
- **Receipts** could be emailed on all supported readers. Only the V660p offered printing. Its printed-or-emailed receipt prompt appeared for successful and failed payments and refunds, but failed transactions were ineligible for email receipts. Other supported readers offered email entry after successful payments and refunds (L78).
- **Sandbox receipts** were sent automatically only for the tester’s own email or another user’s verified email with sandbox access. For other addresses, the Dashboard allowed viewing or manually sending the receipt (L80).
- **Fiscal limits** applied to both options. Stripe described the built-in payment screen as a POS application but cautioned that neither option served as a POS system, cash register or fiscal system. Receipts confirmed card payments only. They were neither fiscal receipts nor tax invoices or legally compliant sales documents. Stripe disclaimed responsibility for local fiscal, tax and cash register compliance (L9, L82).
- **Refunds** could be initiated on the standalone reader or in the mobile app, as well as through the Dashboard or Refunds API. Only standalone offered an optional reader refund passcode. Only the app supported restricting users through the Terminal Operator role, which prevented in-app refunds and Dashboard access. The API example specifically refunded a standalone payment by sending its PaymentIntent ID as `payment_intent` to `https://api.stripe.com/v1/refunds` (L61–63, L86–100).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-payments-ready-made-apps-2026-11-07|terminal/payments/ready-made-apps · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-terminal-payments-ready-made-apps-get-started-2026-11-07|terminal/payments/ready-made-apps/get-started · 2026-11-07]] — Get started with no-code in-person payments using Standalone mode or the Stripe Terminal app
  - Standalone mode `?terminal-no-code-integration-type=standalone` (uncollected)
  - Stripe Terminal app `?terminal-no-code-integration-type=mobile-app` (uncollected)
