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

PayPal requires TLS 1.2 or higher for HTTPS and HTTP/1.1 for all connections (lines 53–55). Applications must use an appropriate PayPal SDK, system browser or approved browser view to show PayPal pages. WebViews and similar custom browsers are prohibited (line 89).

Developers integrating merchant-initiated billing for nonrecurring, nonsubscription purchases must meet the security guidelines. No-login pre-approvals require the PayPal user's express consent (lines 93–99). Authentication, anti-phishing and site security controls appear in lines 107–193.

**Warning:** The login requirement before a PayPal transaction says more than 15 minutes idle in the heading but 15 minutes in the body (lines 131–133). PayPal may request fraud-detection changes after live deployment or introduce a future risk-check redirect (lines 197–199).

## Changes since July 15, 2026

July line 86 told developers to take the merchant-initiated billing guidelines into account. December line 95 says developers must meet them, while both captures retain the conflicting idle-session thresholds (July lines 120–122 and December lines 131–133).

## Related

- Company [[paypal]]
- Topic [[paypal-developer-integration]]

## Raw Sources

- [[raw/paypal-new/reference/guidelines/info-security-guidelines-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reference/guidelines/info-security-guidelines-2026-07-15|July 15, 2026 comparison snapshot]]
