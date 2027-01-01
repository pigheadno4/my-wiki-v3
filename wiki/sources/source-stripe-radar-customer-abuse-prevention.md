---
title: "Stripe — Radar customer abuse prevention"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/customer-abuse-prevention"
raw_files:
  - "stripe-radar-customer-abuse-prevention-2026-12-29.md"
  - "stripe-radar-customer-abuse-prevention-2026-11-07.md"
tags: [stripe, radar]
---

## December 29, 2026 · Customer abuse prevention

Stripe Radar helps businesses decide when to grant access, block high-risk trials or payments, and intervene as unpaid usage grows. The December 2026 guide places checks at signup, login, trial start, payment and throughout the billing cycle.

- Before granting access, send customer information and a Radar Session for assessment without collecting a payment method. Allow access, require verification or block the attempt. Registration and login events can also build an activity history without an assessment.
- Assess trials when customers save a payment method. To block high-risk trials or payments, enable one-click Dashboard controls or write custom rules using abuse risk attributes. Payment checks cover coordinated account farming, bots and serial refund abuse.
- Use updated customer risk levels in rules to review or block payments. For pay-as-you-go non-payment risk, consider usage limits, prepayment or early invoicing. Customer labeling reports account reviews, restrictions or suspensions.

November 7, 2026 described pre-payment account checks, trial screening, payment rules and mid-cycle interventions, including flagging accounts for review (lines 11–25). December 29, 2026 retains those screening stages and specifies assessment inputs, access decisions, one-click controls, ongoing customer risk updates and account labeling. Its pay-as-you-go options list prepayment in place of flagging accounts for review (lines 13–39).

Evidence — [[raw/stripe-radar-customer-abuse-prevention-2026-12-29|Customer abuse prevention, December 29]] · Lines 11–17 cover access assessments and activity reporting, lines 19–29 cover trial and payment controls, and lines 31–39 cover ongoing risk, usage and labeling.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 overview described how businesses could use Radar to detect customer abuse at signup and login, during trials and billing cycles, and when evaluating payments. It outlined optional interventions without establishing plan eligibility or automatic enforcement.

## Key takeaways and detail locators

- Customer account evaluations could detect multi-accounting and account sharing at signup and login before payment collection. Businesses could also report registration and login events independently of evaluations to build an activity history. Customer risk assessment drew on signals across the Stripe network (lines 11–15).
- Free trial abuse detection involved collecting a payment method at trial start. Businesses could block high-risk trials before subscription conversion (line 17).
- Pay-as-you-go evaluation could identify subscribers unlikely to pay their next invoice before the billing cycle ended. Mid-cycle options included limiting usage, invoicing early or flagging accounts for review (line 19).
- Businesses could use their anti-bot policies to write rules blocking high-scoring payments likely made by scripts or agents (line 21).
- Refund abuse rules could block or flag payments from serial refunders based on the refund abuse risk level. For coordinated account farming, the overview described custom rules to block associated card payments (lines 23–25).

## Related

- [[stripe]]
- [[stripe-radar]]

## Raw Sources

- [[raw/stripe-radar-customer-abuse-prevention-2026-12-29|December 29, 2026 · Customer abuse prevention]]

- [[raw/stripe-radar-customer-abuse-prevention-2026-11-07|radar/customer-abuse-prevention · 2026-11-07]]
