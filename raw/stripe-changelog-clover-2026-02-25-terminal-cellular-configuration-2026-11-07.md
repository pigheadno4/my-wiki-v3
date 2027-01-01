<!-- Source URL: https://docs.stripe.com/changelog/clover/2026-02-25/terminal-cellular-configuration -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the ability to manage cellular connectivity settings for Terminal readers

## What’s new

Adds the [cellular](https://docs.stripe.com/api/terminal/configuration/object.md?api-version=2026-02-25.clover#terminal_configuration_object-cellular) hash to the [Configuration](https://docs.stripe.com/api/terminal/configuration/object.md?api-version=2026-02-25.clover) object for Terminal readers. The [cellular.enabled](https://docs.stripe.com/api/terminal/configuration/object.md?api-version=2026-02-25.clover#terminal_configuration_object-cellular-enabled) parameter allows you to configure whether a cellular-capable Terminal reader can connect to the internet over cellular connectivity.

## Impact

You can now programmatically manage cellular connectivity settings for your Terminal readers. This enables you to:

- Configure cellular connectivity settings when [creating Terminal configurations](https://docs.stripe.com/api/terminal/configuration/create.md?api-version=2026-02-25.clover)
- Modify cellular connectivity settings when [updating existing configurations](https://docs.stripe.com/api/terminal/configuration/update.md?api-version=2026-02-25.clover)
- Retrieve cellular configuration status when [fetching Terminal configuration details](https://docs.stripe.com/api/terminal/configuration/retrieve.md?api-version=2026-02-25.clover)

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `cellular` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-02-25.clover), [Terminal.Configuration#create](/api/terminal/configuration/create?api-version=2026-02-25.clover#create_terminal_configuration), [Terminal.Configuration#update](/api/terminal/configuration/update?api-version=2026-02-25.clover#update_terminal_configuration) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `cellular` | Added | [Terminal::Configuration](/api/terminal/configuration/object?api-version=2026-02-25.clover), [Terminal::ConfigurationCreateParams](/api/terminal/configuration/create?api-version=2026-02-25.clover#create_terminal_configuration), [Terminal::ConfigurationUpdateParams](/api/terminal/configuration/update?api-version=2026-02-25.clover#update_terminal_configuration) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `cellular` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-02-25.clover), [terminal.ConfigurationCreateParams](/api/terminal/configuration/create?api-version=2026-02-25.clover#create_terminal_configuration), [terminal.ConfigurationModifyParams](/api/terminal/configuration/update?api-version=2026-02-25.clover#update_terminal_configuration) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `cellular` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-02-25.clover), [Terminal\Configuration.create().$params](/api/terminal/configuration/create?api-version=2026-02-25.clover#create_terminal_configuration), [Terminal\Configuration.update().$params](/api/terminal/configuration/update?api-version=2026-02-25.clover#update_terminal_configuration) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `cellular` | Added | [terminal.Configuration](/api/terminal/configuration/object?api-version=2026-02-25.clover), [terminal.ConfigurationCreateParams](/api/terminal/configuration/create?api-version=2026-02-25.clover#create_terminal_configuration), [terminal.ConfigurationUpdateParams](/api/terminal/configuration/update?api-version=2026-02-25.clover#update_terminal_configuration) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `cellular` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-02-25.clover), [Terminal.ConfigurationCreateParams](/api/terminal/configuration/create?api-version=2026-02-25.clover#create_terminal_configuration), [Terminal.ConfigurationUpdateParams](/api/terminal/configuration/update?api-version=2026-02-25.clover#update_terminal_configuration) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Cellular` | Added | [TerminalConfiguration](/api/terminal/configuration/object?api-version=2026-02-25.clover), [TerminalConfigurationParams](/api/terminal/configuration/update?api-version=2026-02-25.clover#update_terminal_configuration) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Cellular` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-02-25.clover), [Terminal.ConfigurationCreateOptions](/api/terminal/configuration/create?api-version=2026-02-25.clover#create_terminal_configuration), [Terminal.ConfigurationUpdateOptions](/api/terminal/configuration/update?api-version=2026-02-25.clover#update_terminal_configuration) |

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

- [Adds Terminal reader and location to payment method details](https://docs.stripe.com/changelog/clover/2026-02-25/terminal-reader-and-location.md)
- [Adds support for uploading Terminal Wi-Fi certificates and private keys](https://docs.stripe.com/changelog/clover/2026-02-25/terminal-wifi-certificates-and-private-keys.md)
- [Adds support for the Stripe Reader S710](https://docs.stripe.com/changelog/clover/2026-02-25/stripe-reader-s710.md)
