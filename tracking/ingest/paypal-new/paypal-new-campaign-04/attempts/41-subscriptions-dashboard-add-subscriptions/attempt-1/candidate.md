---
title: "PayPal developer portal · Add subscriptions to your website"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/subscriptions/dashboard/add-subscriptions"
raw_files:
  - "paypal-new/subscriptions/dashboard/add-subscriptions-2026-12-26.md"
tags: [paypal, subscriptions]
---

## Overview

The PayPal Subscriptions dashboard guide shows merchants how to add a customized checkout button to their website and test it before launch. Merchants first configure the button in Customize, copy the generated code and paste it where checkout should appear. They then make a test purchase and check their PayPal account to confirm the transaction (lines 20–27).

For the sandbox test, the tester selects the button, signs in with a sandbox buyer account, reviews the price and billing cycle, and selects **Agree & Subscribe**. The tester checks the redirect if an auto-return URL is configured. The merchant checks that the subscription appears as active in their PayPal account (lines 31–37). This simulated purchase does not establish production checkout success.

## Integration detail

Merchants can optionally cancel the test subscription to verify the cancel-return URL and cancellation flow (line 38).

## Related

- Company [[paypal]]
- Topic [[paypal-subscriptions]]

## Raw Sources

- [[raw/paypal-new/subscriptions/dashboard/add-subscriptions-2026-12-26|December 26, 2026 website snapshot]]
