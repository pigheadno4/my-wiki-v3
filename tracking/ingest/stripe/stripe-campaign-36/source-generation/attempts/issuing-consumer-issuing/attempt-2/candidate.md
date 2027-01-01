---
title: "Stripe Issuing — Consumer Credit Issuing private-preview overview"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/consumer-issuing"
raw_files:
  - "stripe-issuing-consumer-issuing-2026-11-07.md"
tags: [stripe, issuing, consumer-credit, preview]
---

## Overview

In this November 7, 2026 capture, [[stripe|Stripe]] describes Consumer Credit Issuing as a US-only private preview for a bank-sponsored credit program. The program covers consumer account onboarding, physical and virtual credit cards, fund movement among Stripe, the platform, and consumers, and configurable rewards. Stripe describes operating the program without the platform obtaining its own sponsor bank or charter. See [[stripe-issuing#Overview]] for the broader Issuing model (raw lines 7–19).

## Managed services and platform choices

- The platform can issue cards through the API or Dashboard. Stripe describes handling physical manufacturing, printing, shipping and card-network processing, and maintaining the credit ledger that tracks customer payments (raw lines 19–27).
- The overview describes Stripe managing and responding to reported disputes and giving outcome notices (raw line 28). The separate [[source-stripe-issuing-consumer-compliance|consumer program compliance guide]] directs the platform to configure the Disputes API for intake in its customer-facing dashboard and immediately report Credit disputes it receives directly (compliance guide raw lines 100 and 114). Stripe also describes making repayment reminders and payment plans available, reporting to credit bureaus in Metro2 format, alerting on suspicious onboarding activity through Radar, and offering consumer support that follows the platform’s policies. The guide locates reporting in the Dashboard, advanced reporting in Sigma, and exports in Data Pipeline (raw lines 28–34).
- This overview describes Stripe’s real-time issuer processing using available credit, account status, and program terms. The separate [[source-stripe-issuing-consumer-issuing-how-it-works|workflow guide]] describes the platform integrating authorization webhooks to approve or deny with its own logic. The captures leave the interaction and decision precedence across configurations unspecified (overview raw line 29 and workflow guide raw line 56). See also the dedicated [[source-stripe-issuing-consumer-issuing-onboarding|consumer onboarding guide]].

## Preview access

The page describes an email waitlist and includes a registration request example using the `consumer_issuing_review_preview` identifier. The example records how to request preview access. The capture leaves eligibility and approval outcomes unspecified (raw lines 9, 36–48).

## Raw Sources

- [[raw/stripe-issuing-consumer-issuing-2026-11-07|November 7, 2026 capture]]
