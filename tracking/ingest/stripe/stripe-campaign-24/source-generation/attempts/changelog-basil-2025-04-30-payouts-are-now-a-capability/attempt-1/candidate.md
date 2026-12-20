---
title: "November 2026 Accounts v2 Account Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/object"
raw_files:
  - "stripe-changelog-basil-2025-04-30-payouts-are-now-a-capability-2026-11-07.md"
  - "stripe-api-v2-core-accounts-object-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## Identity, configurations, and access

A `v2.core.account` represents a company, individual, or other entity. It stores identity information and one or more product configurations. The `applied_configurations` array records customer, merchant, and recipient roles that are applied at creation or added later. The nullable `configuration` object holds configuration details, while nullable `defaults` holds settings shared across configurations. Dashboard access depends on enabled configurations, with `express`, `full`, and `none` defined. The nullable `closed` flag indicates whether the account was closed. (Raw lines 106–154.)

## Requirements and examples

The nullable `requirements` object describes active information requirements and deadlines. The separate nullable `future_requirements` object describes requirements that will come into effect. `created` is documented as an RFC 3339 UTC timestamp with millisecond precision. The example illustrates a company account with customer and merchant configuration, selected active capabilities, full Dashboard access and Stripe as the listed fee, loss, and requirements collector. These are example values. Consult operation references for which fields a response includes. (Raw lines 9–104, 138–139 and 159–172.)

### April 2025 preview Accounts v2 payouts capability

In `2025-04-30.preview`, Stripe made payouts a capability in both the `merchant` and `recipient` configurations. Stripe automatically requested the capability when it created a Stripe balance for the account. The release describes two ways to create that balance: applying Merchant configuration or requesting `stripe_balance.stripe_transfers` on Recipient configuration. The payouts capability indicates whether funds in the connected account’s Stripe balance can be paid out to its external account. (April raw line 9.)

That preview removed `requirements.entries.impact.restricts_payouts`. For a requirement that restricts payouts, look for the relevant Merchant or Recipient payouts capability in `requirements.entries.impact.restricts_capabilities.capability`. (April raw lines 13–19.) The upgrade section specifies `Stripe-Version: 2025-04-30.preview` for direct REST requests (line 181). See [[stripe-accounts-v2#Requirements and events]] for the account requirements and event routes.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Accounts and configurations|Accounts v2 accounts and configurations]]
- [[source-stripe-api-v2-core-accounts|Accounts v2 API]]
- [[source-stripe-api-v2-core-accounts-retrieve|Retrieve an Accounts v2 Account]]
- [[source-stripe-api-includable-response-values|API v2 response shaping]]
- [[source-stripe-api-accounts-object|Connect Accounts v1 Account Object]]
- [[source-stripe-accounts-v2-use-accounts-as-customers|Represent Customers with Accounts v2]]

## Raw Sources

- [[raw/stripe-changelog-basil-2025-04-30-payouts-are-now-a-capability-2026-11-07|April 30, 2025 Accounts v2 payouts capability changelog]]
- [[raw/stripe-api-v2-core-accounts-object-2026-11-07|November 2026 Accounts v2 Account Object reference]]
