---
title: "Stripe — Redaction Jobs API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/privacy/redaction-job"
raw_files:
  - "stripe-changelog-dahlia-2026-06-24-redaction-property-2026-11-07.md"
  - "stripe-api-privacy-redaction-job-2026-11-07.md"
tags: [stripe, api-v1, privacy, redaction-jobs]
---

## Overview

This [[stripe|Stripe]] API family reference was captured on 2026-11-07. [[stripe-privacy-redaction-jobs|Redaction Jobs]] coordinate the removal of personal information from selected Stripe objects, making those objects permanently inaccessible in the Stripe Dashboard and API (line 37). This is a separate API family from [[source-stripe-api-identity-verification-sessions-redact|Identity VerificationSession redaction]].

- [[source-stripe-api-customers-object#June 2026 preview Customer redaction details]] — 2026-06-24.preview reference. Dated Customer readback and distinct Privacy Redaction Job.

### June 2026 preview resource redaction details

The June 24, 2026 changelog adds a `redaction` hash for inspecting redaction details on these returned objects: Card, Charge, Checkout Session, PaymentIntent, PaymentMethod, SetupIntent, Source and Token, plus Issuing Authorization, Card, Cardholder, Dispute and Transaction. The REST row lists the same thirteen object surfaces, and the language-specific binding rows cover the corresponding objects. Direct REST upgrade uses `Stripe-Version: 2026-06-24.preview` (changelog raw lines 9–21, 23–63 and 67–74).

The note leaves the hash’s child fields, presence and visibility rules unspecified. The object-level addition gives no job eligibility list, write action, cross-object effect, status transition or evidence of completed redaction. Use the job routes below for the separate operation contract. See [[stripe-privacy-redaction-jobs#Related routes|Redaction Job related routes]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]].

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

- [[raw/stripe-changelog-dahlia-2026-06-24-redaction-property-2026-11-07|June 2026 preview resource redaction details changelog]]
- [[raw/stripe-api-privacy-redaction-job-2026-11-07|Redaction Jobs, captured 2026-11-07]]
