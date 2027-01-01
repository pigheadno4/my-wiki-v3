---
title: "Stripe — Complete a redaction job"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/privacy/redaction/example"
raw_files:
  - "stripe-privacy-redaction-example-2026-12-29.md"
  - "stripe-privacy-redaction-example-2026-11-07.md"
tags: [stripe, privacy-redaction-jobs]
---

## December 29, 2026 · Complete a redaction job

Stripe’s sandbox walkthrough shows how to remove access to a test customer’s personal data in the API and Dashboard. It covers recovery from an incomplete `PaymentIntent`, redaction execution and confirmation of completion.

- Supply up to 10 object identifiers per new job. Stripe discovers related objects automatically for a `Customer`. With the default `validation_behavior=error`, the incomplete `PaymentIntent` causes `invalid_state`. Confirm or cancel it manually, or select `fix` if there is no business reason to retain the data. Revalidate until `ready`, then run the job. With `validation_behavior=fix`, running applies destructive fixes. The example progresses through `redacting` to `succeeded`.
- Cancel after validation and before redaction to abandon changes. Direct or indirect overlap blocks later jobs. Wait for the holding job to reach `canceled` before creating another overlapping job or revalidating a blocked job.

> [!warning] Contradiction
> The earlier Redaction Jobs API overview described selected objects as permanently inaccessible in the Dashboard and API. The December 29 sandbox example shows a `Customer` with `deleted: true` and a related `PaymentIntent` with visible amounts and identifiers but a `[redacted]` description. These responses establish neither general field visibility nor successful payment execution. (L9, L231–274)

On November 7, 2026, the guide described status-change webhooks and said canceling the holding job released overlapping objects (L71–85, L266–277). On December 29, 2026, it lists five webhook events covering creation, readiness, validation failure, completion and cancellation, and explicitly directs readers to verify `canceled` before creating an overlapping job or revalidating a blocked one (L71–96, L276–287). The `PaymentIntent` creation example now uses top-level `amount`, `currency`, `customer` and `description` instead of nesting them under `objects` (both dates L32–39). The 10-identifier limit, explicit revalidation and destructive fixes applied at run time when `fix` is selected remain unchanged (November 7 L22–24, L148–190 and December 29 L22–24, L158–200).

Evidence — [[raw/stripe-privacy-redaction-example-2026-12-29|Complete a redaction job, December 29]] · L22–38 for sandbox setup and limits, L71–96 for webhook events and status retrieval, L98–127 for `invalid_state`, L129–226 for validation behavior, revalidation and execution, L231–274 for returned objects and L276–287 for cancellation and retries.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 sandbox guide demonstrated how to redact a test customer’s personal data, recover from a validation failure caused by an incomplete PaymentIntent, and inspect the resulting API responses.

## Key takeaways and detail locators

- Creating a job started eligibility checks. For a Customer, the job discovered related objects such as PaymentIntents, Charges and PaymentMethods without requiring their IDs. Each new job accepted up to 10 explicitly supplied object identifiers. (L13–28)
- The example left a PaymentIntent unconfirmed. With the default `validation_behavior=error`, the job reached `failed`. The validation errors endpoint identified the PaymentIntent with `invalid_state`. The guide offered manual confirmation or cancellation through the API or Dashboard, or automatic fixes where there was no business reason to retain the customer’s data. (L30–43, L63–69, L82–117)
- Switching to `fix` changed only the configuration. The job remained `failed` until explicitly revalidated. In this example, revalidation cleared the error and the job reached `ready`. Other errors still needed resolution. **Run applied the destructive fix.** The example then showed `redacting` followed by `succeeded`. Status changes could be tracked through webhooks or job retrieval. (L73–84, L121–148, L150–218)
- Only one job could process an object at a time. Later jobs encountered errors even when they included the same object indirectly. Canceling the blocking job after validation and before redaction abandoned its changes and released the object. The completed example job could no longer be canceled. (L266–277)

> [!warning] Contradiction
> The Redaction Jobs API overview described selected objects as permanently inaccessible through the Dashboard and API. The sandbox guide described loss of access to personal data. Its Customer response showed `deleted: true`, while the related PaymentIntent response still showed amounts and identifiers with the description replaced by `[redacted]`. These dated responses establish neither general field visibility nor successful payment execution. (L9, L221–264)

## Related

- [[stripe]]
- [[stripe-privacy-redaction-jobs]]

## Raw Sources

- [[raw/stripe-privacy-redaction-example-2026-12-29|December 29, 2026 · Complete a redaction job]]

- [[raw/stripe-privacy-redaction-example-2026-11-07|privacy/redaction/example · 2026-11-07]]
