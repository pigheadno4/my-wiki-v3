---
title: "Stripe — Find your use case"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/payments/use-cases/get-started"
raw_files:
  - "stripe-payments-use-cases-get-started-2026-12-29.md"
  - "stripe-payments-use-cases-get-started-2026-11-07.md"
---

## December 29, 2026 · Find your use case

Stripe recommends Payment Links for businesses without a website or that prefer no code, full-page Checkout for businesses with a website and coding capability, and Elements with the Checkout Sessions API for fully custom checkout. The December 29, 2026 guide also matches in-person sales, recurring billing and platform roles to specific integration paths.

- Register for a Stripe account before getting started. The separate registration exception concerns anonymous sandboxes for coding agents.
- For online sales, the guide routes iOS and Android apps to Mobile, customer-selected tips and donations to Payment Links, and businesses seeking Stripe as merchant of record to Managed Payments for digital products only.
- For no-code in-person payments, use Tap to Pay with the Stripe Dashboard or Terminal app on a phone, or ready-made apps with an existing compatible S700, S710 or Verifone V660p reader. Connecting an existing reader to your own app or point of sale requires code and the Terminal SDK.
- For no-code subscriptions, use Payment Links with recurring prices. For SaaS website subscriptions, use Checkout with Billing. Use Invoicing for invoices and off-session payments to charge saved methods on a schedule you control.
- Platform and marketplace operators enabling other businesses to accept payments are directed to Connect. Businesses getting paid through another company’s platform follow its setup without building their own Stripe integration.

November 7, 2026 lines 5–7 and 13–37 presented “Design a payments integration” as a list of products and no-code guides, including Checkout studio in private preview. December 29, 2026 lines 5–7 and 13–61 reorganize “Find your use case” around business needs, distinguish full-page Checkout from fully custom Elements, and add explicit reader, billing and platform choices. The omitted studio link establishes no change in preview status. Both dates retain the account registration instruction and separate anonymous sandbox exception (November lines 11 and 15, December lines 11 and 22). December replaces the npm CLI example with operating-system installation guidance and a new terminal. Both line 9 passages recommend Checkout Sessions with the Payment Element for most integrations and reserve Adaptive Pricing to Checkout Sessions in this comparison. December removes a duplicate `checkout.createPaymentElement()` call from the HTML example without establishing an API change.

Evidence — [[raw/stripe-payments-use-cases-get-started-2026-12-29|Find your use case, December 29]] · December 29, 2026 lines 9–22, Sell online lines 24–33, Sell in person lines 35–42, Beyond payments lines 44–53 and Compare other options lines 55–61

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-use-cases-get-started-2026-12-29|December 29, 2026 · Find your use case]]

- [[raw/stripe-payments-use-cases-get-started-2026-11-07|Previous November 7 capture for comparison]]

