---
title: "Stripe — Update a redaction job"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/privacy/redaction-job/update"
raw_files:
  - "stripe-api-privacy-redaction-job-update-2026-11-07.md"
tags: [stripe, api-v1, privacy, redaction-jobs, validation]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/privacy/redaction_jobs/{id}` takes a required job ID and updates the job’s properties without running or canceling it. Updating a `failed` job does not automatically restart validation. After applying all changes, call [[source-stripe-api-privacy-redaction-job-validate|Validate]] to start validation again (lines 5–9, 33–36).

## Validation behavior and response

The optional `validation_behavior` defaults to `error`. This reports an error for every object that cannot be redacted and requires resolving all errors before Run. `fix` attempts automatic correction where possible, with remaining issues requiring resolution before Run (lines 38–45).

The endpoint returns the updated [[source-stripe-api-privacy-redaction-job-object|Redaction Job object]]. The `2026-10-28.endive` illustration sends `validation_behavior=error`, while its live-mode response reports `status: failed` and `validation_behavior: fix`. The differing example values leave the update outcome in that fixture unresolved (lines 13–31 and 47–49).

See the [[source-stripe-api-privacy-redaction-job|API family]] and [[stripe-privacy-redaction-jobs#Validation and errors|Privacy Redaction Jobs validation]].

## Raw Sources

- [[raw/stripe-api-privacy-redaction-job-update-2026-11-07|Update a redaction job, captured 2026-11-07]]
