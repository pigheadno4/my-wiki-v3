---
title: "Stripe — Save payment details with Tap on consumer device"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/saving-payment-details/tap-on-consumer-device"
raw_files:
  - "stripe-terminal-features-saving-payment-details-tap-on-consumer-device-2026-11-07.md"
tags: [stripe, terminal-save-payment-details]
---

## Overview

The November 7, 2026 Terminal guide described an early-access feature that used the Tap to Pay SDK to collect, store and verify card data on a customer’s phone without processing a payment.

## Key takeaways and detail locators

- Standard Tap to Pay ran on the business’s own device. Tap on consumer device collected card details on the customer’s phone (lines 7–9).
- The guide invited readers to request early access by email. Its example sent a POST request to `https://docs.stripe.com/preview/register` with `email` and the preview identifier `terminal_tap_on_consumer_device_preview` in the JSON body. The example documented an access request and showed no approval or successful card collection (lines 11–21).

## Related

- [[stripe]]
- [[stripe-terminal-save-payment-details]]

## Raw Sources

- [[raw/stripe-terminal-features-saving-payment-details-tap-on-consumer-device-2026-11-07|terminal/features/saving-payment-details/tap-on-consumer-device · 2026-11-07]]
