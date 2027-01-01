---
title: "PayPal developer portal · Fastlane v5 reference"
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

The v5 Fastlane reference covers checkout troubleshooting, authentication and component configuration. If Fastlane is disabled in the PayPal dashboard, the client SDK falls back to guest checkout without profile creation (lines 33–37).

- Collect email first. Load the SDK at checkout `onload` because delays might hurt conversion. Send address updates server-side through `/v2/checkout/orders` (lines 81–83, 109–115).
- On each reload, call `triggerAuthenticationFlow()`. The SDK decides whether to restore the session or repeat authentication. The new single-use token is valid for three hours from issuance (lines 49–59, 117–119).
- Vaulting requires `store_in_vault` on order creation. The FAQ permits vaulting before or after transacting but excludes creating a customer or payment method beforehand (lines 43–47). MOTO and manual entry are unsupported (lines 65–67).

Initialization and shipping selector names differ across lines 55, 101, 123, 133–137 and 198–200.

## Changes since July 15, 2026

December lines 57–67 omit the US-only payer availability and VPN testing FAQ in July lines 55–57. The omission does not establish wider availability, and both captures retain the delayed-loading warning and inconsistent initialization and shipping selector names (July lines 49, 99, 109, 121, 131–135 and 196–198, December lines 55, 101, 111, 123, 133–137 and 198–200).

## Related

- Company [[paypal]]
- Topic [[paypal-fastlane]]

## Raw Sources

- [[raw/paypal-new/v5/fastlane/reference-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/v5/fastlane/reference-2026-07-15|July 15, 2026 comparison snapshot]]
