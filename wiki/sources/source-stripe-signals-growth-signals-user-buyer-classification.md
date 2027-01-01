---
title: "Stripe — User buyer classification"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-growth-signals]
canonical_url: "https://docs.stripe.com/signals/growth-signals/user-buyer-classification"
raw_files:
  - "stripe-signals-growth-signals-user-buyer-classification-2026-12-29.md"
---

## December 29, 2026 · User buyer classification

Stripe’s `user_buyer_classification` Growth signal estimates whether a customer is buying on behalf of a business. The pilot is a Preview Service, and its scores are Stripe Output Data subject to your Stripe agreement.

- Request `user_buyer_classification` in `requested_signals` when creating an Account Evaluations API evaluation. Identify the customer by account ID, customer ID or email address.
- A `buyer_type` of `business` indicates a very high likelihood of business purchasing. The API returns a `buyer_type_score` only for eligible customers estimated to be buying for a business. For ineligible customers and those without an estimated business association, the API returns `buyer_type` of `unknown` and `buyer_type_score` of `null`.
- Account signals are retrievable for up to 90 days after creation. List requests omit older signals.
- In a sandbox, insert `_user_buyer_classification.business` or `_user_buyer_classification.unknown` immediately before `@` in the email address. The API returns a score of `"94.0"` for the business test and `null` for the unknown test. Without a matching suffix, the API returns `unknown` as the buyer type.
- Use the signal to target recommendations, benefits or offers. Do not tailor prices based on individual characteristics or inferred willingness to pay.

Evidence — [[raw/stripe-signals-growth-signals-user-buyer-classification-2026-12-29|User buyer classification, December 29]] · December 29, 2026, lines 7–9 for purpose, Request an evaluation lines 11–15, Buyer types lines 17–26, Test in a sandbox lines 28–35 and Permitted uses lines 37–41.

## Related

[[stripe]] · [[stripe-growth-signals]]

## Raw Sources

- [[raw/stripe-signals-growth-signals-user-buyer-classification-2026-12-29|December 29, 2026 · User buyer classification]]

