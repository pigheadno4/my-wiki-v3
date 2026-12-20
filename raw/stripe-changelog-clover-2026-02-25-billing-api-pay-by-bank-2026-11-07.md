<!-- Source URL: https://docs.stripe.com/changelog/clover/2026-02-25/billing-api-pay-by-bank -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Pay by Bank to the Billing API

## What’s new

Adds [Pay by Bank](https://docs.stripe.com/payments/pay-by-bank.md) (`pay_by_bank`) as a supported payment method in the [Billing](https://docs.stripe.com/billing.md) API. You can use Pay by Bank for [invoices](https://docs.stripe.com/api/invoices/object.md?api-version=2026-02-25.clover#invoice_object-payment_settings-payment_method_types), [subscriptions](https://docs.stripe.com/api/subscriptions/object.md?api-version=2026-02-25.clover#subscription_object-payment_settings-payment_method_types), [customers](https://docs.stripe.com/api/customers/object.md?api-version=2026-02-25.clover#customer_object-subscriptions-data-payment_settings-payment_method_types), and [quotes](https://docs.stripe.com/api/quotes.md?api-version=2026-02-25.preview) billing operations.

## Impact

Pay by Bank provides customers with a direct bank transfer option for recurring billing scenarios, reducing payment processing costs and improving payment success rates for certain customer segments.

Adding Pay by Bank into your billing workflows requires no special configuration or feature enablement. Your existing Pay by Bank integrations continue to function without requiring any changes.

## Changes

#### REST API

| Value | Change | Enums |
| --- | --- | --- |
| `pay_by_bank` | Added | [Invoice#update.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [Invoice#create.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [Invoice.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [Subscription#update.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [Subscription#create.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [Subscription.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Value | Change | Enums |
| --- | --- | --- |
| `pay_by_bank` | Added | [InvoiceModifyParamsPaymentSetting](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [InvoiceCreateParamsPaymentSetting](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [Invoice.PaymentSetting](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [SubscriptionModifyParamsPaymentSetting](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [SubscriptionCreateParamsPaymentSetting](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [Subscription.PaymentSetting](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types) |

#### PHP

| Value | Change | Enums |
| --- | --- | --- |
| `pay_by_bank` | Added | [Invoice.payment_settings](/api/invoices/object?api-version=2026-02-25.clover#invoice_object-payment_settings-payment_method_types), [Subscription.payment_settings](/api/invoices/object?api-version=2026-02-25.clover#invoice_object-payment_settings-payment_method_types) |

#### Java

| Value | Change | Enums |
| --- | --- | --- |
| `pay_by_bank` | Added | [InvoiceUpdateParams.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-paymentMethodTypes), [InvoiceCreateParams.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-paymentMethodTypes), [SubscriptionUpdateParams.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-paymentMethodTypes), [SubscriptionCreateParams.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-paymentMethodTypes) |

#### Node.js

| Value | Change | Enums |
| --- | --- | --- |
| `pay_by_bank` | Added | [InvoiceUpdateParams.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [InvoiceCreateParams.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [Invoice.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [SubscriptionUpdateParams.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [SubscriptionCreateParams.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types), [Subscription.payment_settings](/api/invoices/update?api-version=2026-02-25.clover#update_invoice-payment_settings-payment_method_types) |

#### Go

| Value | Change | Enums |
| --- | --- | --- |
| `pay_by_bank` | Added | [InvoicePaymentSettings](/api/invoices/object?api-version=2026-02-25.clover#invoice_object-payment_settings-PaymentMethodTypes), [SubscriptionPaymentSettings](/api/invoices/object?api-version=2026-02-25.clover#invoice_object-payment_settings-PaymentMethodTypes) |

#### .NET

This change doesn’t affect the .NET SDK.

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-02-25.clover`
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

## Related changes

- [Adds payment behavior control for subscription item deletion](https://docs.stripe.com/changelog/clover/2026-02-25/subscription-item-deletion-payment-behavior-control.md)
