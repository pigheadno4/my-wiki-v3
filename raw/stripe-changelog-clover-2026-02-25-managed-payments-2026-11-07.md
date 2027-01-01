<!-- Source URL: https://docs.stripe.com/changelog/clover/2026-02-25/managed-payments -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Introduces Managed Payments, Stripe's merchant of record solution

## What’s new

Adds the ability to enable [Managed Payments](https://docs.stripe.com/payments/managed-payments.md), Stripe’s merchant of record solution, by setting the [managed_payments](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-02-25.preview#create_checkout_session-managed_payments) parameter when creating a [Checkout Session](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-02-25.preview). To enable Managed Payments, you must accept the [Terms of Service](https://dashboard.stripe.com/settings/managed-payments).

## Impact

Managed Payments allows you to sell your digital products globally while Stripe takes on the responsibility for indirect tax compliance (such as sales taxes, VAT, GST), fraud prevention, customer transaction support, and order management.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `managed_payments` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2026-02-25.preview), [Checkout.Session#create](/api/checkout/sessions/create?api-version=2026-02-25.preview), [PaymentIntent](/api/payment_intents/object?api-version=2026-02-25.preview), [SetupIntent](/api/setup_intents/object?api-version=2026-02-25.preview), [Subscription](/api/subscriptions/object?api-version=2026-02-25.preview) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `managed_payments` | Added | [Checkout::Session](/api/checkout/sessions/object?api-version=2026-02-25.preview), [Checkout::SessionCreateParams](/api/checkout/sessions/create?api-version=2026-02-25.preview), [PaymentIntent](/api/payment_intents/object?api-version=2026-02-25.preview), [SetupIntent](/api/setup_intents/object?api-version=2026-02-25.preview), [Subscription](/api/subscriptions/object?api-version=2026-02-25.preview) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `managed_payments` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2026-02-25.preview), [PaymentIntent](/api/payment_intents/object?api-version=2026-02-25.preview), [SetupIntent](/api/setup_intents/object?api-version=2026-02-25.preview), [Subscription](/api/subscriptions/object?api-version=2026-02-25.preview), [checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2026-02-25.preview) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `managed_payments` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2026-02-25.preview), [Checkout\Session.create().$params](/api/checkout/sessions/create?api-version=2026-02-25.preview), [PaymentIntent](/api/payment_intents/object?api-version=2026-02-25.preview), [SetupIntent](/api/setup_intents/object?api-version=2026-02-25.preview), [Subscription](/api/subscriptions/object?api-version=2026-02-25.preview) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `managedPayments` | Added | [PaymentIntent](/api/payment_intents/object?api-version=2026-02-25.preview), [SetupIntent](/api/setup_intents/object?api-version=2026-02-25.preview), [Subscription](/api/subscriptions/object?api-version=2026-02-25.preview), [checkout.Session](/api/checkout/sessions/object?api-version=2026-02-25.preview), [checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2026-02-25.preview) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `managed_payments` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2026-02-25.preview), [Checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2026-02-25.preview), [PaymentIntent](/api/payment_intents/object?api-version=2026-02-25.preview), [SetupIntent](/api/setup_intents/object?api-version=2026-02-25.preview), [Subscription](/api/subscriptions/object?api-version=2026-02-25.preview) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ManagedPayments` | Added | [CheckoutSession](/api/checkout/sessions/object?api-version=2026-02-25.preview), [CheckoutSessionParams](/api/checkout/sessions/create?api-version=2026-02-25.preview), [PaymentIntent](/api/payment_intents/object?api-version=2026-02-25.preview), [SetupIntent](/api/setup_intents/object?api-version=2026-02-25.preview), [Subscription](/api/subscriptions/object?api-version=2026-02-25.preview) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ManagedPayments` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2026-02-25.preview), [Checkout.SessionCreateOptions](/api/checkout/sessions/create?api-version=2026-02-25.preview), [PaymentIntent](/api/payment_intents/object?api-version=2026-02-25.preview), [SetupIntent](/api/setup_intents/object?api-version=2026-02-25.preview), [Subscription](/api/subscriptions/object?api-version=2026-02-25.preview) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-02-25.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to the latest version.
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
