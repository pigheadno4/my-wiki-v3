<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/opens-external-network-token-support-for-card-payments-to-public-preview -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds external network token support for card payments

## What’s new

Adds API support for processing payments with externally managed Visa and Mastercard network tokens. This enables businesses that self-vault network tokens or use third-party token vaults to pass those tokens directly to Stripe for payment processing.

When [creating a PaymentMethod](https://docs.stripe.com/api/payment_methods/create.md?api-version=2026-12-16.preview), you can provide the [card.network_token](https://docs.stripe.com/api/payment_methods/create.md?api-version=2026-12-16.preview#create_payment_method-card-network_token) parameter containing the token number, expiration date, and payment account reference.

When you don’t provide the full card number, you must provide the last four digits in the [card.last4](https://docs.stripe.com/api/payment_methods/create.md?api-version=2026-12-16.preview#create_payment_method-card-last4) parameter. They’re shown to cardholders in some contexts such as invoices, and Stripe can’t derive them from the token.

You can also provide network token credentials using the undocumented `payment_method_data.card` parameter when creating or updating a PaymentIntent or SetupIntent. It has the same structure as the PaymentMethod [card](https://docs.stripe.com/api/payment_methods/create.md?api-version=2026-12-16.preview#create_payment_method-card) parameter.

At charge time, use `payment_method_options.card.network_token` on a [PaymentIntent](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card-network_token) or [SetupIntent](https://docs.stripe.com/api/setup_intents/create.md?api-version=2026-12-16.preview#create_setup_intent-payment_method_options-card-network_token) to pass a cryptogram and electronic commerce indicator. You can also [update a PaymentMethod](https://docs.stripe.com/api/payment_methods/update.md?api-version=2026-12-16.preview#update_payment_method-card-network_token) to refresh the network token’s expiration date.

When you supply both a full card number and a network token, Stripe tries the network token first and falls back to the card number on eligible decline codes.

After the payment, the PaymentMethod’s [card.network_token](https://docs.stripe.com/api/payment_methods/object.md?api-version=2026-12-16.preview#payment_method_object-card-network_token) property contains details such as the token’s last four digits, expiration, and whether the token was used for the transaction. The Charge contains the same data in its [payment_method_details.card.network_token](https://docs.stripe.com/api/charges/object.md?api-version=2026-12-16.preview#charge_object-payment_method_details-card-network_token) property.

## Impact

If you manage your own network tokens or use a third-party vault, you can pass those tokens to Stripe through the API and SDKs without needing private preview access. Use the `card.network_token` parameter when creating or updating PaymentMethods, PaymentIntents, or SetupIntents. For implementation details, see the [processing external network tokens](https://docs.stripe.com/processing-external-network-tokens.md) guide.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `exp_month`, `exp_year`, `fingerprint`, `last4` | Added | [Charge.payment_method_details.card.network_token](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-network_token), [Charge.payment_method_details.card.wallet.link.funding_sources[].card.network_token](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-wallet-link-funding_sources-card-network_token), [Charge.payment_method_details.link.funding_sources[].card.network_token](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-link-funding_sources-card-network_token) |
| `last4`, `network_token` | Added | [PaymentMethod#create.card](/api/payment_methods/create?api-version=2026-12-16.preview#create_payment_method-card) |
| `network_token` | Added | [ConfirmationToken.payment_method_preview.card](/api/confirmation_tokens/object?api-version=2026-12-16.preview#confirmation_token_object-payment_method_preview-card), [PaymentIntent#confirm.payment_method_options.card](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntent#create.payment_method_options.card](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentMethod#update.card](/api/payment_methods/update?api-version=2026-12-16.preview#update_payment_method-card), [PaymentMethod.card](/api/payment_methods/object?api-version=2026-12-16.preview#payment_method_object-card), [SetupAttempt.payment_method_details.card](/api/setup_attempts/object?api-version=2026-12-16.preview#setup_attempt_object-payment_method_details-card), [SetupIntent#confirm.payment_method_options.card](/api/setup_intents/confirm?api-version=2026-12-16.preview#confirm_setup_intent-payment_method_options-card), [SetupIntent#create.payment_method_options.card](/api/setup_intents/create?api-version=2026-12-16.preview#create_setup_intent-payment_method_options-card), [SetupIntent#update.payment_method_options.card](/api/setup_intents/update?api-version=2026-12-16.preview#update_setup_intent-payment_method_options-card) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `exp_month`, `exp_year`, `fingerprint`, `last4` | Added | [Charge::PaymentMethodDetail::Card::NetworkToken](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-network_token), [Charge::PaymentMethodDetail::Card::Wallet::Link::FundingSource::Card::NetworkToken](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-wallet-link-funding_sources-card-network_token), [Charge::PaymentMethodDetail::Link::FundingSource::Card::NetworkToken](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-link-funding_sources-card-network_token) |
| `last4`, `network_token` | Added | [PaymentMethodCreateParams::Card](/api/payment_methods/create?api-version=2026-12-16.preview#create_payment_method-card) |
| `network_token` | Added | [ConfirmationToken::PaymentMethodPreview::Card](/api/confirmation_tokens/object?api-version=2026-12-16.preview#confirmation_token_object-payment_method_preview-card), [PaymentIntentConfirmParams::PaymentMethodOption::Card](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntentCreateParams::PaymentMethodOption::Card](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentMethod::Card](/api/payment_methods/object?api-version=2026-12-16.preview#payment_method_object-card), [PaymentMethodUpdateParams::Card](/api/payment_methods/update?api-version=2026-12-16.preview#update_payment_method-card), [SetupAttempt::PaymentMethodDetail::Card](/api/setup_attempts/object?api-version=2026-12-16.preview#setup_attempt_object-payment_method_details-card), [SetupIntentConfirmParams::PaymentMethodOption::Card](/api/setup_intents/confirm?api-version=2026-12-16.preview#confirm_setup_intent-payment_method_options-card), [SetupIntentCreateParams::PaymentMethodOption::Card](/api/setup_intents/create?api-version=2026-12-16.preview#create_setup_intent-payment_method_options-card), [SetupIntentUpdateParams::PaymentMethodOption::Card](/api/setup_intents/update?api-version=2026-12-16.preview#update_setup_intent-payment_method_options-card) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `exp_month`, `exp_year`, `fingerprint`, `last4` | Added | [Charge.PaymentMethodDetail.Card.NetworkToken](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-network_token), [Charge.PaymentMethodDetail.Card.Wallet.Link.FundingSource.Card.NetworkToken](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-wallet-link-funding_sources-card-network_token), [Charge.PaymentMethodDetail.Link.FundingSource.Card.NetworkToken](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-link-funding_sources-card-network_token) |
| `last4`, `network_token` | Added | [PaymentMethodCreateParamsCard](/api/payment_methods/create?api-version=2026-12-16.preview#create_payment_method-card) |
| `network_token` | Added | [ConfirmationToken.PaymentMethodPreview.Card](/api/confirmation_tokens/object?api-version=2026-12-16.preview#confirmation_token_object-payment_method_preview-card), [PaymentIntentConfirmParamsPaymentMethodOptionCard](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntentCreateParamsPaymentMethodOptionCard](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentMethod.Card](/api/payment_methods/object?api-version=2026-12-16.preview#payment_method_object-card), [PaymentMethodModifyParamsCard](/api/payment_methods/update?api-version=2026-12-16.preview#update_payment_method-card), [SetupAttempt.PaymentMethodDetail.Card](/api/setup_attempts/object?api-version=2026-12-16.preview#setup_attempt_object-payment_method_details-card), [SetupIntentConfirmParamsPaymentMethodOptionCard](/api/setup_intents/confirm?api-version=2026-12-16.preview#confirm_setup_intent-payment_method_options-card), [SetupIntentCreateParamsPaymentMethodOptionCard](/api/setup_intents/create?api-version=2026-12-16.preview#create_setup_intent-payment_method_options-card), [SetupIntentModifyParamsPaymentMethodOptionCard](/api/setup_intents/update?api-version=2026-12-16.preview#update_setup_intent-payment_method_options-card) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `exp_month`, `exp_year`, `fingerprint`, `last4` | Added | [Charge.payment_method_details.card.network_token](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-network_token), [Charge.payment_method_details.card.wallet.link.funding_sources[].card.network_token](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-wallet-link-funding_sources-card-network_token), [Charge.payment_method_details.link.funding_sources[].card.network_token](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-link-funding_sources-card-network_token) |
| `last4`, `network_token` | Added | [PaymentMethod.create().$params.card](/api/payment_methods/create?api-version=2026-12-16.preview#create_payment_method-card) |
| `network_token` | Added | [ConfirmationToken.payment_method_preview.card](/api/confirmation_tokens/object?api-version=2026-12-16.preview#confirmation_token_object-payment_method_preview-card), [PaymentIntent.confirm().$params.payment_method_options.card](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntent.create().$params.payment_method_options.card](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentMethod.card](/api/payment_methods/object?api-version=2026-12-16.preview#payment_method_object-card), [PaymentMethod.update().$params.card](/api/payment_methods/update?api-version=2026-12-16.preview#update_payment_method-card), [SetupAttempt.payment_method_details.card](/api/setup_attempts/object?api-version=2026-12-16.preview#setup_attempt_object-payment_method_details-card), [SetupIntent.confirm().$params.payment_method_options.card](/api/setup_intents/confirm?api-version=2026-12-16.preview#confirm_setup_intent-payment_method_options-card), [SetupIntent.create().$params.payment_method_options.card](/api/setup_intents/create?api-version=2026-12-16.preview#create_setup_intent-payment_method_options-card), [SetupIntent.update().$params.payment_method_options.card](/api/setup_intents/update?api-version=2026-12-16.preview#update_setup_intent-payment_method_options-card) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `expMonth`, `expYear`, `fingerprint`, `last4` | Added | [Charge.payment_method_details.card.network_token](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-network_token), [Charge.payment_method_details.card.wallet.link.funding_sources[].card.network_token](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-wallet-link-funding_sources-card-network_token), [Charge.payment_method_details.link.funding_sources[].card.network_token](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-link-funding_sources-card-network_token) |
| `last4`, `networkToken` | Added | [PaymentMethodCreateParams.card](/api/payment_methods/create?api-version=2026-12-16.preview#create_payment_method-card) |
| `networkToken` | Added | [ConfirmationToken.payment_method_preview.card](/api/confirmation_tokens/object?api-version=2026-12-16.preview#confirmation_token_object-payment_method_preview-card), [PaymentIntentConfirmParams.payment_method_options.card](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntentCreateParams.payment_method_options.card](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentMethod.card](/api/payment_methods/object?api-version=2026-12-16.preview#payment_method_object-card), [PaymentMethodUpdateParams.card](/api/payment_methods/update?api-version=2026-12-16.preview#update_payment_method-card), [SetupAttempt.payment_method_details.card](/api/setup_attempts/object?api-version=2026-12-16.preview#setup_attempt_object-payment_method_details-card), [SetupIntentConfirmParams.payment_method_options.card](/api/setup_intents/confirm?api-version=2026-12-16.preview#confirm_setup_intent-payment_method_options-card), [SetupIntentCreateParams.payment_method_options.card](/api/setup_intents/create?api-version=2026-12-16.preview#create_setup_intent-payment_method_options-card), [SetupIntentUpdateParams.payment_method_options.card](/api/setup_intents/update?api-version=2026-12-16.preview#update_setup_intent-payment_method_options-card) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `exp_month`, `exp_year`, `fingerprint`, `last4` | Added | [Charge.payment_method_details.card.network_token](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-network_token), [Charge.payment_method_details.card.wallet.link.funding_sources[].card.network_token](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-wallet-link-funding_sources-card-network_token), [Charge.payment_method_details.link.funding_sources[].card.network_token](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-link-funding_sources-card-network_token) |
| `last4`, `network_token` | Added | [PaymentMethodCreateParams.card](/api/payment_methods/create?api-version=2026-12-16.preview#create_payment_method-card) |
| `network_token` | Added | [ConfirmationToken.payment_method_preview.card](/api/confirmation_tokens/object?api-version=2026-12-16.preview#confirmation_token_object-payment_method_preview-card), [PaymentIntentConfirmParams.payment_method_options.card](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntentCreateParams.payment_method_options.card](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentMethod.card](/api/payment_methods/object?api-version=2026-12-16.preview#payment_method_object-card), [PaymentMethodUpdateParams.card](/api/payment_methods/update?api-version=2026-12-16.preview#update_payment_method-card), [SetupAttempt.payment_method_details.card](/api/setup_attempts/object?api-version=2026-12-16.preview#setup_attempt_object-payment_method_details-card), [SetupIntentConfirmParams.payment_method_options.card](/api/setup_intents/confirm?api-version=2026-12-16.preview#confirm_setup_intent-payment_method_options-card), [SetupIntentCreateParams.payment_method_options.card](/api/setup_intents/create?api-version=2026-12-16.preview#create_setup_intent-payment_method_options-card), [SetupIntentUpdateParams.payment_method_options.card](/api/setup_intents/update?api-version=2026-12-16.preview#update_setup_intent-payment_method_options-card) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `ExpMonth`, `ExpYear`, `Fingerprint`, `Last4` | Added | [ChargePaymentMethodDetailsCardNetworkToken](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-network_token), [ChargePaymentMethodDetailsCardWalletLinkFundingSourceCardNetworkToken](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-wallet-link-funding_sources-card-network_token), [ChargePaymentMethodDetailsLinkFundingSourceCardNetworkToken](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-link-funding_sources-card-network_token) |
| `Last4`, `NetworkToken` | Added | [PaymentMethodCardParams](/api/payment_methods/create?api-version=2026-12-16.preview#create_payment_method-card) |
| `NetworkToken` | Added | [ConfirmationTokenPaymentMethodPreviewCard](/api/confirmation_tokens/object?api-version=2026-12-16.preview#confirmation_token_object-payment_method_preview-card), [PaymentIntentConfirmPaymentMethodOptionsCardParams](/api/payment_intents/confirm?api-version=2026-12-16.preview#confirm_payment_intent-payment_method_options-card), [PaymentIntentPaymentMethodOptionsCardParams](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentMethodCard](/api/payment_methods/object?api-version=2026-12-16.preview#payment_method_object-card), [SetupAttemptPaymentMethodDetailsCard](/api/setup_attempts/object?api-version=2026-12-16.preview#setup_attempt_object-payment_method_details-card), [SetupIntentConfirmPaymentMethodOptionsCardParams](/api/setup_intents/confirm?api-version=2026-12-16.preview#confirm_setup_intent-payment_method_options-card), [SetupIntentPaymentMethodOptionsCardParams](/api/setup_intents/create?api-version=2026-12-16.preview#create_setup_intent-payment_method_options-card) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `ExpMonth`, `ExpYear`, `Fingerprint`, `Last4` | Added | [Charge.PaymentMethodDetails.Card.NetworkToken](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-network_token), [Charge.PaymentMethodDetails.Card.Wallet.Link.FundingSource.Card.NetworkToken](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-card-wallet-link-funding_sources-card-network_token), [Charge.PaymentMethodDetails.Link.FundingSource.Card.NetworkToken](/api/charges/object?api-version=2026-12-16.preview#charge_object-payment_method_details-link-funding_sources-card-network_token) |
| `Last4`, `NetworkToken` | Added | [PaymentMethodCardOptions](/api/payment_methods/create?api-version=2026-12-16.preview#create_payment_method-card) |
| `NetworkToken` | Added | [ConfirmationToken.PaymentMethodPreview.Card](/api/confirmation_tokens/object?api-version=2026-12-16.preview#confirmation_token_object-payment_method_preview-card), [PaymentIntentPaymentMethodOptionsCardOptions](/api/payment_intents/create?api-version=2026-12-16.preview#create_payment_intent-payment_method_options-card), [PaymentMethod.Card](/api/payment_methods/object?api-version=2026-12-16.preview#payment_method_object-card), [SetupAttempt.PaymentMethodDetails.Card](/api/setup_attempts/object?api-version=2026-12-16.preview#setup_attempt_object-payment_method_details-card), [SetupIntentPaymentMethodOptionsCardOptions](/api/setup_intents/create?api-version=2026-12-16.preview#create_setup_intent-payment_method_options-card) |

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
- [Adds support for account funding transactions on PaymentIntents](https://docs.stripe.com/changelog/endive/2026-12-16/account-funding-transactions-on-payment-intents.md)
- [Adds PaymentRecord support to Refunds](https://docs.stripe.com/changelog/endive/2026-12-16/adds-payment-record-support-for-refunds-in-public-preview.md)
- [Adds failure details to payment records and payment attempt records](https://docs.stripe.com/changelog/endive/2026-12-16/payment-record-failure-details.md)
