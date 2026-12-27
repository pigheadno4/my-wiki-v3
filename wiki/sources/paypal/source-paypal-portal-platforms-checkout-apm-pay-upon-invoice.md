---
title: "PayPal developer portal · Platforms · Pay Upon Invoice with Ratepay"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/apm/pay-upon-invoice"
raw_files:
  - "paypal-new/platforms/checkout/apm/pay-upon-invoice-2026-12-26.md"
  - "paypal-new/platforms/checkout/apm/pay-upon-invoice-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

Pay Upon Invoice lets German buyers receive goods before paying Ratepay by bank transfer without a PayPal account. Eligible German partners and merchants must accept the terms. Partners must onboard merchants before they accept payments. Transactions range from €5 to €2,500, with refunds within 180 days (lines 15–32). Ratepay assesses buyer risk. Successful checkout triggers immediate merchant funding (lines 77–80).

Businesses must assess their size. PayPal directed large enterprises and businesses unsure of their classification to contact PayPal for configuration before 20 November 2026. From that date, large enterprises can offer only a PayPal-arranged 14-day term and must update buyer communications. SMEs and pre-cutover orders retain 30 days (lines 51–69).

**Warning** — PayPal states that a large enterprise identifying itself as an SME breaches applicable law and its PayPal agreement, may incur liability to customers and must indemnify PayPal against losses arising from non-compliance (line 71).

Simplified integrations require shipment within seven calendar days. Respond to disputes with evidence within 10 business days and retain shipment and delivery proof for at least 180 days from order placement. Missing the response deadline or failing to provide requested proof triggers automatic reversal of disputed funds (lines 104–118).

## Changes since July 15, 2026

July lines 9 and 31 describe a general 30-day buyer payment term. December lines 51–71 retain 30 days for SMEs and pre-cutover orders, assign businesses responsibility for assessing their size, direct large enterprises and uncertain businesses to contact PayPal for configuration before 20 November 2026, require large enterprises to offer and disclose only a 14-day term from that date, and warn that a large enterprise claiming SME status breaches applicable law and its PayPal agreement, may incur customer liability and must indemnify PayPal against losses arising from non-compliance.

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/apm/pay-upon-invoice-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/checkout/apm/pay-upon-invoice-2026-07-15|July 15, 2026 comparison snapshot]]
