---
title: "November 2026 Test-Mode Return a Treasury InboundTransfer API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/inbound_transfers/test_mode_return"
raw_files:
  - "stripe-api-treasury-inbound-transfers-test-mode-return-2026-11-07.md"
tags: [stripe, treasury, inbound-transfers, test-helpers, api-reference]
---

## Simulate return after success

`POST /v1/test_helpers/treasury/inbound_transfers/{id}/return` requires a test-mode InboundTransfer already in `succeeded`. It marks the transfer `returned=true` and links it to a ReceivedDebit. The ID is required, and `failure_details` is optional. The helper returns the InboundTransfer with the return flag set and errors if it has already been returned or cannot be returned. The capture supplies no specific error codes or live eligibility. (Raw lines 5–15 and 72–82.)

The non-live Endive example sends no failure details and shows the ReceivedDebit link, `status=succeeded`, and `returned=true`. This example keeps the lifecycle status and return flag distinct. (Raw lines 11–15, 19–36 and 61–70.)

> [!warning] Contradiction
> The object reference says `failure_details` is set when `returned=true` or `status=failed`. The Return helper fixture shows `returned=true` with null `failure_details`. The two captures do not establish whether the optional request field accounts for the difference. (Return raw lines 28, 61 and 77–82. InboundTransfer Object [raw lines 36–37](../../raw/stripe-api-treasury-inbound-transfers-object-2026-11-07.md).)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Test helpers|Treasury test helpers]]
- [[source-stripe-api-treasury-inbound-transfers-object#InboundTransfer lifecycle and returns|InboundTransfer lifecycle]]
- [[source-stripe-api-treasury-inbound-transfers-test-mode-fail|Test-mode InboundTransfer Fail]]
- [[source-stripe-api-treasury-received-debits-object|Treasury ReceivedDebit Object]]

## Raw Sources

- [[raw/stripe-api-treasury-inbound-transfers-test-mode-return-2026-11-07|November 2026 Test-Mode Return a Treasury InboundTransfer API reference]]
