---
title: "Braintree 3DS merchant-initiated authentication (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/3d-secure/3ri/javascript/v3"
raw_files:
  - "braintree/docs/guides/3d-secure/3ri/javascript/v3-2026-12-26.md"
tags: [braintree, 3d-secure, javascript]
---

## Overview

The December 26, 2026 guide shows JavaScript v3 for initial customer authentication. Merchants reference that authentication to generate fresh authorization data without customer involvement. Only Java SDK 3.35+, .NET SDK 5.26.0+ and GraphQL support 3RI. Recurring 3RI is MasterCard-only.

- Lines 208–254 cover required lookup indicators and recurring and installment fields. A $0 transaction produces a validation error. Merchants must perform a Verification instead.
- For split shipments, aggregate 3RI amounts should not exceed the original 3DS amount (lines 97–126). For delayed shipments, merchants must perform 3RI before the original CAVV expires to obtain another 90 days of validity (lines 129–154).
- For payments with multiple merchants, the authenticating agent must obtain a unique CAVV through a separate 3RI request for each additional merchant. The merchant on record must embed it in the transaction (lines 160–194 and 673–678).
- Lines 433–507 cover the required request type and prior Braintree authentication ID or external authentication details. Lines 597–611 specify required merchant-initiated transaction sources.

The guide mandates 3RI and prohibits CAVV reuse from October 18, 2024, despite retaining wording that describes reuse as current (lines 23, 102, 134 and 164).

## Related

- Company [[braintree]]
- Topic [[braintree-3d-secure]]

## Raw Sources

- [[raw/braintree/docs/guides/3d-secure/3ri/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
