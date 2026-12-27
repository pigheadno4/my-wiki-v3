---
title: "Braintree 3DS merchant-initiated authentication (Android v5)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/3d-secure/3ri/android/v5"
raw_files:
  - "braintree/docs/guides/3d-secure/3ri/android/v5-2026-12-26.md"
tags: [braintree, 3d-secure, android]
---

## Overview

The December 26, 2026 guide describes how merchants reference initial customer authentication to generate fresh 3DS data for later authorization without customer participation. The Android v5 Kotlin example covers initial authentication only. The guide limits 3RI to Java SDK 3.35+, .NET SDK 5.26.0+ and GraphQL, with recurring 3RI limited to Mastercard.

- For split shipments, merchants must submit separate 3RI requests for each subsequent shipment. Their total should not exceed the original customer-authenticated amount (lines 97–126).
- For delayed shipments, merchants must perform 3RI before the original CAVV expires. A new CAVV can extend validity by another 90 days (lines 129–157).
- Lines 206–248 specify the initial `authenticationIndicator`, recurring and installment prerequisites, and mandatory verification for $0 instead of a transaction.
- Lines 439–617 cover request types, prior Braintree authentication IDs versus external authentication details, and required merchant-initiated transaction sources. Lines 679–685 distinguish the agent’s card handoff from the merchant on record’s CAVV submission.

The guide mandates 3RI and prohibits CAVV reuse from October 18, 2024, yet still describes reuse as current (lines 23, 102, 134 and 164).

## Related

- Company [[braintree]]
- Topic [[braintree-3d-secure]]

## Raw Sources

- [[raw/braintree/docs/guides/3d-secure/3ri/android/v5-2026-12-26|December 26, 2026 website snapshot]]
