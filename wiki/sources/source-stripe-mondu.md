---
title: "Stripe: Mondu Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/mondu"
raw_files:
  - "stripe-payments-mondu-2026-12-29.md"
  - "stripe-payments-mondu-2026-11-07.md"
  - "stripe-mondu-2025.md"
tags: [stripe, bnpl, mondu, buy-now-pay-later, b2b, europe, uk, disputes, refunds]
---

## December 29, 2026 · Mondu payments

Stripe’s December 29, 2026 guide requires private preview access to offer Mondu’s single-use, 30-day B2B invoice payments. Buyers authorize payment on Mondu’s website during a credit check, merchants receive immediate notice of success or failure, and payouts follow the standard schedule.

- Merchants must display a privacy policy, meet Stripe account activation requirements and check business location and category eligibility. Qualifying for the waitlist does not establish preview access. Stripe may review an account after activation. Check buyer and business currency tables separately. GBP buyers are limited to England and Wales. The documented range is 0.50–19,999.99 in each of EUR, CHF and GBP.
- Buyers have about one hour to authorize. Mondu supports full disputes only. Customers have 120 calendar days from purchase to file. Merchants have 15 calendar days from opening to submit evidence and can check `evidence_details.due_by`. Stripe withholds the disputed amount pending Mondu’s decision, which cannot be appealed through Stripe’s dispute process.
- Full and partial refunds remain available up to 180 days after purchase and take up to five minutes asynchronously. Verify webhook signatures before acting on `refund.updated`, `refund.failed` or `charge.dispute.created`. Check `Refund.status` for `succeeded` or `failed`. On failure Stripe returns the funds to the merchant’s Stripe balance and the merchant must arrange another refund method.

> [!warning] Contradiction
> The December 29 method guide recommends Checkout Sessions and marks Payment Intents and Payment Intents with `setup_future_usage` unsupported (lines 288–293). The earlier wiki’s May and November 2026 BNPL matrix summary lists `PaymentIntents` and `setup_future_usage` support, with an `off_session` qualification for the latter. The BNPL topic also describes May 6, 2026 `PaymentIntent` integration routes. These conflicting descriptions do not establish a runtime change. Verify API support before retaining a `PaymentIntent` integration.
>
> The December product table marks every listed checkout UI unsupported, including full page, Payment Links and Payment Element. The same guide links to Checkout, Elements and Payment Links and describes a Stripe-hosted Checkout return after success. UI support remains unresolved. Verify the intended integration before relying on it (lines 278–320, 336–338, 346–350).

November 7, 2026 described upfront payment with standard payout timing, listed Connect and manual capture as supported, and offered early-access screening (lines 7–9, 33–47, 82–84). December 29, 2026 distinguishes immediate confirmation from standard payouts, requires private preview access and B2B sales, and marks Connect and manual capture unsupported (lines 9–21, 210–214, 300–304). November gave a maximum of 19,999.99 EUR or equivalent and no minimum (lines 113–115). December specifies 0.50–19,999.99 in each supported currency (lines 184–198). The 15-calendar-day evidence period now explicitly starts when the dispute opens (November lines 234–256, December lines 243–248, 260–264).

Evidence — [[raw/stripe-payments-mondu-2026-12-29|Mondu payments, December 29]] · December 29, 2026 lines 7–39 for timing and eligibility, 41–178 for buyer markets and MCCs, 180–198 for business markets and limits, 200–276 for capabilities, refunds and disputes, 288–293 for API support, and 278–286, 295–350 for product support, integration guidance and authorization.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Mondu offers businesses and marketplaces B2B invoice payment on 30-day net terms for the buyer. The buyer initiates payment, follows a redirect to Mondu for a credit check, then returns to the merchant. Check the payment status after the redirect to determine the outcome. The May and November 2026 guides describe upfront merchant payment and label payout timing Standard. The captures give no bank payout schedule.

## Key Details

- **Availability.** Customer locations are EU and UK. Separately, the guides list 14 Stripe-account business locations (AT, BE, CH, DE, DK, ES, FI, FR, GB, IT, NL, NO, PL and SE). The method lists EUR, CHF and GBP presentment, with EUR as default. Its map lists EUR for DE, NL, FR, FI, AT, IT, ES, BE, PL, NO, DK, SE and CH, CHF for CH, and GBP for GB. The May acceptance guide separately lists EUR for Checkout and the Elements route using Checkout Sessions. See [[source-stripe-mondu-accept-payment]] for the dated integration variants.
- **Connect.** The November 7 method capture says Yes. It adds an email-based early-access route with eligibility screening and a waitlist for applicants who qualify, alongside Dashboard enablement and dynamic display for eligible payments. The capture does not specify eligible Connect account configurations, charge types or provisioning dates. The May 6 method capture said No while the May cross-method matrix said Supported. The November method and cross-method labels agree.
- **Products and payment behavior.** The method overview lists Payment Links, Checkout and Elements. This excludes Checkout setup and subscription modes and the Express Checkout Element. The guides describe customer-initiated confirmation, no recurring payments, manual capture support and a manual configuration route when integrations list methods explicitly.
- **Stripe product and API matrices.** The May and November BNPL product matrices both list Stripe Invoicing and Stripe Subscriptions as Unsupported for Mondu. The buyer’s Mondu invoice is a separate product. Both API matrices list PaymentIntents, manual capture, redirect and `setup_future_usage`, with the latter limited by the footnote to `off_session` for supported non-card/non-bank-debit methods. They list SetupIntents as Unsupported. Mobile Payment Element changes from Unsupported in May to Supported in November in the product matrix. The matrix does not specify a Mondu mobile integration or account entitlement. See [[source-stripe-bnpl-overview]] for the dated tables.
- **Charge limit and prohibited categories.** The November maximum is 19,999.99 EUR or the equivalent in supported currencies. Neither capture gives a minimum. Consult “Prohibited and restricted business categories” in the method capture and Stripe’s linked restrictions. Mondu reserves discretion to prohibit other categories. The method list is unchanged between captures.
- **Disputes.** November gives customers 120 calendar days from the transaction to initiate a dispute and merchants 15 calendar days to submit evidence. The start of the merchant evidence clock is unspecified. The May capture gave merchants 12 calendar days and did not state a customer filing window. Stripe notifies by email, Dashboard or configured `charge.dispute.created` webhook and holds the disputed amount until Mondu resolves the case. Merchants can submit evidence through Dashboard or the disputes API. A merchant win returns the amount to the Stripe balance. A customer win leaves it with the customer.
- **Refunds.** Full and partial refunds are available up to 180 days after purchase. The documented asynchronous completion time is up to five minutes. Use `refund.updated` or `refund.failed` and the final `Refund.status` to determine the outcome. On success the status is `succeeded`. On failure the amount returns to the Stripe balance and the merchant must arrange an alternative refund.

## Related

- [[stripe]] — Stripe company profile
- [[stripe-bnpl]] — Stripe BNPL concept and dated product and API boundaries

## Raw Sources

- [[raw/stripe-payments-mondu-2026-12-29|December 29, 2026 · Mondu payments]]

- [[raw/stripe-payments-mondu-2026-11-07|Stripe Mondu payments, captured 2026-11-07]] — full method overview (273 lines)
- [[raw/stripe-mondu-2025|Stripe Mondu payments, captured 2026-05-06]] — verbatim webpage content (261 lines); fixed `_webhook_` → `*webhook*`; MP4 video URL left as-is
