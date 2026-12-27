---
title: "PayPal developer portal · Accept and manage payments with embedded integration"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/embedded-integration/accept-manage-payments"
raw_files:
  - "paypal-new/platforms/embedded-integration/accept-manage-payments-2026-12-26.md"
  - "paypal-new/platforms/embedded-integration/accept-manage-payments-2026-07-15.md"
tags: [paypal, embedded-integration]
---

## Overview

This guide directs platforms to resources for accepting and managing payments for their merchants. With Expanded Checkout on embedded integration, Fastlane is available by default and requires no additional enablement steps (lines 15–21).

- Lines 23–25 cover capturing authorized payments and transferring money.
- Lines 27–31 describe using the Refunds API at any stage of the payment flow. Include `PayPal-Partner-Attribution-Id` for tracking and `PayPal-Auth-Assertion` containing a JWT for merchant authentication.
- Lines 33–39 point to customer dispute resolution and daily reports for reconciliation, revenue management and operational insights.

## Changes since July 15, 2026

The December title and introduction explicitly identify embedded integration and payment operations for merchants (July lines 5–9, December lines 11–15). The Fastlane default and refund header guidance remain consistent, with December spelling out that `PayPal-Auth-Assertion` contains a JSON Web Token (July lines 15 and 23–25, December lines 21 and 29–31).

## Related

- Company [[paypal]]
- Topic [[paypal-embedded-integration]]

## Raw Sources

- [[raw/paypal-new/platforms/embedded-integration/accept-manage-payments-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/embedded-integration/accept-manage-payments-2026-07-15|July 15, 2026 comparison snapshot]]
