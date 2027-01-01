---
title: "PayPal developer portal · Build merchant onboarding with the Partner SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/embedded-integration/build-merchant-onboarding-flow"
raw_files:
  - "paypal-new/platforms/embedded-integration/build-merchant-onboarding-flow-2026-12-26.md"
  - "paypal-new/platforms/embedded-integration/build-merchant-onboarding-flow-2026-07-15.md"
tags: [paypal, embedded-integration]
---

## Overview

Platforms embed merchant onboarding with the Partner SDK using the Partner Referrals API onboarding URL and a browser-safe OAuth client token. Load the v1 sandbox script only for development and testing, switch to the live script for deployment, and render on a dedicated logged-in page (lines 15–68).

`onComplete()` runs immediately before the Done page. The merchant may be provisioned, need more information, await document review or be denied provisioning (lines 94–105).

Track status through a server-side webhook handler that acknowledges notifications and verifies their source, or poll using the referral `tracking_id`. Ask your PayPal account manager for polling endpoints. Check each required capability for `ACTIVE`. `APPROVED` means temporarily unavailable (lines 81–82, 159–178 and 182–202).

## Changes since July 15, 2026

July used Embedded SDK headings and grouped optional callbacks under `callbacks` (lines 11, 33–40, 55 and 78). December uses Partner SDK headings and names all three optional callbacks (lines 17, 39–46, 61 and 84), retaining the v1 script paths (July lines 15–17, December lines 21–23) while updating the security guidance link to v5 (July line 29, December line 35).

## Related

- Company [[paypal]]
- Topic [[paypal-embedded-integration]]

## Raw Sources

- [[raw/paypal-new/platforms/embedded-integration/build-merchant-onboarding-flow-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/embedded-integration/build-merchant-onboarding-flow-2026-07-15|July 15, 2026 comparison snapshot]]
