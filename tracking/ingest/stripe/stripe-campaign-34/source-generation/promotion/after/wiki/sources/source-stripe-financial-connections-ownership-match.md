---
title: "Stripe Financial Connections Ownership Match"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/ownership-match"
raw_files:
  - "stripe-financial-connections-ownership-match-2026-11-07.md"
tags: [stripe, financial-connections, ownership, preview]
---

## November 2026 Financial Connections ownership matching

The server-side preview compares ownership data for a collected Financial Connections Account with supplied owner information. Live ownership access requires completed registration, and test data is separately available. Collect the Account with the `ownership` permission. The guide recommends prefetching ownership at connection time and describes a webhook for ownership availability. Set the API version and the beta flag `financial_connections_ownership_match_api_preview=v1` for every Ownership Match request. The examples use `2026-10-28.preview` in the `Stripe-Version` header with that flag.

### Match inputs

Call `POST /v1/financial_connections/ownership_match` with `financial_connections_account`. Pass `type=customer` with a Customer ID to use explicit Customer data. Omit `type` to use the Customer already associated as the Account’s holder. To supply owner data directly, pass `type=owner_information` and the corresponding `owner_information` fields. The guide accepts one to four of name, email, phone and address. An international phone number requires `+` and country code, and an address requires every address field except line 2. The Customer routes avoid supplying the same fields individually in the match request.

### Responses and score interpretation

The response includes `owner_information` and the `ownership` ID alongside per-field result scores. The guide describes scores from 0 to 100. The fixture’s missing phone data appears as `match_score: null` and `missing_data: true`. The phone examples use different interpretation ranges from name, email and address.

The integration chooses its risk thresholds. The sample code illustrates a payment decision using thresholds of 70 and 60, but its aggregate adds email twice and omits the separately computed phone score. Treat that formula as an inconsistency in the example. The operation supplies matching signals for a risk decision.

## Related Pages

- [[stripe]]
- [[source-stripe-financial-connections-ownership#November 2026 Financial Connections account ownership]]
- [[source-stripe-api-financial-connections-accounts#Account and refresh events]]
- [[source-stripe-api-financial-connections-ownership-list#Related]]

## Raw Sources

- [[raw/stripe-financial-connections-ownership-match-2026-11-07|November 2026 capture]]
