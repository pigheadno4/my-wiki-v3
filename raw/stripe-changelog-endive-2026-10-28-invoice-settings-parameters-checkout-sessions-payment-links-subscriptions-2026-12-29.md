<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/invoice-settings-parameters-checkout-sessions-payment-links-subscriptions -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds invoice settings parameters for Checkout Sessions and Payment Links subscriptions

## What’s new

Adds the [account_tax_ids](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings-account_tax_ids), [custom_fields](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings-custom_fields), [description](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings-description), and [footer](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings-footer) parameters to the [subscription_data.invoice_settings](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings) hash. Set these parameters when you [create a Checkout Session](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings) or [create](https://docs.stripe.com/api/payment-link/create.md?api-version=2026-10-28.endive#create_payment_link-subscription_data-invoice_settings) or [update a Payment Link](https://docs.stripe.com/api/payment-link/update.md?api-version=2026-10-28.endive#update_payment_link-subscription_data-invoice_settings). These parameters control the tax IDs, custom fields, description, and footer on invoices for the resulting subscription. They correspond to the [invoice_settings](https://docs.stripe.com/api/subscriptions/create.md?api-version=2026-10-28.endive#create_subscription-invoice_settings) parameters in the [Subscriptions](https://docs.stripe.com/api/subscriptions.md?api-version=2026-10-28.endive) API.

## Impact

Use `account_tax_ids`, `custom_fields`, `description`, and `footer` in `subscription_data.invoice_settings` to configure invoice details for Payment Links and Checkout Sessions, consistent with the existing Subscriptions API behavior.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `account_tax_ids`, `custom_fields`, `description`, `footer` | Added | [Checkout.Session#create.subscription_data.invoice_settings](/api/checkout/sessions/create?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings), [PaymentLink#create.subscription_data.invoice_settings](/api/payment-link/create?api-version=2026-10-28.endive#create_payment_link-subscription_data-invoice_settings), [PaymentLink#update.subscription_data.invoice_settings](/api/payment-link/update?api-version=2026-10-28.endive#update_payment_link-subscription_data-invoice_settings), [PaymentLink.subscription_data.invoice_settings](/api/payment-link/object?api-version=2026-10-28.endive#payment_link_object-subscription_data-invoice_settings) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_tax_ids`, `custom_fields`, `description`, `footer` | Added | [Checkout::SessionCreateParams::SubscriptionDatum::InvoiceSetting](/api/checkout/sessions/create?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings), [PaymentLink::SubscriptionDatum::InvoiceSetting](/api/payment-link/object?api-version=2026-10-28.endive#payment_link_object-subscription_data-invoice_settings), [PaymentLinkCreateParams::SubscriptionDatum::InvoiceSetting](/api/payment-link/create?api-version=2026-10-28.endive#create_payment_link-subscription_data-invoice_settings), [PaymentLinkUpdateParams::SubscriptionDatum::InvoiceSetting](/api/payment-link/update?api-version=2026-10-28.endive#update_payment_link-subscription_data-invoice_settings) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_tax_ids`, `custom_fields`, `description`, `footer` | Added | [PaymentLink.SubscriptionDatum.InvoiceSetting](/api/payment-link/object?api-version=2026-10-28.endive#payment_link_object-subscription_data-invoice_settings), [PaymentLinkCreateParamsSubscriptionDatumInvoiceSetting](/api/payment-link/create?api-version=2026-10-28.endive#create_payment_link-subscription_data-invoice_settings), [PaymentLinkModifyParamsSubscriptionDatumInvoiceSetting](/api/payment-link/update?api-version=2026-10-28.endive#update_payment_link-subscription_data-invoice_settings), [checkout.SessionCreateParamsSubscriptionDatumInvoiceSetting](/api/checkout/sessions/create?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_tax_ids`, `custom_fields`, `description`, `footer` | Added | [Checkout\Session.create().$params.subscription_datum.invoice_setting](/api/checkout/sessions/create?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings), [PaymentLink.create().$params.subscription_datum.invoice_setting](/api/payment-link/create?api-version=2026-10-28.endive#create_payment_link-subscription_data-invoice_settings), [PaymentLink.subscription_data.invoice_settings](/api/payment-link/object?api-version=2026-10-28.endive#payment_link_object-subscription_data-invoice_settings), [PaymentLink.update().$params.subscription_datum.invoice_setting](/api/payment-link/update?api-version=2026-10-28.endive#update_payment_link-subscription_data-invoice_settings) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `accountTaxIds`, `customFields`, `description`, `footer` | Added | [PaymentLink.subscription_data.invoice_settings](/api/payment-link/object?api-version=2026-10-28.endive#payment_link_object-subscription_data-invoice_settings), [PaymentLinkCreateParams.subscription_data.invoice_settings](/api/payment-link/create?api-version=2026-10-28.endive#create_payment_link-subscription_data-invoice_settings), [PaymentLinkUpdateParams.subscription_data.invoice_settings](/api/payment-link/update?api-version=2026-10-28.endive#update_payment_link-subscription_data-invoice_settings), [checkout.SessionCreateParams.subscription_data.invoice_settings](/api/checkout/sessions/create?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_tax_ids`, `custom_fields`, `description`, `footer` | Added | [Checkout.SessionCreateParams.subscription_data.invoice_settings](/api/checkout/sessions/create?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings), [PaymentLink.subscription_data.invoice_settings](/api/payment-link/object?api-version=2026-10-28.endive#payment_link_object-subscription_data-invoice_settings), [PaymentLinkCreateParams.subscription_data.invoice_settings](/api/payment-link/create?api-version=2026-10-28.endive#create_payment_link-subscription_data-invoice_settings), [PaymentLinkUpdateParams.subscription_data.invoice_settings](/api/payment-link/update?api-version=2026-10-28.endive#update_payment_link-subscription_data-invoice_settings) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `AccountTaxIDs`, `CustomFields`, `Description`, `Footer` | Added | [CheckoutSessionSubscriptionDataInvoiceSettingsParams](/api/checkout/sessions/create?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings), [PaymentLinkSubscriptionDataInvoiceSettings](/api/payment-link/object?api-version=2026-10-28.endive#payment_link_object-subscription_data-invoice_settings), [PaymentLinkSubscriptionDataInvoiceSettingsParams](/api/payment-link/create?api-version=2026-10-28.endive#create_payment_link-subscription_data-invoice_settings) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `AccountTaxIds`, `CustomFields`, `Description`, `Footer` | Added | [CheckoutSessionSubscriptionDataInvoiceSettingsOptions](/api/checkout/sessions/create?api-version=2026-10-28.endive#create_checkout_session-subscription_data-invoice_settings), [PaymentLink.SubscriptionData.InvoiceSettings](/api/payment-link/object?api-version=2026-10-28.endive#payment_link_object-subscription_data-invoice_settings), [PaymentLinkSubscriptionDataInvoiceSettingsOptions](/api/payment-link/create?api-version=2026-10-28.endive#create_payment_link-subscription_data-invoice_settings) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-10-28.endive`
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

- [Adds payment intent data configuration when updating Checkout Sessions](https://docs.stripe.com/changelog/endive/2026-10-28/adds-payment-intent-data-configuration-when-updating-checkout-sessions.md)
- [Adds Open USD (OUSD) as a supported token currency for crypto payments](https://docs.stripe.com/changelog/endive/2026-10-28/ousd-token-currency.md)
- [Adds support for requesting Scalapay Payment Links](https://docs.stripe.com/changelog/endive/2026-10-28/scalapay-payment-method-support-payment-links.md)
- [Adds the evidence submission method property to Disputes](https://docs.stripe.com/changelog/endive/2026-10-28/evidence-submission-method-property-disputes.md)
- [Adds the ability to specify the intended submission method for Disputes](https://docs.stripe.com/changelog/endive/2026-10-28/adds-intended-submission-method-for-disputes.md)
- [Adds support for submitting evidence to appeal dispute decisions](https://docs.stripe.com/changelog/endive/2026-10-28/evidence-submission-appeal-dispute-decisions.md)
- [Adds refund reference tracking for Klarna, PayPal, and Afterpay Clearpay](https://docs.stripe.com/changelog/endive/2026-10-28/refund-reference-klarna-paypal-afterpay.md)
- [Adds support for specifying card-on-file usage when saving or charging cards](https://docs.stripe.com/changelog/endive/2026-10-28/card-on-file-usage-indicators-support.md)
- [Adds RTP and FedNow as US bank transfer network types for cash balance transactions](https://docs.stripe.com/changelog/endive/2026-10-28/rtp-fednow-support-us-bank-transfer-network-types.md)
- [Adds webhook events and error messages for the Standalone 3DS API](https://docs.stripe.com/changelog/endive/2026-10-28/standalone-3ds-error-messages-and-webhook-events.md)
- [Adds validation for Smart Disputes availability when submitting a dispute](https://docs.stripe.com/changelog/endive/2026-10-28/smart-disputes-availability-validation.md)
