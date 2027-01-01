---
title: "Stripe — Include-dependent response values in API v2"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api-includable-response-values"
raw_files:
  - "stripe-api-includable-response-values-2026-11-07.md"
tags: [stripe, api-v2, accounts-v2, response-shaping, include]
---

## Summary

Stripe's November 7, 2026 guide describes `include` as an API v2 response-shaping parameter. Some response keys appear as null by default even when they have values. Add the required properties to the `include` request array to return their actual values. Check each endpoint's request description and its `include` enum. The same object's property can require `include` at one endpoint and return a value by default at another. API v1 requests do not use this parameter (raw lines 7–19).

- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 future requirements]] — 2025-11-17.preview reference. Dated future requirements and include-dependent access.

## Accounts v2 update example

The worked requests update the same Account using `POST /v2/core/accounts/{id}` and `Stripe-Version: 2026-10-28.preview`. Both apply the customer and merchant configurations. The example without `include` still lists both in `applied_configurations` while `configuration` and `identity` are null (raw lines 21–68).

Including `identity` returns the whole identity hash. Configuration child hashes are selected individually. With `include: ["configuration.customer", "identity"]`, the example returns values for the customer configuration and identity. Merchant and recipient remain null in the configuration response. With no configuration includes, the entire configuration response hash is null (raw lines 19 and 70–149). These example response values show which data was returned. In particular, an applied merchant configuration can still appear as null in the response.

The separately captured November 7 [companion API reference](https://docs.stripe.com/api/include_dependent_response_values) instead illustrates `POST /v2/core/accounts` without an Account ID. Its request also lists `identity` and `configuration.customer` (companion raw lines 11–27). See [[raw/stripe-api-include-dependent-response-values-2026-11-07|the companion API reference capture]] for that create example. [Expanding objects](https://docs.stripe.com/api/expanding_objects) is a separate API reference route.

- [[source-stripe-api-v2-core-accounts-update]] — Exact Accounts v2 Update and its operation-specific response shaping.

## Related Pages

- [[stripe]]
- [[source-stripe-api-tour]]
- [[source-stripe-accounts-v2-use-accounts-as-customers]]
- [[stripe-tax#Accounts v2 vs Customers v1|Accounts v2 and Customers v1 in Stripe Tax]]

- [[source-stripe-api-expanding-objects]] — Separately scoped v1 response expansion.

## Raw Sources

- [[raw/stripe-api-includable-response-values-2026-11-07|Include-dependent response values in API v2, captured 2026-11-07]]
