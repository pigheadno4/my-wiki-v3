---
title: "Stripe Issuing — How Consumer Credit Issuing works"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/consumer-issuing/how-it-works"
raw_files:
  - "stripe-issuing-consumer-issuing-how-it-works-2026-11-07.md"
tags: [stripe, issuing, consumer-credit, underwriting, preview]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] capture describes a US-only private preview for creating and operating a consumer revolving credit program with a bank partner. Stripe describes BIN sponsorship in place of the integrator obtaining its own sponsor bank or charter. Platforms work with the bank on limits, APRs, grace periods, fees, and interest accrual. Rewards and benefits can be configured, and revolving credit has a minimum payment each billing cycle. The guide gives a waitlist route and directs readers to their Stripe account manager for API details (raw lines 7–22, 33–42, 63).

## Capital, underwriting, and ledger

- The platform brings its own capital or works with a provider to purchase consumer balances. It supplies its own underwriting rules. Stripe can supply the decision engine, which applies those rules subject to the issuing bank's credit policy. Managed Support assistance clearing an applicant fraud alert applies to eligible programs (raw lines 24–31).
- The Stripe credit ledger is the system of record for consumer balances and financial activity, including purchases, payments, fees, interest, and adjustments. It applies program rules to interest calculations and payment allocation. See [[source-stripe-issuing-consumer-issuing-data-schema|Consumer Credit data schema]] for the separate analytical tables (raw lines 22, 60).

## Integration stages

1. Build the consumer onboarding interface, collect KYC data through Stripe APIs, and confirm and communicate acceptance of the application. See the separate [[source-stripe-issuing-consumer-issuing-onboarding|onboarding guide]] (raw lines 44–53).
2. Create the Cardholder and SetupIntent to save payment methods without collecting immediate payment. After successful onboarding and Cardholder creation, issue physical or virtual cards. The guide calls for different APIs for physical shipment tracking and activation. [[stripe-issuing#Cardholders and cards]], the [[source-stripe-api-issuing-cardholders-create|Cardholder Create reference]], and the [[source-stripe-api-issuing-cards-create|Card Create reference]] describe the generic resources (raw lines 54–55).
3. Integrate Stripe authorization webhooks for payment approval or denial using the platform’s own logic. The separate [[source-stripe-issuing-consumer-issuing|product overview]] describes Stripe issuer processing using available credit, account status and program terms. The two captures leave the interaction and precedence across configurations unspecified (workflow raw line 56 and product overview raw line 29).
4. Set up money movement among Stripe, consumer, and platform balances, enable credit-period transaction history, and deliver statements. Monitor balances and rewards in the Stripe-maintained ledger and use Stripe Reports for business reporting (raw lines 57–61).

## Raw Sources

- [[raw/stripe-issuing-consumer-issuing-how-it-works-2026-11-07|November 7, 2026 capture]]
