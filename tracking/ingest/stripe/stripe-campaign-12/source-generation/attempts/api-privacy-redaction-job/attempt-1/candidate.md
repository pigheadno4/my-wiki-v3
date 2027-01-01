---
title: "Stripe — Redaction Jobs API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/privacy/redaction-job"
raw_files:
  - "stripe-api-privacy-redaction-job-2026-11-07.md"
tags: [stripe, api-v1, privacy, redaction-jobs]
---

## Overview

This [[stripe|Stripe]] API family reference was captured on 2026-11-07. [[stripe-privacy-redaction-jobs|Redaction Jobs]] coordinate the removal of personal information from selected Stripe objects, making those objects permanently inaccessible in the Stripe Dashboard and API (line 37). This is a separate API family from [[source-stripe-api-identity-verification-sessions-redact|Identity VerificationSession redaction]].

## Routes

| Method and path | Reference |
| --- | --- |
| `POST /v1/privacy/redaction_jobs` | [[source-stripe-api-privacy-redaction-job-create\|Create a redaction job]] |
| `POST /v1/privacy/redaction_jobs/{id}` | [[source-stripe-api-privacy-redaction-job-update\|Update a redaction job]] |
| `GET /v1/privacy/redaction_jobs/{id}` | [Retrieve a redaction job](https://docs.stripe.com/api/privacy/redaction-job/retrieve) |
| `GET /v1/privacy/redaction_jobs` | [List all redaction jobs](https://docs.stripe.com/api/privacy/redaction-job/list) |
| `POST /v1/privacy/redaction_jobs/{id}/cancel` | [[source-stripe-api-privacy-redaction-job-cancel\|Cancel a redaction job]] |
| `POST /v1/privacy/redaction_jobs/{id}/run` | [[source-stripe-api-privacy-redaction-job-run\|Run a redaction job]] |
| `POST /v1/privacy/redaction_jobs/{id}/validate` | [[source-stripe-api-privacy-redaction-job-validate\|Validate a redaction job]] |

The family lists these routes at lines 7–35. See the [[source-stripe-api-privacy-redaction-job-object|Redaction Job object]] for job fields and the [[source-stripe-api-privacy-redaction-job-validation-error-object|Validation Error object]] for validation errors.

## Raw Sources

- [[raw/stripe-api-privacy-redaction-job-2026-11-07|Redaction Jobs, captured 2026-11-07]]
