---
title: "PayPal developer portal · Test and go live with embedded integration"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/embedded-integration/test-go-live"
raw_files:
  - "paypal-new/platforms/embedded-integration/test-go-live-2026-12-26.md"
  - "paypal-new/platforms/embedded-integration/test-go-live-2026-07-15.md"
tags: [paypal, embedded-integration]
---

## Overview

Before going live, platforms using the Partner SDK should validate successful and unsuccessful onboarding flows in the PayPal sandbox. The customer identification program (CIP) failure tables distinguish individual merchants, legal entities and beneficial owners. The case-sensitive test value `DECLINED` goes in the Primary Account User’s first name for all three scenarios and also in the business name for legal entities (lines 15–39).

To go live, switch both the v1 Partner SDK script URL and the API base URL, replace sandbox credentials with your live client ID and client secret, and confirm that your live PayPal Business account is approved for embedded integration. Deploy and test the live integration (lines 41–61).

## Changes since July 15, 2026

December corrects the sandbox SDK URL formatting and uses “live” where July used “production,” retaining the same v1 SDK paths, API endpoints and account approval prerequisite (July lines 37–51, December lines 41–61). The three CIP scenarios, case-sensitive test values and response codes remain the same (July lines 13–35, December lines 17–39).

## Related

- Company [[paypal]]
- Topic [[paypal-embedded-integration]]

## Raw Sources

- [[raw/paypal-new/platforms/embedded-integration/test-go-live-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/embedded-integration/test-go-live-2026-07-15|July 15, 2026 comparison snapshot]]
