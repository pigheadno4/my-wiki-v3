---
title: "Stripe — Server-side integration"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/plan-integration/get-started/server-side-integration"
raw_files:
  - "stripe-plan-integration-get-started-server-side-integration-2026-11-07.md"
tags: [stripe, payment-intents]
---

## Overview

The November 7, 2026 guide covered backend authentication, safe request retries, payment method reuse, refunds, disputes and recommended webhook events for a Stripe integration.

## Key takeaways and detail locators

- The guide required secret keys for server-side authentication. Both secret and publishable keys could create tokens. Restricted keys could limit access to specific resources. (Lines 11–20)
- Stripe recommended a unique idempotency key for every POST request to allow safe retries after network errors. (Lines 22–24)
- For payment method reuse, the guide required attaching the PaymentMethod to a Customer, storing both IDs and specifying both when creating a later charge because a Customer could have multiple payment methods. (Lines 26–40)
- The guide described full or partial refunds through the API or Dashboard. A refund required the PaymentIntent ID or Charge ID. Multiple refunds could not exceed the original charge in total. (Lines 42–48, examples at lines 50–65)
- The November guide said refunds used the available Stripe balance, excluded pending funds and triggered a bank account debit for any shortfall. It said issued refunds could not be canceled and took 5–10 business days to appear on customer statements. It gave no regional, payment-method or refund-state qualifications for these statements. Customers could use an ARN to ask their bank about a refund. (Lines 46–48)
- The business was responsible for disputes. Stripe recommended monitoring them and submitting supporting evidence where appropriate. Stripe described deducting and holding disputed funds pending a decision and returning them if the business won. The guide covered Dashboard and email monitoring and automated responses and evidence submission through the Disputes API. (Lines 67–74)
- The recommended webhook table covered charge success, failure and refunds, refund creation and failure, payout creation, payment and failure, PaymentIntent success, failure and cancellation, and early fraud warnings and dispute creation and closure. Lines 81–98 give the exact event names. Lines 100–106 link to setup, signature verification and configuration resources.

## Related

- [[stripe]]
- [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-plan-integration-get-started-server-side-integration-2026-11-07|plan-integration/get-started/server-side-integration · 2026-11-07]]
