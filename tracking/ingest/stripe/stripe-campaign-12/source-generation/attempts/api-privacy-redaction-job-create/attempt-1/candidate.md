---
title: "Stripe — Create a redaction job"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/privacy/redaction-job/create"
raw_files:
  - "stripe-api-privacy-redaction-job-create-2026-11-07.md"
tags: [stripe, api-v1, privacy, redaction-jobs, validation]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/privacy/redaction_jobs` creates a [[source-stripe-api-privacy-redaction-job-object|Redaction Job]] and starts validation. The required `objects` parameter supplies root objects. Validation covers those roots and related objects (lines 5–7 and 32–35).

## Validation behavior

- `validation_behavior=error` is the default. The job generates a validation error for each object that cannot be redacted. All errors must be resolved before the job can run.
- `validation_behavior=fix` attempts to correct validation errors where possible. Any objects it cannot fix automatically still require resolution before the job can run.

The operation returns the newly created job. The `2026-10-28.endive` example supplies a Customer root with `objects[customers][]` and `validation_behavior=error`. Its response shows `status: validating` and `livemode: true` (lines 11–29 and 37–48).

See the [[source-stripe-api-privacy-redaction-job|Redaction Jobs API family]], [[source-stripe-api-privacy-redaction-job-run|Run operation]], and [[stripe-privacy-redaction-jobs#Validation and errors|Privacy Redaction Jobs validation]].

## Raw Sources

- [[raw/stripe-api-privacy-redaction-job-create-2026-11-07|Create a redaction job, captured 2026-11-07]]
