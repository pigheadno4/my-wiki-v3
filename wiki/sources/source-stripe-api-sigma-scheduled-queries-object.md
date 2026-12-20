---
title: "Stripe — Sigma Scheduled Query Run object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/sigma/scheduled_queries/object"
raw_files:
  - "stripe-api-sigma-scheduled-queries-object-2026-11-07.md"
tags: [stripe, api-v1, sigma, scheduled-queries, files]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `scheduled_query_run`. For a [[stripe-sigma-scheduled-query-runs|Sigma Scheduled Query Run]], `created` records object creation and `data_load_time` identifies the Stripe data snapshot Sigma used. The object also gives the SQL and title (raw lines 41–53 and 67–74).

## Runs and results

`status=completed` denotes a successful run. The other documented outcomes are `canceled`, `failed` and `timed_out`. The nullable `error` carries failure information and the nullable `file` represents query results. `result_available_until` is the run's deadline for downloading its result (raw lines 55–71).

The test-mode fixture shows a completed run with a CSV result. Its nested File has `expires_at=null` even though the run's `result_available_until` is set. The two fields have separate scopes. The reference supplies no general retention duration or access rule for scheduled results (raw lines 9–39 and 58–71).

## Related Pages

- [[source-stripe-api-sigma-scheduled-queries]] — Run lookup routes and completion webhook.
- [[source-stripe-api-files-object#Contents access and purpose]] — Separate File API access and expiry details.
- [[source-stripe-3ds-sigma-query]] — Sigma query examples for 3DS authentication analysis.

## Raw Sources

- [[raw/stripe-api-sigma-scheduled-queries-object-2026-11-07|Sigma Scheduled Query Run object API, captured 2026-11-07]]
