---
title: "PayPal developer portal · Integrate PayPal Complete Payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/get-started"
raw_files:
  - "paypal-new/platforms/get-started-2026-12-26.md"
  - "paypal-new/platforms/get-started-2026-07-15.md"
tags: [paypal, platforms]
---

## Overview

The December 26, 2026 guide walks marketplaces and payments platforms through integrating PayPal Complete Payments. Submit the platform information form for PayPal’s review. Only approved partners have access. Unapproved platform API calls return `401 Unauthorized`, but you can call and test the APIs with sandbox credentials before approval (lines 19–21).

Create a Platform REST app in the sandbox API caller account, obtain credentials and set up the live account (line 25). PayPal recommends onboarding sellers before payment because it supports both PayPal Checkout and Expanded Checkout (line 50).

After testing, contact your PayPal representative with both accounts’ email addresses and client IDs. Once you complete the checklist, the representative can copy your sandbox configuration to your live account (lines 79–85).

## Changes since July 15, 2026

July lines 13 and 23 linked both the platform information form and solution selection back to the guide. December lines 19 and 29 point to separate sections of the platform overview. July line 15 and December line 21 retain the approval requirement and sandbox testing exception.

## Related

- Company [[paypal]]
- Topic [[paypal-platforms]]

## Raw Sources

- [[raw/paypal-new/platforms/get-started-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/get-started-2026-07-15|July 15, 2026 comparison snapshot]]
