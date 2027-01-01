---
title: "Stripe — Signals"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/signals"
raw_files:
  - "stripe-signals-2026-12-29.md"
  - "stripe-signals-2026-11-07.md"
tags: [stripe, signals]
---

## December 29, 2026 · Stripe Signals

Businesses can use Stripe network insights to assess risk, guide payment retries and understand customer preferences, even when another processor handles payments. Businesses review the scores and explanations and make their own decisions.

- Supply relevant metadata or link an existing entity. Stripe uses reported outcomes to improve signal accuracy. (L15–17)
- Smart Retries in private preview recommends when to retry a failed off-session payment. Both growth signals are in private preview. User affinity covers US-based Link customers, while buyer classification estimates whether a customer is buying for a business. (L37, L55–59)

The November 7, 2026 overview covered risk assessments (L7–45). December 29, 2026 adds bot detection, card testing, name verification, Smart Retries and two growth signals (L27–37, L55–59). It labels pay-as-you-go abuse public preview and issuing authorization fraud, merchant delinquency risk and payment delinquency exposure private preview, retaining their earlier descriptions (November L27–29, L43–45 and December L33–35, L51–53). Integration and decision control stayed the same (both L15–17).

Evidence — [[raw/stripe-signals-2026-12-29|Stripe Signals, December 29]] · How Stripe Signals work L15–17, Secure transactions L21–37, Understand your customers L41–43, Understand the businesses on your platform L47–53, Grow your business L55–59

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 overview described how businesses could use insights from interactions across the Stripe network to assess fraud, account abuse and delinquency risk, including when another processor handled payments. Businesses retained control over decisions based on the scores and explanations.

## Key takeaways and detail locators

- Businesses could supply relevant metadata or link an existing entity to receive signals for transactions and events. Stripe described using reported outcomes, such as payment success, disputes and account legitimacy, to improve signal accuracy. (L13–17)
- Transaction assessments covered payment fraud before settlement, the likelihood of fraudulent disputes or early card-network fraud warnings, real-time fraud evaluation for issued-card authorizations and the risk that subscription customers would intentionally leave their next invoice unpaid. (L19–29)
- Customer assessments distinguished simultaneous use of one account in multiple locations from a fraudulent actor operating multiple accounts. (L31–35)
- Platforms could assess fraud risk for new or existing merchant accounts and check business websites for suspicious or misleading content. (L37–41)
- Merchant delinquency risk assessed whether an account might carry a negative balance for more than 90 days. Payment delinquency exposure estimated the dollar amount at risk from disputes and refunds if a connected account became delinquent. (L43–45)

## Related

- [[stripe]]
- [[stripe-signals]]

## Raw Sources

- [[raw/stripe-signals-2026-12-29|December 29, 2026 · Stripe Signals]]

- [[raw/stripe-signals-2026-11-07|signals · 2026-11-07]]
