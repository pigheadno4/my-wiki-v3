---
title: "Adyen · How Adyen applies split instructions"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/how-adyen-applies-split-instructions"
raw_files:
  - "adyen/docs/platforms/how-adyen-applies-split-instructions/2026-12-27.md"
tags: [adyen, automatic-split-configuration, docs]
---

## Overview

This Adyen for Platforms pilot guide explains how Adyen prioritizes request instructions and store-linked split configuration profiles for authorizations, captures, refunds and chargebacks. For refunds and chargebacks, Adyen also considers balance platform defaults. Precedence depends on the transaction type (December 27, 2026, lines 15–23 and 25–42).

## Key takeaways

At authorization, Adyen uses the payment request’s `splits` array first, then the profile linked to the store if the request has no split instructions. At capture, Adyen checks the capture request first, then the original authorization request. The store profile applies only if neither request includes split instructions (lines 25–42).

When you initiate a refund, Adyen first uses any split instructions in the refund request’s `splits` array. Otherwise, it checks for a matching rule with refund instructions in the profile active on the refund’s booking date, then checks for default refund logic on your balance platform. Contact Adyen Support to enable that default (lines 44–68).

If none of those refund instructions apply, Adyen uses the capture’s split ratio as the final fallback only when the refund covers the entire amount of one full capture, including an overcapture, and the capture contains split data. In all other cases at this fallback step, including refunds of partial captures, Adyen books the entire refund to your platform’s liable balance account (line 70).

When your customer initiates a chargeback, Adyen checks `platformChargebackLogic` in the capture request before the original payment request. Next it checks for a matching rule with chargeback instructions in the profile active on the chargeback’s booking date, then for default chargeback logic on your balance platform. Contact Adyen Support to enable that default. If none applies, Adyen books the entire chargeback to your platform’s liable balance account (lines 76–107).

> [!info] Scope and limitations
> The December 27, 2026 guide limits this precedence logic to a pilot unavailable to some platforms. It directs you to Adyen Support to enable balance platform defaults for refunds and chargebacks and does not establish eligibility or enablement for a particular platform (lines 19–23, 46–50 and 78–82).

## Related

- [[adyen]] · [[adyen-automatic-split-configuration]]

## Raw Sources

- [[raw/adyen/docs/platforms/how-adyen-applies-split-instructions/2026-12-27|December 27, 2026 snapshot]]
