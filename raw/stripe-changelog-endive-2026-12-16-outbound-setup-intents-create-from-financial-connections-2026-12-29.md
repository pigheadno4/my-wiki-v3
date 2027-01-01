<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/outbound-setup-intents-create-from-financial-connections -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds an endpoint for creating Outbound Setup Intents from Financial Connections Accounts

## What’s new

Adds an endpoint to the Outbound Setup Intents API that creates an [Outbound Setup Intent](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/object.md?api-version=2026-12-16.preview) directly from a [Financial Connections](https://docs.stripe.com/financial-connections.md) account. Call [/v2/money_management/outbound_setup_intents/create_from_financial_connections](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create-outbound-setup-intent-from-financial-connections.md?api-version=2026-12-16.preview) and pass the ID of a [Financial Connections Account](https://docs.stripe.com/api/financial_connections/accounts/object.md?api-version=2026-12-16.preview) in the [financial_connections_account](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create-outbound-setup-intent-from-financial-connections.md?api-version=2026-12-16.preview#v2_create_outbound_setup_intent_from_financial_connections-financial_connections_account) parameter.

Optionally, you can specify either `payment` or `transfer` in the [usage_intent](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create-outbound-setup-intent-from-financial-connections.md?api-version=2026-12-16.preview#v2_create_outbound_setup_intent_from_financial_connections-usage_intent) parameter. If you don’t specify a value, the default is `payment`.

## Impact

If you use [Financial Connections](https://docs.stripe.com/financial-connections.md) to collect and verify bank account details, you can now [create an Outbound Setup Intent](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create-outbound-setup-intent-from-financial-connections.md?api-version=2026-12-16.preview) using that account’s ID. Provide a [Financial Connections Account](https://docs.stripe.com/api/financial_connections/accounts/object.md?api-version=2026-12-16.preview) ID instead of manually supplying bank account details. This removes the need to extract and re-enter account information when setting up payout methods in your [money management](https://docs.stripe.com/money-management.md) integration.

## Changes

#### REST API

| Endpoint | Change | Resource |
| --- | --- | --- |
| `create_from_financial_connections` | Added | [V2.MoneyManagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-12-16.preview#v2_outbound_setup_intent_object) |

#### Ruby

| Method | Change | Resource |
| --- | --- | --- |
| `create_from_financial_connections` | Added | [V2::MoneyManagement::OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-12-16.preview#v2_outbound_setup_intent_object) |

#### Python

| Method | Change | Resource |
| --- | --- | --- |
| `create_from_financial_connections` | Added | [v2.money_management.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-12-16.preview#v2_outbound_setup_intent_object) |

#### PHP

| Method | Change | Resource |
| --- | --- | --- |
| `create_from_financial_connections` | Added | [V2.MoneyManagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-12-16.preview#v2_outbound_setup_intent_object) |

#### Java

| Method | Change | Resource |
| --- | --- | --- |
| `create_from_financial_connections` | Added | [v2.moneymanagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-12-16.preview#v2_outbound_setup_intent_object) |

#### Node.js

| Method | Change | Resource |
| --- | --- | --- |
| `createFromFinancialConnections` | Added | [V2.MoneyManagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-12-16.preview#v2_outbound_setup_intent_object) |

#### Go

| Method | Change | Resource |
| --- | --- | --- |
| `CreateFromFinancialConnections` | Added | [V2MoneyManagementOutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-12-16.preview#v2_outbound_setup_intent_object) |

#### .NET

| Method | Change | Resource |
| --- | --- | --- |
| `CreateFromFinancialConnections` | Added | [V2.MoneyManagement.OutboundSetupIntent](/api/v2/money-management/outbound-setup-intents/object?api-version=2026-12-16.preview#v2_outbound_setup_intent_object) |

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
