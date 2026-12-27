---
title: "PayPal developer portal · Embedded integration overview"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/embedded-integration/overview"
raw_files:
  - "paypal-new/platforms/embedded-integration/overview-2026-12-26.md"
  - "paypal-new/platforms/embedded-integration/overview-2026-07-15.md"
tags: [paypal, embedded-integration]
---

## Overview

Embedded integration lets US partners offer merchant onboarding, payments and servicing within their own platform. Only US partners are eligible (lines 15–17 and 29–31).

- The partner obtains a signup URL through the Partner Referrals API, generates a client token, initializes the PayPal embedded onboarding SDK and embeds the onboarding flow (lines 35–39).
- The merchant uses an existing PayPal business account or creates one to onboard to PayPal Complete Payments, provides business details, consents to data sharing and completes verification (lines 41–45).
- PayPal creates the merchant account, sends webhooks to the partner, reports verification status changes and provides account details when the partner queries the APIs (lines 47–51).

## Changes since July 15, 2026

December names the Partner Referrals API and PayPal Complete Payments (lines 37 and 43) where July used Referrals API and Partner Payments (lines 27 and 33). Both restrict eligibility to US partners (July line 45, December line 31), and December adds a reference to an end-to-end workflow diagram (lines 53–57).

## Related

- Company [[paypal]]
- Topic [[paypal-embedded-integration]]

## Raw Sources

- [[raw/paypal-new/platforms/embedded-integration/overview-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/embedded-integration/overview-2026-07-15|July 15, 2026 comparison snapshot]]
