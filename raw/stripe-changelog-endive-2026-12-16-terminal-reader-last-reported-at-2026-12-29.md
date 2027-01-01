<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/terminal-reader-last-reported-at -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds a seconds-based timestamp for when a Terminal reader last reported to Stripe

## What’s new

Adds the [last_reported_at](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.endive#terminal_reader_object-last_reported_at) property to the Terminal [Reader](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.endive) object. Its value is the last time the reader reported to Stripe, measured in seconds since the Unix epoch. If the reader hasn’t reported to Stripe, `last_reported_at` is null.

The `last_reported_at` value is the same time as the existing [last_seen_at](https://docs.stripe.com/api/terminal/readers/object.md?api-version=2026-12-16.endive#terminal_reader_object-last_seen_at) property value, which is measured in milliseconds from the Unix epoch.

## Impact

When you [retrieve](https://docs.stripe.com/api/terminal/readers/retrieve.md?api-version=2026-12-16.endive) or [list](https://docs.stripe.com/api/terminal/readers/list.md?api-version=2026-12-16.endive) readers, you can use `last_reported_at` instead of `last_seen_at` to check when a reader was last active. That lets you compare the value to other timestamp properties measured in seconds, such as `created`, without needing to convert from milliseconds.

We recommend that new integrations use `last_reported_at` instead of `last_seen_at`.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `last_reported_at` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `last_reported_at` | Added | [Terminal::Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `last_reported_at` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `last_reported_at` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `lastReportedAt` | Added | [terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `last_reported_at` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `LastReportedAt` | Added | [TerminalReader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `LastReportedAt` | Added | [Terminal.Reader](/api/terminal/readers/object?api-version=2026-12-16.endive#terminal_reader_object) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v22.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.2.0](https://github.com/stripe/stripe-python/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.0.0](https://github.com/stripe/stripe-php/releases/tag/v24.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.0.0](https://github.com/stripe/stripe-java/releases/tag/v35.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.3.0](https://github.com/stripe/stripe-node/releases/tag/v23.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.3.0](https://github.com/stripe/stripe-go/releases/tag/v87.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.3.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Makes Terminal app deployment by API generally available](https://docs.stripe.com/changelog/endive/2026-12-16/launches-the-terminal-deploy-api-for-general-availability.md)
