---
title: "Braintree Fraud Protection Advanced"
type: concept
category: technology
tags: [braintree, fraud-protection-advanced, fraud-management, risk-decisions, card-transactions]
---

## Braintree Fraud Protection Advanced

Braintree's collected guide describes Fraud Protection Advanced as a Premium Fraud Management Tool that uses machine learning plus customer-device and transaction data to evaluate card transactions. Its stated purpose is to produce fraud scores that help merchants reject transactions highly suspected of fraud while reducing false-positive rejection of likely good transactions. [[source-braintree-fraud-tools-premium-fraud-protection-advanced]]

## Eligibility and decision flow

The guide limits availability to eligible Braintree Direct merchants using the latest SDKs, without identifying a concrete SDK or version, and states that additional fees apply. It documents customizable merchant rules, detailed risk data, transaction review and reviewed-transaction webhooks. For gateway handling, **Approve** and **Review** are sent to the processor, **Decline** is gateway rejected, and **Not Evaluated** is sent to the processor by default. A timeout beyond an internal risk-decision threshold or an evaluation error yields **Not Evaluated**. Treat these statements as collected page-scoped evidence, not proof of current eligibility, enablement, processor approval or settlement. [[source-braintree-fraud-tools-premium-fraud-protection-advanced]]

## GraphQL score factors

At `eb3aaef`, `RiskData.decisionReasons` still describes an approve or decline decision. The separate `reasonDetails` list explains contributions to the score. Use a factor's explicit `rank`, not its list position. Each `weight` is a proportion from 0 to 1; the weights should sum to at most 1, not necessarily exactly 1. The list and each factor's `code`, `rank` and `weight` can be null. This GraphQL response shape does not establish which accounts or fraud products return it, or change the gateway actions above. [[source-github-graphql-api]]

## Manual review route

A merchant can designate suspicious payments for manual review by creating a filter with the **Review** decision label, then approve or reject a reviewed transaction; the guide links to a separate webhook route for the resulting notification. Exact Dashboard procedures, custom-field settings, payment-method coverage and scoring configuration remain in the source's raw locators.

## Sources
- [[source-braintree-premium-fraud-management-tools-server-side-node]] - Node.js server-side device-data forwarding, transaction-input prerequisite for Advanced custom fields and risk responses with the risk score qualified to Fraud Protection Advanced
- [[source-braintree-premium-fraud-management-tools-webhooks-node]] - Node.js guide for the Advanced-only `TRANSACTION_REVIEWED` notification step, server-side callback/Promise parsing examples and optional transaction lookup
- [[source-braintree-premium-fraud-management-tools-testing-go-live-node]] - 2026-09-16 Node.js guide snapshot for the Fraud Protection Advanced-only sandbox pending-review simulation and the separate, qualified server-led production transition with real-payment, fee and fraud-testing warnings

- [[source-braintree-fraud-tools-premium-fraud-protection-advanced]] - product purpose, merchant eligibility, configurable rules, manual review, gateway risk-decision actions and Not Evaluated fallback
