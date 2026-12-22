---
title: "Stripe — Radar customer risk"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/customer-risk"
raw_files:
  - "stripe-radar-customer-risk-2026-11-07.md"
tags: [stripe, radar]
---

## Overview

The November 7, 2026 guide described a Radar Pro private preview for assessing fraud and abuse risk on Stripe Customer objects using activity with the business and across the Stripe network. It covered payment rules, Sigma investigations and asynchronous risk updates.

## Key takeaways and detail locators

- The preview required Radar Pro, private-preview access and a Stripe Customer ID. The email form requested access without establishing approval. (L11–25, L35–37)
- Radar considered payments, registrations, refunds and disputes. It linked activity across Customer objects and businesses through identifiers such as devices, payment methods and email addresses without exposing information about other businesses or their customers. Assessments could change as new information arrived. Shared identifiers could have legitimate explanations, and related customers could receive different levels. (L29–43)
- Radar assessed `normal`, `elevated`, `highest` or `unknown`. The last meant Radar could not determine risk. Custom payment rules supported only `normal`, `elevated` and `highest` through `customer_abuse_risk_level`. Block and Review actions applied during payment evaluation and had no effect on customers outside the payment flow. (L41–54)
- Stripe advised backtesting against historical payments before enabling rules and considering false positives. It recommended blocking `highest` matches only when consistent with policy and backtest results, and using manual review or additional criteria for `elevated` matches. (L56–58)
- Sigma users could investigate `elevated` and `highest` assessments in `radar_consumer_abuse_risk_levels`. Each row identified the Customer, assessment time and overall level. Metrics covering the previous 90 days included dispute, refund, authorization, suspected card testing and unpaid invoice rates. The `customer_` prefix scoped metrics to one Customer, while `entity_` aggregated related Customers associated with the same identity. (L62–75)
- On a risk-level change, Stripe created a `customer_risk` AccountSignal and sent a thin `v2.signals.account_signal.customer_risk_ready` event with empty `data`. The guide required webhook signature verification before processing. The webhook could not serve as a synchronous risk evaluation endpoint. (L79–98, L129–131)
- The retrieval example used `related_object.id` to fetch `/v2/signals/account_signals/{id}` with a bearer secret key and `Stripe-Version: 2026-10-28.preview`. The response identified the Customer in `account_details.customer` and the assessed level in `customer_risk.risk_level`. (L100–127)

## Related

- [[stripe]]
- [[stripe-radar]]

## Raw Sources

- [[raw/stripe-radar-customer-risk-2026-11-07|radar/customer-risk · 2026-11-07]]
