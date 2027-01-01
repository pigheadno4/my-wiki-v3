---
title: "Stripe — Customer support for Issuing and Treasury for platforms"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/customer-support"
raw_files:
  - "stripe-issuing-customer-support-2026-11-07.md"
tags: [stripe, issuing, treasury, support, complaints]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide gives support routes for Issuing and Treasury for platforms. Embedded-finance platforms oversee support for their connected accounts, typically through those accounts’ administrators. Direct Issuing businesses using cards for themselves or their staff provide a dedicated cardholder support team with Dashboard or API access. Programs that use Stripe-operated support are directed to Managed Support. See [[stripe-issuing#Overview]] and [[stripe-treasury-money-movement#Related routes]] (raw lines 5–22).

## Issuing support cases

- The guide advises immediate cancellation and replacement for lost or stolen physical or virtual cards. For delayed physical cards, check watchlist screening, active Cardholder status, and outstanding requirements. It recommends cancellation and replacement when an untracked Standard shipment has not arrived after 10 business days, and says Stripe credits the original creation and shipping cost. Express and Priority have tracking through the Dashboard or API. See the dated [[source-stripe-api-issuing-cards-create#November 2026 Issuing card replacements|replacement section]] and [[source-stripe-issuing-issuing-watchlist|watchlist guide]] (support raw lines 30–32).
- Read `request_history.reason` for authorization declines. The support guide assigns voiding a pending authorization to the acquiring merchant and gives a general seven-day expiry and held-funds release, with 31 days for hotels, airlines, and car rentals. The separate [[source-stripe-api-issuing-authorizations-object#March 2025 Basil Issuing authorization expiry status|March 2025 Basil release]] distinguishes merchant reversal from Stripe expiry and says a Stripe-expired authorization may still be captured (support raw lines 33–34).
- For a missing refund, look for refund transactions and compare amount and merchant if a link is absent. For disputes, the guide calls for documenting resolution attempts, then creating and submitting a dispute on the cardholder’s behalf. It describes beta access or Support for dispute-loss reason readback (raw lines 35–37).
- After three consecutive incorrect PIN entries the guide says the PIN blocks and the Card becomes inactive. It points to regional ATM unblocking, eligible encrypted API PIN updates, and an explicit return to `active` after unblocking. For an inactive Cardholder, read requirements and `disabled_reason`. See [[source-stripe-issuing-cards-pin-management|the separate PIN management guide]] for regional scope (support raw lines 38–39).
- The support guide describes connected-account scope for enabling [[source-stripe-issuing-3d-secure|Issuing 3DS]] and links its own access path for fraud challenges. See [[source-stripe-issuing-controls-fraud-challenges|the separate challenge guide]] for the product flow. The support table also locates Card or Cardholder spending controls, connected Issuing top-ups, balance transfers and payouts (support raw lines 40–46).

## Complaints

- **Operational:** The guide expects acknowledgment within five business days and resolution within 15 business days of submission. Include operational complaints in aggregate monthly reporting (raw line 47).
- **Executive:** The guide lists threatened litigation, complaints from regulators, and allegations of unfair or deceptive acts or practices (UDAP), discrimination, consumer harm, or legal concerns. Notify Stripe within one business day of submission and suspend further customer interaction pending Stripe’s review. Include executive complaints in the monthly aggregate (raw line 48).

- [[source-stripe-issuing-stablecoin-cards-manage]] — November 2026 Stripe guide — Manage your stablecoin-backed card program.

## Treasury for platforms support cases

Use the feature-status route to inspect requested features or request and remove applicable features. The guide points potentially restricted businesses to enhanced review and describes retrieving Financial Account routing and account numbers, including to configure the Financial Account as an external payout destination (raw lines 56–59).

Inspect `cancelable` on the outbound transfer or payment before attempting cancellation and check whether the movement has posted. The guide describes credit reversal as conditional on network and source flow. Its ACH debit return window is approximately one business day after receipt. It directs late return requests to Support, with return beyond that window uncertain (raw lines 60–65).

## Raw Sources

- [[raw/stripe-issuing-customer-support-2026-11-07|November 7, 2026 capture]]
