---
title: "November 2026 Stripe health alerts"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/health-alerts"
raw_files:
  - "stripe-health-alerts-2026-11-07.md"
tags: [stripe, workbench, monitoring, health-alerts]
---

## November 2026 Stripe health alerts

The November 7, 2026 guide describes automated monitoring for changes in API request failures, payment volume and latency. A Connect platform's alerts cover its own account and corresponding connected accounts. An organization can view alerts across its accounts in Workbench, where the Health tab shows 30 days of severity, open or resolved status, and impacted requests (raw lines 7–38). The dated guide says users rely on alerts at their own risk and states Stripe disclaims liability for losses or costs tied to alert accuracy or decisions based on the alerts (raw line 11).

### Tiers and alert categories

| Tier | Delivery and documented scope |
| --- | --- |
| Basic | Email and Workbench. The tier summary names `402` partner-outage declines and `500` request failures due to Stripe outages. Basic categories cover increased payments API errors and elevated declines for a payment method (raw lines 17–20 and 54–85). |
| Advanced | Growth, Premium or Enterprise Support adds webhook delivery and categories for integration errors (`400`, `409`, `429`), API and webhook latency, and card or Terminal authorization decline anomalies. Fraud increase, payment-volume decline, Issuing request timeouts, Issuing errors and Billing method errors carry individual private-preview labels (raw lines 19–20 and 87–134). |

The Basic API-error prose specifically names `402` and `500`. The separate status-code table also defines dependency failures as `424` without specifying their Basic alert entitlement (raw lines 54–79). For some methods, including ACH Direct Debit, delayed payment notifications can postpone confirmation. A payment in `processing` has no confirmed success or failure (raw lines 81–85).

### Preferences and test alerts

An account admin can opt in or out of Basic alerts in Communication preferences. A technical account manager configures Advanced email recipients or distribution lists. An organization admin receiving Advanced alerts can manage all account preferences and set sensitivity in Communication management. Raising sensitivity triggers earlier notifications at lower levels of impact. The capture provides no numerical thresholds (raw lines 40–52).

Generate test alerts and insights from Workbench Blueprints. The tests appear in Health without an email notification. This test guidance gives no observed delivery or live incident outcome (raw lines 136–143).

## Related Pages

- [[stripe]] and [[stripe-index#Additional Stripe documentation|Additional Stripe documentation]]
- [[source-stripe-dashboard-basics#Monitoring and mobile|Dashboard monitoring and Workbench]]
- [[source-stripe-events-manage-webhook-endpoints#Public-preview event-generation failures|Separate preview event-generation failure route]]
- [Workbench Health](https://docs.stripe.com/workbench/health.md)
- [[source-stripe-api-errors#November 2026 Stripe API error code catalog|Stripe API error code catalog]]

## Raw Sources

- [[raw/stripe-health-alerts-2026-11-07|November 2026 health alerts guide]]
