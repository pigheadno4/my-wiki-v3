---
title: "Adyen · Refunds"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/managed-risk/refunds"
raw_files:
  - "adyen/docs/platforms/managed-risk/refunds/2026-12-27.md"
tags: [adyen, managed-risk, docs]
---

## Overview

Adyen’s Managed Risk guide explains how Adyen authorizes your platform users’ refunds against their individual balance accounts, when limited negative balance tolerance can help, and how to track refund validation and fund movements separately.

## Key takeaways

The Managed Risk roles and permissions apply. Adyen checks the specific user’s balance account rather than your platform’s overall funds. Refunds must use the original payment currency. Adyen always declines refunds for closed balance accounts and authorizes refunds for suspended accounts with sufficient funds (lines 19, 25, 31–32, 37–39).

Adyen automatically configures a limited negative balance tolerance on one balance account for eligible users. It can cover refunds when funds are temporarily low, but cannot be used for transfers or payouts. Adyen may refuse a refund if funds are insufficient or the refund exceeds the tolerance. You can monitor users’ balances and arrange scheduled or manual top-ups when balances fall below a threshold (lines 21, 33, 37, 45–47, 51–53).

Subscribe to Standard webhooks for refund status and to Transfer webhooks, Transaction webhooks or both for fund movements. The Standard REFUND webhook reports validation status. When `success: false`, check `reason` for the problem. Insufficient in-process funds is one example (lines 29–30, 57–59).

The balancePlatform.transfer.created webhook reports receipt of a refund request for a specific balance account. balancePlatform.transfer.updated reports each refund transfer status change. balancePlatform.transaction.created reports that funds were deducted from a balance account. Decline messages may identify insufficient funds or a closed, suspended or nonexistent account (lines 61–67). The guide links to separate instructions for issuing online and in-person refunds (lines 41, 69–72).

> [!info] Scope and limitations
> Managed Risk negative balance tolerance applies only to refunds on one balance account for eligible users. The guide gives neither an eligibility test nor a numerical tolerance limit (lines 21, 37, 51–53).

## Related

- [[adyen]] · [[adyen-managed-risk]]

## Raw Sources

- [[raw/adyen/docs/platforms/managed-risk/refunds/2026-12-27|December 27, 2026 snapshot]]
