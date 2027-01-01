<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/apple-pay-global-payouts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Apple Pay as a supported payout method for Global Payouts

## What’s new

Adds `apple_pay` as a [Payout Method](https://docs.stripe.com/api/v2/money-management/payout-methods/object.md?api-version=2026-11-18.preview) that can receive [Global Payouts](https://docs.stripe.com/global-payouts/send-money.md).

You can create an [Outbound Setup Intent](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create.md?api-version=2026-11-18.preview) with [payout_method_data.type](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create.md?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data-type)set to `apple_pay` to register an Apple Pay payout method. The resulting Payout Method includes an [apple_pay](https://docs.stripe.com/api/v2/money-management/payout-methods/object.md?api-version=2026-11-18.preview#v2_payout_method_object-apple_pay) property containing Apple Pay card details such as the last four digits, expiration date, fingerprint, and supported currencies.

After the initial setup, you can [create a Payout Intent](https://docs.stripe.com/api/v2/money-management/payout-intents/create.md?api-version=2026-11-18.preview) and set the [payout_method](https://docs.stripe.com/api/v2/money-management/payout-intents/create.md?api-version=2026-11-18.preview#v2_create_payout_intents-to-payout_method) parameter to the ID of the Apple Pay Payout Method.

Learn more about [Apple Pay Global Payouts](https://docs.stripe.com/global-payouts/send-money/apple-pay.md).

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `apple_pay` | Added | [V2.MoneyManagement.OutboundSetupIntent#create.payout_method_data](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data), [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object) |

| Value | Change | Enums |
| --- | --- | --- |
| `apple_pay` | Added | [V2.MoneyManagement.PayoutMethod.type](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object-type), [V2.MoneyManagement.OutboundSetupIntent#create.payout_method_data.type](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data-type), [V2.MoneyManagement.OutboundSetupIntent#update.payout_method_data.type](/api/v2/money-management/outbound-setup-intents/update?api-version=2026-11-18.preview#v2_update_outbound_setup_intents-payout_method_data-type) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `apple_pay` | Added | [V2::MoneyManagement::OutboundSetupIntentCreateParams::PayoutMethodDatum](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data), [V2::MoneyManagement::PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `apple_pay` | Added | [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object), [v2.money_management.OutboundSetupIntentCreateParamsPayoutMethodDatum](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data) |

| Value | Change | Enums |
| --- | --- | --- |
| `apple_pay` | Added | [V2.MoneyManagement.PayoutMethod.type](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object-type), [v2.money_management.OutboundSetupIntentCreateParamsPayoutMethodDatum.type](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data-type), [v2.money_management.OutboundSetupIntentModifyParamsPayoutMethodDatum.type](/api/v2/money-management/outbound-setup-intents/update?api-version=2026-11-18.preview#v2_update_outbound_setup_intents-payout_method_data-type) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `apple_pay` | Added | [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object), [V2\MoneyManagement\OutboundSetupIntent.create().$params.payout_method_datum](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data) |

| Value | Change | Enum |
| --- | --- | --- |
| `apple_pay` | Added | [V2.MoneyManagement.PayoutMethod.type](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object-type) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `applePay` | Added | [v2.moneymanagement.OutboundSetupIntentCreateParams.payout_method_data](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data), [v2.moneymanagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object) |

| Value | Change | Enums |
| --- | --- | --- |
| `apple_pay` | Added | [v2.moneymanagement.OutboundSetupIntentCreateParams.payout_method_data.type](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data-type), [v2.moneymanagement.OutboundSetupIntentUpdateParams.payout_method_data.type](/api/v2/money-management/outbound-setup-intents/update?api-version=2026-11-18.preview#v2_update_outbound_setup_intents-payout_method_data-type) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `apple_pay` | Added | [V2.MoneyManagement.OutboundSetupIntentCreateParams.payout_method_data](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data), [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object) |

| Value | Change | Enums |
| --- | --- | --- |
| `apple_pay` | Added | [V2.MoneyManagement.PayoutMethod.type](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object-type), [V2.MoneyManagement.OutboundSetupIntentCreateParams.payout_method_data.type](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data-type), [V2.MoneyManagement.OutboundSetupIntentUpdateParams.payout_method_data.type](/api/v2/money-management/outbound-setup-intents/update?api-version=2026-11-18.preview#v2_update_outbound_setup_intents-payout_method_data-type) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ApplePay` | Added | [V2MoneyManagementOutboundSetupIntentPayoutMethodDataParams](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data), [V2MoneyManagementPayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object) |

| Value | Change | Enum |
| --- | --- | --- |
| `apple_pay` | Added | [V2MoneyManagementPayoutMethod.Type](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object-Type) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ApplePay` | Added | [V2.MoneyManagement.PayoutMethod](/api/v2/money-management/payout-methods/object?api-version=2026-11-18.preview#v2_payout_method_object), [V2MoneyManagementOutboundSetupIntentPayoutMethodDataOptions](/api/v2/money-management/outbound-setup-intents/create?api-version=2026-11-18.preview#v2_create_outbound_setup_intents-payout_method_data) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-11-18.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v21.2.0-beta.1](https://github.com/stripe/stripe-ruby/releases/tag/v21.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.2.0b1](https://github.com/stripe/stripe-python/releases/tag/v17.2.0b1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v23.2.0-beta.1](https://github.com/stripe/stripe-php/releases/tag/v23.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v34.3.0-beta.1](https://github.com/stripe/stripe-java/releases/tag/v34.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.3.0-beta.1](https://github.com/stripe/stripe-node/releases/tag/v23.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.3.0-beta.1](https://github.com/stripe/stripe-go/releases/tag/v87.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.3.0-beta.1](https://github.com/stripe/stripe-dotnet/releases/tag/v53.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
