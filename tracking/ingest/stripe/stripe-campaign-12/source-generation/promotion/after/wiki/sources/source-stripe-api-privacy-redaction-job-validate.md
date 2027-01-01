---
title: "Stripe — Validate a redaction job"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/privacy/redaction-job/validate"
raw_files:
  - "stripe-api-privacy-redaction-job-validate-2026-11-07.md"
tags: [stripe, api-v1, privacy, redaction-jobs, validation]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/privacy/redaction_jobs/{id}/validate` takes a required job ID and starts a new validation attempt on a `failed` job after validation errors are resolved or its `validation_behavior` changes. Validation starts automatically when the job is first created (lines 5–11 and 34–37).

## Validation results

The job moves to `validating`. It becomes `ready` once all configured objects are validated or returns to `failed` if errors prevent it from running (lines 9–11). See the [List validation errors endpoint](https://docs.stripe.com/api/privacy/redaction-job-validation-error/list) and the [[source-stripe-api-privacy-redaction-job-validation-error-object|Validation Error object]] for diagnostics.

Success returns a [[source-stripe-api-privacy-redaction-job-object|Redaction Job object]]. Otherwise, the endpoint returns an error. The live-mode `2026-10-28.endive` illustration returns `validating`, showing an attempt in progress (lines 15–32 and 39–41).

See [[stripe-privacy-redaction-jobs#Validation and errors|Privacy Redaction Jobs validation]], the [[source-stripe-api-privacy-redaction-job|API family]], and [[source-stripe-api-privacy-redaction-job-update|Update]] for changes made before revalidating. [[source-stripe-api-identity-verification-sessions-redact|Identity VerificationSession redaction]] is a separate route.

## Raw Sources

- [[raw/stripe-api-privacy-redaction-job-validate-2026-11-07|Validate a redaction job, captured 2026-11-07]]
