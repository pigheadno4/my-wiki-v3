---
title: "Stripe — Radar customer risk"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/customer-risk"
raw_files:
  - "stripe-radar-customer-risk-2026-12-29.md"
  - "stripe-radar-customer-risk-2026-11-07.md"
tags: [stripe, radar]
---

## December 29, 2026 · Customer risk

Stripe Radar assesses fraud and abuse risk for a Stripe `Customer` and lets businesses block or review payments based on that assessment. Joining the Radar Pro preview enables no controls, and webhook delivery requires separate approval.

- To join, you need an eligible Radar Pro account and permission to manage Radar rules. In Radar Overview, select **Join preview** under **Customer risk** and confirm. Assessments require a Stripe Customer ID. Dashboard indicators provide context and might not directly affect the level. (L11–20, L30–44)
- The default-off control blocks payments for `highest` risk. Test past payments over a chosen date range and review matches against policy and false-positive tolerance before enabling it. Custom payment rules use `customer_risk_level` with `normal`, `elevated` or `highest`. An `unknown` assessment means risk could not be determined. Backtest rules before enabling them. Block `highest` matches only when policy and results support it. For `elevated`, review manually or combine criteria. Rules act only during payment evaluation. (L36–38, L48–73)
- After separate webhook approval, configure a thin event destination in Workbench for `v2.signals.account_signal.customer_risk_ready`. Verify signatures before processing. On a risk-level change, the unversioned notification has empty `data`. Use `related_object.id` to retrieve the `AccountSignal` with `Stripe-Version` set to `2026-10-14.preview` or a later preview. Read `account_details.customer`, `customer_risk.risk_level` and any `customer_risk.additional_details.indicators` from the signal. Updates are asynchronous. (L94–114, L131–167)

On November 7, 2026, Stripe documented an email request for the private preview, `customer_abuse_risk_level` in custom rules and a `2026-10-28.preview` retrieval example (L11–25, L47–58, L79–107). On December 29, 2026, it documented Dashboard enrollment, risk views, a separate optional blocking control and `customer_risk_level` in rules (L11–20, L40–73). It also specified separate webhook approval, a retrieval minimum of `2026-10-14.preview`, an unversioned notification and optional signal indicators. The new example uses `2026-12-16.preview` (L94–114, L131–167). Both captures retain `customer_abuse_risk_level` in Sigma and the previous 90 days of metrics (November L62–75, December L77–90).

Evidence — [[raw/stripe-radar-customer-risk-2026-12-29|Customer risk, December 29]] · December 29, 2026 L13–20 for enrollment, L40–73 for Dashboard investigation and payment controls, L75–90 for Sigma, and L92–167 for webhook approval and signal retrieval.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-radar-customer-risk-2026-12-29|December 29, 2026 · Customer risk]]

- [[raw/stripe-radar-customer-risk-2026-11-07|radar/customer-risk · 2026-11-07]]
