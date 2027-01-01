---
title: "Stripe Batch Jobs"
type: concept
category: technology
tags: [stripe, batch-jobs, bulk-operations, api]
---

## Batch job lifecycle

A Batch Job asynchronously processes a JSONL input file against one supported Stripe API endpoint. Use each request’s `id` to correlate results because processing and output order are unspecified. Jobs that exceed the processing window can return partial results. See [[source-stripe-batch-api]].

- [[source-stripe-batch-api-best-practices]] — November 2026 guidance on batch validation, test runs and per-request failures.

- [[source-stripe-batch-api-create]] — November 2026 execution guide for creation, upload, validation, v2 event monitoring, cancellation, results and Connect.

- [[raw/stripe-batch-api-supported-endpoints-2026-11-07]] — Batch api supported endpoints.

- [[source-stripe-batch-api-create#June 2026 preview Batch Job rate limit parameter removal|June 2026 preview Batch Job rate limit parameter removal]] — June 2026 preview removes `maximum_rps` from Batch Job v2 Create and readback and documents the old-input error.

- [[raw/stripe-changelog-dahlia-2026-06-24-batch-job-creation-optional-metadata-2026-11-07]] — 2026-06-24.preview reference. Dated Batch Job Create job-level metadata omission.

## Failures and results

Batch input validation checks file and request shape before execution. Resource-state errors can still appear on individual result lines even when the job completes. Inspect each result’s HTTP status and retry only the corrected failed requests in a new job. See [[source-stripe-batch-api-best-practices]].

The November [[source-stripe-batch-api-create#Upload the input file|execution guide]] defaulted to `skip_validation=false` and described a direct transition to `in_progress` when validation was skipped. It left the over-limit case unresolved. The [[source-stripe-batch-api-create#December 29, 2026 · Running a batch job|December 29 execution guide]] requires an explicit `skip_validation` choice. Exceeding the endpoint’s line limit produces `validation_failed` with no requests processed, even with `skip_validation=true`.

## Sources

- [[source-stripe-batch-api]] — November 2026 overview of Batch Jobs, input constraints, asynchronous processing and result availability.

- [[raw/stripe-changelog-dahlia-2026-03-25-batch-jobs-v2-api-2026-11-07]] — 2026-03-25.preview reference. Dated preview v2 Batch Jobs input, lifecycle and correlation.

## December 2026 documentation

- [[source-stripe-batch-api-supported-endpoints#December 29, 2026 · Supported endpoints|Supported endpoints]] — Stripe Batch Jobs endpoint catalog for December 29, 2026 covering supported `/v1` methods, paths and per-job input line limits.

- [[source-stripe-batch-api-create#December 29, 2026 · Running a batch job|Running a batch job]] — December 2026 Stripe API v2 batch execution guide covering required validation choice, endpoint limits, thin events and partial results.

- [[source-stripe-batch-api-best-practices#December 29, 2026 · Best practices|Best practices]] — Stripe Batch Jobs best practices for endpoint-specific file limits, validation, subscription migration and per-request failures.
- [[source-stripe-batch-api#December 29, 2026 · Batch jobs|Batch jobs]] — Stripe Batch Jobs overview covering endpoint-specific line limits, asynchronous file processing and result retrieval.
