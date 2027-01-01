---
title: "Stripe — Process off-session payments in bulk"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-off-session-payments]
canonical_url: "https://docs.stripe.com/payments/off-session-payments/batch-payments"
raw_files:
  - "stripe-payments-off-session-payments-batch-payments-2026-12-29.md"
---

## December 29, 2026 · Process off-session payments in bulk

Stripe’s private-preview bulk off-session payment flow uses the Batch Jobs API to process a JSONL file asynchronously. Batch completion covers initial authorization attempts, while eligible payments can continue retrying independently.

- Create the job with API version `2026-12-16.preview` or later. Each customer and payment method must already exist and be set up for off-session use. Connect platforms can mix platform and connected-account lines by setting `context` only for the latter. Both objects must exist on the specified account.
- Prepare UTF-8 JSONL before creating the job. Use a unique `id` and request `params` per line. Limit each file to 5 GB and 2 million lines. Split larger workloads into sequential jobs. Upload by `PUT` with `application/jsonlines` within 5 minutes of creation. An expired upload requires a new job.
- Set the required `skip_validation` flag explicitly. With `false`, failed file or envelope validation creates no payments. With `true`, invalid lines can fail individually, but exceeding the line cap still rejects the whole job. Stripe checks payment body parameters during execution either way.
- Poll the job or verify signed v2 thin events at a v2 event destination. Keep individual payment notifications enabled to track final outcomes. A line-level HTTP `200` confirms creation only. Match unordered results by `id` and reconcile against payment records before resubmitting only confirmed uncreated requests.
- Processing times out after 7 days. Cancellation lets in-flight requests finish and existing payments continue. Partial results may be available. For `batch_failed` without a partial output file, contact Stripe support to recover results. Download results within 30 days after completion.

Evidence — [[raw/stripe-payments-off-session-payments-batch-payments-2026-12-29|Process off-session payments in bulk, December 29]] · December 29, 2026 capture, lines 5–11 and 27–38 for scope and prerequisites, 40–96 for job creation and limits, 98–143 for upload, input, replay and validation, 145–221 for job and payment events, 225–265 for results and recovery, 307–329 for cancellation and Connect.

## Related

[[stripe]] · [[stripe-off-session-payments]]

## Raw Sources

- [[raw/stripe-payments-off-session-payments-batch-payments-2026-12-29|December 29, 2026 · Process off-session payments in bulk]]

