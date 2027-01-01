---
title: "Stripe — Cancel a redaction job"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/privacy/redaction-job/cancel"
raw_files:
  - "stripe-api-privacy-redaction-job-cancel-2026-11-07.md"
tags: [stripe, api-v1, privacy, redaction-jobs]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/privacy/redaction_jobs/{id}/cancel` takes a required job ID and accepts a job in `ready` or `failed`. Cancellation abandons that job’s attempt to redact its configured objects. A canceled job cannot be used again (lines 5–16 and 32–35).

## Response

Success returns a [[source-stripe-api-privacy-redaction-job-object|Redaction Job object]]. Otherwise, the endpoint returns an error. The `2026-10-28.endive` illustration returns `status: canceling` and `livemode: true`. That response illustrates cancellation in progress (lines 13–29 and 37–39).

See the [[source-stripe-api-privacy-redaction-job|Redaction Jobs API family]] and the [[stripe-privacy-redaction-jobs#Job lifecycle|Privacy Redaction Jobs lifecycle]]. [[source-stripe-api-identity-verification-sessions-redact|Identity VerificationSession redaction]] is a separate route.

## Raw Sources

- [[raw/stripe-api-privacy-redaction-job-cancel-2026-11-07|Cancel a redaction job, captured 2026-11-07]]
