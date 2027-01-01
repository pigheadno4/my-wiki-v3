---
title: "Stripe — Use Stripe Tax with machine payments"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-machine-payments]
canonical_url: "https://docs.stripe.com/payments/machine/mpp/tax"
raw_files:
  - "stripe-payments-machine-mpp-tax-2026-12-29.md"
---

## December 29, 2026 · Use Stripe Tax with machine payments

The December 29, 2026 Stripe MPP guide explains how sellers collect customer addresses, calculate tax and attach a Tax Calculation to a machine payment’s `PaymentIntent`. Stripe Tax records the transaction in the Dashboard when the `PaymentIntent` succeeds.

- Set up a machine-payable endpoint and Stripe Tax, then add tax registrations. Stripe Tax calculates tax only in jurisdictions where you have an active registration. Consult your tax advisor about your obligations.
- Require the agent to supply the customer address in the request body or retrieve it from the payment credential. Supply at least a postal code for the US, a postal code or province for Canada and India, and a country code elsewhere. A full US address improves accuracy. The example additionally validates a two-letter country code for every address.
- For tax-exclusive pricing, calculate tax before returning the challenge so the total includes tax. For tax-inclusive pricing, wait for a credential and pass a resolver to `paymentIntentOptions`. When possible, `mppx` runs it after credential validation. Otherwise, it runs immediately before the final payment operation.
- Pass the calculation ID through `hooks.inputs.tax.calculation`. Use the `paymentIntentOptions` charge argument with `stripe.defaultMethods` or an SPT. Otherwise, set the field where your integration creates the `PaymentIntent`.
- Stripe Tax rounds tax to the nearest minor currency unit, which can yield zero tax on small payments. Review Stripe Tax fees when assessing micropayment costs.

Evidence — [[raw/stripe-payments-machine-mpp-tax-2026-12-29|Use Stripe Tax with machine payments, December 29]] · December 29, 2026, lines 9–17 for tax obligations and setup, 19–27 for address requirements, 29–97 for example validation, 99–114 for calculation timing and PaymentIntent attachment, 116–184 for the tax-inclusive resolver and address error example, and 186–192 for micropayment rounding, fees and contact details.

## Related

[[stripe]] · [[stripe-machine-payments]]

## Raw Sources

- [[raw/stripe-payments-machine-mpp-tax-2026-12-29|December 29, 2026 · Use Stripe Tax with machine payments]]

