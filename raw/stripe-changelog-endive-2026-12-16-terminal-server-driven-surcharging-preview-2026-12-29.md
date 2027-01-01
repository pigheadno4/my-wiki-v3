<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/terminal-server-driven-surcharging-preview -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Makes Terminal server-driven surcharging available in public preview

## What’s new

Makes [Terminal server-driven surcharging](https://docs.stripe.com/terminal/features/surcharges.md?terminal-sdk-platform=server-driven) available in public preview. Previously, it was available only to accounts in the private preview.

You can now collect surcharges using the following properties:

- When you hand off a PaymentIntent to a reader and collect card details, you can provide a surcharge notice in the [collect_config.surcharge_notice](https://docs.stripe.com/api/terminal/readers/collect_payment_method.md?api-version=2026-12-16.preview#collect_payment_method-collect_config-surcharge_notice) parameter.
- After you collect the PaymentMethod, the Reader object contains the maximum allowed surcharge amount in its [action.collect_payment_method.surcharge.maximum_amount](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method-surcharge-maximum_amount) property and whether surcharging is available for the PaymentMethod in its [action.collect_payment_method.surcharge.status](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method-surcharge-status) property.
- When you confirm a PaymentIntent on a reader, you can specify a surcharge amount in the [confirm_config.surcharge.amount](https://docs.stripe.com/api/terminal/readers/confirm_payment_intent.md?api-version=2026-12-16.preview#terminal_readers_confirm_payment_intent-confirm_config-surcharge-amount) parameter and configure surcharge consent in the [confirm_config.surcharge.consent](https://docs.stripe.com/api/terminal/readers/confirm_payment_intent.md?api-version=2026-12-16.preview#terminal_readers_confirm_payment_intent-confirm_config-surcharge-consent) parameter.
- After you collect the PaymentMethod or confirm the PaymentIntent, the Reader object contains the surcharge currency in its [action.collect_payment_method.currency](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method-currency) and [action.confirm_payment_intent.currency](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent-currency) properties, respectively. The currency is also included in the `terminal.reader.action_updated` and `terminal.reader.action_succeeded` webhook Events.

`currency` is returned only when surcharge data is present. It’s also omitted when the Reader action’s PaymentIntent belongs to a connected account, so read the currency from the PaymentIntent in that case.

## Impact

The new properties are now available in public preview, and they appear as typed parameters and properties in the preview SDKs. You don’t have to take any action unless you want to try surcharging with server-driven readers.

If you were using the private preview, update your integration to incorporate the following changes:

- Previously, you set the surcharge amount with the [confirm_config.amount_surcharge](https://docs.stripe.com/api/terminal/readers/confirm_payment_intent.md?api-version=2026-12-16.preview#terminal_readers_confirm_payment_intent-confirm_config-amount_surcharge) parameter. To set the surcharge amount when confirming a PaymentIntent, use the [confirm_config.surcharge.amount](https://docs.stripe.com/api/terminal/readers/confirm_payment_intent.md?api-version=2026-12-16.preview#terminal_readers_confirm_payment_intent-confirm_config-surcharge-amount) parameter instead.
- Previously, you had to request the PaymentIntent separately to get a surcharge’s currency. You can now find it in the Reader object’s [action.collect_payment_method.currency](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method-currency) and [action.confirm_payment_intent.currency](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent-currency) properties after taking the corresponding action, and in the `terminal.reader.action_updated` and `terminal.reader.action_succeeded` webhook events. You still need to request the PaymentIntent separately only when the Reader action’s PaymentIntent belongs to a connected account.

To learn how to implement surcharging with server-driven readers, see the [Surcharges guide](https://docs.stripe.com/terminal/features/surcharges.md?terminal-sdk-platform=server-driven).

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `surcharge_notice` | Added | [Terminal.Reader#collect_payment_method.collect_config](/api/terminal/readers/collect_payment_method?api-version=2026-12-16.preview#collect_payment_method-collect_config), [Terminal.Reader.action.collect_payment_method.collect_config](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method-collect_config) |
| `amount_surcharge`, `surcharge` | Added | [Terminal.Reader#confirm_payment_intent.confirm_config](/api/terminal/readers/confirm_payment_intent?api-version=2026-12-16.preview#terminal_readers_confirm_payment_intent-confirm_config), [Terminal.Reader.action.confirm_payment_intent.confirm_config](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent-confirm_config) |
| `currency`, `surcharge` | Added | [Terminal.Reader.action.collect_payment_method](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method) |
| `currency` | Added | [Terminal.Reader.action.confirm_payment_intent](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `surcharge_notice` | Added | [Terminal::Reader::Action::CollectPaymentMethod::CollectConfig](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method-collect_config), [Terminal::ReaderCollectPaymentMethodParams::CollectConfig](/api/terminal/readers/collect_payment_method?api-version=2026-12-16.preview#collect_payment_method-collect_config) |
| `amount_surcharge`, `surcharge` | Added | [Terminal::Reader::Action::ConfirmPaymentIntent::ConfirmConfig](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent-confirm_config), [Terminal::ReaderConfirmPaymentIntentParams::ConfirmConfig](/api/terminal/readers/confirm_payment_intent?api-version=2026-12-16.preview#terminal_readers_confirm_payment_intent-confirm_config) |
| `currency`, `surcharge` | Added | [Terminal::Reader::Action::CollectPaymentMethod](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method) |
| `currency` | Added | [Terminal::Reader::Action::ConfirmPaymentIntent](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `surcharge_notice` | Added | [Terminal.Reader.Action.CollectPaymentMethod.CollectConfig](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method-collect_config), [terminal.ReaderCollectPaymentMethodParamsCollectConfig](/api/terminal/readers/collect_payment_method?api-version=2026-12-16.preview#collect_payment_method-collect_config) |
| `amount_surcharge`, `surcharge` | Added | [Terminal.Reader.Action.ConfirmPaymentIntent.ConfirmConfig](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent-confirm_config), [terminal.ReaderConfirmPaymentIntentParamsConfirmConfig](/api/terminal/readers/confirm_payment_intent?api-version=2026-12-16.preview#terminal_readers_confirm_payment_intent-confirm_config) |
| `currency`, `surcharge` | Added | [Terminal.Reader.Action.CollectPaymentMethod](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method) |
| `currency` | Added | [Terminal.Reader.Action.ConfirmPaymentIntent](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `surcharge_notice` | Added | [Terminal.Reader.action.collect_payment_method.collect_config](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method-collect_config), [Terminal\Reader.collect_payment_method().$params.collect_config](/api/terminal/readers/collect_payment_method?api-version=2026-12-16.preview#collect_payment_method-collect_config) |
| `amount_surcharge`, `surcharge` | Added | [Terminal.Reader.action.confirm_payment_intent.confirm_config](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent-confirm_config), [Terminal\Reader.confirm_payment_intent().$params.confirm_config](/api/terminal/readers/confirm_payment_intent?api-version=2026-12-16.preview#terminal_readers_confirm_payment_intent-confirm_config) |
| `currency`, `surcharge` | Added | [Terminal.Reader.action.collect_payment_method](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method) |
| `currency` | Added | [Terminal.Reader.action.confirm_payment_intent](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `surchargeNotice` | Added | [terminal.Reader.action.collect_payment_method.collect_config](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method-collect_config), [terminal.ReaderCollectPaymentMethodParams.collect_config](/api/terminal/readers/collect_payment_method?api-version=2026-12-16.preview#collect_payment_method-collect_config) |
| `amountSurcharge`, `surcharge` | Added | [terminal.Reader.action.confirm_payment_intent.confirm_config](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent-confirm_config), [terminal.ReaderConfirmPaymentIntentParams.confirm_config](/api/terminal/readers/confirm_payment_intent?api-version=2026-12-16.preview#terminal_readers_confirm_payment_intent-confirm_config) |
| `currency`, `surcharge` | Added | [terminal.Reader.action.collect_payment_method](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method) |
| `currency` | Added | [terminal.Reader.action.confirm_payment_intent](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `surcharge_notice` | Added | [Terminal.Reader.action.collect_payment_method.collect_config](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method-collect_config), [Terminal.ReaderCollectPaymentMethodParams.collect_config](/api/terminal/readers/collect_payment_method?api-version=2026-12-16.preview#collect_payment_method-collect_config) |
| `amount_surcharge`, `surcharge` | Added | [Terminal.Reader.action.confirm_payment_intent.confirm_config](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent-confirm_config), [Terminal.ReaderConfirmPaymentIntentParams.confirm_config](/api/terminal/readers/confirm_payment_intent?api-version=2026-12-16.preview#terminal_readers_confirm_payment_intent-confirm_config) |
| `currency`, `surcharge` | Added | [Terminal.Reader.action.collect_payment_method](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method) |
| `currency` | Added | [Terminal.Reader.action.confirm_payment_intent](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `SurchargeNotice` | Added | [TerminalReaderActionCollectPaymentMethodCollectConfig](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method-collect_config), [TerminalReaderCollectPaymentMethodCollectConfigParams](/api/terminal/readers/collect_payment_method?api-version=2026-12-16.preview#collect_payment_method-collect_config) |
| `AmountSurcharge`, `Surcharge` | Added | [TerminalReaderActionConfirmPaymentIntentConfirmConfig](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent-confirm_config), [TerminalReaderConfirmPaymentIntentConfirmConfigParams](/api/terminal/readers/confirm_payment_intent?api-version=2026-12-16.preview#terminal_readers_confirm_payment_intent-confirm_config) |
| `Currency`, `Surcharge` | Added | [TerminalReaderActionCollectPaymentMethod](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method) |
| `Currency` | Added | [TerminalReaderActionConfirmPaymentIntent](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `SurchargeNotice` | Added | [Terminal.Reader.Action.CollectPaymentMethod.CollectConfig](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method-collect_config), [TerminalReaderCollectConfigOptions](/api/terminal/readers/collect_payment_method?api-version=2026-12-16.preview#collect_payment_method-collect_config) |
| `AmountSurcharge`, `Surcharge` | Added | [Terminal.Reader.Action.ConfirmPaymentIntent.ConfirmConfig](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent-confirm_config), [TerminalReaderConfirmConfigOptions](/api/terminal/readers/confirm_payment_intent?api-version=2026-12-16.preview#terminal_readers_confirm_payment_intent-confirm_config) |
| `Currency`, `Surcharge` | Added | [Terminal.Reader.Action.CollectPaymentMethod](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-collect_payment_method) |
| `Currency` | Added | [Terminal.Reader.Action.ConfirmPaymentIntent](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object-action-confirm_payment_intent) |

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
