<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/2026-12-16-updates-terminal-reader-device-health-preview -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds device health information to Terminal readers

## What’s new

Adds [device health](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.preview#terminal_reader_object-device_health) reporting to the Terminal Reader API. You can identify readers with an unrecoverable tamper condition and [filter readers by health status](https://docs.stripe.com/api/terminal/readers/list.md?api-version=2026-12-16.preview#list_terminal_reader-device_health).

By default, device health assessments are available only for smart readers. If an assessment isn’t available for a reader, the API returns `unavailable` for [device_health](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.preview#terminal_reader_object-device_health) and an empty [device_health_details](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.preview#terminal_reader_object-device_health_details) array.

## Why is this a breaking change?

For integrations upgrading from private preview, `2026-12-16.preview` replaces `healthy` with `no_issues_detected` and `unhealthy` with `needs_attention` in `device_health` responses. The List Readers API no longer accepts `device_health=unhealthy`.

The `device_health` and `device_health_details` response properties are now always present and non-null. If a reader doesn’t have a device health assessment, the API returns `unavailable` and an empty array, respectively.

## Impact

If you used device health in private preview and upgrade to `2026-12-16.preview`, update any logic that checks for `healthy` or `unhealthy` in API responses. When listing readers, use `device_health=needs_attention` instead of `device_health=unhealthy`. You don’t need to make these changes if you stay on your existing API version.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `device_health`, `device_health_details` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object), [Terminal.Reader#list](/api/terminal/readers/list?api-version=2026-12-16.preview#list_terminal_reader) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `device_health`, `device_health_details` | Added | [Terminal::Reader](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object), [Terminal::ReaderListParams](/api/terminal/readers/list?api-version=2026-12-16.preview#list_terminal_reader) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `device_health`, `device_health_details` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object), [terminal.ReaderListParams](/api/terminal/readers/list?api-version=2026-12-16.preview#list_terminal_reader) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `device_health`, `device_health_details` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object), [Terminal\Reader.all().$params](/api/terminal/readers/list?api-version=2026-12-16.preview#list_terminal_reader) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `deviceHealth`, `deviceHealthDetails` | Added | [terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object), [terminal.ReaderListParams](/api/terminal/readers/list?api-version=2026-12-16.preview#list_terminal_reader) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `device_health`, `device_health_details` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object), [Terminal.ReaderListParams](/api/terminal/readers/list?api-version=2026-12-16.preview#list_terminal_reader) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DeviceHealth`, `DeviceHealthDetails` | Added | [TerminalReader](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object), [TerminalReaderListParams](/api/terminal/readers/list?api-version=2026-12-16.preview#list_terminal_reader) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `DeviceHealth`, `DeviceHealthDetails` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.preview#terminal_reader_object), [Terminal.ReaderListOptions](/api/terminal/readers/list?api-version=2026-12-16.preview#list_terminal_reader) |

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
