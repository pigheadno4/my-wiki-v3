---
title: "November 2026 Accounts v2 Account Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/object"
raw_files:
  - "stripe-api-v2-core-accounts-object-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## Identity, configurations, and access

A `v2.core.account` represents a company, individual, or other entity. It stores identity information and one or more product configurations. The `applied_configurations` array records customer, merchant, and recipient roles that are applied at creation or added later. The nullable `configuration` object holds configuration details, while nullable `defaults` holds settings shared across configurations. Dashboard access depends on enabled configurations, with `express`, `full`, and `none` defined. The nullable `closed` flag indicates whether the account was closed. (Raw lines 106–154.)

## Requirements and examples

The nullable `requirements` object describes active information requirements and deadlines. The separate nullable `future_requirements` object describes requirements that will come into effect. `created` is documented as an RFC 3339 UTC timestamp with millisecond precision. The example illustrates a company account with customer and merchant configuration, selected active capabilities, full Dashboard access and Stripe as the listed fee, loss, and requirements collector. These are example values. Consult operation references for which fields a response includes. (Raw lines 9–104, 138–139 and 159–172.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Accounts and configurations|Accounts v2 accounts and configurations]]
- [[source-stripe-api-v2-core-accounts|Accounts v2 API]]
- [[source-stripe-api-v2-core-accounts-retrieve|Retrieve an Accounts v2 Account]]
- [[source-stripe-api-includable-response-values|API v2 response shaping]]
- [[source-stripe-api-accounts-object|Connect Accounts v1 Account Object]]
- [[source-stripe-accounts-v2-use-accounts-as-customers|Represent Customers with Accounts v2]]

## Raw Sources

- [[raw/stripe-api-v2-core-accounts-object-2026-11-07|November 2026 Accounts v2 Account Object reference]]
