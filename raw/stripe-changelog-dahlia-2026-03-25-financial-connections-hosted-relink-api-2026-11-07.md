<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-03-25/financial-connections-hosted-relink-api -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds hosted relink flow for Financial Connections

## What’s new

Adds the ability to configure a [hosted relink flow](https://docs.stripe.com/financial-connections/relink/hosted.md#api-integration) when creating a [Financial Connections Session](https://docs.stripe.com/api/financial_connections/sessions/create.md?api-version=2026-03-25.preview). Previously, you could only configure a hosted relink flow through the Stripe Dashboard.

## Impact

This API offers more flexibility in processing high volumes of accounts, and allows you to customize emails or notifications by providing a link to the hosted page.

To request access to this preview feature, [email us](mailto:financial-connections-beta+hosted-relink-api@stripe.com).

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `hosted`, `ui_mode` | Added | [FinancialConnections.Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview), [FinancialConnections.Session#create](/api/financial_connections/sessions/create?api-version=2026-03-25.preview) |
| `url` | Added | [FinancialConnections.Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `hosted`, `ui_mode` | Added | [FinancialConnections::Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview), [FinancialConnections::SessionCreateParams](/api/financial_connections/sessions/create?api-version=2026-03-25.preview) |
| `url` | Added | [FinancialConnections::Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `hosted`, `ui_mode` | Added | [FinancialConnections.Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview), [financial_connections.SessionCreateParams](/api/financial_connections/sessions/create?api-version=2026-03-25.preview) |
| `url` | Added | [FinancialConnections.Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `hosted`, `ui_mode` | Added | [FinancialConnections.Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview), [FinancialConnections\Session.create().$params](/api/financial_connections/sessions/create?api-version=2026-03-25.preview) |
| `url` | Added | [FinancialConnections.Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `hosted`, `uiMode` | Added | [financialconnections.Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview), [financialconnections.SessionCreateParams](/api/financial_connections/sessions/create?api-version=2026-03-25.preview) |
| `url` | Added | [financialconnections.Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `hosted`, `ui_mode` | Added | [FinancialConnections.Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview), [FinancialConnections.SessionCreateParams](/api/financial_connections/sessions/create?api-version=2026-03-25.preview) |
| `url` | Added | [FinancialConnections.Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Hosted`, `UIMode` | Added | [FinancialConnectionsSession](/api/financial_connections/sessions/object?api-version=2026-03-25.preview), [FinancialConnectionsSessionParams](/api/financial_connections/sessions/create?api-version=2026-03-25.preview) |
| `URL` | Added | [FinancialConnectionsSession](/api/financial_connections/sessions/object?api-version=2026-03-25.preview) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Hosted`, `UiMode` | Added | [FinancialConnections.Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview), [FinancialConnections.SessionCreateOptions](/api/financial_connections/sessions/create?api-version=2026-03-25.preview) |
| `Url` | Added | [FinancialConnections.Session](/api/financial_connections/sessions/object?api-version=2026-03-25.preview) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-03-25.preview`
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
