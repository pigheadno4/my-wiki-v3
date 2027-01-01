---
title: "Stripe — Terminal ready-made apps for in-person payments"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/ready-made-apps"
raw_files:
  - "stripe-terminal-payments-ready-made-apps-2026-12-29.md"
  - "stripe-terminal-payments-ready-made-apps-2026-11-07.md"
tags: [stripe, terminal]
---

## December 29, 2026 · Use Terminal ready-made apps to accept in-person payments

Stripe documents two ways to collect in-person payments without writing code. Use standalone mode on a supported production reader or download the Stripe Terminal app on a phone supporting Tap to Pay. Both require internet access.

- Register a Stripe Reader S700/S710 or Verifone V660p to your account and assign it to a Location. Enable standalone mode through a Dashboard `Configuration` and reboot. Developer kits and readers running an app on device are excluded. Test with a supported production reader registered in a sandbox and a test card (L9, L22–35).
- Download the mobile app from the App Store or Google Play, sign in and select an account and location. Switching locations changes the reader ID and can change visible transaction history. Both options process payments through Stripe and expose them as `PaymentIntent` objects. Neither supports surcharging. Only standalone supports on-reader tipping and P2PE (L28–30, L39–50, L54–75).
- Only the V660p prints receipts. Failed transactions cannot receive email receipts. Neither option serves as a POS system, cash register or fiscal system. Receipts confirm card payments only and cannot serve as fiscal receipts, tax invoices or legally compliant sales documents. Stripe disclaims responsibility for local compliance. Standalone refunds can require a reader passcode. The mobile app’s Terminal Operator role blocks in-app refunds and Dashboard access (L79–83, L89–95).

On November 7, 2026, Stripe labeled standalone mode public preview and the mobile app private preview, with access requested by email (L13–14, L41). On December 29, 2026, it omitted both labels and directed mobile users to the App Store or Google Play (L13–14, L41). This does not establish general availability or account eligibility. December explicitly listed public-preview surcharging as unsupported for both options and specified selecting the payment’s sandbox in the Dashboard account picker, then opening Payments to view or manually send receipts to other test addresses (November L52–74, L80, December L52–75, L81). Device requirements, online-only collection and refund controls stayed the same (November L16–35, L39, L86–99, December L16–35, L39, L87–100). The refund example changed only the placeholder spelling for `payment_intent`.

Evidence — [[raw/stripe-terminal-payments-ready-made-apps-2026-12-29|Use Terminal ready-made apps to accept in-person payments, December 29]] · December 29, 2026, L9–50 for device choice and setup, Feature availability L52–75, Provide customer receipts L77–83 and Refunds L85–101.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-terminal-payments-ready-made-apps-2026-12-29|December 29, 2026 · Use Terminal ready-made apps to accept in-person payments]]

- [[raw/stripe-terminal-payments-ready-made-apps-2026-11-07|terminal/payments/ready-made-apps · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-terminal-payments-ready-made-apps-get-started-2026-11-07|terminal/payments/ready-made-apps/get-started · 2026-11-07]] — Get started with no-code in-person payments using Standalone mode or the Stripe Terminal app
  - Standalone mode `?terminal-no-code-integration-type=standalone` (uncollected)
  - Stripe Terminal app `?terminal-no-code-integration-type=mobile-app` (uncollected)
