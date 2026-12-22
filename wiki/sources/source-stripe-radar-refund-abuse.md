---
title: "Stripe — Radar refund abuse prevention"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/refund-abuse"
raw_files:
  - "stripe-radar-refund-abuse-2026-11-07.md"
tags: [stripe, radar]
---

## Overview

The November 7, 2026 guide described how Radar assessed serial refund abuse risk at payment time, supported automatic blocking and custom rules, and offered a separate preview for enforcing policies when customers requested refunds.

## Key takeaways and detail locators

- Radar assigned each payment a `refund_abuse_risk_level` of `normal`, `elevated`, or `highest` based on the customer’s refund behavior across Stripe. The signal estimated the likelihood of a refund policy violation. It did not measure payment fraud or malicious intent, and Stripe advised against using it as a standalone fraud signal. (L17–25)
- Enabling the refund abuse risk control in the Dashboard automatically blocked card payments from likely refund abusers. Merchants could monitor performance and inspect affected payments there. The automatic control applied only to cards. (L29–33)
- Custom rules could act on any of the three risk levels. Blocking `highest` payments and reviewing `elevated` payments were examples, not documented defaults. (L35–40)
- The refund-time preview described sending customer refund requests to Stripe for automatic policy enforcement based on refund history and risk level. The example POST to `https://docs.stripe.com/preview/register` requested preview access by email. It did not document how to submit customer refund requests. (L42–58)

## Related

- [[stripe]]
- [[stripe-radar]]

## Raw Sources

- [[raw/stripe-radar-refund-abuse-2026-11-07|radar/refund-abuse · 2026-11-07]]
