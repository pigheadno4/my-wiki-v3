<!-- Source URL: https://docs.stripe.com/changelog/acacia/2025-02-24/target-date -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds ability to schedule debit payments for a specific date

## What’s new

The [target_date](https://docs.stripe.com/api/payment_intents/object.md?api-version=2025-02-24.acacia#payment_intent_object-payment_method_options-us_bank_account-target_date) parameter is now available for all [bank debit payment methods](https://docs.stripe.com/payments/bank-debits.md) (including [ACH](https://docs.stripe.com/payments/ach-direct-debit.md), [SEPA](https://docs.stripe.com/payments/sepa-debit.md), [BACS](https://docs.stripe.com/payments/bacs-debit.md), [AU BECS](https://docs.stripe.com/payments/au-becs-debit.md), and [PADS](https://docs.stripe.com/payments/acss-debit.md)). You can use this parameter to specify a future date (3 to 15 days ahead) to debit funds from the user’s bank account when you [create](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2025-02-24.acacia) or [update](https://docs.stripe.com/api/checkout/sessions/update.md?api-version=2025-02-24.acacia) a Checkout Session; or when you [create](https://docs.stripe.com/api/payment_intents/create.md?api-version=2025-02-24.acacia) or [update](https://docs.stripe.com/api/payment_intents/update.md?api-version=2025-02-24.acacia) a Payment Intent.

## Impact

The [target_date](https://docs.stripe.com/api/payment_intents/object.md?api-version=2025-02-24.acacia#payment_intent_object-payment_method_options-us_bank_account-target_date) parameter helps you manage your financial planning and customer expectations. You can synchronize your debit transactions with your cash flow needs by scheduling payments more strategically. For example, you could align payments with billing cycles, customer payment habits, or other financial considerations.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `target_date` | Added | `Checkout.Session#create.payment_method_options.acss_debit`, `Checkout.Session#create.payment_method_options.au_becs_debit`, [Checkout.Session#create.payment_method_options.bacs_debit](/api/checkout/sessions/create?api-version=2025-02-24.acacia#create_checkout_session-payment_method_options-bacs_debit), [Checkout.Session#create.payment_method_options.sepa_debit](/api/checkout/sessions/create?api-version=2025-02-24.acacia#create_checkout_session-payment_method_options-sepa_debit), `Checkout.Session#create.payment_method_options.us_bank_account`, `Checkout.Session.payment_method_options.acss_debit`, `Checkout.Session.payment_method_options.au_becs_debit`, [Checkout.Session.payment_method_options.bacs_debit](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-bacs_debit), [Checkout.Session.payment_method_options.sepa_debit](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-sepa_debit), `Checkout.Session.payment_method_options.us_bank_account`, `PaymentIntent#confirm.payment_method_options.acss_debit`, `PaymentIntent#confirm.payment_method_options.au_becs_debit`, [PaymentIntent#confirm.payment_method_options.bacs_debit](/api/payment_intents/confirm?api-version=2025-02-24.acacia#confirm_payment_intent-payment_method_options-bacs_debit), `PaymentIntent#confirm.payment_method_options.sepa_debit`, `PaymentIntent#confirm.payment_method_options.us_bank_account`, `PaymentIntent#create.payment_method_options.acss_debit`, `PaymentIntent#create.payment_method_options.au_becs_debit`, [PaymentIntent#create.payment_method_options.bacs_debit](/api/payment_intents/create?api-version=2025-02-24.acacia#create_payment_intent-payment_method_options-bacs_debit), `PaymentIntent#create.payment_method_options.sepa_debit`, `PaymentIntent#create.payment_method_options.us_bank_account`, `PaymentIntent#update.payment_method_options.acss_debit`, `PaymentIntent#update.payment_method_options.au_becs_debit`, [PaymentIntent#update.payment_method_options.bacs_debit](/api/payment_intents/update?api-version=2025-02-24.acacia#update_payment_intent-payment_method_options-bacs_debit), `PaymentIntent#update.payment_method_options.sepa_debit`, `PaymentIntent#update.payment_method_options.us_bank_account`, `PaymentIntent.payment_method_options.acss_debit`, `PaymentIntent.payment_method_options.au_becs_debit`, [PaymentIntent.payment_method_options.bacs_debit](/api/payment_intents/object?api-version=2025-02-24.acacia#payment_intent_object-payment_method_options-bacs_debit), `PaymentIntent.payment_method_options.sepa_debit`, `PaymentIntent.payment_method_options.us_bank_account` |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `target_date` | Added | `stripe.PaymentIntent.ConfirmParamsPaymentMethodOptionsAcssDebit`, `stripe.PaymentIntent.ConfirmParamsPaymentMethodOptionsAuBecsDebit`, `stripe.PaymentIntent.ConfirmParamsPaymentMethodOptionsBacsDebit`, `stripe.PaymentIntent.ConfirmParamsPaymentMethodOptionsSepaDebit`, `stripe.PaymentIntent.ConfirmParamsPaymentMethodOptionsUsBankAccount`, `stripe.PaymentIntent.CreateParamsPaymentMethodOptionsAcssDebit`, `stripe.PaymentIntent.CreateParamsPaymentMethodOptionsAuBecsDebit`, `stripe.PaymentIntent.CreateParamsPaymentMethodOptionsBacsDebit`, `stripe.PaymentIntent.CreateParamsPaymentMethodOptionsSepaDebit`, `stripe.PaymentIntent.CreateParamsPaymentMethodOptionsUsBankAccount`, `stripe.PaymentIntent.ModifyParamsPaymentMethodOptionsAcssDebit`, `stripe.PaymentIntent.ModifyParamsPaymentMethodOptionsAuBecsDebit`, `stripe.PaymentIntent.ModifyParamsPaymentMethodOptionsBacsDebit`, `stripe.PaymentIntent.ModifyParamsPaymentMethodOptionsSepaDebit`, `stripe.PaymentIntent.ModifyParamsPaymentMethodOptionsUsBankAccount`, `stripe.checkout.Session.CreateParamsPaymentMethodOptionsAcssDebit`, `stripe.checkout.Session.CreateParamsPaymentMethodOptionsAuBecsDebit`, [stripe.checkout.Session.CreateParamsPaymentMethodOptionsBacsDebit](/api/checkout/sessions/create?api-version=2025-02-24.acacia#create_checkout_session-payment_method_options-bacs_debit), [stripe.checkout.Session.CreateParamsPaymentMethodOptionsSepaDebit](/api/checkout/sessions/create?api-version=2025-02-24.acacia#create_checkout_session-payment_method_options-sepa_debit), `stripe.checkout.Session.CreateParamsPaymentMethodOptionsUsBankAccount`, `stripe.PaymentIntent.PaymentMethodOptions.AcssDebit`, `stripe.PaymentIntent.PaymentMethodOptions.AuBecsDebit`, `stripe.PaymentIntent.PaymentMethodOptions.BacsDebit`, `stripe.PaymentIntent.PaymentMethodOptions.SepaDebit`, `stripe.PaymentIntent.PaymentMethodOptions.UsBankAccount`, `stripe.checkout.Session.PaymentMethodOptions.AcssDebit`, `stripe.checkout.Session.PaymentMethodOptions.AuBecsDebit`, [stripe.checkout.Session.PaymentMethodOptions.BacsDebit](/api/checkout/sessions/create?api-version=2025-02-24.acacia#create_checkout_session-payment_method_options-bacs_debit), [stripe.checkout.Session.PaymentMethodOptions.SepaDebit](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-sepa_debit), `stripe.checkout.Session.PaymentMethodOptions.UsBankAccount` |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `target_date` | Added | `Checkout.Session.payment_method_options.acss_debit`, `Checkout.Session.payment_method_options.au_becs_debit`, [Checkout.Session.payment_method_options.bacs_debit](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-bacs_debit), [Checkout.Session.payment_method_options.sepa_debit](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-sepa_debit), `Checkout.Session.payment_method_options.us_bank_account`, `PaymentIntent.payment_method_options.acss_debit`, `PaymentIntent.payment_method_options.au_becs_debit`, [PaymentIntent.payment_method_options.bacs_debit](/api/payment_intents/object?api-version=2025-02-24.acacia#payment_intent_object-payment_method_options-bacs_debit), `PaymentIntent.payment_method_options.sepa_debit`, `PaymentIntent.payment_method_options.us_bank_account`, `PaymentIntentConfirmParams.payment_method_options.acss_debit`, `PaymentIntentConfirmParams.payment_method_options.au_becs_debit`, [PaymentIntentConfirmParams.payment_method_options.bacs_debit](/api/payment_intents/confirm?api-version=2025-02-24.acacia#confirm_payment_intent-payment_method_options-bacs_debit), `PaymentIntentConfirmParams.payment_method_options.sepa_debit`, `PaymentIntentConfirmParams.payment_method_options.us_bank_account`, `PaymentIntentCreateParams.payment_method_options.acss_debit`, `PaymentIntentCreateParams.payment_method_options.au_becs_debit`, [PaymentIntentCreateParams.payment_method_options.bacs_debit](/api/payment_intents/create?api-version=2025-02-24.acacia#create_payment_intent-payment_method_options-bacs_debit), `PaymentIntentCreateParams.payment_method_options.sepa_debit`, `PaymentIntentCreateParams.payment_method_options.us_bank_account`, `PaymentIntentUpdateParams.payment_method_options.acss_debit`, `PaymentIntentUpdateParams.payment_method_options.au_becs_debit`, [PaymentIntentUpdateParams.payment_method_options.bacs_debit](/api/payment_intents/update?api-version=2025-02-24.acacia#update_payment_intent-payment_method_options-bacs_debit), `PaymentIntentUpdateParams.payment_method_options.sepa_debit`, `PaymentIntentUpdateParams.payment_method_options.us_bank_account`, `checkout.SessionCreateParams.payment_method_options.acss_debit`, `checkout.SessionCreateParams.payment_method_options.au_becs_debit`, [checkout.SessionCreateParams.payment_method_options.bacs_debit](/api/checkout/sessions/create?api-version=2025-02-24.acacia#create_checkout_session-payment_method_options-bacs_debit), [checkout.SessionCreateParams.payment_method_options.sepa_debit](/api/checkout/sessions/create?api-version=2025-02-24.acacia#create_checkout_session-payment_method_options-sepa_debit), `checkout.SessionCreateParams.payment_method_options.us_bank_account` |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `target_date` | Added | `Checkout.Session.payment_method_options.acss_debit`, `Checkout.Session.payment_method_options.au_becs_debit`, [Checkout.Session.payment_method_options.bacs_debit](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-bacs_debit), [Checkout.Session.payment_method_options.sepa_debit](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-sepa_debit), `Checkout.Session.payment_method_options.us_bank_account`, `Checkout.SessionCreateParams.payment_method_options.acss_debit`, `Checkout.SessionCreateParams.payment_method_options.au_becs_debit`, [Checkout.SessionCreateParams.payment_method_options.bacs_debit](/api/checkout/sessions/create?api-version=2025-02-24.acacia#create_checkout_session-payment_method_options-bacs_debit), [Checkout.SessionCreateParams.payment_method_options.sepa_debit](/api/checkout/sessions/create?api-version=2025-02-24.acacia#create_checkout_session-payment_method_options-sepa_debit), `Checkout.SessionCreateParams.payment_method_options.us_bank_account`, `PaymentIntent.payment_method_options.acss_debit`, `PaymentIntent.payment_method_options.au_becs_debit`, [PaymentIntent.payment_method_options.bacs_debit](/api/payment_intents/object?api-version=2025-02-24.acacia#payment_intent_object-payment_method_options-bacs_debit), `PaymentIntent.payment_method_options.sepa_debit`, `PaymentIntent.payment_method_options.us_bank_account`, `PaymentIntentConfirmParams.payment_method_options.acss_debit`, `PaymentIntentConfirmParams.payment_method_options.au_becs_debit`, [PaymentIntentConfirmParams.payment_method_options.bacs_debit](/api/payment_intents/confirm?api-version=2025-02-24.acacia#confirm_payment_intent-payment_method_options-bacs_debit), `PaymentIntentConfirmParams.payment_method_options.sepa_debit`, `PaymentIntentConfirmParams.payment_method_options.us_bank_account`, `PaymentIntentCreateParams.payment_method_options.acss_debit`, `PaymentIntentCreateParams.payment_method_options.au_becs_debit`, [PaymentIntentCreateParams.payment_method_options.bacs_debit](/api/payment_intents/create?api-version=2025-02-24.acacia#create_payment_intent-payment_method_options-bacs_debit), `PaymentIntentCreateParams.payment_method_options.sepa_debit`, `PaymentIntentCreateParams.payment_method_options.us_bank_account`, `PaymentIntentUpdateParams.payment_method_options.acss_debit`, `PaymentIntentUpdateParams.payment_method_options.au_becs_debit`, [PaymentIntentUpdateParams.payment_method_options.bacs_debit](/api/payment_intents/update?api-version=2025-02-24.acacia#update_payment_intent-payment_method_options-bacs_debit), `PaymentIntentUpdateParams.payment_method_options.sepa_debit`, `PaymentIntentUpdateParams.payment_method_options.us_bank_account` |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `TargetDate` | Added | `CheckoutSessionPaymentMethodOptionsAcssDebitParams`, `CheckoutSessionPaymentMethodOptionsAcssDebit`, `CheckoutSessionPaymentMethodOptionsAuBecsDebitParams`, `CheckoutSessionPaymentMethodOptionsAuBecsDebit`, [CheckoutSessionPaymentMethodOptionsBacsDebitParams](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-bacs_debit), [CheckoutSessionPaymentMethodOptionsBacsDebit](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-bacs_debit), [CheckoutSessionPaymentMethodOptionsSepaDebitParams](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-sepa_debit), [CheckoutSessionPaymentMethodOptionsSepaDebit](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-sepa_debit), `CheckoutSessionPaymentMethodOptionsUsBankAccountParams`, `CheckoutSessionPaymentMethodOptionsUsBankAccount`, `PaymentIntentConfirmPaymentMethodOptionsAcssDebitParams`, `PaymentIntentConfirmPaymentMethodOptionsAuBecsDebitParams`, [PaymentIntentConfirmPaymentMethodOptionsBacsDebitParams](/api/payment_intents/confirm?api-version=2025-02-24.acacia#confirm_payment_intent-payment_method_options-bacs_debit), `PaymentIntentConfirmPaymentMethodOptionsSepaDebitParams`, `PaymentIntentConfirmPaymentMethodOptionsUsBankAccountParams`, `PaymentIntentPaymentMethodOptionsAcssDebitParams`, `PaymentIntentPaymentMethodOptionsAcssDebit`, `PaymentIntentPaymentMethodOptionsAuBecsDebitParams`, `PaymentIntentPaymentMethodOptionsAuBecsDebit`, [PaymentIntentPaymentMethodOptionsBacsDebitParams](/api/payment_intents/create?api-version=2025-02-24.acacia#create_payment_intent-payment_method_options-bacs_debit), [PaymentIntentPaymentMethodOptionsBacsDebit](/api/payment_intents/object?api-version=2025-02-24.acacia#payment_intent_object-payment_method_options-bacs_debit), `PaymentIntentPaymentMethodOptionsSepaDebitParams`, `PaymentIntentPaymentMethodOptionsSepaDebit`, `PaymentIntentPaymentMethodOptionsUsBankAccountParams`, `PaymentIntentPaymentMethodOptionsUsBankAccount` |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `TargetDate` | Added | `CheckoutSessionPaymentMethodOptionsAcssDebitOptions`, `CheckoutSessionPaymentMethodOptionsAcssDebit`, `CheckoutSessionPaymentMethodOptionsAuBecsDebitOptions`, `CheckoutSessionPaymentMethodOptionsAuBecsDebit`, [CheckoutSessionPaymentMethodOptionsBacsDebitOptions](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-bacs_debit), [CheckoutSessionPaymentMethodOptionsBacsDebit](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-bacs_debit), [CheckoutSessionPaymentMethodOptionsSepaDebitOptions](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-sepa_debit), [CheckoutSessionPaymentMethodOptionsSepaDebit](/api/checkout/sessions/object?api-version=2025-02-24.acacia#checkout_session_object-payment_method_options-sepa_debit), `CheckoutSessionPaymentMethodOptionsUsBankAccountOptions`, `CheckoutSessionPaymentMethodOptionsUsBankAccount`, `PaymentIntentPaymentMethodOptionsAcssDebitOptions`, `PaymentIntentPaymentMethodOptionsAcssDebit`, `PaymentIntentPaymentMethodOptionsAuBecsDebitOptions`, `PaymentIntentPaymentMethodOptionsAuBecsDebit`, [PaymentIntentPaymentMethodOptionsBacsDebitOptions](/api/payment_intents/create?api-version=2025-02-24.acacia#create_payment_intent-payment_method_options-bacs_debit), [PaymentIntentPaymentMethodOptionsBacsDebit](/api/payment_intents/object?api-version=2025-02-24.acacia#payment_intent_object-payment_method_options-bacs_debit), `PaymentIntentPaymentMethodOptionsSepaDebitOptions`, `PaymentIntentPaymentMethodOptionsSepaDebit`, `PaymentIntentPaymentMethodOptionsUsBankAccountOptions`, `PaymentIntentPaymentMethodOptionsUsBankAccount` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-02-24.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.5.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.5.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.6.0](https://github.com/stripe/stripe-python/releases/tag/v11.6.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.6.0](https://github.com/stripe/stripe-php/releases/tag/v16.6.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v28.4.0](https://github.com/stripe/stripe-java/releases/tag/v28.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.7.0](https://github.com/stripe/stripe-node/releases/tag/v17.7.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v81.4.0](https://github.com/stripe/stripe-go/releases/tag/v81.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v47.4.0](https://github.com/stripe/stripe-dotnet/releases/tag/v47.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
