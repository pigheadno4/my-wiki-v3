<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-09-30/adds-reference-and-company-details-payment-method-options-for-billie -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Billie company details and reference properties to Quote Preview Invoices

## What’s new

Adds the [company_details](https://docs.stripe.com/api/quotes/preview_invoices/object.md?api-version=2026-10-28.preview#quote_preview_invoice_object-payment_settings-payment_method_options-billie-company_details) and [reference](https://docs.stripe.com/api/quotes/preview_invoices/object.md?api-version=2026-10-28.preview#quote_preview_invoice_object-payment_settings-payment_method_options-billie-reference) properties to the Billie payment method options on [Quote Preview Invoice](https://docs.stripe.com/api/quotes/preview_invoices/object.md?api-version=2026-10-28.preview) objects. These response properties expose Billie-specific company information and the transaction reference in invoice previews.

## Impact

You can now inspect `company_details` and `reference` in the Billie payment method options on Quote Preview Invoice responses. Existing Payment Intent, Invoice, and Subscription request behavior is unchanged. See [Billie payments](https://docs.stripe.com/payments/billie.md) for integration guidance.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `company_details`, `reference` | Added | [QuotePreviewInvoice.payment_settings.payment_method_options.billie](/api/quote-preview-invoices/object?api-version=2026-09-30.preview#quote_preview_invoice_object-payment_settings-payment_method_options-billie) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `company_details`, `reference` | Added | [QuotePreviewInvoice::PaymentSetting::PaymentMethodOption::Billie](/api/quote-preview-invoices/object?api-version=2026-09-30.preview#quote_preview_invoice_object-payment_settings-payment_method_options-billie) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `company_details`, `reference` | Added | [QuotePreviewInvoice.PaymentSetting.PaymentMethodOption.Billie](/api/quote-preview-invoices/object?api-version=2026-09-30.preview#quote_preview_invoice_object-payment_settings-payment_method_options-billie) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `company_details`, `reference` | Added | [QuotePreviewInvoice.payment_settings.payment_method_options.billie](/api/quote-preview-invoices/object?api-version=2026-09-30.preview#quote_preview_invoice_object-payment_settings-payment_method_options-billie) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `companyDetails`, `reference` | Added | [QuotePreviewInvoice.payment_settings.payment_method_options.billie](/api/quote-preview-invoices/object?api-version=2026-09-30.preview#quote_preview_invoice_object-payment_settings-payment_method_options-billie) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `company_details`, `reference` | Added | [QuotePreviewInvoice.payment_settings.payment_method_options.billie](/api/quote-preview-invoices/object?api-version=2026-09-30.preview#quote_preview_invoice_object-payment_settings-payment_method_options-billie) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `CompanyDetails`, `Reference` | Added | [QuotePreviewInvoicePaymentSettingsPaymentMethodOptionsBillie](/api/quote-preview-invoices/object?api-version=2026-09-30.preview#quote_preview_invoice_object-payment_settings-payment_method_options-billie) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `CompanyDetails`, `Reference` | Added | [QuotePreviewInvoice.PaymentSettings.PaymentMethodOptions.Billie](/api/quote-preview-invoices/object?api-version=2026-09-30.preview#quote_preview_invoice_object-payment_settings-payment_method_options-billie) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-09-30.preview`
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

- [Adds archiving and trial end behavior settings to Trial Offers](https://docs.stripe.com/changelog/endive/2026-09-30/trial-offers-archiving-and-trial-end-behavior-settings.md)
- [Adds session recovery for expired customer portal sessions](https://docs.stripe.com/changelog/endive/2026-09-30/adds-session-recovery-for-expired-customer-portal-sessions.md)
