---
title: "Stripe — Growth signals"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-growth-signals]
canonical_url: "https://docs.stripe.com/signals/growth-signals"
raw_files:
  - "stripe-signals-growth-signals-2026-12-29.md"
---

## December 29, 2026 · Growth signals

Stripe’s growth signals help businesses make decisions for eligible US-based Link customers by estimating customer affinity and the likelihood of purchasing on behalf of a business. The guide uses API version `2026-11-18.preview` to demonstrate signal evaluation, offer selection and marketing activity reporting.

- Request one or more signals through Account Evaluations using an account ID, customer ID or email address. An associated Account or Customer object is optional.
- Stripe recommends starting with categorical values and using raw scores to refine decisions. The example returns `unknown` for buyer type and `null` for its score.
- The example selects a 30-day trial for `very_strong` affinity or a `business` buyer type, otherwise 14 days. Review the permitted uses of both signals before choosing other offers.
- After the customer responds, report the marketing action through Account Activities as `custom_marketing_action`, setting `account_evaluation` to the ID of the evaluation that informed the action.

Evidence — [[raw/stripe-signals-growth-signals-2026-12-29|Growth signals, December 29]] · Lines 9–19 cover eligibility and signal selection. Lines 21–42 cover customer identification, the preview request and typical results. Lines 55–67 show the example scores. Lines 72–83 cover trial selection and permitted uses. Lines 85–107 cover reporting after the customer responds.

## Related

[[stripe]] · [[stripe-growth-signals]]

## Raw Sources

- [[raw/stripe-signals-growth-signals-2026-12-29|December 29, 2026 · Growth signals]]

