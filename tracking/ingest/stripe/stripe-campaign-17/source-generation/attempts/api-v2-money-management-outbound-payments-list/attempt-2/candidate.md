---
title: "November 2026 List Stripe Money Management v2 Outbound Payments"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/outbound-payments/list"
raw_files:
  - "stripe-api-v2-money-management-outbound-payments-list-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## Filters and page navigation

`GET /v2/money_management/outbound_payments` lists payments matching the supplied filters. Optional `created` filters by creation time, `recipient` by destination recipient and array-valued `status` by payment status. Optional `limit` caps the count and `page` specifies the page token. The response schema defines `data` and nullable `next_page_url` and `previous_page_url` at their respective boundaries. The two HTTP 400 cases distinguish `invalid_filters` from `invalid_page_token`. Sorting and the default limit are unspecified (raw lines 7, 105–155).

> [!warning] Contradiction
> The non-live `2026-10-28.endive` example requests only `status[0]=canceled`; the response contains both a canceled and a processing payment. The fixture leaves runtime status filtering unverified (raw lines 11–16, 49–61, 88–102).

## Transaction effects by status

| Status | Documented Transaction effect |
| --- | --- |
| `processing` | A pending Transaction holds funds still part of the current balance. Cancellation depends on `cancelable`. |
| `posted` | The funds have left the account and the underlying Transaction posts. |
| `canceled` | Cancellation before posting voids the pending Transaction and returns the funds. |
| `failed` | Failure to confirm voids the pending Transaction and returns the funds. |
| `returned` | Failure to arrive returns the funds through a second posted Transaction attached to the same flow. |

These descriptions come from the List status filter (raw lines 119–135).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Outbound Payments]]
- [[source-stripe-api-v2-money-management-outbound-payments-object]]
- [[source-stripe-api-v2-overview#Lists and response shaping]]
- [[source-stripe-api-treasury-outbound-payments]] for the separate v1 family.

## Raw Sources

- [[raw/stripe-api-v2-money-management-outbound-payments-list-2026-11-07|List Outbound Payments API reference]]
