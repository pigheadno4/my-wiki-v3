---
title: "Stripe: Monitor Usage with Alerts"
type: source
date_ingested: 2026-05-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/monitor"
raw_files:
  - "stripe-billing-subscriptions-usage-based-monitor-2026-12-29.md"
  - "stripe-billing-subscriptions-usage-based-monitor-2026-11-07.md"
  - "stripe-usage-based-billing-monitor-usage-alerts-2025.md"
tags: [stripe, billing, usage-based, meters, alerts, thresholds, monitoring]
---

## December 29, 2026 · Monitor usage with alerts

Stripe evaluates a usage alert when you report usage after creating it and includes usage reported before creation. Usage alerts notify you when customers exceed meter limits, while billing thresholds trigger invoices when customers reach specified thresholds.

- Configure usage alerts in the Dashboard or API for specific customers or all customers. The limit is 25 alerts per meter and customer combination. Spend and low-credit-balance alerts have a separate preview access request.
- Billing thresholds do not apply to trial subscriptions. Stripe skips evaluation in the final 24 hours before a subscription ends. Billing thresholds do not support per-package tiered pricing.
- Each subscription can have one monetary threshold, which must exceed the sum of flat rates on usage-based subscription items. Stripe excludes taxes and includes discounts and billing credits from credit grants when checking that threshold. Each subscription item can have one usage threshold.
- Invoice issuance can lag behind threshold crossing, so invoiced amounts or usage may slightly exceed the threshold.

On November 7, 2026, line 43 included discounts and billing credits and excluded taxes. On December 29, 2026, line 43 retained that treatment and identified credit grants as the source of the billing credits. November 7 line 47 described per-package tiered pricing as currently unsupported under billing threshold limitations. December 29 line 47 explicitly assigns that restriction to billing thresholds. Neither edit establishes a change in runtime behavior. Both captures require a usage report after alert creation for evaluation and include earlier usage (line 35 in each).

Evidence — [[raw/stripe-billing-subscriptions-usage-based-monitor-2026-12-29|Monitor usage with alerts, December 29]] · December 29, 2026, lines 7–15 and 25–29 cover monitoring options, preview requests and workflow examples. Under “Before you begin,” lines 33–36 cover alert evaluation and limits, lines 38–47 cover billing thresholds and lines 49–51 link to setup guides.

Related — [[stripe]] · [[stripe-usage-based-billing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Hub page for UBB monitoring. Introduces two mechanisms — usage alerts (notify on meter threshold) and billing thresholds (trigger invoice on spend) — with key limitations for each. Links to detailed setup pages.

## Key Details

**Two monitoring mechanisms**:
- **Usage alerts** — notify when a customer exceeds a meter usage threshold. Use cases: email users, deprovision access, upsell sales team notification.
- **Billing thresholds** — trigger an invoice when a customer reaches a spend amount.

**Usage alert limits**:
- Max **25 alerts** per meter+customer combination
- Evaluation includes usage reported before the alert was created (retroactive)

**Billing threshold constraints**:
- Not applicable to trial subscriptions
- Not evaluated in last **24 hours** before subscription ends
- Monetary threshold must exceed sum of flat rates on usage-based items
- Monetary threshold value excludes taxes but **includes discounts and billing credits**
- One monetary threshold per subscription; one usage threshold per subscription item
- Per-package tiered pricing not supported
- Invoiced amount may slightly exceed threshold (not triggered at exact moment)

- [[raw/stripe-billing-subscriptions-usage-based-monitor-2026-11-07]] — Monitor usage with alerts.

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-monitor-2026-12-29|December 29, 2026 · Monitor usage with alerts]]

- [[raw/stripe-billing-subscriptions-usage-based-monitor-2026-11-07|Previous capture for comparison]]

- [[stripe-usage-based-billing-monitor-usage-alerts-2025]] — verbatim webpage content (38 lines, hub page)
