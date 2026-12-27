---
title: "PayPal developer portal · Platforms · Capture payments immediately"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/immediate-capture"
raw_files:
  - "paypal-new/platforms/checkout/immediate-capture-2026-12-26.md"
  - "paypal-new/platforms/checkout/immediate-capture-2026-07-15.md"
tags: [paypal, platforms]
---

## Overview

Approved partners use server-side Orders v2 to capture buyer payments and disburse funds instantly to sellers. Partners must first onboard sellers, obtain an access token and explain Seller Protection exclusions (lines 15–28).

- Generate `PayPal-Auth-Assertion` using the platform client ID and receiving seller’s payer ID or email. Lines 32–128 show client-side JavaScript, Node.js and Java examples.
- Create the order with `CAPTURE` intent, identify the payee and set disbursement to `INSTANT`. Platform fees require seller onboarding with `PARTNER_FEE` (lines 28, 134–138).
- Call Capture Order only after buyer checkout sets the order to `APPROVED` (lines 217, 262).

**Warning** — Both create examples omit the documented payee and `PayPal-Request-ID` (lines 32, 136, 143–213). Capture cURL uses the live host while Node uses sandbox (lines 228, 243).

## Changes since July 15, 2026

July line 135 instructed partners to use `DELAYED`, although both examples used `INSTANT` (July lines 154 and 190). December line 137 now specifies `INSTANT`, matching both examples (December lines 156 and 192).

## Related

- Company [[paypal]]
- Topic [[paypal-platforms]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/immediate-capture-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/checkout/immediate-capture-2026-07-15|July 15, 2026 comparison snapshot]]
