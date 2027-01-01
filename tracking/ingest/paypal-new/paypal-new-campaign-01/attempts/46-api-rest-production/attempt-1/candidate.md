---
title: "PayPal developer portal · Move your app to the live environment"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/rest/production"
raw_files:
  - "paypal-new/api/rest/production-2026-12-26.md"
  - "paypal-new/api/rest/production-2026-07-15.md"
tags: [paypal, developer-integration]
---

## Overview

After sandbox testing, the application owner must register the app before accessing live servers. Live accounts hold actual balances. Use live credentials and `https://api-m.paypal.com`. The sandbox AppID will not work live (lines 34–46).

- Credentials and submission require a verified Premier or Business account, but the checklist specifies Business verification (lines 29–30, 54–59, 105).
- Merchant API apps can make live calls upon registration. The guide gives a 24–72-hour review window. Answer reviewer questions before continuing calls. Review pauses until all requests are answered. Timing varies and expedited review is unavailable (lines 61–77).
- Mass Pay requires allowlisting before launch (line 69).
- Lines 111–114 cover seller authorizations and live SDK profiles without naming an SDK version.

## Changes since July 15, 2026

July lines 5–9 and 31–33 call the destination production. December lines 11–15 and 37–39 use live environment and retain the same host. July lines 55–63 and December lines 61–69 both distinguish Merchant API calls permitted upon registration from Mass Pay’s pre-launch allowlisting requirement.

## Related

- Company [[paypal]]
- Topic [[paypal-developer-integration]]

## Raw Sources

- [[raw/paypal-new/api/rest/production-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/rest/production-2026-07-15|July 15, 2026 comparison snapshot]]
