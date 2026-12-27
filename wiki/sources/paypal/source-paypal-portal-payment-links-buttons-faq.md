---
title: "PayPal developer portal · Payment Links and Buttons FAQ"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payment-links-buttons/faq"
raw_files:
  - "paypal-new/payment-links-buttons/faq-2026-12-26.md"
  - "paypal-new/payment-links-buttons/faq-2026-07-15.md"
tags: [paypal, payment-links]
---

## Overview

Merchants share payment links by URL or embed payment buttons in website HTML. Payment links support one-time payments only. They do not support subscriptions, single-use links or expiration. Payment method availability for links can vary by market (lines 148–166).

- Lines 42–52 and 73–95 cover merchant webhook setup in Live and Sandbox, sandbox testing URLs, IPN and Payment Data Transfer after checkout with Auto Return enabled. Venmo testing requires Live.
- The FAQ says the account’s bulk shipping override does not apply (lines 97–99). The [[source-paypal-portal-payment-links-buttons-use-cases|REST use cases]] separately show an explicit `PREFERENCE` and `PROFILE` shipping request using preconfigured merchant rates (December lines 402–439). PayPal stores button configuration on its servers, but changing the product currency code requires replacing the button code. Leave the client ID intact. Hide labels only when no customer input is required. Hiding required fields can cause transaction failure.

## Changes since July 15, 2026

July line 67 points to the sandbox homepage, while December line 75 lists separate link and cart creation URLs. Compared with July lines 150, 154 and 162, December lines 158, 162 and 170 replace the brand colors example with payment methods, specify that payment method availability for links can vary by market and change the API reference from the overview to `/api/payment-links-buttons`. December lines 172–197 add button styling guidance.

## Related

- Company [[paypal]]
- Topic [[paypal-payment-links]]

## Raw Sources

- [[raw/paypal-new/payment-links-buttons/faq-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/payment-links-buttons/faq-2026-07-15|July 15, 2026 comparison snapshot]]
