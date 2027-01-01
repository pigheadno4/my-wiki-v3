---
title: "Stripe — Fraud Alerts"
type: source
date_ingested: 2026-05-10
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/analytics/transaction-fraud-alerts"
raw_files:
  - "stripe-radar-analytics-transaction-fraud-alerts-2026-11-07.md"
  - "stripe-radar-fraud-alerts-2026.md"
tags: [stripe, radar, fraud-alerts, monitoring, attack-detection]
date_updated: 2026-12-21
---

## November 2026 · radar/analytics/transaction-fraud-alerts

The November 7, 2026 Radar guide described how Stripe notified merchants of potential fraud attacks by email and Dashboard bell, how merchants could investigate unusual payment patterns, and which responses depended on plan support.

- A significant shift in the distribution of Radar risk scores was one example of an unusual pattern that could prompt an alert. Both notifications linked to a dedicated investigation page (lines 9–20).
- The page compared the distribution of risk scores or risk levels during the alert period with previous weeks. It also listed elevated-risk payments and showed the volume and count of potentially fraudulent payments (lines 24–28).
- Where the plan supported the feature, merchants could review elevated- or high-risk payments, check whether the shift was expected, review proactive refund recommendations, enable controls to block or authenticate higher-risk payments, and create or modify rules targeting the pattern (lines 32–38).
- The May 2026 tier table remains historical guidance. The November guide named no tiers for these actions and established neither plan equivalence nor individual account eligibility. Its omission of the upgrade option did not establish that Stripe had removed it (lines 32–38).
- Stripe advised prompt review, comparison with expected business activity, checks for shared billing addresses, IP addresses or card BINs, and continued monitoring of fraud metrics after intervention (lines 44–48).

- [[stripe]]

## Summary

Stripe auto-detects unusual fraud patterns and notifies via email + Dashboard bell. Fraud Teams users get additional action options (Smart Refunds, controls, rules).

## Trigger

Significant shift in Radar risk score distribution → email + Dashboard bell notification → dedicated fraud alert investigation page.

## Alert Investigation Page Shows

- Risk trend charts (current period vs prior weeks)
- List of elevated-risk payments
- Volume and count of potentially fraudulent payments

## Actions by Tier

| Tier | Available actions |
| --- | --- |
| Radar | Review elevated payments; verify attack; upgrade to Fraud Teams |
| Radar for Fraud Teams | + Smart Refunds recommendations; enable fraud controls; adjust Radar rules |

## Best Practices

Act quickly → verify pattern vs business activity → look for common attributes (billing address/IP/card BIN) → take preventive action → monitor results.

## Related Pages

- [[stripe-radar]] — concept page (updated with fraud alerts)
- [[source-stripe-radar-risk-settings]] — fraud controls to enable
- [[source-stripe-radar-reviews]] — Smart Refunds (recommended refunds)

## Raw Sources

- [[raw/stripe-radar-analytics-transaction-fraud-alerts-2026-11-07|radar/analytics/transaction-fraud-alerts · 2026-11-07]]

- [[stripe-radar-fraud-alerts-2026]] — verbatim fraud alerts guide
