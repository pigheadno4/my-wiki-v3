<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/bank-account-token-to-payment-method -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Makes us_bank_account.token parameter generally available

## What’s new

Adds the `us_bank_account.token` parameter to [Payment Intent](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-12-16.endive#create_payment_intent-payment_method_data-us_bank_account-token), [Setup Intent](https://docs.stripe.com/api/setup_intents/create.md?api-version=2026-12-16.endive#create_setup_intent-payment_method_data-us_bank_account-token), [Payment Method](https://docs.stripe.com/api/payment_methods/create.md?api-version=2026-12-16.endive#create_payment_method-us_bank_account-token), test [Confirmation Token](https://docs.stripe.com/api/confirmation_tokens/test_create.md?api-version=2026-12-16.endive#test_create-payment_method_data-us_bank_account-token), and Treasury for platforms v1 [Outbound Payment](https://docs.stripe.com/api/treasury/outbound_payments/create.md?api-version=2026-12-16.endive#create_outbound_payment-destination_payment_method_data-us_bank_account-token) creation endpoints.

## Impact

You can use this parameter to create a `us_bank_account` payment method from a bank account token obtained through manual entry in a [Financial Connections Session](https://docs.stripe.com/api/financial_connections/sessions/object.md?api-version=2026-12-16.endive#financial_connections_session_object-bank_account_token).

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `token` | Added | [ConfirmationToken.testHelpers#create.payment_method_data.us_bank_account](/api/confirmation_tokens/test_create?api-version=2026-12-16.endive#test_create-payment_method_data-us_bank_account), [PaymentIntent#confirm.payment_method_data.us_bank_account](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-payment_method_data-us_bank_account), [PaymentIntent#create.payment_method_data.us_bank_account](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-payment_method_data-us_bank_account), [PaymentIntent#update.payment_method_data.us_bank_account](/api/payment_intents/update?api-version=2026-12-16.endive#update_payment_intent-payment_method_data-us_bank_account), [PaymentMethod#create.us_bank_account](/api/payment_methods/create?api-version=2026-12-16.endive#create_payment_method-us_bank_account), [SetupIntent#confirm.payment_method_data.us_bank_account](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent-payment_method_data-us_bank_account), [SetupIntent#create.payment_method_data.us_bank_account](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent-payment_method_data-us_bank_account), [SetupIntent#update.payment_method_data.us_bank_account](/api/setup_intents/update?api-version=2026-12-16.endive#update_setup_intent-payment_method_data-us_bank_account), [Treasury.OutboundPayment#create.destination_payment_method_data.us_bank_account](/api/treasury/outbound_payments/create?api-version=2026-12-16.endive#create_outbound_payment-destination_payment_method_data-us_bank_account) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `token` | Added | [ConfirmationTokenCreateParams::PaymentMethodDatum::UsBankAccount](/api/confirmation_tokens/test_create?api-version=2026-12-16.endive#test_create-payment_method_data-us_bank_account), [PaymentIntentConfirmParams::PaymentMethodDatum::UsBankAccount](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-payment_method_data-us_bank_account), [PaymentIntentCreateParams::PaymentMethodDatum::UsBankAccount](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-payment_method_data-us_bank_account), [PaymentIntentUpdateParams::PaymentMethodDatum::UsBankAccount](/api/payment_intents/update?api-version=2026-12-16.endive#update_payment_intent-payment_method_data-us_bank_account), [PaymentMethodCreateParams::UsBankAccount](/api/payment_methods/create?api-version=2026-12-16.endive#create_payment_method-us_bank_account), [SetupIntentConfirmParams::PaymentMethodDatum::UsBankAccount](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent-payment_method_data-us_bank_account), [SetupIntentCreateParams::PaymentMethodDatum::UsBankAccount](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent-payment_method_data-us_bank_account), [SetupIntentUpdateParams::PaymentMethodDatum::UsBankAccount](/api/setup_intents/update?api-version=2026-12-16.endive#update_setup_intent-payment_method_data-us_bank_account), [Treasury::OutboundPaymentCreateParams::DestinationPaymentMethodDatum::UsBankAccount](/api/treasury/outbound_payments/create?api-version=2026-12-16.endive#create_outbound_payment-destination_payment_method_data-us_bank_account) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `token` | Added | [ConfirmationTokenCreateParamsPaymentMethodDatumUsBankAccount](/api/confirmation_tokens/test_create?api-version=2026-12-16.endive#test_create-payment_method_data-us_bank_account), [PaymentIntentConfirmParamsPaymentMethodDatumUsBankAccount](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-payment_method_data-us_bank_account), [PaymentIntentCreateParamsPaymentMethodDatumUsBankAccount](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-payment_method_data-us_bank_account), [PaymentIntentModifyParamsPaymentMethodDatumUsBankAccount](/api/payment_intents/update?api-version=2026-12-16.endive#update_payment_intent-payment_method_data-us_bank_account), [PaymentMethodCreateParamsUsBankAccount](/api/payment_methods/create?api-version=2026-12-16.endive#create_payment_method-us_bank_account), [SetupIntentConfirmParamsPaymentMethodDatumUsBankAccount](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent-payment_method_data-us_bank_account), [SetupIntentCreateParamsPaymentMethodDatumUsBankAccount](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent-payment_method_data-us_bank_account), [SetupIntentModifyParamsPaymentMethodDatumUsBankAccount](/api/setup_intents/update?api-version=2026-12-16.endive#update_setup_intent-payment_method_data-us_bank_account), [treasury.OutboundPaymentCreateParamsDestinationPaymentMethodDatumUsBankAccount](/api/treasury/outbound_payments/create?api-version=2026-12-16.endive#create_outbound_payment-destination_payment_method_data-us_bank_account) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `token` | Added | [ConfirmationToken.create().$params.payment_method_datum.us_bank_account](/api/confirmation_tokens/test_create?api-version=2026-12-16.endive#test_create-payment_method_data-us_bank_account), [PaymentIntent.confirm().$params.payment_method_datum.us_bank_account](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-payment_method_data-us_bank_account), [PaymentIntent.create().$params.payment_method_datum.us_bank_account](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-payment_method_data-us_bank_account), [PaymentIntent.update().$params.payment_method_datum.us_bank_account](/api/payment_intents/update?api-version=2026-12-16.endive#update_payment_intent-payment_method_data-us_bank_account), [PaymentMethod.create().$params.us_bank_account](/api/payment_methods/create?api-version=2026-12-16.endive#create_payment_method-us_bank_account), [SetupIntent.confirm().$params.payment_method_datum.us_bank_account](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent-payment_method_data-us_bank_account), [SetupIntent.create().$params.payment_method_datum.us_bank_account](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent-payment_method_data-us_bank_account), [SetupIntent.update().$params.payment_method_datum.us_bank_account](/api/setup_intents/update?api-version=2026-12-16.endive#update_setup_intent-payment_method_data-us_bank_account), [Treasury\OutboundPayment.create().$params.destination_payment_method_datum.us_bank_account](/api/treasury/outbound_payments/create?api-version=2026-12-16.endive#create_outbound_payment-destination_payment_method_data-us_bank_account) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `token` | Added | [ConfirmationTokenCreateParams.payment_method_data.us_bank_account](/api/confirmation_tokens/test_create?api-version=2026-12-16.endive#test_create-payment_method_data-us_bank_account), [PaymentIntentConfirmParams.payment_method_data.us_bank_account](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-payment_method_data-us_bank_account), [PaymentIntentCreateParams.payment_method_data.us_bank_account](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-payment_method_data-us_bank_account), [PaymentIntentUpdateParams.payment_method_data.us_bank_account](/api/payment_intents/update?api-version=2026-12-16.endive#update_payment_intent-payment_method_data-us_bank_account), [PaymentMethodCreateParams.us_bank_account](/api/payment_methods/create?api-version=2026-12-16.endive#create_payment_method-us_bank_account), [SetupIntentConfirmParams.payment_method_data.us_bank_account](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent-payment_method_data-us_bank_account), [SetupIntentCreateParams.payment_method_data.us_bank_account](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent-payment_method_data-us_bank_account), [SetupIntentUpdateParams.payment_method_data.us_bank_account](/api/setup_intents/update?api-version=2026-12-16.endive#update_setup_intent-payment_method_data-us_bank_account), [treasury.OutboundPaymentCreateParams.destination_payment_method_data.us_bank_account](/api/treasury/outbound_payments/create?api-version=2026-12-16.endive#create_outbound_payment-destination_payment_method_data-us_bank_account) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `token` | Added | [ConfirmationTokenCreateParams.testHelpers.payment_method_data.us_bank_account](/api/confirmation_tokens/test_create?api-version=2026-12-16.endive#test_create-payment_method_data-us_bank_account), [PaymentIntentConfirmParams.payment_method_data.us_bank_account](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-payment_method_data-us_bank_account), [PaymentIntentCreateParams.payment_method_data.us_bank_account](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-payment_method_data-us_bank_account), [PaymentIntentUpdateParams.payment_method_data.us_bank_account](/api/payment_intents/update?api-version=2026-12-16.endive#update_payment_intent-payment_method_data-us_bank_account), [PaymentMethodCreateParams.us_bank_account](/api/payment_methods/create?api-version=2026-12-16.endive#create_payment_method-us_bank_account), [SetupIntentConfirmParams.payment_method_data.us_bank_account](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent-payment_method_data-us_bank_account), [SetupIntentCreateParams.payment_method_data.us_bank_account](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent-payment_method_data-us_bank_account), [SetupIntentUpdateParams.payment_method_data.us_bank_account](/api/setup_intents/update?api-version=2026-12-16.endive#update_setup_intent-payment_method_data-us_bank_account), [Treasury.OutboundPaymentCreateParams.destination_payment_method_data.us_bank_account](/api/treasury/outbound_payments/create?api-version=2026-12-16.endive#create_outbound_payment-destination_payment_method_data-us_bank_account) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Token` | Added | [ConfirmationTokenPaymentMethodDataUsBankAccountParams](/api/confirmation_tokens/test_create?api-version=2026-12-16.endive#test_create-payment_method_data-us_bank_account), [PaymentIntentConfirmPaymentMethodDataUsBankAccountParams](/api/payment_intents/confirm?api-version=2026-12-16.endive#confirm_payment_intent-payment_method_data-us_bank_account), [PaymentIntentPaymentMethodDataUsBankAccountParams](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-payment_method_data-us_bank_account), [PaymentMethodUsBankAccountParams](/api/payment_methods/create?api-version=2026-12-16.endive#create_payment_method-us_bank_account), [SetupIntentConfirmPaymentMethodDataUsBankAccountParams](/api/setup_intents/confirm?api-version=2026-12-16.endive#confirm_setup_intent-payment_method_data-us_bank_account), [SetupIntentPaymentMethodDataUsBankAccountParams](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent-payment_method_data-us_bank_account), [TreasuryOutboundPaymentDestinationPaymentMethodDataUsBankAccountParams](/api/treasury/outbound_payments/create?api-version=2026-12-16.endive#create_outbound_payment-destination_payment_method_data-us_bank_account) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Token` | Added | [ConfirmationTokenPaymentMethodDataUsBankAccountOptions](/api/confirmation_tokens/test_create?api-version=2026-12-16.endive#test_create-payment_method_data-us_bank_account), [PaymentIntentPaymentMethodDataUsBankAccountOptions](/api/payment_intents/create?api-version=2026-12-16.endive#create_payment_intent-payment_method_data-us_bank_account), [PaymentMethodUsBankAccountOptions](/api/payment_methods/create?api-version=2026-12-16.endive#create_payment_method-us_bank_account), [SetupIntentPaymentMethodDataUsBankAccountOptions](/api/setup_intents/create?api-version=2026-12-16.endive#create_setup_intent-payment_method_data-us_bank_account), [TreasuryOutboundPaymentDestinationPaymentMethodDataUsBankAccountOptions](/api/treasury/outbound_payments/create?api-version=2026-12-16.endive#create_outbound_payment-destination_payment_method_data-us_bank_account) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v22.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.2.0](https://github.com/stripe/stripe-python/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.0.0](https://github.com/stripe/stripe-php/releases/tag/v24.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.0.0](https://github.com/stripe/stripe-java/releases/tag/v35.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.3.0](https://github.com/stripe/stripe-node/releases/tag/v23.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.3.0](https://github.com/stripe/stripe-go/releases/tag/v87.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.3.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds Arabic and Hebrew locales to hosted Checkout](https://docs.stripe.com/changelog/endive/2026-12-16/arabic-and-hebrew.md)
- [Adds appeal method to the Dispute object](https://docs.stripe.com/changelog/endive/2026-12-16/adds-appeal-method-to-the-dispute-object.md)
- [Adds the Klarna dispute ID to the Dispute object](https://docs.stripe.com/changelog/endive/2026-12-16/klarna-dispute-id.md)
- [Adds documented bank transfer types](https://docs.stripe.com/changelog/endive/2026-12-16/additional-ga-bank-transfer-types.md)
- [Adds the Link card funding source group to the Charge, PaymentAttemptRecord, and PaymentRecord objects](https://docs.stripe.com/changelog/endive/2026-12-16/link-card-funding-source-group.md)
- [Adds Wero payment capability to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-12-16/wero-v2-accounts.md)
- [Adds support for Wero, a pan-European payment method](https://docs.stripe.com/changelog/endive/2026-12-16/adds-support-for-wero-a-pan-european-payment-method.md)
