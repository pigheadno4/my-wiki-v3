---
title: "Stripe — Query disputes and fraud data"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/query-disputes-and-fraud-data"
raw_files:
  - "stripe-data-query-disputes-and-fraud-data-2026-11-07.md"
tags: [stripe, sigma, radar, disputes, fraud]
---

## November 2026 Stripe dispute and fraud data queries

The November 7 [[stripe]] guide covers querying disputes and fraud through Sigma or Data Pipeline. The `disputes` table has one row per Dispute and includes submitted evidence where available. The sample joins `disputes.charge_id` to `charges.id` to retrieve ZIP and CVC checks for lost, fraudulent disputes. Its formatted-day ordering lacks a within-day tie-breaker, and the displayed fixture repeats IDs with different check values. See raw lines 5–39.

### Radar and dispute joins

- With a supporting Radar plan, `radar_rules` provides custom rule IDs, actions and predicates. Use IDs with `rule_decisions` for affected activity, including 3DS rules triggered for PaymentIntents and SetupIntents. Built-in rule IDs are fixed. The 3DS example joins decisions to `authentication_report_attempts`; the rule-attribute example joins `radar_rule_attributes.transaction_id` to `disputes.charge_id`. See raw lines 41–61 and 92–141.
- The platform example concerns destination charges. Its nonzero-disputes branch divides the paid count by itself, so the expression cannot be used as a dispute-rate calculation. See raw lines 63–90.

### Network monitoring estimates

The Sigma example assumes a US business counting domestic and cross-border payments. It distinguishes volume and count, uses the latest FX rates in its sample, groups payments by capture date, and groups early fraud warnings and disputes by their own creation dates. It includes separate 3DS and prevented-dispute metrics and flags the lag in recent dispute data. See raw lines 145–335.

Its previous-row `lag` has no network partition and can cross networks. A missing sales month can also make the previous row differ from the previous calendar month. The sample starts with payment rows, and its Mastercard fraud calculation omits Australia and 3DS regulatory differences. Treat the SQL as a dated estimate example. See raw lines 336–394.

## Related Pages

- [[stripe-dispute-monitoring-programs#Overview|Dispute and fraud monitoring programs]] for program definitions and reporting scope.
- [[source-stripe-3ds-sigma-query#Key Table: `authentication_report_attempts`|3DS authentication-attempt data]] for attempt grain and the final-attempt query route.

## Raw Sources

- [[raw/stripe-data-query-disputes-and-fraud-data-2026-11-07|November 2026 capture]]
