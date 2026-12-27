---
title: "Braintree Validation errors overview (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/general/validation-errors/overview/node"
raw_files:
  - "braintree/docs/reference/general/validation-errors/overview/node-2026-12-26.md"
tags: [braintree, server-sdk, node]
---

## Overview

The unversioned Braintree Node.js server SDK guide explains how a merchant backend can inspect validation errors when invalid parameters prevent an API call from being processed. Errors follow the request parameter hierarchy. The overview links to Ruby for error result objects (lines 16–24).

- Use `result.errors.deepErrors()` across all levels, `for()` to select a level, `length` to count errors only at that level and `on()` to select an attribute (lines 55–173).
- Errors unrelated to a specific parameter use `base`. The example covers an attempted update to a canceled subscription (lines 175–194).
- Add-on and discount errors follow zero-based request order. The subscription example uses `forIndex()` to select an add-on update (lines 196–243).

## Related

- Company [[braintree]]
- Topic [[braintree-server-sdk]]

## Raw Sources

- [[raw/braintree/docs/reference/general/validation-errors/overview/node-2026-12-26|December 26, 2026 website snapshot]]
