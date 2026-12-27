---
title: "PayPal developer portal · Build action widgets for embedded integration"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/embedded-integration/manage-merchant-services/build-action-widgets"
raw_files:
  - "paypal-new/platforms/embedded-integration/manage-merchant-services/build-action-widgets-2026-12-26.md"
  - "paypal-new/platforms/embedded-integration/manage-merchant-services/build-action-widgets-2026-07-15.md"
tags: [paypal, embedded-integration]
---

## Overview

Platforms use the Partner SDK to embed action widgets that guide merchants to account tasks. Use sandbox URLs only for development and testing, then switch to live URLs for deployment (lines 21–38). Initialize `window.PayPal.ACTION_WIDGETS` with the merchant’s spoke account payer ID, the partner ID and the ID of a visible block-level container in the platform’s authenticated experience (lines 42–49, 65–74).

After initialization, the SDK prompts merchants to sign in with PayPal Business credentials in a pop-up. The guide describes PayPal.com login as temporary (lines 78–80). Examples show how merchants resume incomplete onboarding, access pending disputes or view details of a hold requiring action (lines 82–98).

## Changes since July 15, 2026

July called the SDK Servicing or Embedded and named `window.PayPal.MONEY` as the load result despite using `window.PayPal.ACTION_WIDGETS.initialize()` (July lines 9–13, 24, 34). December calls it the Partner SDK and consistently names `window.PayPal.ACTION_WIDGETS` (December lines 15–19, 30, 42), while retaining the temporary login notice but omitting July’s planned OpenID Connect replacement (July lines 70–72, December lines 78–80).

## Related

- Company [[paypal]]
- Topic [[paypal-embedded-integration]]

## Raw Sources

- [[raw/paypal-new/platforms/embedded-integration/manage-merchant-services/build-action-widgets-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/embedded-integration/manage-merchant-services/build-action-widgets-2026-07-15|July 15, 2026 comparison snapshot]]
