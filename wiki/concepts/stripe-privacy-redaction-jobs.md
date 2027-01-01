---
title: "Stripe Privacy Redaction Jobs"
type: concept
category: technology
tags: [stripe, privacy, data-redaction, job-status, validation]
---

## Overview

Stripe Privacy Redaction Jobs coordinate redaction of personal information from selected Stripe objects. The November 2026 API describes validation before redaction and tracks each job's outcome. Stripe Identity VerificationSession redaction has a separate API and lifecycle. See [[stripe]] and [[source-stripe-api-identity-verification-sessions-redact]].

The earlier [[source-stripe-api-privacy-redaction-job|Redaction Jobs API overview]] described permanent loss of access to selected objects. The [[source-stripe-privacy-redaction-example#December 29, 2026 · Complete a redaction job|December 29 sandbox example]] returns a deleted Customer and shows amounts and identifiers on a related PaymentIntent with a redacted description. The example concerns personal data and does not establish field visibility for every object.

## Job lifecycle

The [[source-stripe-privacy-redaction#December 29, 2026 · Redact personal data|December 29 public preview guide]] permits Run only from `ready`. Correct validation errors and revalidate a `failed` job, or cancel it. Review the proposed automatic fixes before running.

- [[source-stripe-api-privacy-redaction-job-cancel|Cancel]] accepts `ready` or `failed`, abandons the attempt to redact the configured objects, and prevents reuse once the job is canceled. The example returns `canceling`.
- The [[source-stripe-api-privacy-redaction-job-object|Redaction Job object]] distinguishes `failed` (validation failed), `redacting` (running), and `succeeded` (complete, with the job’s objects redacted).
- [[source-stripe-api-privacy-redaction-job-run|Run]] starts irreversible asynchronous redaction from `ready`. The job moves to `redacting` and reaches `succeeded` once all configured objects are redacted. With `validation_behavior=fix`, automatic fixes are applied during Run.

- [[raw/stripe-api-privacy-redaction-job-list-2026-11-07]] — List redaction jobs by status. The object lists `succeeded`; one List fixture uses `success`.

- [[raw/stripe-api-privacy-redaction-job-retrieve-2026-11-07]] — Retrieve a Redaction Job by ID and inspect the status shown in the dated example.

## Validation and errors

- The [[source-stripe-api-privacy-redaction-job-validation-error-object|Validation Error object]] distinguishes an object’s own state from a related object’s state. For `locked_by_other_job`, cancel the other job. For `too_many_objects`, cancel this job and create a new one with fewer IDs.
- [[source-stripe-api-privacy-redaction-job-create|Create]] starts validation of the required root objects and related objects. The default `error` behavior requires resolving all validation errors before Run. `fix` attempts automatic repair, and remaining errors still require resolution before the job can run.
- The [[source-stripe-api-privacy-redaction-job-object|Redaction Job object]] exposes the first 10 errors for the current validation attempt in `validation_errors`. Use the validation errors list endpoint for the full paginated list.
- [[source-stripe-api-privacy-redaction-job-update|Update]] changes the job without running or canceling it. For a `failed` job, apply the changes and then call [[source-stripe-api-privacy-redaction-job-validate|Validate]] explicitly to restart validation.
- [[source-stripe-api-privacy-redaction-job-validate|Validate]] restarts eligibility checks from `failed` after errors are resolved or the validation behavior changes. The job moves to `validating`, then reaches `ready` once all configured objects validate or returns to `failed` if errors prevent Run.

- [[raw/stripe-api-privacy-redaction-job-validation-error-list-2026-11-07]] — Paginate the errors from validation. The dated example includes an invalid-state failure.

- [[raw/stripe-api-privacy-redaction-job-validation-error-2026-11-07]] — Validation Error family and its separate error listing route.

- [[source-stripe-api-privacy-redaction-job-validation-error-object#May 2025 redaction validation error object preview|May 2025 redaction validation error object preview]] — See the May 2025 redaction validation error object preview for the historical map-to-object transition and its two documented members.

## Related routes

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-privacy-deletion-requests|deletion guide]] stated a 90-day wait for transactions (L25). The [[source-stripe-privacy-redaction|public-preview Redaction Jobs guide]] gave 90 days from creation for most transactions, with immediate eligibility for failed and sandbox transactions and eligibility after refund completion for refunded transactions (L118–126). The [[source-stripe-privacy-redaction-integration|private-preview individual redaction guide]] described a 90-day dispute window (L146). The captures do not establish which rule takes precedence.

- [[source-stripe-privacy-deletion-requests]] — Business guide to choosing redaction or deletion for customer requests, checking eligibility, and handling invoices.
- [[source-stripe-privacy-redaction]] — November 2026 public-preview guide to redaction roots, cascading effects, automatic fixes, transaction waiting periods and irreversible consequences.

> [!warning] Contradiction
> The API overview described redacted objects as permanently inaccessible, while the guide said the Dashboard and API could still show placeholders on inoperable objects. See [[source-stripe-privacy-redaction]].

- [[source-stripe-privacy-redaction-integration]] — November 2026 private preview integration guide for individual resource redaction, transaction eligibility and Customer deletion.

> [!warning] Contradiction
> The individual redaction guide retained masked API and Dashboard access, while the Redaction Jobs API described permanent object inaccessibility. The relationship between the workflows was unspecified. See [[source-stripe-privacy-redaction-integration]].

- [[source-stripe-privacy-redaction-example]] — Sandbox walkthrough of Customer redaction, recovery from an incomplete PaymentIntent, overlapping jobs and post-redaction API responses.

> [!warning] Contradiction
> The API overview’s broad inaccessibility claim needs qualification. The sandbox example returned a deleted Customer and a related PaymentIntent with a redacted description but visible amounts and identifiers. See [[source-stripe-privacy-redaction-example]].

- [[source-stripe-api-privacy-redaction-job|Redaction Jobs API]] lists Create, Update, Retrieve, List, Cancel, Run and Validate.

## December 2026 documentation

- [[source-stripe-privacy-redaction-example#December 29, 2026 · Complete a redaction job|Complete a redaction job]] — Stripe sandbox guide to Customer redaction, incomplete PaymentIntent recovery, webhook tracking and overlapping job cancellation.
- [[source-stripe-privacy-redaction#December 29, 2026 · Redact personal data|Redact personal data]] — December 2026 public-preview Redaction Jobs guide covering validation retries, Run and Cancel eligibility, and irreversible transaction effects.
