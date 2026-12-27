---
title: "PayPal developer portal · Platforms · Get started with Fastlane"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/fastlane/getstarted"
raw_files:
  - "paypal-new/platforms/checkout/fastlane/getstarted-2026-12-26.md"
  - "paypal-new/platforms/checkout/fastlane/getstarted-2026-07-15.md"
tags: [paypal, fastlane]
---

## Overview

This Platforms guide covers Fastlane guest checkout and sandbox setup. Guests can opt to save their details and become members at checkout. Returning members enter a one-time code before receiving prefilled payment and shipping details (lines 29–55).

- A sandbox business account is required. PayPal usually sets it up for Fastlane automatically. Choose Partner for a new REST app, verify Fastlane and Vault, and contact your PayPal representative if either option is missing on an existing app (lines 61–68).
- Update CSP and use only root domains for client-token requests (lines 85–98, 381–384). Line 75 ambiguously groups the secret with client-side credentials. The examples use the secret server-side. The guide instructs developers to pass the resulting client token to the SDK (lines 102–114, 347–371).
- Upgrade existing integrations to Orders v2 first (line 402).

## Changes since July 15, 2026

July called for an Orders v2 upgrade and linked to `/platforms/checkout/fastlane` (July lines 389–397). December explicitly places the upgrade before Fastlane integration and changes the upgrade link to `/v5/fastlane/upgrade` (December lines 402–410), without specifying a JS SDK version.

## Related

- Company [[paypal]]
- Topic [[paypal-fastlane]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/fastlane/getstarted-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/checkout/fastlane/getstarted-2026-07-15|July 15, 2026 comparison snapshot]]
