---
title: "Stripe Batch Jobs Overview"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/batch-api"
raw_files:
  - "stripe-batch-api-2026-11-07.md"
tags: [stripe, batch-jobs, bulk-operations, api]
---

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

- [[raw/stripe-batch-api-2026-11-07|Stripe guide captured November 7, 2026]]
