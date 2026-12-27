---
title: "PayPal developer portal · Configure your sandbox and live accounts"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/create-account"
raw_files:
  - "paypal-new/platforms/create-account-2026-12-26.md"
  - "paypal-new/platforms/create-account-2026-07-15.md"
tags: [paypal, platforms]
---

## Overview

PayPal Complete Payments partners can test platform APIs with sandbox credentials before approval. Unapproved live calls return `401 Unauthorized` (line 17). Select **Platform** for the sandbox app or **Merchant** for embedded integration (lines 27–29). Share each environment’s client ID with your PayPal account manager (lines 41, 68).

Going live requires partner approval and a PayPal Business account. Configure it with your representative. It no longer holds a PayPal balance (lines 54–59).

For platform fees, link and confirm a bank account, reserve the partner account for fees and use another account for seller or direct buyer payments to avoid automatic bank transfers. PayPal must configure fees. Include the permissions scope in Partner Referrals during seller onboarding to avoid repeat onboarding (lines 60–61, 76).

Lines 72–101 cover exchanging the client ID and secret for a bearer token, reusing it until expiry and requesting another.

## Changes since July 15, 2026

The approval form link moved from `/platforms/get-started` (July line 11) to `/platforms/overview#tell-us-about-your-platform` (December line 17). The guide retains the approval and settlement rules (July lines 49–56, December lines 54–61) and the cURL example’s bare `POST` argument (July line 81, December line 86).

## Related

- Company [[paypal]]
- Topic [[paypal-platforms]]

## Raw Sources

- [[raw/paypal-new/platforms/create-account-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/create-account-2026-07-15|July 15, 2026 comparison snapshot]]
