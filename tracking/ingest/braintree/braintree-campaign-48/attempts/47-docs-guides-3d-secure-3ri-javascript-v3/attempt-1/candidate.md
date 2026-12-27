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

The December 26, 2026 guide shows JavaScript v3 for initial customer authentication. Merchants use 3RI to generate fresh authentication data without customer involvement before a merchant-initiated transaction. Only Java SDK 3.35+, .NET SDK 5.26.0+ and GraphQL support 3RI. Recurring 3RI is MasterCard-only.

- Lines 208–254 cover required lookup indicators, recurring and installment fields, and mandatory verification for $0 transactions.
- Lines 433–507 distinguish the required request type and prior Braintree authentication ID from external authentication details. Lines 597–611 cover required transaction sources.

The guide mandates 3RI and prohibits CAVV reuse from October 18, 2024, despite retaining wording that describes reuse as current (lines 23, 102, 134 and 164).

## Related

- Company [[braintree]]
- Topic [[braintree-3d-secure]]

## Raw Sources

- [[raw/braintree/docs/guides/3d-secure/3ri/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
