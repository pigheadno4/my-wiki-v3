---
title: "Stripe — Complete a redaction job"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/privacy/redaction/example"
raw_files:
  - "stripe-privacy-redaction-example-2026-11-07.md"
tags: [stripe, privacy-redaction-jobs]
---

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

- [[raw/stripe-privacy-redaction-example-2026-11-07|privacy/redaction/example · 2026-11-07]]
