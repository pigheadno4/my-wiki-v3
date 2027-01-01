---
title: "PayPal developer portal · Troubleshoot Payment Links and Buttons"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payment-links-buttons/troubleshooting"
raw_files:
  - "paypal-new/payment-links-buttons/troubleshooting-2026-12-26.md"
  - "paypal-new/payment-links-buttons/troubleshooting-2026-07-15.md"
tags: [paypal, payment-links]
---

## Overview

The December 26, 2026 guide helps merchants troubleshoot Payment Links and Buttons. Access requires a Business account. Buyers’ payment methods depend on country and eligibility. Merchant account restrictions can prevent payment (lines 24–43).

- For missing buttons, check connectivity, saved code and Content Security Policy in HTML or server headers (lines 49–111). Avoid duplicate stacked button IDs. For slow or missing buttons with different IDs, load JavaScript SDK v5 once per currency per page (lines 15, 113–122).
- For US billing-country defaults on card checkout or unexpected checkout language, use `locale.x` and `country.x` query parameters on Payment Links or Buy Button scripts, or `locale` and `country` attributes on Shopping Cart Button scripts. Overrides affect all buyers (lines 132–154).

## Changes since July 15, 2026

July lines 130–132 and 142–144 marked both button types unsupported for billing-country and language fixes. December lines 140–142 and 152–154 document fixes for both, while December lines 113–118 narrow the duplicate-ID warning to stacked buttons and specify one SDK script per currency per page instead of July lines 102–108’s warning against mixing currencies and instruction to load the script once per page.

## Related

- Company [[paypal]]
- Topic [[paypal-payment-links]]

## Raw Sources

- [[raw/paypal-new/payment-links-buttons/troubleshooting-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/payment-links-buttons/troubleshooting-2026-07-15|July 15, 2026 comparison snapshot]]
