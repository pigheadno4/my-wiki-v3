<!-- Source URL: https://docs.stripe.com/changelog/acacia/2024-09-30/financial-connections-filters -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for filtering by account subcategories on Financial Connections

## What’s new

Adds support for filtering Financial Connections Accounts by subcategory across several Payment APIs: Checkout, Invoice, PaymentIntent, SetupIntent, and Subscription. The supported values are `checking` and `savings`.

## Impact

This is net new opt-in functionality for advanced users who want to limit allowed Financial Connections Accounts to either checking or savings accounts. There is no impact unless you adopt the functionality.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `filters` | Added | [Checkout.Session.payment_method_options.us_bank_account.financial_connections](/api/checkout/sessions/object?api-version=2024-09-30.acacia#checkout_session_object-payment_method_options-us_bank_account-financial_connections), [Invoice#create.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/invoices/create?api-version=2024-09-30.acacia#create_invoice-payment_settings-payment_method_options-us_bank_account-financial_connections), [Invoice#update.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/invoices/update?api-version=2024-09-30.acacia#update_invoice-payment_settings-payment_method_options-us_bank_account-financial_connections), [Invoice.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/invoices/object?api-version=2024-09-30.acacia#invoice_object-payment_settings-payment_method_options-us_bank_account-financial_connections), [PaymentIntent#confirm.payment_method_options.us_bank_account.financial_connections](/api/payment_intents/confirm?api-version=2024-09-30.acacia#confirm_payment_intent-payment_method_options-us_bank_account-financial_connections), [PaymentIntent#create.payment_method_options.us_bank_account.financial_connections](/api/payment_intents/create?api-version=2024-09-30.acacia#create_payment_intent-payment_method_options-us_bank_account-financial_connections), [PaymentIntent#update.payment_method_options.us_bank_account.financial_connections](/api/payment_intents/update?api-version=2024-09-30.acacia#update_payment_intent-payment_method_options-us_bank_account-financial_connections), [PaymentIntent.payment_method_options.us_bank_account.financial_connections](/api/payment_intents/object?api-version=2024-09-30.acacia#payment_intent_object-payment_method_options-us_bank_account-financial_connections), [SetupIntent#confirm.payment_method_options.us_bank_account.financial_connections](/api/setup_intents/confirm?api-version=2024-09-30.acacia#confirm_setup_intent-payment_method_options-us_bank_account-financial_connections), [SetupIntent#create.payment_method_options.us_bank_account.financial_connections](/api/setup_intents/create?api-version=2024-09-30.acacia#create_setup_intent-payment_method_options-us_bank_account-financial_connections), [SetupIntent#update.payment_method_options.us_bank_account.financial_connections](/api/setup_intents/update?api-version=2024-09-30.acacia#update_setup_intent-payment_method_options-us_bank_account-financial_connections), [SetupIntent.payment_method_options.us_bank_account.financial_connections](/api/setup_intents/object?api-version=2024-09-30.acacia#setup_intent_object-payment_method_options-us_bank_account-financial_connections), [Subscription#create.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/subscriptions/create?api-version=2024-09-30.acacia#create_subscription-payment_settings-payment_method_options-us_bank_account-financial_connections), [Subscription#update.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/subscriptions/update?api-version=2024-09-30.acacia#update_subscription-payment_settings-payment_method_options-us_bank_account-financial_connections), [Subscription.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/subscriptions/object?api-version=2024-09-30.acacia#subscription_object-payment_settings-payment_method_options-us_bank_account-financial_connections) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `filters` | Added | [stripe.Invoice.CreateParamsPaymentSettingsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/invoices/create?api-version=2024-09-30.acacia#create_invoice-payment_settings-payment_method_options-us_bank_account-financial_connections), [stripe.Invoice.ModifyParamsPaymentSettingsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/invoices/update?api-version=2024-09-30.acacia#update_invoice-payment_settings-payment_method_options-us_bank_account-financial_connections), [stripe.PaymentIntent.ConfirmParamsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/payment_intents/confirm?api-version=2024-09-30.acacia#confirm_payment_intent-payment_method_options-us_bank_account-financial_connections), [stripe.PaymentIntent.CreateParamsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/payment_intents/create?api-version=2024-09-30.acacia#create_payment_intent-payment_method_options-us_bank_account-financial_connections), [stripe.PaymentIntent.ModifyParamsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/payment_intents/update?api-version=2024-09-30.acacia#update_payment_intent-payment_method_options-us_bank_account-financial_connections), [stripe.SetupIntent.ConfirmParamsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/setup_intents/confirm?api-version=2024-09-30.acacia#confirm_setup_intent-payment_method_options-us_bank_account-financial_connections), [stripe.SetupIntent.CreateParamsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/setup_intents/create?api-version=2024-09-30.acacia#create_setup_intent-payment_method_options-us_bank_account-financial_connections), [stripe.SetupIntent.ModifyParamsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/setup_intents/update?api-version=2024-09-30.acacia#update_setup_intent-payment_method_options-us_bank_account-financial_connections), [stripe.Subscription.CreateParamsPaymentSettingsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/setup_intents/create?api-version=2024-09-30.acacia#create_setup_intent-payment_method_options-us_bank_account-financial_connections), [stripe.Subscription.ModifyParamsPaymentSettingsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/setup_intents/update?api-version=2024-09-30.acacia#update_setup_intent-payment_method_options-us_bank_account-financial_connections), [stripe.Invoice.PaymentSettings.PaymentMethodOptions.UsBankAccount.FinancialConnections](/api/invoices/object?api-version=2024-09-30.acacia#invoice_object-payment_settings-payment_method_options-us_bank_account-financial_connections), [stripe.PaymentIntent.PaymentMethodOptions.UsBankAccount.FinancialConnections](/api/payment_intents/object?api-version=2024-09-30.acacia#payment_intent_object-payment_method_options-us_bank_account-financial_connections), [stripe.SetupIntent.PaymentMethodOptions.UsBankAccount.FinancialConnections](/api/setup_intents/object?api-version=2024-09-30.acacia#setup_intent_object-payment_method_options-us_bank_account-financial_connections), [stripe.Subscription.PaymentSettings.PaymentMethodOptions.UsBankAccount.FinancialConnections](/api/subscriptions/object?api-version=2024-09-30.acacia#subscription_object-payment_settings-payment_method_options-us_bank_account-financial_connections), [stripe.checkout.Session.PaymentMethodOptions.UsBankAccount.FinancialConnections](/api/checkout/sessions/object?api-version=2024-09-30.acacia#checkout_session_object-payment_method_options-us_bank_account-financial_connections) |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `filters` | Added | [Checkout.Session.payment_method_options.us_bank_account.financial_connections](/api/checkout/sessions/object?api-version=2024-09-30.acacia#checkout_session_object-payment_method_options-us_bank_account-financial_connections), [Invoice.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/invoices/object?api-version=2024-09-30.acacia#invoice_object-payment_settings-payment_method_options-us_bank_account-financial_connections), [InvoiceCreateParams.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/invoices/create?api-version=2024-09-30.acacia#create_invoice-payment_settings-payment_method_options-us_bank_account-financial_connections), [InvoiceUpdateParams.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/invoices/update?api-version=2024-09-30.acacia#update_invoice-payment_settings-payment_method_options-us_bank_account-financial_connections), [PaymentIntent.payment_method_options.us_bank_account.financial_connections](/api/payment_intents/object?api-version=2024-09-30.acacia#payment_intent_object-payment_method_options-us_bank_account-financial_connections), [PaymentIntentConfirmParams.payment_method_options.us_bank_account.financial_connections](/api/payment_intents/confirm?api-version=2024-09-30.acacia#confirm_payment_intent-payment_method_options-us_bank_account-financial_connections), [PaymentIntentCreateParams.payment_method_options.us_bank_account.financial_connections](/api/payment_intents/create?api-version=2024-09-30.acacia#create_payment_intent-payment_method_options-us_bank_account-financial_connections), [PaymentIntentUpdateParams.payment_method_options.us_bank_account.financial_connections](/api/payment_intents/update?api-version=2024-09-30.acacia#update_payment_intent-payment_method_options-us_bank_account-financial_connections), [SetupIntent.payment_method_options.us_bank_account.financial_connections](/api/setup_intents/object?api-version=2024-09-30.acacia#setup_intent_object-payment_method_options-us_bank_account-financial_connections), [SetupIntentConfirmParams.payment_method_options.us_bank_account.financial_connections](/api/setup_intents/create?api-version=2024-09-30.acacia#create_setup_intent-payment_method_options-us_bank_account-financial_connections), [SetupIntentCreateParams.payment_method_options.us_bank_account.financial_connections](/api/setup_intents/create?api-version=2024-09-30.acacia#create_setup_intent-payment_method_options-us_bank_account-financial_connections), [SetupIntentUpdateParams.payment_method_options.us_bank_account.financial_connections](/api/setup_intents/update?api-version=2024-09-30.acacia#update_setup_intent-payment_method_options-us_bank_account-financial_connections), [Subscription.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/subscriptions/object?api-version=2024-09-30.acacia#subscription_object-payment_settings-payment_method_options-us_bank_account-financial_connections), [SubscriptionCreateParams.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/subscriptions/create?api-version=2024-09-30.acacia#create_subscription-payment_settings-payment_method_options-us_bank_account-financial_connections), [SubscriptionUpdateParams.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/subscriptions/update?api-version=2024-09-30.acacia#update_subscription-payment_settings-payment_method_options-us_bank_account-financial_connections) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `filters` | Added | [Checkout.Session.payment_method_options.us_bank_account.financial_connections](/api/checkout/sessions/object?api-version=2024-09-30.acacia#checkout_session_object-payment_method_options-us_bank_account-financial_connections), [Invoice.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/invoices/object?api-version=2024-09-30.acacia#invoice_object-payment_settings-payment_method_options-us_bank_account-financial_connections), [InvoiceCreateParams.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/invoices/create?api-version=2024-09-30.acacia#create_invoice-payment_settings-payment_method_options-us_bank_account-financial_connections), [InvoiceUpdateParams.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/invoices/update?api-version=2024-09-30.acacia#update_invoice-payment_settings-payment_method_options-us_bank_account-financial_connections), [PaymentIntent.payment_method_options.us_bank_account.financial_connections](/api/payment_intents/object?api-version=2024-09-30.acacia#payment_intent_object-payment_method_options-us_bank_account-financial_connections), [PaymentIntentConfirmParams.payment_method_options.us_bank_account.financial_connections](/api/payment_intents/confirm?api-version=2024-09-30.acacia#confirm_payment_intent-payment_method_options-us_bank_account-financial_connections), [PaymentIntentCreateParams.payment_method_options.us_bank_account.financial_connections](/api/payment_intents/create?api-version=2024-09-30.acacia#create_payment_intent-payment_method_options-us_bank_account-financial_connections), [PaymentIntentUpdateParams.payment_method_options.us_bank_account.financial_connections](/api/payment_intents/update?api-version=2024-09-30.acacia#update_payment_intent-payment_method_options-us_bank_account-financial_connections), [SetupIntent.payment_method_options.us_bank_account.financial_connections](/api/setup_intents/object?api-version=2024-09-30.acacia#setup_intent_object-payment_method_options-us_bank_account-financial_connections), [SetupIntentConfirmParams.payment_method_options.us_bank_account.financial_connections](/api/setup_intents/confirm?api-version=2024-09-30.acacia#confirm_setup_intent-payment_method_options-us_bank_account-financial_connections), [SetupIntentCreateParams.payment_method_options.us_bank_account.financial_connections](/api/setup_intents/create?api-version=2024-09-30.acacia#create_setup_intent-payment_method_options-us_bank_account-financial_connections), [SetupIntentUpdateParams.payment_method_options.us_bank_account.financial_connections](/api/setup_intents/update?api-version=2024-09-30.acacia#update_setup_intent-payment_method_options-us_bank_account-financial_connections), [Subscription.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/subscriptions/object?api-version=2024-09-30.acacia#subscription_object-payment_settings-payment_method_options-us_bank_account-financial_connections), [SubscriptionCreateParams.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/subscriptions/create?api-version=2024-09-30.acacia#create_subscription-payment_settings-payment_method_options-us_bank_account-financial_connections), [SubscriptionUpdateParams.payment_settings.payment_method_options.us_bank_account.financial_connections](/api/subscriptions/update?api-version=2024-09-30.acacia#update_subscription-payment_settings-payment_method_options-us_bank_account-financial_connections) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Filters` | Added | [CheckoutSessionPaymentMethodOptionsUsBankAccountFinancialConnections](/api/checkout/sessions/object?api-version=2024-09-30.acacia#checkout_session_object-payment_method_options-us_bank_account-financial_connections), [InvoicePaymentSettingsPaymentMethodOptionsUsBankAccountFinancialConnectionsParams](/api/invoices/create?api-version=2024-09-30.acacia#create_invoice-payment_settings-payment_method_options-us_bank_account-financial_connections), [InvoicePaymentSettingsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/invoices/object?api-version=2024-09-30.acacia#invoice_object-payment_settings-payment_method_options-us_bank_account-financial_connections), [PaymentIntentConfirmPaymentMethodOptionsUsBankAccountFinancialConnectionsParams](/api/payment_intents/confirm?api-version=2024-09-30.acacia#confirm_payment_intent-payment_method_options-us_bank_account-financial_connections), [PaymentIntentPaymentMethodOptionsUsBankAccountFinancialConnectionsParams](/api/payment_intents/create?api-version=2024-09-30.acacia#create_payment_intent-payment_method_options-us_bank_account-financial_connections), [PaymentIntentPaymentMethodOptionsUsBankAccountFinancialConnections](/api/payment_intents/object?api-version=2024-09-30.acacia#payment_intent_object-payment_method_options-us_bank_account-financial_connections), [SetupIntentConfirmPaymentMethodOptionsUsBankAccountFinancialConnectionsParams](/api/setup_intents/confirm?api-version=2024-09-30.acacia#confirm_setup_intent-payment_method_options-us_bank_account-financial_connections), [SetupIntentPaymentMethodOptionsUsBankAccountFinancialConnectionsParams](/api/setup_intents/create?api-version=2024-09-30.acacia#create_setup_intent-payment_method_options-us_bank_account-financial_connections), [SetupIntentPaymentMethodOptionsUsBankAccountFinancialConnections](/api/setup_intents/object?api-version=2024-09-30.acacia#setup_intent_object-payment_method_options-us_bank_account-financial_connections), [SubscriptionPaymentSettingsPaymentMethodOptionsUsBankAccountFinancialConnectionsParams](/api/subscriptions/create?api-version=2024-09-30.acacia#create_subscription-payment_settings-payment_method_options-us_bank_account-financial_connections), [SubscriptionPaymentSettingsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/subscriptions/object?api-version=2024-09-30.acacia#subscription_object-payment_settings-payment_method_options-us_bank_account-financial_connections) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Filters` | Added | [CheckoutSessionPaymentMethodOptionsUsBankAccountFinancialConnections](/api/checkout/sessions/object?api-version=2024-09-30.acacia#checkout_session_object-payment_method_options-us_bank_account-financial_connections), [InvoicePaymentSettingsPaymentMethodOptionsUsBankAccountFinancialConnectionsOptions](/api/invoices/create?api-version=2024-09-30.acacia#create_invoice-payment_settings-payment_method_options-us_bank_account-financial_connections), [InvoicePaymentSettingsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/invoices/object?api-version=2024-09-30.acacia#invoice_object-payment_settings-payment_method_options-us_bank_account-financial_connections), [PaymentIntentPaymentMethodOptionsUsBankAccountFinancialConnectionsOptions](/api/payment_intents/create?api-version=2024-09-30.acacia#create_payment_intent-payment_method_options-us_bank_account-financial_connections), [PaymentIntentPaymentMethodOptionsUsBankAccountFinancialConnections](/api/payment_intents/object?api-version=2024-09-30.acacia#payment_intent_object-payment_method_options-us_bank_account-financial_connections), [SetupIntentPaymentMethodOptionsUsBankAccountFinancialConnectionsOptions](/api/setup_intents/create?api-version=2024-09-30.acacia#create_setup_intent-payment_method_options-us_bank_account-financial_connections), [SetupIntentPaymentMethodOptionsUsBankAccountFinancialConnections](/api/setup_intents/object?api-version=2024-09-30.acacia#setup_intent_object-payment_method_options-us_bank_account-financial_connections), [SubscriptionPaymentSettingsPaymentMethodOptionsUsBankAccountFinancialConnectionsOptions](/api/subscriptions/create?api-version=2024-09-30.acacia#create_subscription-payment_settings-payment_method_options-us_bank_account-financial_connections), [SubscriptionPaymentSettingsPaymentMethodOptionsUsBankAccountFinancialConnections](/api/subscriptions/object?api-version=2024-09-30.acacia#subscription_object-payment_settings-payment_method_options-us_bank_account-financial_connections) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2024-09-30.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.0.0](https://github.com/stripe/stripe-python/releases/tag/v11.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.0.0](https://github.com/stripe/stripe-php/releases/tag/v16.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v27.0.0](https://github.com/stripe/stripe-java/releases/tag/v27.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.0.0](https://github.com/stripe/stripe-node/releases/tag/v17.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v80.0.0](https://github.com/stripe/stripe-go/releases/tag/v80.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v46.0.0](https://github.com/stripe/stripe-dotnet/releases/tag/v46.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Expands filtering support for Financial Connections Sessions](https://docs.stripe.com/changelog/acacia/2024-09-30/financial-connections-additional-filters.md)
