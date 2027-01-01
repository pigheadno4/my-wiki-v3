---
title: "Stripe Running a Batch Job Guide"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/batch-api/create"
raw_files:
  - "stripe-batch-api-create-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-06-24-batch-job-v2-remove-rate-limit-parameter-2026-11-07.md"
  - "stripe-batch-api-create-2026-11-07.md"
tags: [stripe, batch-jobs, bulk-operations, api, webhooks]
---

## December 29, 2026 · Running a batch job

Create a Stripe API v2 batch job for one supported `post` or `delete` endpoint, explicitly choose `skip_validation` and upload UTF-8 JSONL within five minutes of creation. The default file limit is 2 million lines, but lower endpoint limits apply even when validation is skipped.

- With `skip_validation=false`, Stripe checks the entire file before execution. For `/v1` targets it also checks request parameters. For `/v2` targets it checks the envelope only, so body errors can affect individual results while other requests succeed. Exceeding the endpoint limit always produces `validation_failed` with no requests processed.
- Poll the job or verify thin event signatures with the v2 event destination’s signing secret before processing events. Retrieve the job referenced by `related_object` for metadata. Match results by unique input `id`. If `batch_failed` follows partial processing, check `status_details.batch_failed.partial_output_file`, which is absent when no output was produced.

On November 7, 2026, `skip_validation` was optional and defaulted to `false`. The 2 million line cap and terminal status table left over-limit handling with validation skipped unclear. On December 29, 2026, the guide requires an explicit choice and resolves that ambiguity by enforcing the endpoint’s limit even when validation is skipped (November lines 65, 94, 636, 644–656 and December lines 65, 94–96, 809, 817–831). November described metadata in every batch event and used `cancelled` for the terminal status. December directs readers to retrieve the job for metadata, uses `canceled` and documents conditional partial output for `batch_failed` (November lines 638, 679, 711–718 and December lines 811, 856, 888–897).

Evidence — [[raw/stripe-batch-api-create-2026-12-29|Running a batch job, December 29]] · December 29, 2026, lines 18–67, 69–116, 793–858, 888–910 and 974–1035.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes running [[stripe-batch-jobs|Batch Jobs]] with API v2. Send `POST /v2/core/batch_jobs` to create a job for one supported endpoint and a `post` or `delete` target method. The example uses `2026-10-28.preview`. The request's `Stripe-Version` is the default for underlying calls. A top-level `api_version` on an input line replaces the whole version string, including beta flags, and normal access requirements apply (raw lines 18–67 and 106–121).

- [[raw/stripe-changelog-dahlia-2026-04-22-batch-api-delete-method-2026-11-07]] — 2026-04-22.preview reference. Dated Batch API support for DELETE request rows.

- [[raw/stripe-changelog-dahlia-2026-06-24-batch-job-creation-optional-metadata-2026-11-07]] — 2026-06-24.preview reference. Dated Batch Job Create job-level metadata omission.

### June 2026 preview Batch Job rate limit parameter removal

The June 24, 2026 preview removes `maximum_rps` from the Batch Job v2 Create request and the Batch Job v2 object. The previous Create option set a per-second request rate limit. Stripe now manages Batch Job throughput automatically. Before upgrading, remove `maximum_rps` from Create requests. The changelog says requests that still send it after the change return an error. The direct REST upgrade uses `Stripe-Version: 2026-06-24.preview`.

The changelog's link for the old field points to the May preview, and its removal table points to the June preview. The note gives no error code, HTTP status, rate formula or throughput guarantee. See [[stripe-batch-jobs#Batch job lifecycle|Batch Job lifecycle]] for the related job flow.

## Upload the input file

The `ready_for_upload` status exposes a presigned URL in `status_details`. Upload UTF-8 JSONL via HTTP `PUT` with `Content-Type: application/jsonlines` before the five-minute deadline. An expired upload window changes the job to `upload_timeout` and requires a new job. An HTTP 200 from storage confirms the upload. Stripe checks file content asynchronously when validation is enabled (raw lines 37–57 and 69–104).

Use a unique `id` for each request and supply matching `path_params` when the endpoint has placeholders. With default `skip_validation=false`, Stripe validates the entire file before execution, including row syntax, IDs, required path parameters and per-line API versions. For `/v1` targets it also checks each request’s parameters and rejects unknown or invalid values. A validation failure prevents all requests from running. Errors that depend on resource state appear during execution as per-request failures in the results. The input section gives a two-million-line cap and describes `validation_failed` for over-cap files, while the terminal status table limits that status to validation-enabled jobs. The guide leaves the over-cap outcome with validation skipped unresolved. With validation skipped, the job moves directly to `in_progress`, and individual request errors appear in the results, including HTTP 400 for an invalid per-line API version (raw lines 90–104, 588, and 620–656).

## Monitor and cancel

Poll the retrieve endpoint for status and progress counts, or receive lifecycle events through a v2 Event Destination. Batch events are thin and require v2 delivery. Suppressing underlying operation webhooks with `notification_suppression.scope=all` leaves batch-level events enabled. An unfinished job may be canceled asynchronously. In-flight requests finish while `cancelling` before the job reaches `cancelled`. The guide gives a seven-day maximum processing duration before `timeout` and documents possible partial results (raw lines 590–681 and 819–829).

- [[raw/stripe-changelog-dahlia-2026-03-25-batch-jobs-v2-api-2026-11-07]] — 2026-03-25.preview reference. Dated preview v2 Batch Jobs input, lifecycle and correlation.

## Download the results

The guide lists an output file for `complete`, `cancelled`, `timeout` and `validation_failed`. For a completed job, get the presigned URL from `status_details.complete.output_file.download_url.url` and its deadline from `status_details.complete.output_file.download_url.expires_at` (raw lines 683–718). On cancellation, any results from requests processed before cancellation are available. The terminal table says partial results might be available on timeout (raw lines 638–640 and 819–829).

Successful and failed requests share one JSONL results file. Inspect each line's HTTP status and match by `id` because the output and processing order are independent of line order. Run dependent requests as separate batches. Use successful results to map the input IDs to created Stripe object IDs for the next batch (raw lines 683–731 and 795–817).

For Connect, create the job with the platform credentials and set a connected account ID in each affected row's `context`. Rows without it run as the platform, and the same file may contain both contexts (raw lines 831–855).

## Related Pages

- [[stripe-batch-jobs]] — Batch Job lifecycle and inputs.
- [[source-stripe-batch-api]] — Overview and time limits.
- [[source-stripe-batch-api-best-practices]] — Validation and troubleshooting.
- [[source-stripe-api-v2-overview]] — API v2 reference and version context.
- [[stripe-event-destinations]] — Core v2 event delivery.

- [[raw/stripe-batch-api-supported-endpoints-2026-11-07]] — Separate November Batch Jobs supported endpoint and method list.

## Related raw API references

- [[raw/stripe-batch-api-supported-endpoints-2026-11-07|Supported endpoint list]]

## Raw Sources

- [[raw/stripe-batch-api-create-2026-12-29|December 29, 2026 · Running a batch job]]

- [[raw/stripe-changelog-dahlia-2026-06-24-batch-job-v2-remove-rate-limit-parameter-2026-11-07|June 2026 Batch Job maximum_rps removal changelog]]
- [[raw/stripe-batch-api-create-2026-11-07|Stripe guide captured November 7, 2026]]
