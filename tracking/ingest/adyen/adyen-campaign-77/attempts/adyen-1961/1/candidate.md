---
title: "Adyen · Dynamic settlement delays"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/managed-risk/dynamic-settlement-delay"
raw_files:
  - "adyen/docs/platforms/managed-risk/dynamic-settlement-delay/2026-12-27.md"
tags: [adyen, managed-risk, docs]
---

## Overview

Adyen’s Dynamic settlement delays guide explains how Managed Risk controls when daily settlement batch funds become available in each platform user’s balance account. It covers probation for newly onboarded users, subsequent periods of elevated risk and how to track changes through webhooks and the Customer Area.

## Key takeaways

For platforms enrolled in Managed Risk, Adyen adjusts each user’s settlement delay independently according to risk level and industry. If you have the Managed Risk roles and permissions, the guide specifies no additional requirements, limitations or preparations. Settlement delays are measured in business days (lines 21–31).

Adyen automatically extends the delay for all newly onboarded users from the day of their first captured transaction. Probation ends when the user meets the necessary processing and risk criteria. Adyen continues monitoring transactions after probation and applies delays if risk becomes elevated. When probation ends or elevated risk subsides, Adyen lifts the Managed Risk delay and the platform default or separately customized settlement settings apply again (lines 33–37).

Listen for balancePlatform.managedRisk.settlementDelay.updated when Adyen applies or changes a delay. The data object identifies the account holder and balance platform. Each entry in data.configurations pairs paymentMethod with settlementDelay. The reason is settlementDelayChanged. The four-day default and six-day ACH values appear in a test example (lines 43–45, 53–95).

Listen for balancePlatform.managedRisk.settlementDelay.lifted when Managed Risk stops imposing delays on a user. The reason is riskReviewPeriodPassed. Adyen can reapply delays if monitoring detects elevated risk (lines 47–51, 97–125).

In the Customer Area, go to Balance account > Overview. Check Summary for the current delay, which can vary by payment method, and Balance risk events for recent configuration changes (lines 128–135).

> [!info] Scope and limitations
> Lifting a Managed Risk delay restores the applicable platform default or customized settlement settings. It does not establish immediate fund availability or prevent Adyen from reapplying a delay during elevated risk (lines 29, 37, 47–51).

## Related

- [[adyen]] · [[adyen-managed-risk]]

## Raw Sources

- [[raw/adyen/docs/platforms/managed-risk/dynamic-settlement-delay/2026-12-27|December 27, 2026 snapshot]]
