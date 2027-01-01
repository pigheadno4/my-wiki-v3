---
title: "Adyen Managed Risk"
type: concept
category: technology
tags: [adyen, managed-risk]
---

## Definition

With Managed Risk, Adyen monitors and mitigates fraud and default risks associated with your platform users’ payment processing and assumes responsibility for negative balances in users’ balance accounts. The December 27 overview requires split information at capture for all transactions. It also describes automatic submission at authorization through split configuration profiles. It leaves open whether that submission alone satisfies the capture requirement. [[source-adyen-docs-platforms-managed-risk]]

- **Settlement delays.** Lifting a delay restores the applicable default or customized settlement settings. Funds may still be unavailable, and Adyen can reapply a delay during elevated risk. [[source-adyen-docs-platforms-managed-risk-dynamic-settlement-delay]]
- **Refunds.** Adyen evaluates refunds against individual balance accounts. Limited negative balance tolerance applies only to eligible users for refunds on one balance account. The guide gives neither a numerical limit nor an eligibility test. [[source-adyen-docs-platforms-managed-risk-refunds]]

> [!warning] Contradiction
> **Rolling reserve example.** The wiki finds a discrepancy in the December 27 example with a 10% reserve, 30-day cycle and two-day settlement delay. The prose describes availability on day 33, but the formula says D31. Using the stated sales, the formula produces $2,800. The day 33 row shows $2,700 available and $300 released. The example leaves the day 33 calculation unresolved. [[source-adyen-docs-platforms-managed-risk-rolling-reserve]]

## Sources

- [[source-adyen-docs-platforms-managed-risk]] — 2026-12-27 · This Adyen for Platforms guide explains how Managed Risk handles users’ payment processing risks, negative balances and risk notifications.
- [[source-adyen-docs-platforms-managed-risk-dynamic-settlement-delay]] — 2026-12-27 · Adyen’s guide explains how Managed Risk adjusts individual users’ settlement delays and how to track changes through webhooks and the Customer Area.
- [[source-adyen-docs-platforms-managed-risk-refunds]] — 2026-12-27 · This guide explains how Adyen authorizes Managed Risk refunds for platform users and how to track refund validation and fund movements through webhooks.
- [[source-adyen-docs-platforms-managed-risk-rolling-reserve]] — 2026-12-27 · This Adyen Managed Risk guide explains how Adyen reserves and releases platform users’ sales funds and how you can track those movements through webhooks and the Customer Area.

## Related

- [[adyen]]
