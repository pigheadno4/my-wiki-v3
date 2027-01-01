---
title: "PayPal developer portal · Fastlane reference on the v5 route"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/v5/fastlane/reference"
raw_files:
  - "paypal-new/v5/fastlane/reference-2026-12-26.md"
  - "paypal-new/v5/fastlane/reference-2026-07-15.md"
tags: [paypal, fastlane]
---

## Overview

The Fastlane reference on the v5 route covers checkout troubleshooting, authentication and component configuration. Disabling Fastlane in the PayPal dashboard makes the client SDK fall back to guest checkout without profile creation (lines 33–37).

- Collect email first. Load the SDK at checkout `onload` because delays might hurt conversion. Send shipping and billing updates server-side through `/v2/checkout/orders` (lines 81–83, 109–115).
- Call `triggerAuthenticationFlow()` on each reload. The SDK chooses session restoration or reauthentication. Members must authenticate again after expiry. The new single-use `paymentToken` is valid for three hours from issuance (lines 49–51, 57–63, 117–119).
- Vaulting requires `store_in_vault` on order creation. The FAQ permits vaulting before or after transacting but excludes creating a customer or payment method beforehand (lines 43–47). MOTO and manual entry are unsupported (lines 65–67).
- All Fastlane integrations must meet WCAG levels A and AA. Inadequate contrast can cause PayPal to restore default colors (lines 403–410). See lines 412–427 for UI thresholds.

Initialization, address options and shipping selector names differ across lines 55, 101, 123, 133–137 and 198–200.

## Changes since July 15, 2026

December lines 57–67 omit the US-only payer availability and VPN testing FAQ from July lines 55–57. This omission does not establish wider availability. Both captures retain the delayed-loading warning and inconsistent initialization, address option and shipping selector names (July lines 49, 99, 109, 121, 131–135 and 196–198, December lines 55, 101, 111, 123, 133–137 and 198–200).

## Related

- Company [[paypal]]
- Topic [[paypal-fastlane]]

## Raw Sources

- [[raw/paypal-new/v5/fastlane/reference-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/v5/fastlane/reference-2026-07-15|July 15, 2026 comparison snapshot]]
