---
title: "Stripe — Radar customer abuse prevention"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/customer-abuse-prevention"
raw_files:
  - "stripe-radar-customer-abuse-prevention-2026-11-07.md"
tags: [stripe, radar]
---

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

- [[raw/stripe-radar-customer-abuse-prevention-2026-11-07|radar/customer-abuse-prevention · 2026-11-07]]
