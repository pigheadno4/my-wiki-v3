<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/connect-embedded-components-ordering-terminal-hardware -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Connect embedded components for buying Terminal hardware

## What’s new

Adds two Connect embedded components:

- [terminal-hardware-orders](https://docs.stripe.com/connect/supported-embedded-components/terminal-hardware-orders.md): Displays a connected account’s hardware order history and gives the account access to hardware order management actions.
- [terminal-hardware-shop](https://docs.stripe.com/connect/supported-embedded-components/terminal-hardware-shop.md): Lets connected accounts discover and order hardware directly from Stripe.

Platforms can use these components to let connected accounts purchase Terminal hardware and manage their orders.

## Impact

Embed these components in your platform to let connected accounts purchase hardware and manage their orders. To use the shop component, enable Terminal hardware shop configurations in your Dashboard settings. Then follow the [integration guide](https://docs.stripe.com/connect/supported-embedded-components/terminal-hardware-shop.md#integrate-the-terminal-hardware-shop-component) to configure an [Account Session](https://docs.stripe.com/api/account_sessions.md?api-version=2026-10-28.endive) and render the component.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `terminal_hardware_orders`, `terminal_hardware_shop` | Added | [AccountSession#create.components](/api/account_sessions/create?api-version=2026-10-28.endive#create_account_session-components), [AccountSession.components](/api/account_sessions/object?api-version=2026-10-28.endive#account_session_object-components) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `terminal_hardware_orders`, `terminal_hardware_shop` | Added | [AccountSession::Component](/api/account_sessions/object?api-version=2026-10-28.endive#account_session_object-components), [AccountSessionCreateParams::Component](/api/account_sessions/create?api-version=2026-10-28.endive#create_account_session-components) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `terminal_hardware_orders`, `terminal_hardware_shop` | Added | [AccountSession.Component](/api/account_sessions/object?api-version=2026-10-28.endive#account_session_object-components), [AccountSessionCreateParamsComponent](/api/account_sessions/create?api-version=2026-10-28.endive#create_account_session-components) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `terminal_hardware_orders`, `terminal_hardware_shop` | Added | [AccountSession.components](/api/account_sessions/object?api-version=2026-10-28.endive#account_session_object-components), [AccountSession.create().$params.component](/api/account_sessions/create?api-version=2026-10-28.endive#create_account_session-components) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `terminalHardwareOrders`, `terminalHardwareShop` | Added | [AccountSession.components](/api/account_sessions/object?api-version=2026-10-28.endive#account_session_object-components), [AccountSessionCreateParams.components](/api/account_sessions/create?api-version=2026-10-28.endive#create_account_session-components) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `terminal_hardware_orders`, `terminal_hardware_shop` | Added | [AccountSession.components](/api/account_sessions/object?api-version=2026-10-28.endive#account_session_object-components), [AccountSessionCreateParams.components](/api/account_sessions/create?api-version=2026-10-28.endive#create_account_session-components) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `TerminalHardwareOrders`, `TerminalHardwareShop` | Added | [AccountSessionComponents](/api/account_sessions/object?api-version=2026-10-28.endive#account_session_object-components), [AccountSessionComponentsParams](/api/account_sessions/create?api-version=2026-10-28.endive#create_account_session-components) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `TerminalHardwareOrders`, `TerminalHardwareShop` | Added | [AccountSession.Components](/api/account_sessions/object?api-version=2026-10-28.endive#account_session_object-components), [AccountSessionComponentsOptions](/api/account_sessions/create?api-version=2026-10-28.endive#create_account_session-components) |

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

- [Adds the Reporting Chart embedded component](https://docs.stripe.com/changelog/endive/2026-10-28/reporting-chart-embedded-component.md)
- [Adds alternative requirements to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-10-28/alternative-requirements-accounts-v2-api.md)
