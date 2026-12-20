<!-- Source URL: https://docs.stripe.com/changelog/clover/2026-02-25/us-bank-account-payments-transaction-purpose -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds transaction purpose to PaymentIntents for US bank account payments

## What’s new

Adds the [transaction_purpose](https://docs.stripe.com/api/payment_intents/object.md?api-version=2026-02-25.clover#payment_intent_object-payment_method_options-us_bank_account-transaction_purpose) parameter to the [payment_method_options.us_bank_account](https://docs.stripe.com/api/payment_intents/object.md?api-version=2026-02-25.clover#payment_intent_object-payment_method_options-us_bank_account) hash in the [PaymentIntents](https://docs.stripe.com/api/payment_intents.md?api-version=2026-02-25.clover) API. This optional parameter allows you to specify the purpose of ACH debit transactions as `goods`, `services`, `other`, or `unspecified`. The parameter defaults to `unspecified` when not provided.

## Impact

You can now specify a transaction purpose for US bank account payments when creating or updating PaymentIntents. While this parameter is optional, providing accurate transaction purpose information helps ensure compliance with ACH network requirements, including Nacha regulations that require certain ACH debit transactions to be explicitly identified as e-commerce purchases. You might not need to specify a transaction purpose to ensure compliance—learn more about [ACH Direct Debit](https://docs.stripe.com/payments/ach-direct-debit.md).

If you process ACH debit payments for goods or services, consider updating your integration to include the appropriate `transaction_purpose` value when creating PaymentIntents.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `transaction_purpose` | Added | [PaymentIntent#confirm.payment_method_options.us_bank_account](/api/payment_intents/confirm?api-version=2026-02-25.clover#confirm_payment_intent-payment_method_options-us_bank_account), [PaymentIntent#create.payment_method_options.us_bank_account](/api/payment_intents/create?api-version=2026-02-25.clover#create_payment_intent-payment_method_options-us_bank_account), [PaymentIntent#update.payment_method_options.us_bank_account](/api/payment_intents/update?api-version=2026-02-25.clover#update_payment_intent-payment_method_options-us_bank_account), [PaymentIntent.payment_method_options.us_bank_account](/api/payment_intents/object?api-version=2026-02-25.clover#payment_intent_object-payment_method_options-us_bank_account) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `transaction_purpose` | Added | [PaymentIntent::PaymentMethodOption::UsBankAccount](/api/payment_intents/object?api-version=2026-02-25.clover#payment_intent_object-payment_method_options-us_bank_account), [PaymentIntentConfirmParams::PaymentMethodOption::UsBankAccount](/api/payment_intents/confirm?api-version=2026-02-25.clover#confirm_payment_intent-payment_method_options-us_bank_account), [PaymentIntentCreateParams::PaymentMethodOption::UsBankAccount](/api/payment_intents/create?api-version=2026-02-25.clover#create_payment_intent-payment_method_options-us_bank_account), [PaymentIntentUpdateParams::PaymentMethodOption::UsBankAccount](/api/payment_intents/update?api-version=2026-02-25.clover#update_payment_intent-payment_method_options-us_bank_account) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `transaction_purpose` | Added | [PaymentIntent.PaymentMethodOption.UsBankAccount](/api/payment_intents/object?api-version=2026-02-25.clover#payment_intent_object-payment_method_options-us_bank_account), [PaymentIntentConfirmParamsPaymentMethodOptionUsBankAccount](/api/payment_intents/confirm?api-version=2026-02-25.clover#confirm_payment_intent-payment_method_options-us_bank_account), [PaymentIntentCreateParamsPaymentMethodOptionUsBankAccount](/api/payment_intents/create?api-version=2026-02-25.clover#create_payment_intent-payment_method_options-us_bank_account), [PaymentIntentModifyParamsPaymentMethodOptionUsBankAccount](/api/payment_intents/update?api-version=2026-02-25.clover#update_payment_intent-payment_method_options-us_bank_account) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `transaction_purpose` | Added | [PaymentIntent.confirm().$params.payment_method_option.us_bank_account](/api/payment_intents/confirm?api-version=2026-02-25.clover#confirm_payment_intent-payment_method_options-us_bank_account), [PaymentIntent.create().$params.payment_method_option.us_bank_account](/api/payment_intents/create?api-version=2026-02-25.clover#create_payment_intent-payment_method_options-us_bank_account), [PaymentIntent.payment_method_options.us_bank_account](/api/payment_intents/object?api-version=2026-02-25.clover#payment_intent_object-payment_method_options-us_bank_account), [PaymentIntent.update().$params.payment_method_option.us_bank_account](/api/payment_intents/update?api-version=2026-02-25.clover#update_payment_intent-payment_method_options-us_bank_account) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `transactionPurpose` | Added | [PaymentIntent.payment_method_options.us_bank_account](/api/payment_intents/object?api-version=2026-02-25.clover#payment_intent_object-payment_method_options-us_bank_account), [PaymentIntentConfirmParams.payment_method_options.us_bank_account](/api/payment_intents/confirm?api-version=2026-02-25.clover#confirm_payment_intent-payment_method_options-us_bank_account), [PaymentIntentCreateParams.payment_method_options.us_bank_account](/api/payment_intents/create?api-version=2026-02-25.clover#create_payment_intent-payment_method_options-us_bank_account), [PaymentIntentUpdateParams.payment_method_options.us_bank_account](/api/payment_intents/update?api-version=2026-02-25.clover#update_payment_intent-payment_method_options-us_bank_account) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `transaction_purpose` | Added | [PaymentIntent.payment_method_options.us_bank_account](/api/payment_intents/object?api-version=2026-02-25.clover#payment_intent_object-payment_method_options-us_bank_account), [PaymentIntentConfirmParams.payment_method_options.us_bank_account](/api/payment_intents/confirm?api-version=2026-02-25.clover#confirm_payment_intent-payment_method_options-us_bank_account), [PaymentIntentCreateParams.payment_method_options.us_bank_account](/api/payment_intents/create?api-version=2026-02-25.clover#create_payment_intent-payment_method_options-us_bank_account), [PaymentIntentUpdateParams.payment_method_options.us_bank_account](/api/payment_intents/update?api-version=2026-02-25.clover#update_payment_intent-payment_method_options-us_bank_account) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `TransactionPurpose` | Added | [PaymentIntentConfirmPaymentMethodOptionsUsBankAccountParams](/api/payment_intents/confirm?api-version=2026-02-25.clover#confirm_payment_intent-payment_method_options-us_bank_account), [PaymentIntentPaymentMethodOptionsUsBankAccount](/api/payment_intents/object?api-version=2026-02-25.clover#payment_intent_object-payment_method_options-us_bank_account), [PaymentIntentPaymentMethodOptionsUsBankAccountParams](/api/payment_intents/create?api-version=2026-02-25.clover#create_payment_intent-payment_method_options-us_bank_account) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `TransactionPurpose` | Added | [PaymentIntent.PaymentMethodOptions.UsBankAccount](/api/payment_intents/object?api-version=2026-02-25.clover#payment_intent_object-payment_method_options-us_bank_account), [PaymentIntentPaymentMethodOptionsUsBankAccountOptions](/api/payment_intents/create?api-version=2026-02-25.clover#create_payment_intent-payment_method_options-us_bank_account) |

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

- [Adds display name and service user number to Bacs Direct Debit mandates](https://docs.stripe.com/changelog/clover/2026-02-25/display-name-and-service-user-number.md)
- [Adds events for reserve holds, releases, and plans](https://docs.stripe.com/changelog/clover/2026-02-25/reserve-holds-releases-plans-events.md)
- [Makes Boleto tax ID nullable in payment method details for Payment Records](https://docs.stripe.com/changelog/clover/2026-02-25/makes-tax-id-field-nullable-in-boleto-payment-method-details.md)
