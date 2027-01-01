---
title: "Stripe — Send money to other financial accounts"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/send/instant-transfers"
raw_files:
  - "stripe-treasury-send-instant-transfers-2026-12-29.md"
  - "stripe-treasury-send-instant-transfers-2026-11-07.md"
tags: [stripe, treasury]
---

## December 29, 2026 · Send money to other financial accounts

Stripe’s December 29, 2026 Treasury guide describes instant transfers between two businesses’ Stripe financial accounts when both businesses have Stripe profiles. Before confirming a `stripe pay` transfer, review the returned fee and delivery timing because other payment routes can differ.

- Check Stripe’s Availability link for geographic coverage. The guide lists no eligible regions.
- In the Treasury Dashboard, select **Send**, enter the recipient’s profile or use **Add recipient** with the business’s email and country, choose the amount, select **Review**, check the details and select **Send**. You can also start from the recipient’s Stripe profile page.
- Each instant transfer must be between 1 and 50,000 units of its transfer currency. The table lists USD, USDC and GBP.

On November 7, 2026, Stripe identified `stripe pay` as the CLI command for instant transfers (L22). On December 29, 2026, Stripe explicitly scoped that instruction to transfers between financial accounts and added a warning about other routes’ fees and delivery times, with a pre-confirmation review step (L22). Both captures retained the profile requirements, Dashboard steps and currency limits (L7–L20, L26–L32).

Evidence — [[raw/stripe-treasury-send-instant-transfers-2026-12-29|Send money to other financial accounts, December 29]] · December 29, 2026, L7–L9 for prerequisites and availability, L15–L22 for Dashboard and CLI instructions, and L26–L32 for transfer limits.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Treasury guide described instant transfers from a business’s financial account to another business’s financial account on Stripe. Both businesses needed a Stripe profile (L7–L9).

## Key takeaways and detail locators

- The guide linked to [Availability](https://stripe.com/money-management/availability#explore) for geographic coverage without listing eligible regions (L9).
- In the Dashboard, the sender could select **Send** on the Treasury page, enter the recipient’s profile or use **Add recipient** with the business’s email and country to find its profile, choose an amount, review the details and select **Send**. The sender could also start from the business’s Stripe profile page (L15–L20).
- The guide identified `stripe pay` as the Stripe CLI command for instant transfers (L22).
- Each transfer had a minimum of 1 and a maximum of 50,000 in its transfer currency. The table listed USD, USDC and GBP (L26–L32).

## Related

- [[stripe]]
- [[stripe-treasury]]

## Raw Sources

- [[raw/stripe-treasury-send-instant-transfers-2026-12-29|December 29, 2026 · Send money to other financial accounts]]

- [[raw/stripe-treasury-send-instant-transfers-2026-11-07|treasury/send/instant-transfers · 2026-11-07]]
