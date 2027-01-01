---
title: "PayPal developer portal · Pay Upon Invoice with Ratepay"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/pay-upon-invoice"
raw_files:
  - "paypal-new/pay-upon-invoice-2026-12-26.md"
  - "paypal-new/ratepay-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

Pay Upon Invoice with Ratepay lets German buyers pay Ratepay by bank transfer after delivery without a PayPal account. Approved German B2C merchants receive immediate funding on successful checkout. Payments range from EUR 5 to EUR 2,500, with refunds within 180 days. Merchants must accept the terms and ship within seven days of the transaction. Digital and virtual goods are excluded. PayPal requests a valid VAT ID and must collect additional VAT on its fees as applicable without one (lines 15–47, 91–95).

From 20 November 2026, SMEs retain 30-day terms. Large enterprises must arrange 14-day terms with PayPal and update all buyer communications. Pre-cutover orders retain 30 days. Merchants assess their own size. Large enterprises and merchants unsure of their classification must contact PayPal. The CCD2 warning states that a large enterprise claiming SME status breaches applicable law and its PayPal agreement, may face customer liability and must indemnify PayPal against losses arising from non-compliance (lines 55–85).

Display the applicable due date matching Ratepay’s invoice at payment selection. Show the prescribed legal text near **Buy Now** before sending buyer information to PayPal. For a Ratepay buyer-risk decline, display the specified error message. Use transaction-specific payment instructions on the invoice and direct payment only to Ratepay (lines 95–114).

Send tracking to PayPal upon shipment. Retain shipment and delivery proof for at least 180 days from order placement. Failure to respond to disputes with evidence within 10 business days or provide requested proof risks automatic reversal of disputed funds (lines 126–146).

## Related July 15, 2026 guide

The July `/ratepay` guide gives buyers 30 days to pay Ratepay by bank transfer (July lines 9, 43). At the different URL `/pay-upon-invoice`, the December guide distinguishes SME and large-enterprise terms from 20 November 2026 and preserves 30 days for orders placed before cutover (December lines 17, 65–77).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/pay-upon-invoice-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/ratepay-2026-07-15|July 15, 2026 related guide, different URL]]
