<!-- Source URL: https://docs.stripe.com/privacy/redaction -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Redact personal data

Remove system access to personal data on objects.

You can use redaction jobs to remove your users’ data from your Dashboard and API for consumer data deletion requests. Use it to redact objects containing personal data, such as their customer’s name and address. Redacting an object also redacts its related objects such as events and request logs. This feature allows you to create processes to facilitate customer deletion requests

Redaction Jobs is in [public preview](https://docs.stripe.com/release-phases.md).

Sign in to request access

## Overview

Follow these steps to redact data from your Dashboard and API.

1. Create a redaction job using the object identifiers containing the personal data you want to redact.
2. Validate and resolve any validation errors before continuing.
3. After the job passes validation, run (or cancel) the job to redact the objects.

You can redact *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes) and *live mode* (Use this mode when you're ready to launch your app in production. Live mode processes real payments) objects. Verify your integration in a sandbox before using live mode.

We recommend following the guide to complete [your first redaction job](https://docs.stripe.com/privacy/redaction/example.md).

Guest customer redaction is supported [upon request](https://docs.stripe.com/privacy/redaction.md#redacting-guest-customers).

> #### Redaction is irreversible
> 
> You can’t update or reuse redacted objects. Treat redacted objects as inoperable. When accessing them using the Dashboard or API, you’ll see `[redacted]` or similar placeholders in place of the values that previously contained personal data.
> 
> This also means redacting objects removes the optionality for future actions. [Redacted transactions](https://docs.stripe.com/privacy/redaction.md#redacting-transactions) are automatically lost in a dispute, and you can’t refund them.

## Create a redaction job

First, identify which Stripe objects to redact. The most common use case is to redact a *Customer* (Customer objects and some v2 Account objects represent customers of your business. They let you reuse payment methods and track multiple payments) object.

Redacting an object also redacts all of its related objects. For example if you redact using a `Customer` object, that customer’s related data is also redacted. If you want to redact a smaller set of objects, you can choose a different object as the root. The following are all of the supported objects:

- [Customers](https://docs.stripe.com/api/customers/object.md)
- [Payment Intents](https://docs.stripe.com/api/payment_intents/object.md)
- [Checkout Sessions](https://docs.stripe.com/api/checkout/sessions/object.md)
- [Setup Intents](https://docs.stripe.com/api/setup_intents/object.md)
- [Issuing Cards](https://docs.stripe.com/api/issuing/cards/object.md)
- [Fraud Value List Items](https://docs.stripe.com/api/radar/value_list_items/object.md)
- [Identity Verification Sessions](https://docs.stripe.com/api/identity/verification_sessions/object.md)
- [Charges](https://docs.stripe.com/api/charges/create.md)

When a redaction job reaches related payment methods, it supports all local payment methods except vault and forward payment methods, such as Adyen Pay.

Use [Create a redaction job](https://docs.stripe.com/api/privacy/redaction-job/create.md) to configure and create a new job. Creating a job doesn’t immediately redact data. First, a validation check evaluates all the related objects to see whether the job can redact the objects.

## Validate and resolve any validation errors

After creating a job, it starts validating. The `validation_behavior` determines how the job validates the objects. It also changes how the job redacts objects if you run the job later:

- `error` is the default. The job generates a validation error for every object that you can’t redact. If you have any errors, you need to resolve all of them before the job can run.
- `fix` attempts to fix validation errors whenever possible. The fixes on the objects apply when you run the job. Some objects can’t be fixed automatically and you need to resolve them before the job can run.

You can configure a job’s validation behavior when [creating a new one](https://docs.stripe.com/api/privacy/redaction-job/create.md#create_privacy_redaction_job-validation_behavior) or [updating an existing one](https://docs.stripe.com/api/privacy/redaction-job/update.md#update_privacy_redaction_job-validation_behavior).

We might need you to finalize an object’s usage or wait for risk periods to end. For example, you can redact `PaymentIntent` objects when they’re in a `succeeded` or `canceled` state. Similarly, charges and other transactions must be in a terminal state before they can be redacted.

A job with error validation behavior fails and returns the error. A job with fix validation behavior applies a fix when the job runs. You can [view the list of fix validation behavior](https://docs.stripe.com/privacy/redaction.md#fix-validation-behaviors) for all objects. In the PaymentIntent example, running a redaction job with fix validation behavior cancels the object.

You can use [List all validation errors](https://docs.stripe.com/api/privacy/redaction-job-validation-error/list.md) to view the validation errors of a job, like the following:

```curl
curl https://api.stripe.com/v1/privacy/redaction_jobs/prj_xxx/validation_errors \
  -u "<<YOUR_SECRET_KEY>>:"
```

```json
{
  "object": "list",
  "data": [
    {
      "id": "prjve_123",
      "object": "privacy.redaction_job_validation_error",
      "code": "invalid_state",
      "erroring_object": {
        "id": "pi_123",
        "object_type": "payment_intent"
      },
      "message": "PaymentIntent isn't finalized. Confirm or cancel the payment intent."
    }
  ],
  "has_more": false,
  "url": "/v1/privacy/redaction_jobs/:job/validation_errors"
}
```

## Run or cancel a redaction job

After validation is complete, the job moves to a status of `ready` or `failed`.

If the status is `failed`, resolve the validation errors and validate the job again using [validate a redaction job](https://docs.stripe.com/api/privacy/redaction-job/validate.md).

You can [run a redaction job](https://docs.stripe.com/api/privacy/redaction-job/run.md) only when its status is `ready`. You can [cancel a redaction job](https://docs.stripe.com/api/privacy/redaction-job/cancel.md) when its status is `ready` or `failed`.

After you take either action, it’s irreversible and continues until it’s completed.

- You can’t unredact an object after you redact it.
- Canceling a job leaves the objects in their current state and no objects are redacted. To redact the same objects again, you can create a new redaction job using the same configuration.

## Fix validation behaviors

The following is a list of fixes that Stripe applies when validation behavior is set to `fix`. The documentation link provides more details on the product behavior.

| Object type | Error | Fix validation behavior action |
| --- | --- | --- |
| Customer | Not deleted | [Delete the Customer](https://docs.stripe.com/api/customers/delete.md) |
| PaymentIntent | Not finalized | [Cancel the PaymentIntent](https://docs.stripe.com/api/payment_intents/cancel.md) |
| PaymentMethod | Payment method is still attached to a Customer | [Detach the Customer from the card](https://docs.stripe.com/api/payment_methods/detach.md) |
| Card | Attempted to redact a card attached to an active customer | [Detach the Customer from the card](https://docs.stripe.com/api/payment_methods/detach.md) |
| Dispute | Dispute isn’t submitted | [Close the dispute](https://docs.stripe.com/api/disputes/close.md). You can’t submit evidence for a dispute after it expires |
| Issuing card | Not finalized | [Close the Issuing card](https://docs.stripe.com/api/issuing/cards/update.md) |
| VerificationSession | VerificationSession is awaiting action | [Cancel the VerificationSession](https://docs.stripe.com/api/identity/verification_sessions/cancel.md) |
| Radar value list item | Not deleted | [Delete the Radar value list item](https://docs.stripe.com/api/radar/value_list_items/delete.md) |

## Redacting transactions

You can redact most transactions 90 days after their creation to help prevent fraud and risk. If you plan to redact a Customer, [delete the Customer](https://docs.stripe.com/api/customers/delete.md) first to prevent new transactions that might delay the redaction.

Some other transactions can be redacted sooner than 90 days:

- Failed transactions: immediately
- Sandbox transactions: immediately
- Refunded transactions: when the refund is complete

### Considerations 

Before you redact any type of transaction, review the following and assess your data minimization strategy:

- You can’t challenge disputes on a redacted transaction. The dispute automatically results as a loss because your account can’t access the relevant data to submit supporting evidence.
- You can’t refund redacted transactions. If your customer requests to redact their data and refund a transaction, first [refund the payment](https://docs.stripe.com/refunds.md), then redact the API object.

## Redacting Setup Intents

Under most circumstances, by following our recommendation for integrating with Setup Intents, you can redact these objects without changing them. Avoid [long-lived, unconfirmed Setup Intents](https://docs.stripe.com/api/setup_intents.md) because the collected payment credentials might not be valid.

## Redacting guest customers

Guest customer redaction is supported on a per-request basis. It’s not available through Stripe’s API or Dashboard. Contact [Support](https://support.stripe.com/contact/login) to request redaction for Guest Customer objects.

## RedactionJob response times and object support

While almost all objects for your Stripe integration path are supported and most jobs process within minutes, some edge cases for complex object configurations might take longer to process.

It can take up to 30 days to asynchronously identify and redact all associated data. During this time, the job’s `status` field is `validating` or `redacting`.

## See also

- [Complete a redaction job](https://docs.stripe.com/privacy/redaction/example.md)
- [Redaction Jobs API reference](https://docs.stripe.com/api/privacy/redaction-job.md)
- [Handling customer deletion requests](https://docs.stripe.com/privacy/deletion-requests.md)
