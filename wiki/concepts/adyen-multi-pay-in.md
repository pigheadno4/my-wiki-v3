---
title: "Adyen multi pay-in"
type: concept
category: technology
tags: [adyen, platforms, multi-pay-in, third-party-payments, balance-accounts]
---

## Definition

> [!warning] Contradiction
> **Multi pay-in refunds, December 27.** The split table requires `account`, but the Commission example omits it. Whether omission works is unresolved (lines 51, 80–87). The top-level refund currency must match authorization. The different-currency condition for split `amount.currency` does not by itself authorize a different top-level currency (lines 38, 52). [[source-adyen-docs-platforms-multi-pay-in-refunds]]

Adyen multi pay-in is an Adyen for Platforms online-payment service for consolidating Adyen-acquired and third-party pay-in-partner volume within a balance platform. Third-party partner payouts reach a distinct multi pay-in account, which the 2026-09-15 overview says Adyen legally holds solely for users' benefit until allocation to user and platform liable balance accounts. The platform must allocate received funds within 24 hours. This service does not support separate authorization and capture. [[source-adyen-docs-platforms-multi-pay-in]]

## Evidence boundary

The overview requires Checkout/Transfers API credentials, transfer and/or transaction webhooks, and account-holder send/receive balance-account capabilities. It says a payment allocation request without split instructions books all funds and fees to the platform liable balance account. The pay-in partner generally handles the customer's external refund while Adyen handles the balance-account debit and multi pay-in offset. The overview does not prove account or partner enablement, Merchant-of-Record status, exact legal ownership of a particular payment, regional/currency support, successful allocation, payout or customer receipt. Its refund diagram mixes EUR deductions with a USD transfer; treat example values as illustrative. [[source-adyen-docs-platforms-multi-pay-in]]

## December 27, 2026 guide revisions

> [!warning] Contradiction
> **Refunds without split instructions.** In September, refunds equal to the original payment used the authorization splits regardless of the capture splits. If the authorization had no splits, the liable account covered the entire refund. That rule can still apply outside the December refund split logic pilot. Participation in multi pay-in alone does not establish access to that pilot. In the refund split logic pilot, Adyen first checks for applicable split instructions in the store’s split configuration profile, then for default refund logic on the balance platform. If neither applies, Adyen uses the capture ratio only for a full refund of one full capture, including an overcapture. All other cases at this step debit the entire refund from the liable account, including refunds of partial captures. Adyen strongly recommends explicit splits for partial refunds. The split account identifies the account to debit. The partner is responsible for repaying the customer. [[source-adyen-docs-platforms-multi-pay-in-refunds]]

> [!warning] Contradiction
> **Fee splits in payment allocation.** The split table requires `amount.value`, yet the `AdyenFees` example omits it in both captures. The example does not settle validation. Omitting fee instructions books all transaction fees to the liable account. [[source-adyen-docs-platforms-multi-pay-in-payments]]

## Sources

- [[source-adyen-docs-marketplaces-multi-pay-in-receive-funds]] — 2026-09-15 Marketplace guide to allowlisted pay-in-partner bank payouts into the Adyen-held multi pay-in account, incoming bank/transaction webhook evidence and later allocation boundary; authorized example's top-level status conflicts with its prose.


- [[source-adyen-docs-marketplaces-multi-pay-in-top-up-multi-pay-in]] — 2026-09-15 Marketplace guide to internal liable-account-to-multi-pay-in top-up, request fields and two-sided booked-event tracking; sample response amount conflicts with the request.


- [[source-adyen-docs-platforms-multi-pay-in]] — 2026-12-27 · The 2026-12-27 guide describes the Adyen for Platforms online multi pay-in pilot for consolidating third-party and Adyen-processed payments.

- [[source-adyen-docs-marketplaces-multi-pay-in]] — 2026-09-15 Marketplace-path service overview for partner proceeds, Adyen-held source account, 24-hour allocation, liable split default and partner-owned customer refunds; refund illustration mixes EUR and USD.


## Related

- [[adyen-platforms]] — broader platform account and payment context.
- [[source-adyen-docs-platforms-multi-pay-in-payments]] — 2026-12-27 · Adyen’s 2026-12-27 multi pay-in guide explains how platforms allocate and reconcile individual payments processed by third-party pay-in partners.
- [[source-adyen-docs-platforms-multi-pay-in-refunds]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers third-party multi pay-in refunds through Checkout API and the pilot rules for omitted splits.
- [[source-adyen-docs-platforms-multi-pay-in-top-up-multi-pay-in]] — internal top-up route.
