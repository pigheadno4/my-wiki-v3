---
title: "Stripe Issuing — Test an Issuing Credit integration"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/credit/test-credit"
raw_files:
  - "stripe-issuing-credit-test-credit-2026-11-07.md"
tags: [stripe, issuing, issuing-credit, funding-obligations, sandbox]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes validating automated platform funding for Issuing Credit in a sandbox. It follows the order of the [[source-stripe-issuing-credit-connect-credit-setup|live connected-account setup guide]]: create a connected account, request `funding_credit`, update and activate the associated `CreditPolicy`, and pay the connected account’s `FundingObligation`. See [[stripe-issuing#Testing and shipping]] for general Issuing tests and the [[source-stripe-api-issuing-authorizations-test-mode-create|separate test Authorization Create helper]] (Credit testing raw lines 5–14).

## Credit cycle and retention

- A sandbox platform or connected-account CreditPolicy can set `credit_period_interval=minute` to create an obligation as often as once per minute. Simulated spend and disputes through the sandbox Dashboard or Issuing API can update the applicable obligation asynchronously. The guide describes a few seconds for exercising webhook handling, without naming the event or establishing a timing guarantee (raw lines 16–21).
- An active policy continues generating obligations. The guide directs the operator to deactivate it after testing and states that Stripe deletes prior test obligations after seven days (raw lines 22–23).

## Platform post-funding simulation

The sandbox-only platform steps allow updating the platform CreditPolicy’s normally Stripe-controlled `status` and `credit_period_interval_count`. Set `status=inactive` to stop new obligations on the platform test account. Simulate the platform’s daily FundingObligation payment by adding sandbox funds in the Dashboard or using the [[source-stripe-api-issuing-funding-instructions-fund|fund balance test helper]] (raw lines 25–31).

## Raw Sources

- [[raw/stripe-issuing-credit-test-credit-2026-11-07|November 7, 2026 capture]]
