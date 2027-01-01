---
title: "Adyen · Filter payment methods by store"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/filter-by-store"
raw_files:
  - "adyen/docs/online-payments/filter-by-store/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s online payments guide explains how to control which payment methods the Checkout API returns from `/paymentMethods` for a store. It covers explicit filtering modes and how the API version and account setting affect the defaults.

## Key takeaways

If you have built an Advanced flow integration, the guide specifies no additional requirements (lines 21–25). To filter by store, send `store` with the reference assigned when the store was created, not the ID beginning with `ST` (lines 29–31).

On any Checkout API version, send `storeFiltrationMode` with `store`. Use `exclusive` for only the specified store’s methods or `inclusive` to also include methods configured for no store (lines 33–40). The v70 test request illustrates `exclusive` on Web. Its response lists JCB and Visa in `brands` and excludes Mastercard, which the merchant account accepts but the specified store does not (lines 42–65 and 367–381).

When `storeFiltrationMode` is omitted, v70 or later and v69 or earlier with store filtering on return only methods configured for no store if `store` is absent. Supplying `store` adds the specified store’s methods. On v69 or earlier with filtering off, either request returns methods configured for the merchant account or any of its stores. Other request fields such as `countryCode` and `channel` can narrow these results (lines 383–391).

On v69 or earlier, contact Adyen Support to check the account setting, send an explicit mode with `store`, or upgrade to v70 or later. The API version can also affect the returned methods in other ways (lines 393–395).

> [!info] Scope and limitations
> Supplying `store` alone does not restrict `/paymentMethods` to that store’s configured methods. For that result, send the store reference with `storeFiltrationMode` set to `exclusive` on any Checkout API version. Other request filters can still narrow the list (lines 31–40 and 383–393).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/online-payments/filter-by-store/2026-12-27|December 27, 2026 snapshot]]
