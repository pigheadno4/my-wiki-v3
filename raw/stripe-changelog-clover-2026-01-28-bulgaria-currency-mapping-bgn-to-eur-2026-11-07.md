<!-- Source URL: https://docs.stripe.com/changelog/clover/2026-01-28/bulgaria-currency-mapping-bgn-to-eur -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Changes currency mapping for Bulgaria from BGN to EUR

## What’s new

Changes the default currency mapping for Bulgaria (country code BG) from Bulgarian Lev (`BGN`) to Euro (`EUR`) across Stripe’s systems. This change removes `BGN` as a supported currency option in [terminal tipping configurations](https://docs.stripe.com/terminal/fleet/tipping.md). The update also modifies currency mappings in the Dashboard and various API specifications to reflect Bulgaria’s transition to the Euro.

## Impact

This change only affects Terminal integrations. If your Terminal tipping configuration specifies BGN for Bulgarian transactions, update it to use EUR, as this update aligns Stripe’s currency handling with Bulgaria’s official currency adoption.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `bgn` | Removed | [Terminal.Configuration#create.tipping](/api/terminal/configuration/create?api-version=2026-01-28.clover#create_terminal_configuration-tipping), [Terminal.Configuration#update.tipping](/api/terminal/configuration/update?api-version=2026-01-28.clover#update_terminal_configuration-tipping), [Terminal.Configuration.tipping](/api/terminal/configuration/object?api-version=2026-01-28.clover#terminal_configuration_object-tipping) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `bgn` | Removed | [Terminal::Configuration::Tipping](/api/terminal/configuration/object?api-version=2026-01-28.clover#terminal_configuration_object-tipping), [Terminal::ConfigurationCreateParams::Tipping](/api/terminal/configuration/create?api-version=2026-01-28.clover#create_terminal_configuration-tipping), [Terminal::ConfigurationUpdateParams::Tipping](/api/terminal/configuration/update?api-version=2026-01-28.clover#update_terminal_configuration-tipping) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `bgn` | Removed | [Terminal.Configuration.Tipping](/api/terminal/configuration/object?api-version=2026-01-28.clover#terminal_configuration_object-tipping), [terminal.ConfigurationCreateParamsTipping](/api/terminal/configuration/create?api-version=2026-01-28.clover#create_terminal_configuration-tipping), [terminal.ConfigurationModifyParamsTipping](/api/terminal/configuration/update?api-version=2026-01-28.clover#update_terminal_configuration-tipping) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `bgn` | Removed | [Terminal.Configuration.tipping](/api/terminal/configuration/object?api-version=2026-01-28.clover#terminal_configuration_object-tipping), [Terminal\Configuration.create().$params.tipping](/api/terminal/configuration/create?api-version=2026-01-28.clover#create_terminal_configuration-tipping), [Terminal\Configuration.update().$params.tipping](/api/terminal/configuration/update?api-version=2026-01-28.clover#update_terminal_configuration-tipping) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `bgn` | Removed | [terminal.Configuration.tipping](/api/terminal/configuration/object?api-version=2026-01-28.clover#terminal_configuration_object-tipping), [terminal.ConfigurationCreateParams.tipping](/api/terminal/configuration/create?api-version=2026-01-28.clover#create_terminal_configuration-tipping), [terminal.ConfigurationUpdateParams.tipping](/api/terminal/configuration/update?api-version=2026-01-28.clover#update_terminal_configuration-tipping) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `bgn` | Removed | [Terminal.Configuration.tipping](/api/terminal/configuration/object?api-version=2026-01-28.clover#terminal_configuration_object-tipping), [Terminal.ConfigurationCreateParams.tipping](/api/terminal/configuration/create?api-version=2026-01-28.clover#create_terminal_configuration-tipping), [Terminal.ConfigurationUpdateParams.tipping](/api/terminal/configuration/update?api-version=2026-01-28.clover#update_terminal_configuration-tipping) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Bgn` | Removed | [TerminalConfigurationTipping](/api/terminal/configuration/object?api-version=2026-01-28.clover#terminal_configuration_object-tipping), [TerminalConfigurationTippingParams](/api/terminal/configuration/update?api-version=2026-01-28.clover#update_terminal_configuration-tipping) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Bgn` | Removed | [Terminal.Configuration.Tipping](/api/terminal/configuration/object?api-version=2026-01-28.clover#terminal_configuration_object-tipping), [TerminalConfigurationTippingOptions](/api/terminal/configuration/update?api-version=2026-01-28.clover#update_terminal_configuration-tipping) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-01-28.clover`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v18.2.0](https://github.com/stripe/stripe-ruby/releases/tag/v18.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v14.2.0](https://github.com/stripe/stripe-python/releases/tag/v14.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v19.2.0](https://github.com/stripe/stripe-php/releases/tag/v19.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v31.2.0](https://github.com/stripe/stripe-java/releases/tag/v31.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v20.2.0](https://github.com/stripe/stripe-node/releases/tag/v20.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v84.2.0](https://github.com/stripe/stripe-go/releases/tag/v84.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v50.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v50.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
