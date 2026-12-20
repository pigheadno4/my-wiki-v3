---
title: "Stripe — The Redaction Job Validation Error object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/privacy/redaction-job-validation-error/object"
raw_files:
  - "stripe-api-privacy-redaction-job-validation-error-object-2026-11-07.md"
tags: [stripe, api-v1, privacy, redaction-jobs, validation]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. The object type is `privacy.redaction_job_validation_error`. It carries its own ID, a reason `code`, and a human-readable `message`. When the error concerns a specific object, the nullable `erroring_object` carries its ID and type (lines 22–31 and 48–52).

## Validation codes and actions

| Code | Meaning and documented action |
| --- | --- |
| `invalid_cascading_source` | A related object’s state prevents redaction. Consult `message`. |
| `invalid_file_purpose` | A related file cannot be redacted. Consult `message`. |
| `invalid_state` | The object’s own state prevents redaction. Consult `message`. |
| `locked_by_other_job` | Another redaction job uses the object. Cancel the other job. |
| `too_many_objects` | Cancel this job and create a new one with fewer object IDs. Contact support if the error persists. |

Lines 30–46 define these codes and give the cancel targets. The example gives `invalid_state` for an unfinalized PaymentIntent and suggests confirmation or cancellation in that fixture (lines 9–20). The capture provides no numeric object limit or HTTP status mapping for these codes.

See [[stripe-privacy-redaction-jobs|Privacy Redaction Jobs]], the [[source-stripe-api-privacy-redaction-job-validate|Validate operation]], and the [validation error collection](https://docs.stripe.com/api/privacy/redaction-job-validation-error). [[source-stripe-api-errors|Stripe API errors]] covers general API error responses.

## Raw Sources

- [[raw/stripe-api-privacy-redaction-job-validation-error-object-2026-11-07|The Redaction Job Validation Error object, captured 2026-11-07]]
