---
title: "Stripe — Send money to other financial accounts"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/send/instant-transfers"
raw_files:
  - "stripe-treasury-send-instant-transfers-2026-11-07.md"
tags: [stripe, treasury]
---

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

- [[raw/stripe-treasury-send-instant-transfers-2026-11-07|treasury/send/instant-transfers · 2026-11-07]]
