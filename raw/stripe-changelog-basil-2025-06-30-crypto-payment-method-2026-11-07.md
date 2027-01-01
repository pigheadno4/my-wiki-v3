<!-- Source URL: https://docs.stripe.com/changelog/basil/2025-06-30/crypto-payment-method -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for crypto payment method

## What’s new

This release adds support for the `crypto` payment method type in the [Payment Methods API](https://docs.stripe.com/api/payment_methods.md?api-version=2025-06-30.basil).

## Impact

If you have a Stripe account based in the US, you can now enable `crypto` as a payment method in your account. Learn more about [stablecoin payments](https://docs.stripe.com/payments/stablecoin-payments.md), including how to [accept crypto payments that settle as fiat](https://docs.stripe.com/payments/accept-stablecoin-payments.md) in your Stripe balance.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `crypto_payments` | Added | [Account#create.capabilities](/api/accounts/create?api-version=2025-06-30.basil#create_account-capabilities), [Account#update.capabilities](/api/accounts/update?api-version=2025-06-30.basil#update_account-capabilities), [Account.capabilities](/api/accounts/object?api-version=2025-06-30.basil#account_object-capabilities) |
| `crypto` | Added | [Charge.payment_method_details](/api/charges/object?api-version=2025-06-30.basil#charge_object-payment_method_details), [ConfirmationToken.payment_method_preview](/api/confirmation_tokens/object?api-version=2025-06-30.basil#confirmation_token_object-payment_method_preview), [ConfirmationToken.testHelpers#create.payment_method_data](/api/confirmation_tokens/test_create?api-version=2025-06-30.basil#test_create-payment_method_data), [PaymentIntent#confirm.payment_method_data](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_data), [PaymentIntent#confirm.payment_method_options](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_options), [PaymentIntent#create.payment_method_data](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_data), [PaymentIntent#create.payment_method_options](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_options), [PaymentIntent#update.payment_method_data](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_data), [PaymentIntent#update.payment_method_options](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_options), [PaymentIntent.payment_method_options](/api/payment_intents/object?api-version=2025-06-30.basil#payment_intent_object-payment_method_options), [PaymentMethod](/api/payment_methods/object?api-version=2025-06-30.basil), [PaymentMethod#create](/api/payment_methods/create?api-version=2025-06-30.basil), [SetupIntent#confirm.payment_method_data](/api/setup_intents/confirm?api-version=2025-06-30.basil#confirm_setup_intent-payment_method_data), [SetupIntent#create.payment_method_data](/api/setup_intents/create?api-version=2025-06-30.basil#create_setup_intent-payment_method_data), [SetupIntent#update.payment_method_data](/api/setup_intents/update?api-version=2025-06-30.basil#update_setup_intent-payment_method_data) |

| Values | Change | Enums |
| --- | --- | --- |
| `crypto` | Added | [Checkout.Session#create.payment_method_types](/api/checkout/sessions/create?api-version=2025-06-30.basil#create_checkout_session-payment_method_types) |
| `crypto` | Added | [ConfirmationToken.testHelpers#create.payment_method_data.type](/api/confirmation_tokens/test_create?api-version=2025-06-30.basil#test_create-payment_method_data-type), [PaymentIntent#confirm.payment_method_data.type](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_data-type), [PaymentIntent#create.payment_method_data.type](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_data-type), [PaymentIntent#update.payment_method_data.type](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_data-type), [SetupIntent#confirm.payment_method_data.type](/api/setup_intents/confirm?api-version=2025-06-30.basil#confirm_setup_intent-payment_method_data-type), [SetupIntent#create.payment_method_data.type](/api/setup_intents/create?api-version=2025-06-30.basil#create_setup_intent-payment_method_data-type), [SetupIntent#update.payment_method_data.type](/api/setup_intents/update?api-version=2025-06-30.basil#update_setup_intent-payment_method_data-type) |
| `crypto` | Added | [ConfirmationToken.payment_method_preview.type](/api/confirmation_tokens/object?api-version=2025-06-30.basil#confirmation_token_object-payment_method_preview-type), [PaymentMethod.type](/api/payment_methods/object?api-version=2025-06-30.basil#payment_method_object-type) |
| `crypto` | Added | [Customer#list_payment_methods.type](/api/payment_methods/customer_list?api-version=2025-06-30.basil#list_customer_payment_methods-type), [PaymentMethod#create.type](/api/payment_methods/create?api-version=2025-06-30.basil#create_payment_method-type), [PaymentMethod#list.type](/api/payment_methods/list?api-version=2025-06-30.basil#list_payment_methods-type) |
| `crypto` | Added | [Invoice#create.payment_settings.payment_method_types](/api/invoices/create?api-version=2025-06-30.basil#create_invoice-payment_settings-payment_method_types), [Invoice#update.payment_settings.payment_method_types](/api/invoices/update?api-version=2025-06-30.basil#update_invoice-payment_settings-payment_method_types), [Invoice.payment_settings.payment_method_types](/api/invoices/object?api-version=2025-06-30.basil#invoice_object-payment_settings-payment_method_types), [Subscription#create.payment_settings.payment_method_types](/api/subscriptions/create?api-version=2025-06-30.basil#create_subscription-payment_settings-payment_method_types), [Subscription#update.payment_settings.payment_method_types](/api/subscriptions/update?api-version=2025-06-30.basil#update_subscription-payment_settings-payment_method_types), [Subscription.payment_settings.payment_method_types](/api/subscriptions/object?api-version=2025-06-30.basil#subscription_object-payment_settings-payment_method_types) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `crypto_payments` | Added | [Account::Capability](/api/accounts/object?api-version=2025-06-30.basil#account_object-capabilities), [Account::CreateParams::Capability](/api/accounts/create?api-version=2025-06-30.basil#create_account-capabilities), [Account::UpdateParams::Capability](/api/accounts/update?api-version=2025-06-30.basil#update_account-capabilities) |
| `crypto` | Added | [Charge::PaymentMethodDetail](/api/charges/object?api-version=2025-06-30.basil#charge_object-payment_method_details), [ConfirmationToken::CreateParams::PaymentMethodDatum](/api/confirmation_tokens/test_create?api-version=2025-06-30.basil#test_create-payment_method_data), [ConfirmationToken::PaymentMethodPreview](/api/confirmation_tokens/object?api-version=2025-06-30.basil#confirmation_token_object-payment_method_preview), [PaymentIntent::ConfirmParams::PaymentMethodDatum](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_data), [PaymentIntent::ConfirmParams::PaymentMethodOption](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_options), [PaymentIntent::CreateParams::PaymentMethodDatum](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_data), [PaymentIntent::CreateParams::PaymentMethodOption](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_options), [PaymentIntent::PaymentMethodOption](/api/payment_intents/object?api-version=2025-06-30.basil#payment_intent_object-payment_method_options), [PaymentIntent::UpdateParams::PaymentMethodDatum](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_data), [PaymentIntent::UpdateParams::PaymentMethodOption](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_options), [PaymentMethod](/api/payment_methods/object?api-version=2025-06-30.basil), [PaymentMethod::CreateParams](/api/payment_methods/create?api-version=2025-06-30.basil), [SetupIntent::ConfirmParams::PaymentMethodDatum](/api/setup_intents/confirm?api-version=2025-06-30.basil#confirm_setup_intent-payment_method_data), [SetupIntent::CreateParams::PaymentMethodDatum](/api/setup_intents/create?api-version=2025-06-30.basil#create_setup_intent-payment_method_data), [SetupIntent::UpdateParams::PaymentMethodDatum](/api/setup_intents/update?api-version=2025-06-30.basil#update_setup_intent-payment_method_data) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `crypto_payments` | Added | [Account.Capability](/api/accounts/object?api-version=2025-06-30.basil#account_object-capabilities), [Account.CreateParamsCapability](/api/accounts/create?api-version=2025-06-30.basil#create_account-capabilities), [Account.ModifyParamsCapability](/api/accounts/update?api-version=2025-06-30.basil#update_account-capabilities) |
| `crypto` | Added | [Charge.PaymentMethodDetail](/api/charges/object?api-version=2025-06-30.basil#charge_object-payment_method_details), [ConfirmationToken.CreateParamsPaymentMethodDatum](/api/confirmation_tokens/test_create?api-version=2025-06-30.basil#test_create-payment_method_data), [ConfirmationToken.PaymentMethodPreview](/api/confirmation_tokens/object?api-version=2025-06-30.basil#confirmation_token_object-payment_method_preview), [PaymentIntent.ConfirmParamsPaymentMethodDatum](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_data), [PaymentIntent.ConfirmParamsPaymentMethodOption](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_options), [PaymentIntent.CreateParamsPaymentMethodDatum](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_data), [PaymentIntent.CreateParamsPaymentMethodOption](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_options), [PaymentIntent.ModifyParamsPaymentMethodDatum](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_data), [PaymentIntent.ModifyParamsPaymentMethodOption](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_options), [PaymentIntent.PaymentMethodOption](/api/payment_intents/object?api-version=2025-06-30.basil#payment_intent_object-payment_method_options), [PaymentMethod](/api/payment_methods/object?api-version=2025-06-30.basil), [PaymentMethod.CreateParams](/api/payment_methods/create?api-version=2025-06-30.basil), [SetupIntent.ConfirmParamsPaymentMethodDatum](/api/setup_intents/confirm?api-version=2025-06-30.basil#confirm_setup_intent-payment_method_data), [SetupIntent.CreateParamsPaymentMethodDatum](/api/setup_intents/create?api-version=2025-06-30.basil#create_setup_intent-payment_method_data), [SetupIntent.ModifyParamsPaymentMethodDatum](/api/setup_intents/update?api-version=2025-06-30.basil#update_setup_intent-payment_method_data) |

| Values | Change | Enums |
| --- | --- | --- |
| `crypto` | Added | [checkout.Session.CreateParams.payment_method_types](/api/checkout/sessions/create?api-version=2025-06-30.basil#create_checkout_session-payment_method_types) |
| `crypto` | Added | [ConfirmationToken.CreateParamsPaymentMethodDatum.type](/api/confirmation_tokens/test_create?api-version=2025-06-30.basil#test_create-payment_method_data-type), [PaymentIntent.ConfirmParamsPaymentMethodDatum.type](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_data-type), [PaymentIntent.CreateParamsPaymentMethodDatum.type](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_data-type), [PaymentIntent.ModifyParamsPaymentMethodDatum.type](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_data-type), [SetupIntent.ConfirmParamsPaymentMethodDatum.type](/api/setup_intents/confirm?api-version=2025-06-30.basil#confirm_setup_intent-payment_method_data-type), [SetupIntent.CreateParamsPaymentMethodDatum.type](/api/setup_intents/create?api-version=2025-06-30.basil#create_setup_intent-payment_method_data-type), [SetupIntent.ModifyParamsPaymentMethodDatum.type](/api/setup_intents/update?api-version=2025-06-30.basil#update_setup_intent-payment_method_data-type) |
| `crypto` | Added | [ConfirmationToken.PaymentMethodPreview.type](/api/confirmation_tokens/object?api-version=2025-06-30.basil#confirmation_token_object-payment_method_preview-type), [PaymentMethod.type](/api/payment_methods/object?api-version=2025-06-30.basil#payment_method_object-type) |
| `crypto` | Added | [Customer.ListPaymentMethodsParams.type](/api/payment_methods/customer_list?api-version=2025-06-30.basil#list_customer_payment_methods-type), [PaymentMethod.CreateParams.type](/api/payment_methods/create?api-version=2025-06-30.basil#create_payment_method-type), [PaymentMethod.ListParams.type](/api/payment_methods/list?api-version=2025-06-30.basil#list_payment_methods-type) |
| `crypto` | Added | [Invoice.CreateParamsPaymentSetting.payment_method_types](/api/invoices/create?api-version=2025-06-30.basil#create_invoice-payment_settings-payment_method_types), [Invoice.ModifyParamsPaymentSetting.payment_method_types](/api/invoices/update?api-version=2025-06-30.basil#update_invoice-payment_settings-payment_method_types), [Invoice.PaymentSetting.payment_method_types](/api/invoices/object?api-version=2025-06-30.basil#invoice_object-payment_settings-payment_method_types), [Subscription.CreateParamsPaymentSetting.payment_method_types](/api/subscriptions/create?api-version=2025-06-30.basil#create_subscription-payment_settings-payment_method_types), [Subscription.ModifyParamsPaymentSetting.payment_method_types](/api/subscriptions/update?api-version=2025-06-30.basil#update_subscription-payment_settings-payment_method_types), [Subscription.PaymentSetting.payment_method_types](/api/subscriptions/object?api-version=2025-06-30.basil#subscription_object-payment_settings-payment_method_types) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `crypto` | Added | [PaymentMethod](/api/payment_methods/object?api-version=2025-06-30.basil) |

| Values | Change | Enums |
| --- | --- | --- |
| `crypto` | Added | [ConfirmationToken.payment_method_preview.type](/api/confirmation_tokens/object?api-version=2025-06-30.basil#confirmation_token_object-payment_method_preview-type), [PaymentMethod.type](/api/payment_methods/object?api-version=2025-06-30.basil#payment_method_object-type) |
| `crypto` | Added | [Invoice.payment_settings.payment_method_types](/api/invoices/object?api-version=2025-06-30.basil#invoice_object-payment_settings-payment_method_types), [Subscription.payment_settings.payment_method_types](/api/subscriptions/object?api-version=2025-06-30.basil#subscription_object-payment_settings-payment_method_types) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `cryptoPayments` | Added | [Account.capabilities](/api/accounts/object?api-version=2025-06-30.basil#account_object-capabilities), [AccountCreateParams.capabilities](/api/accounts/create?api-version=2025-06-30.basil#create_account-capabilities), [AccountUpdateParams.capabilities](/api/accounts/update?api-version=2025-06-30.basil#update_account-capabilities) |
| `crypto` | Added | [Charge.payment_method_details](/api/charges/object?api-version=2025-06-30.basil#charge_object-payment_method_details), [ConfirmationToken.payment_method_preview](/api/confirmation_tokens/object?api-version=2025-06-30.basil#confirmation_token_object-payment_method_preview), [ConfirmationTokenCreateParams.payment_method_data](/api/confirmation_tokens/test_create?api-version=2025-06-30.basil#test_create-payment_method_data), [PaymentIntent.payment_method_options](/api/payment_intents/object?api-version=2025-06-30.basil#payment_intent_object-payment_method_options), [PaymentIntentConfirmParams.payment_method_data](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_data), [PaymentIntentConfirmParams.payment_method_options](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_options), [PaymentIntentCreateParams.payment_method_data](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_data), [PaymentIntentCreateParams.payment_method_options](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_options), [PaymentIntentUpdateParams.payment_method_data](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_data), [PaymentIntentUpdateParams.payment_method_options](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_options), [PaymentMethod](/api/payment_methods/object?api-version=2025-06-30.basil), [PaymentMethodCreateParams](/api/payment_methods/create?api-version=2025-06-30.basil), [SetupIntentConfirmParams.payment_method_data](/api/setup_intents/confirm?api-version=2025-06-30.basil#confirm_setup_intent-payment_method_data), [SetupIntentCreateParams.payment_method_data](/api/setup_intents/create?api-version=2025-06-30.basil#create_setup_intent-payment_method_data), [SetupIntentUpdateParams.payment_method_data](/api/setup_intents/update?api-version=2025-06-30.basil#update_setup_intent-payment_method_data) |

| Values | Change | Enums |
| --- | --- | --- |
| `crypto` | Added | [checkout.SessionCreateParams.paymentMethodTypes](/api/checkout/sessions/create?api-version=2025-06-30.basil#create_checkout_session-payment_method_types) |
| `crypto` | Added | [ConfirmationTokenCreateParams.payment_method_data.type](/api/confirmation_tokens/test_create?api-version=2025-06-30.basil#test_create-payment_method_data-type), [PaymentIntentConfirmParams.payment_method_data.type](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_data-type), [PaymentIntentCreateParams.payment_method_data.type](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_data-type), [PaymentIntentUpdateParams.payment_method_data.type](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_data-type), [SetupIntentConfirmParams.payment_method_data.type](/api/setup_intents/confirm?api-version=2025-06-30.basil#confirm_setup_intent-payment_method_data-type), [SetupIntentCreateParams.payment_method_data.type](/api/setup_intents/create?api-version=2025-06-30.basil#create_setup_intent-payment_method_data-type), [SetupIntentUpdateParams.payment_method_data.type](/api/setup_intents/update?api-version=2025-06-30.basil#update_setup_intent-payment_method_data-type) |
| `crypto` | Added | [CustomerListPaymentMethodsParams.type](/api/payment_methods/customer_list?api-version=2025-06-30.basil#list_customer_payment_methods-type), [PaymentMethodCreateParams.type](/api/payment_methods/create?api-version=2025-06-30.basil#create_payment_method-type), [PaymentMethodListParams.type](/api/payment_methods/list?api-version=2025-06-30.basil#list_payment_methods-type) |
| `crypto` | Added | [InvoiceCreateParams.payment_settings.paymentMethodTypes](/api/invoices/create?api-version=2025-06-30.basil#create_invoice-payment_settings-payment_method_types), [InvoiceUpdateParams.payment_settings.paymentMethodTypes](/api/invoices/update?api-version=2025-06-30.basil#update_invoice-payment_settings-payment_method_types), [SubscriptionCreateParams.payment_settings.paymentMethodTypes](/api/subscriptions/create?api-version=2025-06-30.basil#create_subscription-payment_settings-payment_method_types), [SubscriptionUpdateParams.payment_settings.paymentMethodTypes](/api/subscriptions/update?api-version=2025-06-30.basil#update_subscription-payment_settings-payment_method_types) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `crypto_payments` | Added | [Account.capabilities](/api/accounts/object?api-version=2025-06-30.basil#account_object-capabilities), [AccountCreateParams.capabilities](/api/accounts/create?api-version=2025-06-30.basil#create_account-capabilities), [AccountUpdateParams.capabilities](/api/accounts/update?api-version=2025-06-30.basil#update_account-capabilities) |
| `crypto` | Added | [Charge.payment_method_details](/api/charges/object?api-version=2025-06-30.basil#charge_object-payment_method_details), [ConfirmationToken.payment_method_preview](/api/confirmation_tokens/object?api-version=2025-06-30.basil#confirmation_token_object-payment_method_preview), [ConfirmationTokenCreateParams.testHelpers.payment_method_data](/api/confirmation_tokens/test_create?api-version=2025-06-30.basil#test_create-payment_method_data), [PaymentIntent.payment_method_options](/api/payment_intents/object?api-version=2025-06-30.basil#payment_intent_object-payment_method_options), [PaymentIntentConfirmParams.payment_method_data](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_data), [PaymentIntentConfirmParams.payment_method_options](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_options), [PaymentIntentCreateParams.payment_method_data](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_data), [PaymentIntentCreateParams.payment_method_options](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_options), [PaymentIntentUpdateParams.payment_method_data](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_data), [PaymentIntentUpdateParams.payment_method_options](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_options), [PaymentMethod](/api/payment_methods/object?api-version=2025-06-30.basil), [PaymentMethodCreateParams](/api/payment_methods/create?api-version=2025-06-30.basil), [SetupIntentConfirmParams.payment_method_data](/api/setup_intents/confirm?api-version=2025-06-30.basil#confirm_setup_intent-payment_method_data), [SetupIntentCreateParams.payment_method_data](/api/setup_intents/create?api-version=2025-06-30.basil#create_setup_intent-payment_method_data), [SetupIntentUpdateParams.payment_method_data](/api/setup_intents/update?api-version=2025-06-30.basil#update_setup_intent-payment_method_data) |

| Values | Change | Enums |
| --- | --- | --- |
| `crypto` | Added | [Checkout.SessionCreateParams.payment_method_types](/api/checkout/sessions/create?api-version=2025-06-30.basil#create_checkout_session-payment_method_types) |
| `crypto` | Added | [ConfirmationTokenCreateParams.testHelpers.payment_method_data.type](/api/confirmation_tokens/test_create?api-version=2025-06-30.basil#test_create-payment_method_data-type), [PaymentIntentConfirmParams.payment_method_data.type](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_data-type), [PaymentIntentCreateParams.payment_method_data.type](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_data-type), [PaymentIntentUpdateParams.payment_method_data.type](/api/payment_intents/update?api-version=2025-06-30.basil#update_payment_intent-payment_method_data-type), [SetupIntentConfirmParams.payment_method_data.type](/api/setup_intents/confirm?api-version=2025-06-30.basil#confirm_setup_intent-payment_method_data-type), [SetupIntentCreateParams.payment_method_data.type](/api/setup_intents/create?api-version=2025-06-30.basil#create_setup_intent-payment_method_data-type), [SetupIntentUpdateParams.payment_method_data.type](/api/setup_intents/update?api-version=2025-06-30.basil#update_setup_intent-payment_method_data-type) |
| `crypto` | Added | [ConfirmationToken.payment_method_preview.type](/api/confirmation_tokens/object?api-version=2025-06-30.basil#confirmation_token_object-payment_method_preview-type), [PaymentMethod.type](/api/payment_methods/object?api-version=2025-06-30.basil#payment_method_object-type) |
| `crypto` | Added | [CustomerListPaymentMethodsParams.type](/api/payment_methods/customer_list?api-version=2025-06-30.basil#list_customer_payment_methods-type), [PaymentMethodCreateParams.type](/api/payment_methods/create?api-version=2025-06-30.basil#create_payment_method-type), [PaymentMethodListParams.type](/api/payment_methods/list?api-version=2025-06-30.basil#list_payment_methods-type) |
| `crypto` | Added | [Invoice.payment_settings.payment_method_types](/api/invoices/object?api-version=2025-06-30.basil#invoice_object-payment_settings-payment_method_types), [InvoiceCreateParams.payment_settings.payment_method_types](/api/invoices/create?api-version=2025-06-30.basil#create_invoice-payment_settings-payment_method_types), [InvoiceUpdateParams.payment_settings.payment_method_types](/api/invoices/update?api-version=2025-06-30.basil#update_invoice-payment_settings-payment_method_types), [Subscription.payment_settings.payment_method_types](/api/subscriptions/object?api-version=2025-06-30.basil#subscription_object-payment_settings-payment_method_types), [SubscriptionCreateParams.payment_settings.payment_method_types](/api/subscriptions/create?api-version=2025-06-30.basil#create_subscription-payment_settings-payment_method_types), [SubscriptionUpdateParams.payment_settings.payment_method_types](/api/subscriptions/update?api-version=2025-06-30.basil#update_subscription-payment_settings-payment_method_types) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `CryptoPayments` | Added | [AccountCapabilities](/api/accounts/object?api-version=2025-06-30.basil#account_object-capabilities), [AccountCapabilitiesParams](/api/accounts/create?api-version=2025-06-30.basil#create_account-capabilities) |
| `Crypto` | Added | [ChargePaymentMethodDetails](/api/charges/object?api-version=2025-06-30.basil#charge_object-payment_method_details), [ConfirmationTokenPaymentMethodDataParams](/api/confirmation_tokens/test_create?api-version=2025-06-30.basil#test_create-payment_method_data), [ConfirmationTokenPaymentMethodPreview](/api/confirmation_tokens/object?api-version=2025-06-30.basil#confirmation_token_object-payment_method_preview), [PaymentIntentConfirmPaymentMethodDataParams](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_data), [PaymentIntentConfirmPaymentMethodOptionsParams](/api/payment_intents/confirm?api-version=2025-06-30.basil#confirm_payment_intent-payment_method_options), [PaymentIntentPaymentMethodDataParams](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_data), [PaymentIntentPaymentMethodOptions](/api/payment_intents/object?api-version=2025-06-30.basil#payment_intent_object-payment_method_options), [PaymentIntentPaymentMethodOptionsParams](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_options), [PaymentMethod](/api/payment_methods/object?api-version=2025-06-30.basil), [PaymentMethodParams](/api/payment_methods/create?api-version=2025-06-30.basil), [SetupIntentConfirmPaymentMethodDataParams](/api/setup_intents/confirm?api-version=2025-06-30.basil#confirm_setup_intent-payment_method_data), [SetupIntentPaymentMethodDataParams](/api/setup_intents/create?api-version=2025-06-30.basil#create_setup_intent-payment_method_data) |

| Values | Change | Enums |
| --- | --- | --- |
| `crypto` | Added | [ConfirmationTokenPaymentMethodPreview.Type](/api/confirmation_tokens/object?api-version=2025-06-30.basil#confirmation_token_object-payment_method_preview-type), [PaymentMethod.Type](/api/payment_methods/object?api-version=2025-06-30.basil#payment_method_object-type) |
| `crypto` | Added | [InvoicePaymentSettings.PaymentMethodTypes](/api/invoices/object?api-version=2025-06-30.basil#invoice_object-payment_settings-payment_method_types), [SubscriptionPaymentSettings.PaymentMethodTypes](/api/subscriptions/object?api-version=2025-06-30.basil#subscription_object-payment_settings-payment_method_types) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `CryptoPayments` | Added | [Account.Capabilities](/api/accounts/object?api-version=2025-06-30.basil#account_object-capabilities), [AccountCapabilitiesOptions](/api/accounts/create?api-version=2025-06-30.basil#create_account-capabilities) |
| `Crypto` | Added | [Charge.PaymentMethodDetails](/api/charges/object?api-version=2025-06-30.basil#charge_object-payment_method_details), [ConfirmationToken.PaymentMethodPreview](/api/confirmation_tokens/object?api-version=2025-06-30.basil#confirmation_token_object-payment_method_preview), [ConfirmationTokenPaymentMethodDataOptions](/api/confirmation_tokens/test_create?api-version=2025-06-30.basil#test_create-payment_method_data), [PaymentIntent.PaymentMethodOptions](/api/payment_intents/object?api-version=2025-06-30.basil#payment_intent_object-payment_method_options), [PaymentIntentPaymentMethodDataOptions](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_data), [PaymentIntentPaymentMethodOptionsOptions](/api/payment_intents/create?api-version=2025-06-30.basil#create_payment_intent-payment_method_options), [PaymentMethod](/api/payment_methods/object?api-version=2025-06-30.basil), [PaymentMethodCreateOptions](/api/payment_methods/create?api-version=2025-06-30.basil), [SetupIntentPaymentMethodDataOptions](/api/setup_intents/create?api-version=2025-06-30.basil#create_setup_intent-payment_method_data) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-06-30.basil`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v15.3.0](https://github.com/stripe/stripe-ruby/releases/tag/v15.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v12.3.0](https://github.com/stripe/stripe-python/releases/tag/v12.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v17.4.0](https://github.com/stripe/stripe-php/releases/tag/v17.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v29.3.0](https://github.com/stripe/stripe-java/releases/tag/v29.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v18.3.0](https://github.com/stripe/stripe-node/releases/tag/v18.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v82.3.0](https://github.com/stripe/stripe-go/releases/tag/v82.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v48.3.0](https://github.com/stripe/stripe-dotnet/releases/tag/v48.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds new plan types for Japan installments](https://docs.stripe.com/changelog/basil/2025-06-30/add_jp_installments_plan_types.md)
- [Adds support for saving Klarna payment methods](https://docs.stripe.com/changelog/basil/2025-06-30/klarna-saved-payment-methods.md)
- [Adds BUUT as a supported bank when using iDEAL](https://docs.stripe.com/changelog/basil/2025-06-30/ideal-buut-support.md)
