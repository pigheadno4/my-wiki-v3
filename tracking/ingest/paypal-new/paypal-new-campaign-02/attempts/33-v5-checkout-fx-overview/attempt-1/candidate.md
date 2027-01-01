---
title: "PayPal developer portal · FXaaS overview"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/v5/checkout/fx/overview"
raw_files:
  - "paypal-new/v5/checkout/fx/overview-2026-12-26.md"
  - "paypal-new/v5/checkout/fx/overview-2026-07-15.md"
tags: [paypal, fxaas]
---

## Overview

PayPal FXaaS lets merchants and partners display prices in over 100 local currencies, accept local currency payments and hold funds in over 20 currencies (lines 19–25). The merchant or partner requests and caches a rate that PayPal locks. PayPal checks its validity, converts the payment to the merchant’s or partner’s base currency, deducts applicable fees and settles the funds (lines 31–52).

A PayPal Business account needs FXaaS approval before integration and launch. Existing merchants and partners confirm country and currency eligibility with their account manager. The contract sets rate expiration, refresh timing and FX fees (lines 54–61). Integration is API-only and uses payment methods with Orders v2 capture. Partners choose immediate or delayed disbursement (lines 63–73).

## Changes since July 15, 2026

July line 19 specified 25 currencies for holding funds. December line 23 says over 20, a less precise count that does not establish a reduction in availability.

## Related

- Company [[paypal]]
- Topic [[paypal-fxaas]]

## Raw Sources

- [[raw/paypal-new/v5/checkout/fx/overview-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/v5/checkout/fx/overview-2026-07-15|July 15, 2026 comparison snapshot]]
