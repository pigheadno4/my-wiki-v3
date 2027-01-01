---
title: "Stripe Financial Connections Ownership Match"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/ownership-match"
raw_files:
  - "stripe-financial-connections-ownership-match-2026-12-29.md"
  - "stripe-financial-connections-ownership-match-2026-11-07.md"
tags: [stripe, financial-connections, ownership, preview]
---

## December 29, 2026 · Verify bank account ownership with Financial Connections

Stripe’s server-side Ownership Match preview compares a user’s bank account ownership data with supplied owner information. Your integration uses the per-field scores to decide whether to proceed or require further verification.

- Complete Financial Connections registration for live ownership access. Collect the Account with `ownership` permission and set the API version and `financial_connections_ownership_match_api_preview=v1` on every match request. Stripe recommends prefetching ownership and sends a webhook when the data becomes available.
- Pass a Customer ID with `type=customer`, omit `type` for an associated account holder Customer, or supply `type=owner_information` with direct inputs. Use one to four fields from name, email, phone and address. International numbers need `+` and country code. Addresses require every field except line 2.

On 2026-11-07 the risk example counted email twice and omitted phone. On 2026-12-29 it averages name, address, email and phone once each. Both examples retain the illustrative thresholds of 70 and 60 (both captures, lines 273–293). The match examples changed from `2026-10-28.preview` to `2026-12-16.preview` and renamed the Account ID placeholder, with the same `financial_connections_account` parameter and beta flag (both captures, lines 15, 97–100, 226–227 and 257–259).

Evidence — [[raw/stripe-financial-connections-ownership-match-2026-12-29|Verify bank account ownership with Financial Connections, December 29]] · Lines 11–46 cover access and inputs, 92–107 and 221–268 cover Customer and direct requests, 271–293 show risk decisions, and 296–381 show score interpretations and missing phone data.

Related — [[stripe]] · [[stripe-financial-connections]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-financial-connections-ownership-match-2026-12-29|December 29, 2026 · Verify bank account ownership with Financial Connections]]

- [[raw/stripe-financial-connections-ownership-match-2026-11-07|November 2026 capture]]
