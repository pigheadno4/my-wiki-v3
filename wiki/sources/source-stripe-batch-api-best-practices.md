---
title: "Stripe Batch Jobs Best Practices"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/batch-api/best-practices"
raw_files:
  - "stripe-batch-api-best-practices-2026-12-29.md"
  - "stripe-batch-api-best-practices-2026-11-07.md"
tags: [stripe, batch-jobs, validation, bulk-operations]
---

## December 29, 2026 · Best practices

Split Stripe Batch Jobs input files at 5 GB or the target endpoint’s line limit, whichever comes first. The default is 2 million lines, but some endpoints allow fewer.

- Set `skip_validation` to `false` when partial processing would cause problems. Test a small batch for resource-state errors and check each result for non-`200` statuses before retrying corrected failures in a new job.
- Select subscriptions carefully for `/v1/subscriptions/:id/migrate`. It also migrates canceled and incomplete subscriptions. An unsupported flexible billing feature returns `400` with `param` set to `billing_mode.type`. A subscription already on flexible billing returns `200` unchanged.

November 7, 2026 described a uniform 2 million-line limit, called `false` the validation default and said inactive or already migrated subscriptions would fail (lines 11, 17, 27, 47–50). December 29, 2026 documents lower endpoint-specific limits, omits the validation default and says migration ignores subscription status and succeeds without changes for subscriptions already on flexible billing (lines 11, 17, 27, 47–49). Both captures retain the 5 GB cap and recommend testing a small batch and checking individual results (lines 17, 23, 31).

Evidence — [[raw/stripe-batch-api-best-practices-2026-12-29|Best practices, December 29]] · Lines 9–31 cover validation, workload limits, testing and retries. Lines 33–49 cover upload expiry and subscription migration outcomes. Lines 65–84 cover upload format, asynchronous validation and processing timeout.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The [[stripe|Stripe]] [[stripe-batch-jobs|Batch Jobs]] best-practices guide captured November 7, 2026 covers input preparation, validation, and partial request failures.

## Plan and validate input

Keep the default `skip_validation=false` when partial processing would cause problems. Stripe checks file format before executing requests. The guide offers skipping validation for already validated input when quicker startup is useful, or for work that can tolerate partial processing. File validation does not cover errors that depend on a resource's state. Verify the required state and run a small batch first, then check its result lines. For example, subscription migration expects an active subscription (raw lines 9–27 and 43–50).

Generate the file before creating the job because the upload URL expires after five minutes. Keep each input within 2 million lines and 5 GB. For large workloads, the guide recommends waiting for each job to finish before creating the next one. For upload, use HTTP `PUT` with `Content-Type: application/jsonlines`. HTTP 200 confirms the upload and file-format validation happens asynchronously. Poll job status for the outcome (raw lines 15–19, 33–41 and 66–81).

## Diagnose and rerun failed lines

A completed job can contain failed requests. Check the `status` of each result line, then correct failed requests and include them in a new job. A job that runs longer than seven days moves to `timeout`, with results from completed requests available (raw lines 29–31 and 83–85).

For troubleshooting endpoint paths, matching `path_params` names, invalid per-line API versions, and file format or duplicate IDs, see raw lines 52–81. With the default validation, file-format errors can move the whole job to `validation_failed`. With validation skipped, malformed lines can fail individually (raw lines 70–81).

## Related Pages

- [[stripe-batch-jobs]] — Batch job lifecycle and input constraints.
- [[source-stripe-batch-api]] — Batch Jobs overview.
- [[source-stripe-batch-api-create#Upload the input file]] — Upload workflow.
- [[source-stripe-batch-api-create#Download the results]] — Results and per-line status.

## Related raw API references

- [[raw/stripe-batch-api-supported-endpoints-2026-11-07|Supported endpoints reference]]

## Raw Sources

- [[raw/stripe-batch-api-best-practices-2026-12-29|December 29, 2026 · Best practices]]

- [[raw/stripe-batch-api-best-practices-2026-11-07|Stripe guide captured November 7, 2026]]
