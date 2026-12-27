---
title: "Braintree Foreign Exchange as a Service currencies"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/fxaas/reference"
raw_files:
  - "braintree/docs/guides/fxaaS/reference-2026-12-26.md"
tags: [braintree, fxaas]
---

## Overview

The FXaaS reference distinguishes the presentment currency the buyer sees and uses at checkout from the settlement currency the merchant receives from Braintree. If the presentment currency is not also a settlement currency, the transaction is converted into one of the merchant’s supported settlement currencies. Availability depends on account setup and the company’s country. Country-specific transaction restrictions may also apply (lines 13–17).

- Lines 22–154 and 157–171 list presentment and settlement currencies respectively, including codes and zero-digit currency notes.
- Effective January 1, 2026, BGN is unsupported for authorization or settlement. Use EUR for all transactions involving Bulgaria. Update integrations that use BGN to use EUR immediately. The transition affects all merchants with BGN merchant accounts (line 17).

## Related

- Company [[braintree]]
- Topic [[braintree-fxaas]]

## Raw Sources

- [[raw/braintree/docs/guides/fxaaS/reference-2026-12-26|December 26, 2026 website snapshot]]
