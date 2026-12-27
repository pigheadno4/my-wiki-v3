---
title: "PayPal developer portal · PayPal Expanded Checkout best practices"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/expanded/best-practices"
raw_files:
  - "paypal-new/expanded/best-practices-2026-12-26.md"
  - "paypal-new/expanded/best-practices-2026-07-15.md"
tags: [paypal, expanded-checkout]
---

## Overview

PayPal’s Expanded Checkout guide covers card authorization, fraud risk, liability and retries for payments and backend engineers. It provides no SDK instructions or account eligibility criteria.

- Lines 39–49 tell merchants to include CVV for customer-initiated transactions (CITs) and explicitly exempt merchant-initiated transactions (MITs). The same passage recommends CVV for CITs outside a list that already includes CITs. The general fraud checklist at line 301 says to always collect and verify AVS/CVV.
- When storing credentials, authenticate the first CIT with 3D Secure and retain its network transaction reference for later automated charges without customer participation. Lines 128–156 distinguish references for initial payments processed by PayPal and by other providers.

## Changes since July 15, 2026

July lines 19–36 listed CVV among important fields without distinguishing transaction initiators. December lines 24–49 add explicit CIT and MIT guidance, while the blanket AVS/CVV instruction remains in July line 284 and December line 301.

## Related

- Company [[paypal]]
- Topic [[paypal-expanded-checkout]]

## Raw Sources

- [[raw/paypal-new/expanded/best-practices-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/expanded/best-practices-2026-07-15|July 15, 2026 comparison snapshot]]
