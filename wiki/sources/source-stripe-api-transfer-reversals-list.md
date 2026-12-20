---
title: "November 2026 List Transfer Reversals API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/transfer_reversals/list"
raw_files:
  - "stripe-api-transfer-reversals-list-2026-11-07.md"
tags: [stripe, connect, transfers, transfer-reversals, api-reference]
---

## List the reversals for one transfer

`GET /v1/transfers/{id}/reversals` requires the parent Connect Transfer ID. This reference says the Transfer object includes the ten most recent reversals by default and directs clients to the dedicated List endpoint with `limit` and `starting_after` for more history. The list limit ranges from 1 to 100 and defaults to 10. Use `starting_after` for the next page and `ending_before` for the previous page. The reference calls the embedded entries the most recent and leaves the dedicated List sort order unspecified. (Raw lines 7–15 and 42–54.)

The response holds up to `limit` separate Transfer Reversal objects in `data`. An exhausted list returns an empty array. A nonexistent parent Transfer ID raises an error, with no specific error code supplied. The Endive example requests `limit=3` and shows one reversal and `has_more=false`. (Raw lines 11–38 and 56–58.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-connect-transfers#Transfer Reversals|Connect Transfer Reversals]]
- [[source-stripe-api-transfer-reversals#Related Pages|Transfer Reversals operation map]]
- [[source-stripe-api-transfers-object|Connect Transfer Object]]

## Raw Sources

- [[raw/stripe-api-transfer-reversals-list-2026-11-07|November 2026 List Transfer Reversals API reference]]
