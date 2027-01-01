<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/stripe-terminal-t600-reader-availability -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for the Stripe Terminal T600 reader

## What’s new

The `stripe_t600` and `simulated_stripe_t600` values for the [device_type](https://docs.stripe.com/api/terminal/readers/list.md?api-version=2026-10-28.endive#list_terminal_reader-device_type) parameter are now available to all Terminal API integrations. Use these values to filter the list of [Readers](https://docs.stripe.com/api/terminal/readers/list.md?api-version=2026-10-28.endive#list_terminal_reader-device_type). They can also appear in a Reader’s [device_type](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-10-28.endive#terminal_reader_object-device_type) property.

The [stripe_t600](https://docs.stripe.com/api/terminal/configuration/object.md?api-version=2026-10-28.endive#terminal_configuration_object-stripe_t600) configuration object is also available to all Terminal API integrations. Use its [splashscreen](https://docs.stripe.com/api/terminal/configuration/create.md?api-version=2026-10-28.endive#create_configuration-stripe_t600-splashscreen) parameter to customize the T600 splash screen when you [create](https://docs.stripe.com/api/terminal/configuration/create.md?api-version=2026-10-28.endive) or [update](https://docs.stripe.com/api/terminal/configuration/update.md?api-version=2026-10-28.endive) a Terminal configuration.

## Impact

Follow the [setup guide](https://docs.stripe.com/terminal/payments/setup-reader/stripe-reader-t600.md) to integrate a Stripe Reader T600. To apply reader settings, see [Terminal configurations](https://docs.stripe.com/terminal/fleet/configurations-overview.md). You don’t need to change existing integrations.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `stripe_t600` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [Terminal.Configuration#create](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [Terminal.Configuration#update](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

| Values | Change | Enums |
| --- | --- | --- |
| `simulated_stripe_t600`, `stripe_t600` | Added | [Terminal.Reader#list.device_type](/api/terminal/readers/list?api-version=2026-10-28.endive#list_terminal_reader-device_type), [Terminal.Reader.device_type](/api/terminal/readers/object?api-version=2026-10-28.endive#terminal_reader_object-device_type) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `stripe_t600` | Added | [Terminal::Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [Terminal::ConfigurationCreateParams](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [Terminal::ConfigurationUpdateParams](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `stripe_t600` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [terminal.ConfigurationCreateParams](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [terminal.ConfigurationModifyParams](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

| Values | Change | Enums |
| --- | --- | --- |
| `simulated_stripe_t600`, `stripe_t600` | Added | [terminal.ReaderListParams.device_type](/api/terminal/readers/list?api-version=2026-10-28.endive#list_terminal_reader-device_type), [Terminal.Reader.device_type](/api/terminal/readers/object?api-version=2026-10-28.endive#terminal_reader_object-device_type) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `stripe_t600` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [Terminal\Configuration.create().$params](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [Terminal\Configuration.update().$params](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

| Values | Change | Enum |
| --- | --- | --- |
| `simulated_stripe_t600`, `stripe_t600` | Added | [Terminal.Reader.device_type](/api/terminal/readers/object?api-version=2026-10-28.endive#terminal_reader_object-device_type) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `stripeT600` | Added | [terminal.Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [terminal.ConfigurationCreateParams](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [terminal.ConfigurationUpdateParams](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

| Values | Change | Enum |
| --- | --- | --- |
| `simulated_stripe_t600`, `stripe_t600` | Added | [terminal.ReaderListParams.deviceType](/api/terminal/readers/list?api-version=2026-10-28.endive#list_terminal_reader-device_type) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `stripe_t600` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [Terminal.ConfigurationCreateParams](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [Terminal.ConfigurationUpdateParams](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

| Values | Change | Enums |
| --- | --- | --- |
| `simulated_stripe_t600`, `stripe_t600` | Added | [Terminal.ReaderListParams.device_type](/api/terminal/readers/list?api-version=2026-10-28.endive#list_terminal_reader-device_type), [Terminal.Reader.device_type](/api/terminal/readers/object?api-version=2026-10-28.endive#terminal_reader_object-device_type) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `StripeT600` | Added | [TerminalConfiguration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [TerminalConfigurationParams](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

| Values | Change | Enum |
| --- | --- | --- |
| `simulated_stripe_t600`, `stripe_t600` | Added | [TerminalReader.DeviceType](/api/terminal/readers/object?api-version=2026-10-28.endive#terminal_reader_object-device_type) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `StripeT600` | Added | [Terminal.Configuration](/api/terminal/configuration/object?api-version=2026-10-28.endive#terminal_configuration_object), [Terminal.ConfigurationCreateOptions](/api/terminal/configuration/create?api-version=2026-10-28.endive#create_configuration), [Terminal.ConfigurationUpdateOptions](/api/terminal/configuration/update?api-version=2026-10-28.endive#update_configuration) |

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

- [Adds admin menu passcode to Terminal configurations](https://docs.stripe.com/changelog/endive/2026-10-28/terminal-configuration-admin-menu-passcode.md)
