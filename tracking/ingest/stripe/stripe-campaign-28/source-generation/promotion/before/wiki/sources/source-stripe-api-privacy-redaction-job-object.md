---
title: "Stripe — The Redaction Job object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/privacy/redaction-job/object"
raw_files:
  - "stripe-api-privacy-redaction-job-object-2026-11-07.md"
tags: [stripe, api-v1, privacy, redaction-jobs, validation]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. The job has its own ID, object discriminator `privacy.redaction_job`, creation timestamp, and `livemode`. The nullable `objects` field describes the objects to redact and is omitted by default. Request it with `expand` (lines 20–35).

## Job status

| Status | Meaning |
| --- | --- |
| `created` | Newly created and will start validation shortly. |
| `validating` | Checking objects for redaction eligibility. |
| `failed` | Validation failed. Inspect the validation errors. |
| `ready` | Ready to run or cancel. |
| `redacting` | Running and redacting the specified objects. |
| `succeeded` | Complete. The job’s objects are redacted. |
| `canceling` | Cancellation is in progress. No objects will be redacted. |
| `canceled` | Cancellation is complete. No objects are redacted. |

These definitions are at lines 37–62. The illustrated live-mode object shows `validating` and `validation_behavior: error` (lines 9–18).

## Validation results

The nullable `validation_behavior` defaults to `error`. It reports errors for objects that cannot be redacted and requires resolving all of them before the job can run. `fix` attempts to fix errors automatically, with remaining issues still requiring resolution. Nullable `validation_errors` contains the first 10 errors for the current attempt. Use the [validation errors list endpoint](https://docs.stripe.com/api/privacy/redaction-job-validation-error/list) to paginate through the full list (lines 64–74).

See [[stripe-privacy-redaction-jobs|Privacy Redaction Jobs]], the [[source-stripe-api-privacy-redaction-job|API family]], and the [[source-stripe-api-privacy-redaction-job-validation-error-object|Validation Error object]]. [[source-stripe-api-identity-verification-sessions-redact|Identity VerificationSession redaction]] describes a separate resource.

- [[raw/stripe-changelog-dahlia-2026-04-22-redaction-job-validation-errors-property-2026-11-07]] — 2026-04-22.preview reference. Dated preview Privacy Redaction Job validation errors and list wrapper.

## Raw Sources

- [[raw/stripe-api-privacy-redaction-job-object-2026-11-07|The Redaction Job object, captured 2026-11-07]]
