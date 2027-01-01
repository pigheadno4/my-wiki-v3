<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/terminal-configuration-admin-menu-passcode -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds admin menu passcode to Terminal configurations

## What’s new

Adds the [reader_security](https://docs.stripe.com/api/terminal/configuration/create.md?api-version=2026-10-28.endive#create_configuration-reader_security) parameter, including the [admin_menu_passcode](https://docs.stripe.com/api/terminal/configuration/create.md?api-version=2026-10-28.endive#create_configuration-reader_security-admin_menu_passcode) child parameter, to the [Terminal Configuration](https://docs.stripe.com/api/terminal/configuration/object.md?api-version=2026-10-28.endive) object. Set `reader_security[admin_menu_passcode]` to configure the passcode required for accessing a Terminal reader’s admin menu. To remove the passcode, set the parameter to an empty string.

## Impact

Your Terminal readers have a default 5-digit passcode. To enhance security, you can now use `reader_security[admin_menu_passcode]` to remotely configure and retrieve custom admin menu passcodes for your readers.

For more information, see [Configure the admin menu passcode](https://docs.stripe.com/terminal/fleet/admin-menu-passcode.md).

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `reader_security` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [Terminal.Configuration#create](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [Terminal.Configuration#update](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `reader_security` | Added | [Terminal::Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [Terminal::ConfigurationCreateParams](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [Terminal::ConfigurationUpdateParams](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `reader_security` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [terminal.ConfigurationCreateParams](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [terminal.ConfigurationModifyParams](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `reader_security` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [Terminal\Configuration.create().$params](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [Terminal\Configuration.update().$params](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `readerSecurity` | Added | [terminal.Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [terminal.ConfigurationCreateParams](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [terminal.ConfigurationUpdateParams](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `reader_security` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [Terminal.ConfigurationCreateParams](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [Terminal.ConfigurationUpdateParams](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ReaderSecurity` | Added | [TerminalConfiguration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [TerminalConfigurationParams](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ReaderSecurity` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [Terminal.ConfigurationCreateOptions](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [Terminal.ConfigurationUpdateOptions](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-10-28.endive`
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

- [Adds support for the Stripe Terminal T600 reader](https://docs.stripe.com/changelog/endive/2026-10-28/stripe-terminal-t600-reader-availability.md)
