<!-- Source URL: https://docs.stripe.com/changelog/2013-08-12/allows-description-email-fields-null -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Lets the description and email fields be null on several objects

## What’s new

Allows the `description` property on `Customer`, `Charge`, `InvoiceItem`, and `Recipient` objects, and the `email` property on `Customer` and `Recipient` objects, to be set to null by providing empty string values in POST requests.

## Impact

Allows setting `description` and `email` to null on various objects, providing more flexibility in how you manage data.

## Changes

#### REST API

| Fields | Change | From → to |
| --- | --- | --- |
| `Customer.description` | Changed | `string → nullable(string)` |
| `Charge.description` | Changed | `string → nullable(string)` |
| `InvoiceItem.description` | Changed | `string → nullable(string)` |
| `Recipient.description` | Changed | `string → nullable(string)` |
| `Customer.email` | Changed | `string → nullable(string)` |
| `Recipient.email` | Changed | `string → nullable(string)` |

#### Ruby

| Fields | Change | From → to |
| --- | --- | --- |
| `Customer.description` | Changed | `string → nullable(string)` |
| `Charge.description` | Changed | `string → nullable(string)` |
| `InvoiceItem.description` | Changed | `string → nullable(string)` |
| `Recipient.description` | Changed | `string → nullable(string)` |
| `Customer.email` | Changed | `string → nullable(string)` |
| `Recipient.email` | Changed | `string → nullable(string)` |

#### Python

| Fields | Change | From → to |
| --- | --- | --- |
| `Customer.description` | Changed | `string → nullable(string)` |
| `Charge.description` | Changed | `string → nullable(string)` |
| `InvoiceItem.description` | Changed | `string → nullable(string)` |
| `Recipient.description` | Changed | `string → nullable(string)` |
| `Customer.email` | Changed | `string → nullable(string)` |
| `Recipient.email` | Changed | `string → nullable(string)` |

#### PHP

| Fields | Change | From → to |
| --- | --- | --- |
| `Customer.description` | Changed | `string → nullable(string)` |
| `Charge.description` | Changed | `string → nullable(string)` |
| `InvoiceItem.description` | Changed | `string → nullable(string)` |
| `Recipient.description` | Changed | `string → nullable(string)` |
| `Customer.email` | Changed | `string → nullable(string)` |
| `Recipient.email` | Changed | `string → nullable(string)` |

#### Java

| Fields | Change | From → to |
| --- | --- | --- |
| `Customer.description` | Changed | `string → nullable(string)` |
| `Charge.description` | Changed | `string → nullable(string)` |
| `InvoiceItem.description` | Changed | `string → nullable(string)` |
| `Recipient.description` | Changed | `string → nullable(string)` |
| `Customer.email` | Changed | `string → nullable(string)` |
| `Recipient.email` | Changed | `string → nullable(string)` |

#### Node.js

| Fields | Change | From → to |
| --- | --- | --- |
| `Customer.description` | Changed | `string → string \| null` |
| `Charge.description` | Changed | `string → string \| null` |
| `InvoiceItem.description` | Changed | `string → string \| null` |
| `Recipient.description` | Changed | `string → string \| null` |
| `Customer.email` | Changed | `string → string \| null` |
| `Recipient.email` | Changed | `string → string \| null` |

#### Go

| Fields | Change | From → to |
| --- | --- | --- |
| `Customer.Description` | Changed | `string → nullable(string)` |
| `Charge.Description` | Changed | `string → nullable(string)` |
| `InvoiceItem.Description` | Changed | `string → nullable(string)` |
| `Recipient.Description` | Changed | `string → nullable(string)` |
| `Customer.Email` | Changed | `string → nullable(string)` |
| `Recipient.Email` | Changed | `string → nullable(string)` |

#### .NET

| Fields | Change | From → to |
| --- | --- | --- |
| `Customer.Description` | Changed | `string → nullable(string)` |
| `Charge.Description` | Changed | `string → nullable(string)` |
| `InvoiceItem.Description` | Changed | `string → nullable(string)` |
| `Recipient.Description` | Changed | `string → nullable(string)` |
| `Customer.Email` | Changed | `string → nullable(string)` |
| `Recipient.Email` | Changed | `string → nullable(string)` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2013-08-12`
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
