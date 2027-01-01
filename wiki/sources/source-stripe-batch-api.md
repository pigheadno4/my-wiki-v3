---
title: "Stripe Batch Jobs Overview"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/batch-api"
raw_files:
  - "stripe-batch-api-2026-12-29.md"
  - "stripe-batch-api-2026-11-07.md"
tags: [stripe, batch-jobs, bulk-operations, api]
---

## December 29, 2026 · Batch jobs

Stripe Batch Jobs process bulk API requests asynchronously from one JSONL file per supported endpoint. Check the endpoint’s line limit before uploading because some endpoints allow fewer than the default 2 million lines per run.

- Keep files within 5 GB and use only `POST` or `DELETE` for request rows. Split workloads exceeding the endpoint’s line limit into sequential jobs. The overview says over-limit jobs fail validation before any requests run and does not address skipped validation.
- Upload with `PUT` within 5 minutes of job creation or create a new job after `upload_timeout`. Separate dependent steps and avoid repeated updates to one object because processing order is unspecified. Match results by `id`. Jobs exceeding 7 days enter `timeout` with partial results. Downloads remain available for 30 days after completion.

November 7, 2026 described a uniform cap of 2 million lines per run and said exceeding it failed validation and created no resources (line 57). December 29, 2026 describes that figure as the default, identifies lower endpoint limits and says exceeding the applicable limit fails validation without processing any requests (line 57). Both recommend sequential jobs for larger workloads and retain the 5 GB file limit (lines 45 and 57 in both captures).

Evidence — [[raw/stripe-batch-api-2026-12-29|Batch jobs, December 29]] · When to use batch jobs, lines 20–24. How batch jobs work and Supported endpoints, lines 30–39. Limitations, lines 45–63, especially line 57.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The [[stripe|Stripe]] [[stripe-batch-jobs|Batch Jobs]] guide captured November 7, 2026 describes uploading a file to run many API operations asynchronously. A job targets one supported endpoint. The guide recommends batching for migrations and mass updates. Use separate jobs for dependent steps, and avoid multiple updates to the same object within a single job because processing order is unspecified (raw lines 7–39).

## Input, lifecycle and correlation

Create the job and choose the endpoint, upload the input, monitor status with polling or webhooks, then download the results (raw lines 26–39). The input is JSONL, with a 5 GB maximum and at most 2 million lines per run. Each request uses `POST` or `DELETE` against the selected endpoint. The upload itself uses HTTP `PUT` to the upload URL. Processing and output order are unspecified. Use the client-supplied `id` to correlate each result to its request (raw lines 45–57 and 63).

The overview says exceeding the line cap fails validation and creates no resources (raw line 57). The [running guide’s input file section](../../raw/stripe-batch-api-create-2026-11-07.md#L90-L95) also gives the cap and describes `validation_failed` before processing. Its [lifecycle table](../../raw/stripe-batch-api-create-2026-11-07.md#L625-L636) limits `validation_failed` to `skip_validation: false`. The captures leave the outcome for an over-cap file with validation skipped unresolved. See [[source-stripe-batch-api-create]] for the separate running guide.

- [[raw/stripe-changelog-dahlia-2026-03-25-batch-jobs-v2-api-2026-11-07]] — 2026-03-25.preview reference. Dated preview v2 Batch Jobs input, lifecycle and correlation.

- [[raw/stripe-changelog-dahlia-2026-04-22-batch-api-delete-method-2026-11-07]] — 2026-04-22.preview reference. Dated Batch API support for DELETE request rows.

## Time limits and partial results

The upload URL expires five minutes after creation. The job moves to `upload_timeout` if its upload window expires, and you need a new job. Processing is limited to seven days. A job that exceeds it moves to `timeout` with partial output available. Results remain downloadable for 30 days after the job finishes, and obtaining the job again returns a new download URL (raw lines 55–63).

## Related Pages

- [[stripe-batch-jobs]] — Lifecycle, inputs and outcomes.
- [[source-stripe-batch-api-create]] — Run a batch job.
- [[source-stripe-batch-api-best-practices]] — Plan and monitor batch workloads.

- [[raw/stripe-batch-api-supported-endpoints-2026-11-07]] — Batch api supported endpoints.

## Related raw API references

- [[raw/stripe-batch-api-supported-endpoints-2026-11-07|Supported endpoints reference]]

## Raw Sources

- [[raw/stripe-batch-api-2026-12-29|December 29, 2026 · Batch jobs]]

- [[raw/stripe-batch-api-2026-11-07|Stripe guide captured November 7, 2026]]
