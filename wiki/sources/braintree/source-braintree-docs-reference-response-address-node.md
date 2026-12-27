---
title: "Braintree Address response (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/response/address/node"
raw_files:
  - "braintree/docs/reference/response/address/node-2026-12-26.md"
tags: [braintree, server-sdk, node]
---

## Overview

The December 26, 2026 unversioned Node.js reference describes the server-side `Address` object returned directly or within a successful result from Address Create, Find or Update (lines 7–11).

`customerId` identifies the existing Vault customer who owns the address. The two-letter address `id` is associated with a specific customer ID. Each customer can have at most 50 addresses (lines 39–53).

The `internationalPhone` map lists required `countryCode` and `nationalNumber` fields of 1–3 and 4–12 digits respectively (lines 55–65). The deprecation notice for `phoneNumber` recommends `international_phone` and announces future removal without a date (lines 75–79). Its spelling differs from the response map heading.

## Related

- Company [[braintree]]
- Topic [[braintree-server-sdk]]

## Raw Sources

- [[raw/braintree/docs/reference/response/address/node-2026-12-26|December 26, 2026 website snapshot]]
