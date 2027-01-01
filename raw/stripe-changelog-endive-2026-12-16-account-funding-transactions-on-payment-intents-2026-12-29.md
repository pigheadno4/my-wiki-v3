<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/account-funding-transactions-on-payment-intents -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for account funding transactions on PaymentIntents

## What’s new

Adds support for requesting account funding transactions on PaymentIntents. Account funding transactions are card transactions that move money into an account, such as a brokerage, remittance, crypto, or wallet account, instead of paying for goods or services.

To request an account funding transaction, set [payment_details.money_services.transaction_type](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-12-16.preview#create_payment_intent-payment_details-money_services-transaction_type) to `account_funding` when you create a PaymentIntent, and include the sender and recipient details that card networks require. For crypto purchases, you can also specify the type of digital asset being purchased in the [payment_method_options.card.payment_details.money_services.account_funding.digital_asset_category](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card-payment_details-money_services-account_funding-digital_asset_category) parameter.

After the payment is processed, the Charge shows whether the card network processed it as an account funding transaction or as a standard purchase.

Account funding transactions are subject to additional compliance and regulatory requirements. They’re available in public preview to eligible businesses that have requested access and completed onboarding.

## Impact

Your integration can now request account funding transactions alongside your regular payments on the same account.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `account_funding` | Added | [Charge.payment_method_details.card](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card) |
| `money_services` | Added | [PaymentIntent#confirm.payment_details](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_details), [PaymentIntent#create.payment_details](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_details), [PaymentIntent#update.payment_details](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_details), [PaymentIntent.payment_details](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_details) |
| `payment_details` | Added | [PaymentIntent#confirm.payment_method_options.card](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntent#confirm.payment_method_options.card_present](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card_present), [PaymentIntent#create.payment_method_options.card](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentIntent#create.payment_method_options.card_present](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card_present), [PaymentIntent#update.payment_method_options.card](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_method_options-card), [PaymentIntent#update.payment_method_options.card_present](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_method_options-card_present), [PaymentIntent.payment_method_options.card](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card), [PaymentIntent.payment_method_options.card_present](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card_present) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_funding` | Added | [Charge::PaymentMethodDetail::Card](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card) |
| `money_services` | Added | [PaymentIntent::PaymentDetail](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_details), [PaymentIntentConfirmParams::PaymentDetail](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_details), [PaymentIntentCreateParams::PaymentDetail](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_details), [PaymentIntentUpdateParams::PaymentDetail](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_details) |
| `payment_details` | Added | [PaymentIntent::PaymentMethodOption::Card](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card), [PaymentIntent::PaymentMethodOption::CardPresent](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card_present), [PaymentIntentConfirmParams::PaymentMethodOption::Card](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntentConfirmParams::PaymentMethodOption::CardPresent](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card_present), [PaymentIntentCreateParams::PaymentMethodOption::Card](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentIntentCreateParams::PaymentMethodOption::CardPresent](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card_present), [PaymentIntentUpdateParams::PaymentMethodOption::Card](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_method_options-card), [PaymentIntentUpdateParams::PaymentMethodOption::CardPresent](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_method_options-card_present) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_funding` | Added | [Charge.PaymentMethodDetail.Card](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card) |
| `money_services` | Added | [PaymentIntent.PaymentDetail](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_details), [PaymentIntentConfirmParamsPaymentDetail](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_details), [PaymentIntentCreateParamsPaymentDetail](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_details), [PaymentIntentModifyParamsPaymentDetail](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_details) |
| `payment_details` | Added | [PaymentIntent.PaymentMethodOption.Card](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card), [PaymentIntent.PaymentMethodOption.CardPresent](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card_present), [PaymentIntentConfirmParamsPaymentMethodOptionCard](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntentConfirmParamsPaymentMethodOptionCardPresent](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card_present), [PaymentIntentCreateParamsPaymentMethodOptionCard](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentIntentCreateParamsPaymentMethodOptionCardPresent](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card_present), [PaymentIntentModifyParamsPaymentMethodOptionCard](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_method_options-card), [PaymentIntentModifyParamsPaymentMethodOptionCardPresent](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_method_options-card_present) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_funding` | Added | [Charge.payment_method_details.card](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card) |
| `money_services` | Added | [PaymentIntent.confirm().$params.payment_detail](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_details), [PaymentIntent.create().$params.payment_detail](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_details), [PaymentIntent.payment_details](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_details), [PaymentIntent.update().$params.payment_detail](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_details) |
| `payment_details` | Added | [PaymentIntent.confirm().$params.payment_method_option.card](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntent.confirm().$params.payment_method_option.card_present](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card_present), [PaymentIntent.create().$params.payment_method_option.card](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentIntent.create().$params.payment_method_option.card_present](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card_present), [PaymentIntent.payment_method_options.card](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card), [PaymentIntent.payment_method_options.card_present](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card_present), [PaymentIntent.update().$params.payment_method_option.card](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_method_options-card), [PaymentIntent.update().$params.payment_method_option.card_present](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_method_options-card_present) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `accountFunding` | Added | [Charge.payment_method_details.card](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card) |
| `moneyServices` | Added | [PaymentIntent.payment_details](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_details), [PaymentIntentConfirmParams.payment_details](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_details), [PaymentIntentCreateParams.payment_details](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_details), [PaymentIntentUpdateParams.payment_details](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_details) |
| `paymentDetails` | Added | [PaymentIntent.payment_method_options.card](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card), [PaymentIntent.payment_method_options.card_present](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card_present), [PaymentIntentConfirmParams.payment_method_options.card](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntentConfirmParams.payment_method_options.card_present](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card_present), [PaymentIntentCreateParams.payment_method_options.card](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentIntentCreateParams.payment_method_options.card_present](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card_present), [PaymentIntentUpdateParams.payment_method_options.card](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_method_options-card), [PaymentIntentUpdateParams.payment_method_options.card_present](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_method_options-card_present) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `account_funding` | Added | [Charge.payment_method_details.card](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card) |
| `money_services` | Added | [PaymentIntent.payment_details](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_details), [PaymentIntentConfirmParams.payment_details](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_details), [PaymentIntentCreateParams.payment_details](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_details), [PaymentIntentUpdateParams.payment_details](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_details) |
| `payment_details` | Added | [PaymentIntent.payment_method_options.card](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card), [PaymentIntent.payment_method_options.card_present](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card_present), [PaymentIntentConfirmParams.payment_method_options.card](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntentConfirmParams.payment_method_options.card_present](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card_present), [PaymentIntentCreateParams.payment_method_options.card](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentIntentCreateParams.payment_method_options.card_present](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card_present), [PaymentIntentUpdateParams.payment_method_options.card](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_method_options-card), [PaymentIntentUpdateParams.payment_method_options.card_present](/api/payment_intents/update?api-version=2026-12-16.preview#update_payment_intent-payment_method_options-card_present) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `AccountFunding` | Added | [ChargePaymentMethodDetailsCard](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card) |
| `MoneyServices` | Added | [PaymentIntentConfirmPaymentDetailsParams](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_details), [PaymentIntentPaymentDetails](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_details), [PaymentIntentPaymentDetailsParams](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_details) |
| `PaymentDetails` | Added | [PaymentIntentConfirmPaymentMethodOptionsCardParams](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntentConfirmPaymentMethodOptionsCardPresentParams](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card_present), [PaymentIntentPaymentMethodOptionsCard](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card), [PaymentIntentPaymentMethodOptionsCardParams](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentIntentPaymentMethodOptionsCardPresent](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card_present), [PaymentIntentPaymentMethodOptionsCardPresentParams](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card_present) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `AccountFunding` | Added | [Charge.PaymentMethodDetails.Card](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card) |
| `MoneyServices` | Added | [PaymentIntent.PaymentDetails](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_details), [PaymentIntentPaymentDetailsOptions](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_details) |
| `PaymentDetails` | Added | [PaymentIntent.PaymentMethodOptions.Card](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card), [PaymentIntent.PaymentMethodOptions.CardPresent](/api/payment_intents/object?api-version=2026-12-16.preview#payment_intent_object-payment_method_options-card_present), [PaymentIntentPaymentMethodOptionsCardOptions](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentIntentPaymentMethodOptionsCardPresentOptions](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card_present) |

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
- [Adds the Off Session Payments v2 API](https://docs.stripe.com/changelog/endive/2026-12-16/adds-off-session-payments-resource-in-api-v2-public-preview.md)
- [Adds PaymentRecord support to Refunds](https://docs.stripe.com/changelog/endive/2026-12-16/adds-payment-record-support-for-refunds-in-public-preview.md)
- [Adds external network token support for card payments](https://docs.stripe.com/changelog/endive/2026-12-16/opens-external-network-token-support-for-card-payments-to-public-preview.md)
- [Adds failure details to payment records and payment attempt records](https://docs.stripe.com/changelog/endive/2026-12-16/payment-record-failure-details.md)
