---
title: "Stripe — Run a redaction job"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/privacy/redaction-job/run"
raw_files:
  - "stripe-api-privacy-redaction-job-run-2026-11-07.md"
tags: [stripe, api-v1, privacy, redaction-jobs]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/privacy/redaction_jobs/{id}/run` accepts a job in `ready` and requires its ID. Running starts asynchronous redaction of the configured objects. The action is irreversible and cannot be canceled once started (lines 5–11 and 34–37).

## Progress and completion

The job moves to `redacting` and becomes `succeeded` once all objects are redacted. For `validation_behavior=fix`, automatic fixes are applied to the objects during Run (lines 9–11).

Success returns a [[source-stripe-api-privacy-redaction-job-object|Redaction Job object]]. Otherwise, the endpoint returns an error. The `2026-10-28.endive` example returns a live-mode job with `status: redacting` and `validation_behavior: error`, illustrating the in-progress state (lines 15–32 and 39–41).

See the [[stripe-privacy-redaction-jobs#Job lifecycle|Privacy Redaction Jobs lifecycle]], the [[source-stripe-api-privacy-redaction-job|API family]], [[source-stripe-api-privacy-redaction-job-validate|Validate]], and [[source-stripe-api-privacy-redaction-job-cancel|Cancel]].

## Raw Sources

- [[raw/stripe-api-privacy-redaction-job-run-2026-11-07|Run a redaction job, captured 2026-11-07]]
