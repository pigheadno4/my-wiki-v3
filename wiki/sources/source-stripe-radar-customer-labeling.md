---
title: "Stripe — Radar Customer Labeling"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/customer-labeling"
raw_files:
  - "stripe-radar-customer-labeling-2026-11-07.md"
tags: [stripe, radar]
---

## Overview

The November 7, 2026 private-preview guide described how businesses could report their own customer reviews, restrictions and suspensions as Account Activities to improve Radar fraud and abuse signals. Stripe required businesses to request access before reporting.

## Key takeaways and detail locators

- The guide directed businesses to report an activity each time they reviewed, restricted or suspended a customer. Each submitted label created an Account Activity (lines 9–13).
- All three labels accepted a `Customer` ID, a v2 `Account` ID belonging to the reporting platform with a customer configuration, or inline account data. Without either ID, businesses could supply the customer’s email in `account_details.data.contact_email` (lines 27–33 and 103–122).
- `account_reviewed` recorded a completed point-in-time review. The outcome was `trusted` for high confidence in trustworthy behavior or `other` for any other outcome. Stripe used this report only for model training and left the customer’s internal account state unchanged (lines 35–63).
- `account_restricted` reported limited access while the account remained active. `account_suspended` reported disabled access. Both supported `abuse` for abusive behavior and `other` for another reason (lines 29–30, 65–67, 84–86 and 124–131).
- `occurred_at` defaulted to activity creation time. The guide instructed businesses to supply the actual timestamp for earlier events and suggested `metadata` for context such as the review source (line 133).
- The authenticated `POST /v2/signals/account_activities` examples used the `Stripe-Version` header value `2026-10-28.preview`. The linked Account Activity object and creation references specified `api-version=2026-09-30.preview` in their URLs (lines 11, 40–43, 70–73, 89–92, 108–111 and 138).

## Related

- [[stripe]]
- [[stripe-radar]]

## Raw Sources

- [[raw/stripe-radar-customer-labeling-2026-11-07|radar/customer-labeling · 2026-11-07]]
