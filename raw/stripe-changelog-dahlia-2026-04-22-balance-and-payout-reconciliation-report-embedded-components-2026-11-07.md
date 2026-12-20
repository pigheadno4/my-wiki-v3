<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-04-22/balance-and-payout-reconciliation-report-embedded-components -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds balance report and payout reconciliation report embedded components to the Account Session API

## What’s new

You can now use the [balance_report](https://docs.stripe.com/api/account_sessions/create.md?api-version=2026-04-22.dahlia#create_account_session-components-balance_report) and [payout_reconciliation_report](https://docs.stripe.com/api/account_sessions/create.md?api-version=2026-04-22.dahlia#create_account_session-components-payout_reconciliation_report) components in the [Account Session](https://docs.stripe.com/api/account_sessions.md?api-version=2026-04-22.dahlia) API to embed financial reporting directly into your dashboard for your connected accounts.

## Impact

The `balance_report` component shows balance summaries, activity changes, and payout information. The `payout_reconciliation_report` component shows balance summaries and payout reconciliation details. Both components support filtering by date range, currency, and time zone, and also CSV exports (summarized or itemized). Connected accounts can view and export these reports independently without needing your platform’s support.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `balance_report`, `payout_reconciliation_report` | Added | [AccountSession#create.components](/api/account_sessions/create?api-version=2026-04-22.dahlia#create_account_session-components), [AccountSession.components](/api/account_sessions/object?api-version=2026-04-22.dahlia#account_session_object-components) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `balance_report`, `payout_reconciliation_report` | Added | [AccountSession::Component](/api/account_sessions/object?api-version=2026-04-22.dahlia#account_session_object-components), [AccountSessionCreateParams::Component](/api/account_sessions/create?api-version=2026-04-22.dahlia#create_account_session-components) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `balance_report`, `payout_reconciliation_report` | Added | [AccountSession.Component](/api/account_sessions/object?api-version=2026-04-22.dahlia#account_session_object-components), [AccountSessionCreateParamsComponent](/api/account_sessions/create?api-version=2026-04-22.dahlia#create_account_session-components) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `balance_report`, `payout_reconciliation_report` | Added | [AccountSession.components](/api/account_sessions/object?api-version=2026-04-22.dahlia#account_session_object-components), [AccountSession.create().$params.component](/api/account_sessions/create?api-version=2026-04-22.dahlia#create_account_session-components) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `balanceReport`, `payoutReconciliationReport` | Added | [AccountSession.components](/api/account_sessions/object?api-version=2026-04-22.dahlia#account_session_object-components), [AccountSessionCreateParams.components](/api/account_sessions/create?api-version=2026-04-22.dahlia#create_account_session-components) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `balance_report`, `payout_reconciliation_report` | Added | [AccountSession.components](/api/account_sessions/object?api-version=2026-04-22.dahlia#account_session_object-components), [AccountSessionCreateParams.components](/api/account_sessions/create?api-version=2026-04-22.dahlia#create_account_session-components) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `BalanceReport`, `PayoutReconciliationReport` | Added | [AccountSessionComponents](/api/account_sessions/object?api-version=2026-04-22.dahlia#account_session_object-components), [AccountSessionComponentsParams](/api/account_sessions/create?api-version=2026-04-22.dahlia#create_account_session-components) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `BalanceReport`, `PayoutReconciliationReport` | Added | [AccountSession.Components](/api/account_sessions/object?api-version=2026-04-22.dahlia#account_session_object-components), [AccountSessionComponentsOptions](/api/account_sessions/create?api-version=2026-04-22.dahlia#create_account_session-components) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-04-22.dahlia`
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
