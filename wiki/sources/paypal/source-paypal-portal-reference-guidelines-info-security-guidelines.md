---
title: "PayPal developer portal · Information security guidelines"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/reference/guidelines/info-security-guidelines"
raw_files:
  - "paypal-new/reference/guidelines/info-security-guidelines-2026-12-26.md"
  - "paypal-new/reference/guidelines/info-security-guidelines-2026-07-15.md"
tags: [paypal, developer-integration]
---

## Overview

PayPal requires TLS 1.2 or higher for HTTPS and HTTP/1.1 for all connections (lines 53–55). Applications must not show PayPal pages in WebViews or similar custom browsers. Use an appropriate PayPal SDK, system browser or approved browser view (line 89).

The guide describes nonrecurring, nonsubscription purchases on behalf of third-party customers without redirecting them to PayPal, including Adaptive Payments pre-approvals and Express Checkout reference transactions. Developers must meet the Information Security Guidelines specific to pre-approval capabilities. No-login pre-approvals require the PayPal user's express consent (lines 93–99). Authentication, anti-phishing and site security controls appear in lines 107–193.

**Warning** For no-login pre-approval applications, the heading requires login before a PayPal transaction after more than 15 minutes idle. The body says to require login if the session has ever been idle for 15 minutes, even if activity resumed (lines 111, 131–133). PayPal may request fraud-detection changes after live deployment or introduce a future risk-check redirect (lines 197–199).

## Changes since July 15, 2026

For the merchant-initiated billing flows described, July told developers to take the pre-approval-specific guidelines into account (July lines 84–90), while December says developers must meet them (December lines 93–99). Both retain the discrepancy for no-login pre-approval applications between more than 15 minutes idle in the heading and any past idle period of 15 minutes in the body (July lines 102, 120–122 and December lines 111, 131–133).

## Related

- Company [[paypal]]
- Topic [[paypal-developer-integration]]

## Raw Sources

- [[raw/paypal-new/reference/guidelines/info-security-guidelines-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reference/guidelines/info-security-guidelines-2026-07-15|July 15, 2026 comparison snapshot]]
