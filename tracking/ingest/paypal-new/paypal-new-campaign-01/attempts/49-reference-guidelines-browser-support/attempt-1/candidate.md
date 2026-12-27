---
title: "PayPal developer portal · Browser support for JavaScript SDK v5"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/reference/guidelines/browser-support"
raw_files:
  - "paypal-new/reference/guidelines/browser-support-2026-12-26.md"
  - "paypal-new/reference/guidelines/browser-support-2026-07-15.md"
tags: [paypal, web-sdk]
---

## Overview

PayPal lists supported desktop and mobile browsers for JavaScript SDK v5 payment buttons (lines 18–30). Compatibility is not guaranteed in unlisted browsers. The standalone SDK needs no polyfill, though integrations using `fetch` or `Promise` may need one in older browsers (line 34).

- Buttons continue to work in third-party web views. PayPal does not support merchants loading their own sites in a web view (lines 49–52).
- PayPal directs developers to pass the nonce used for both `script-src` and `style-src` to the SDK, but the header and SDK examples show different values (lines 38–46).
- Internet Explorer and Edge intranet or trusted modes disrupt checkout. Lines 66–74 list the corporate browsing conditions and a personal-device test.

## Changes since July 15, 2026

December explicitly identifies JavaScript SDK v5 (December lines 6–14), while July used an unversioned heading (July line 5). December tells merchants directly to avoid loading their own sites in web views (December lines 51–52), strengthening July’s recommendation against an integration already described as unsupported (July lines 42–43).

## Related

- Company [[paypal]]
- Topic [[paypal-web-sdk]]

## Raw Sources

- [[raw/paypal-new/reference/guidelines/browser-support-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reference/guidelines/browser-support-2026-07-15|July 15, 2026 comparison snapshot]]
