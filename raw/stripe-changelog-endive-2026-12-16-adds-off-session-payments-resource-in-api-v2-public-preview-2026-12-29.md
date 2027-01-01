<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/adds-off-session-payments-resource-in-api-v2-public-preview -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the Off Session Payments v2 API

## What’s new

Introduces the [OffSessionPayments API](https://docs.stripe.com/api/v2/payments/off-session-payments/object.md?api-version=2026-12-16.preview) for collecting payments from customers outside of an active checkout flow.

The Off Session Payments API includes endpoints to create and manage an `OffSessionPayment` object throughout its lifecycle. You can track the lifecycle of each payment with thin events delivered through an [event destination](https://docs.stripe.com/events/how-events-work.md).

The Off Session Payments API supports automatic retries of failed payments. It also supports [items](https://docs.stripe.com/api/v2/payments/off-session-payments/object.md?api-version=2026-12-16.preview#v2_off_session_payment_object-items), enabling you to integrate directly with the Stripe [product catalog](https://docs.stripe.com/products-prices/manage-prices.md) for features such as automatic tax.

For more details, see the [Off Session Payments guide](https://docs.stripe.com/payments/off-session-payments.md).

## Impact

We recommend the [Checkout Sessions API](https://docs.stripe.com/payments/checkout.md) for on-session payments and the Off Session Payments API for recurring and unscheduled off-session payments. [Save a customer’s payment method with Checkout Sessions](https://docs.stripe.com/payments/checkout/save-and-reuse.md), then use Off Session Payments to charge it when the customer isn’t present.

If you currently create off-session payments with the Payment Intents API and [off_session](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-12-16.preview#create_payment_intent-off_session) set to `true`, we recommend [migrating those payments to Off Session Payments](https://docs.stripe.com/payments/off-session-payments/migrate-from-payment-intents.md). You can keep your existing payment method collection and setup flow. See the [Off Session Payments guide](https://docs.stripe.com/payments/off-session-payments.md) for integration instructions.

## Changes

#### REST API

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.Payments.OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

| Endpoints | Change | Resource |
| --- | --- | --- |
| `cancel`, `create`, `list`, `pause`, `resume`, `retrieve`, `update` | Added | [V2.Payments.OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

|  | Change | Event types |
| --- | --- | --- |
|  | Added | [v2.payments.off_session_payment.attempt_failed](/api/v2/core/events/event-types?api-version=2026-12-16.preview#v2_event_types-v2.payments.off_session_payment.attempt_failed), [v2.payments.off_session_payment.attempt_started](/api/v2/core/events/event-types?api-version=2026-12-16.preview#v2_event_types-v2.payments.off_session_payment.attempt_started), [v2.payments.off_session_payment.canceled](/api/v2/core/events/event-types?api-version=2026-12-16.preview#v2_event_types-v2.payments.off_session_payment.canceled), [v2.payments.off_session_payment.created](/api/v2/core/events/event-types?api-version=2026-12-16.preview#v2_event_types-v2.payments.off_session_payment.created), [v2.payments.off_session_payment.failed](/api/v2/core/events/event-types?api-version=2026-12-16.preview#v2_event_types-v2.payments.off_session_payment.failed), [v2.payments.off_session_payment.paused](/api/v2/core/events/event-types?api-version=2026-12-16.preview#v2_event_types-v2.payments.off_session_payment.paused), [v2.payments.off_session_payment.resumed](/api/v2/core/events/event-types?api-version=2026-12-16.preview#v2_event_types-v2.payments.off_session_payment.resumed), [v2.payments.off_session_payment.succeeded](/api/v2/core/events/event-types?api-version=2026-12-16.preview#v2_event_types-v2.payments.off_session_payment.succeeded) |

#### Ruby

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2::Payments::OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `cancel`, `create`, `list`, `pause`, `resume`, `retrieve`, `update` | Added | [V2::Payments::OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2PaymentsOffSessionPaymentAttemptFailedEvent`, `V2PaymentsOffSessionPaymentAttemptStartedEvent`, `V2PaymentsOffSessionPaymentCanceledEvent`, `V2PaymentsOffSessionPaymentCreatedEvent`, `V2PaymentsOffSessionPaymentFailedEvent`, `V2PaymentsOffSessionPaymentPausedEvent`, `V2PaymentsOffSessionPaymentResumedEvent`, `V2PaymentsOffSessionPaymentSucceededEvent` | Added | `V2::Payments::OffSessionPayment` |

#### Python

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [v2.payments.OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `cancel`, `create`, `list`, `modify`, `pause`, `resume`, `retrieve` | Added | [v2.payments.OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2PaymentsOffSessionPaymentAttemptFailedEvent`, `V2PaymentsOffSessionPaymentAttemptStartedEvent`, `V2PaymentsOffSessionPaymentCanceledEvent`, `V2PaymentsOffSessionPaymentCreatedEvent`, `V2PaymentsOffSessionPaymentFailedEvent`, `V2PaymentsOffSessionPaymentPausedEvent`, `V2PaymentsOffSessionPaymentResumedEvent`, `V2PaymentsOffSessionPaymentSucceededEvent` | Added | `v2.payments.OffSessionPayment` |

#### PHP

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.Payments.OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `all`, `cancel`, `create`, `pause`, `resume`, `retrieve`, `update` | Added | [V2.Payments.OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2PaymentsOffSessionPaymentAttemptFailedEvent`, `V2PaymentsOffSessionPaymentAttemptStartedEvent`, `V2PaymentsOffSessionPaymentCanceledEvent`, `V2PaymentsOffSessionPaymentCreatedEvent`, `V2PaymentsOffSessionPaymentFailedEvent`, `V2PaymentsOffSessionPaymentPausedEvent`, `V2PaymentsOffSessionPaymentResumedEvent`, `V2PaymentsOffSessionPaymentSucceededEvent` | Added | `V2.Payments.OffSessionPayment` |

#### Java

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [v2.payments.OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `cancel`, `create`, `list`, `pause`, `resume`, `retrieve`, `update` | Added | [v2.payments.OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2PaymentsOffSessionPaymentAttemptFailedEvent`, `V2PaymentsOffSessionPaymentAttemptStartedEvent`, `V2PaymentsOffSessionPaymentCanceledEvent`, `V2PaymentsOffSessionPaymentCreatedEvent`, `V2PaymentsOffSessionPaymentFailedEvent`, `V2PaymentsOffSessionPaymentPausedEvent`, `V2PaymentsOffSessionPaymentResumedEvent`, `V2PaymentsOffSessionPaymentSucceededEvent` | Added | `v2.payments.OffSessionPayment` |

#### Node.js

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.Payments.OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `cancel`, `create`, `list`, `pause`, `resume`, `retrieve`, `update` | Added | [V2.Payments.OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2PaymentsOffSessionPaymentAttemptFailedEvent`, `V2PaymentsOffSessionPaymentAttemptStartedEvent`, `V2PaymentsOffSessionPaymentCanceledEvent`, `V2PaymentsOffSessionPaymentCreatedEvent`, `V2PaymentsOffSessionPaymentFailedEvent`, `V2PaymentsOffSessionPaymentPausedEvent`, `V2PaymentsOffSessionPaymentResumedEvent`, `V2PaymentsOffSessionPaymentSucceededEvent` | Added | `V2.Payments.OffSessionPayment` |

#### Go

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2PaymentsOffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `Cancel`, `Get`, `List`, `New`, `Pause`, `Resume`, `Update` | Added | [V2PaymentsOffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2PaymentsOffSessionPaymentAttemptFailedEvent`, `V2PaymentsOffSessionPaymentAttemptStartedEvent`, `V2PaymentsOffSessionPaymentCanceledEvent`, `V2PaymentsOffSessionPaymentCreatedEvent`, `V2PaymentsOffSessionPaymentFailedEvent`, `V2PaymentsOffSessionPaymentPausedEvent`, `V2PaymentsOffSessionPaymentResumedEvent`, `V2PaymentsOffSessionPaymentSucceededEvent` | Added | `V2PaymentsOffSessionPayment` |

#### .NET

|  | Change | Resource |
| --- | --- | --- |
|  | Added | [V2.Payments.OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

| Methods | Change | Resource |
| --- | --- | --- |
| `Cancel`, `Create`, `Get`, `List`, `Pause`, `Resume`, `Update` | Added | [V2.Payments.OffSessionPayment](/api/v2/payments/off-session-payments/object?api-version=2026-12-16.preview#v2_off_session_payment_object) |

|  | Change | Event type |
| --- | --- | --- |
| `V2PaymentsOffSessionPaymentAttemptFailedEvent`, `V2PaymentsOffSessionPaymentAttemptStartedEvent`, `V2PaymentsOffSessionPaymentCanceledEvent`, `V2PaymentsOffSessionPaymentCreatedEvent`, `V2PaymentsOffSessionPaymentFailedEvent`, `V2PaymentsOffSessionPaymentPausedEvent`, `V2PaymentsOffSessionPaymentResumedEvent`, `V2PaymentsOffSessionPaymentSucceededEvent` | Added | `V2.Payments.OffSessionPayment` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.1.0-beta.2](https://github.com/stripe/stripe-ruby/releases/tag/v22.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.3.0b2](https://github.com/stripe/stripe-python/releases/tag/v17.3.0b2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.1.0-beta.2](https://github.com/stripe/stripe-php/releases/tag/v24.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.1.0-beta.2](https://github.com/stripe/stripe-java/releases/tag/v35.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.5.0-beta.2](https://github.com/stripe/stripe-node/releases/tag/v23.5.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.4.0-beta.2](https://github.com/stripe/stripe-go/releases/tag/v87.4.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.4.0-beta.2](https://github.com/stripe/stripe-dotnet/releases/tag/v53.4.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds balance transaction references to payment records](https://docs.stripe.com/changelog/endive/2026-12-16/balance-transactions-on-payment-records.md)
- [Adds support for account funding transactions on PaymentIntents](https://docs.stripe.com/changelog/endive/2026-12-16/account-funding-transactions-on-payment-intents.md)
- [Adds PaymentRecord support to Refunds](https://docs.stripe.com/changelog/endive/2026-12-16/adds-payment-record-support-for-refunds-in-public-preview.md)
- [Adds external network token support for card payments](https://docs.stripe.com/changelog/endive/2026-12-16/opens-external-network-token-support-for-card-payments-to-public-preview.md)
- [Adds failure details to payment records and payment attempt records](https://docs.stripe.com/changelog/endive/2026-12-16/payment-record-failure-details.md)
