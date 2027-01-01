---
title: "Stripe — Platform cash rewards for legacy Treasury v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/cash-rewards"
raw_files:
  - "stripe-treasury-connect-legacy-v1-cash-rewards-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described a preview feature for legacy Treasury for platforms v1 that let platforms configure Stripe to calculate and distribute cash rewards automatically based on connected accounts’ end-of-day financial account balances (L13–L17, L28–L30).

## Key takeaways and detail locators

- Stripe warned against building new v1 integrations because v1 lacked many features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md) (L9–L11).
- Platforms could set a single annual reward rate as a percentage of connected account balances, choose the financial account that funded rewards and review projected payouts before distribution (L15–L17).
- The platform had to enable Treasury for platforms. Connected accounts had to complete onboarding with no outstanding requirements, and each intended recipient needed an associated financial account (L21–L25).
- The platform had to request `intra_stripe_flows` on both its own financial account and each recipient’s financial account (L26).
- Access was limited to preview users. The registration example showed how to request access by submitting an email address and `cash_rewards_preview` in the JSON body of a POST request. It did not establish eligibility or activation (L28–L38).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-cash-rewards-2026-11-07|treasury/connect/legacy/v1/cash-rewards · 2026-11-07]]
