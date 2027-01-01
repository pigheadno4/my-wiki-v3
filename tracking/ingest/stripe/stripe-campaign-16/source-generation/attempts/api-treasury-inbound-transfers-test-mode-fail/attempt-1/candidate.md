---
title: "November 2026 Test-Mode Fail a Treasury InboundTransfer API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/treasury/inbound_transfers/test_mode_fail"
raw_files:
  - "stripe-api-treasury-inbound-transfers-test-mode-fail-2026-11-07.md"
tags: [stripe, treasury, inbound-transfers, test-helpers, api-reference]
---

## Simulate failure in test mode

`POST /v1/test_helpers/treasury/inbound_transfers/{id}/fail` is scoped to an InboundTransfer created in test mode and already in `processing`. The stated transition is to `failed`. The ID is required and `failure_details` is optional. The reference says the helper errors if the transfer has already failed or cannot be failed, without providing a specific error response. (Raw lines 5–16 and 75–85.)

> [!warning] Contradiction
> The Returns text says the object is returned in the “returned state.” The opening says the helper transitions it to `failed`, and the non-live Endive example shows `status=failed`, `returned=false`, a set `failed_at`, and null `succeeded_at`. The example sends and displays `failure_details.code=insufficient_funds`. The capture leaves the Returns wording unresolved and shows no live outcome. (Raw lines 7, 11–16, 29–37, 64–73 and 85.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-treasury-money-movement#Test helpers|Treasury test helpers]]
- [[source-stripe-api-treasury-inbound-transfers|Inbound Transfers API]]
- [[source-stripe-api-treasury-inbound-transfers-object#InboundTransfer lifecycle and returns|InboundTransfer lifecycle]]
- [[source-stripe-api-treasury-inbound-transfers-test-mode-return|Test-mode InboundTransfer Return]]

## Raw Sources

- [[raw/stripe-api-treasury-inbound-transfers-test-mode-fail-2026-11-07|November 2026 Test-Mode Fail a Treasury InboundTransfer API reference]]
