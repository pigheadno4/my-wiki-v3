---
title: "Braintree Foreign Exchange as a Service overview"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/fxaaS/overview"
raw_files:
  - "braintree/docs/guides/fxaaS/overview-2026-12-26.md"
tags: [braintree, fxaas]
---

## Overview

Braintree Foreign Exchange as a Service (FXaaS) lets merchants display prices and accept payments in the buyer’s local currency. The December 26, 2026 guide describes access by request for eligible UK and EU merchants with Braintree approval and an FXaaS contract (lines 52–56, 74).

Merchants request a rate through an SDK or GraphQL, cache the `exchangeRateQuoteId` for pricing and submit it with the transaction through the Braintree SDK. The rate includes Braintree’s FX fee and any merchant markup. The contract specifies expiry and refresh timing. Braintree charges the buyer’s card at the quoted rate, converts funds to the merchant’s business currency, deducts transaction and FX fees and disburses the proceeds (lines 38–47, 56). Lines 59–69 list supported cards and wallet examples.

## Related

- Company [[braintree]]
- Topic [[braintree-fxaas]]

## Raw Sources

- [[raw/braintree/docs/guides/fxaaS/overview-2026-12-26|December 26, 2026 website snapshot]]
