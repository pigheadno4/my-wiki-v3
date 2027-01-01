<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/non-controlled-accounts-in-accounts-v2 -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for non-controlled connected accounts in the Accounts v2 API

## What’s new

Lets you use the [Accounts v2 API](https://docs.stripe.com/api/v2/core/accounts.md?api-version=2026-12-16.endive) to [list](https://docs.stripe.com/api/v2/core/accounts/list.md?api-version=2026-12-16.endive), [retrieve](https://docs.stripe.com/api/v2/core/accounts/retrieve.md?api-version=2026-12-16.endive), and perform limited [updates](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=2026-12-16.endive) to connected accounts that your platform doesn’t exclusively control.

Adds [defaults.responsibilities.application_controller](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-12-16.endive#v2_account_object-defaults-responsibilities-application_controller) to indicate which application controls the account, relative to the calling application:

- `self`: The calling application controls the account.
- `other`: Another application controls the account.
- `null`: No application controls the account.

Two thin events are available through [event destinations](https://docs.stripe.com/api/v2/core/event-destinations.md?api-version=2026-12-16.endive):

- [v2.core.account.connected](https://docs.stripe.com/api/v2/core/events/event-types.md?api-version=2026-12-16.endive#v2_event_types-v2.core.account.connected): Sent when a non-controlled account connects to your platform or app.
- [v2.core.account.disconnected](https://docs.stripe.com/api/v2/core/events/event-types.md?api-version=2026-12-16.endive#v2_event_types-v2.core.account.disconnected): Sent when a non-controlled account disconnects from your platform or app.

The existing [v2.core.account.updated](https://docs.stripe.com/api/v2/core/events/event-types.md?api-version=2026-12-16.endive#v2_event_types-v2.core.account.updated) event for non-controlled accounts doesn’t include change details. Retrieve the account to get its current state.

## Impact

You now receive non-controlled connected accounts in [list](https://docs.stripe.com/api/v2/core/accounts/list.md?api-version=2026-12-16.endive) results. Previously, these accounts weren’t included. Check `defaults.responsibilities.application_controller` to distinguish accounts your application controls from accounts controlled by another application or by no application.

For more details on configuring connected account behavior, see [Configure the behavior of connected accounts](https://docs.stripe.com/connect/accounts-v2/connected-account-configuration.md).

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `application_controller` | Added | [V2.Core.Account.defaults.responsibilities](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-defaults-responsibilities) |

|  | Change | Event types |
| --- | --- | --- |
|  | Added | [V2CoreAccountConnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.connected), [V2CoreAccountDisconnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.disconnected) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `application_controller` | Added | [V2::Core::Account::Default::Responsibility](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-defaults-responsibilities) |

|  | Change | Event types |
| --- | --- | --- |
|  | Added | [V2CoreAccountConnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.connected), [V2CoreAccountDisconnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.disconnected) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `application_controller` | Added | [V2.Core.Account.Default.Responsibility](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-defaults-responsibilities) |

|  | Change | Event types |
| --- | --- | --- |
|  | Added | [V2CoreAccountConnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.connected), [V2CoreAccountDisconnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.disconnected) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `application_controller` | Added | [V2.Core.Account.defaults.responsibilities](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-defaults-responsibilities) |

|  | Change | Event types |
| --- | --- | --- |
|  | Added | [V2CoreAccountConnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.connected), [V2CoreAccountDisconnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.disconnected) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `applicationController` | Added | [v2.core.Account.defaults.responsibilities](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-defaults-responsibilities) |

|  | Change | Event types |
| --- | --- | --- |
|  | Added | [V2CoreAccountConnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.connected), [V2CoreAccountDisconnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.disconnected) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `application_controller` | Added | [V2.Core.Account.defaults.responsibilities](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-defaults-responsibilities) |

|  | Change | Event types |
| --- | --- | --- |
|  | Added | [V2CoreAccountConnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.connected), [V2CoreAccountDisconnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.disconnected) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ApplicationController` | Added | [V2CoreAccountDefaultsResponsibilities](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-defaults-responsibilities) |

|  | Change | Event types |
| --- | --- | --- |
|  | Added | [V2CoreAccountConnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.connected), [V2CoreAccountDisconnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.disconnected) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ApplicationController` | Added | [V2.Core.Account.Defaults.Responsibilities](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object-defaults-responsibilities) |

|  | Change | Event types |
| --- | --- | --- |
|  | Added | [V2CoreAccountConnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.connected), [V2CoreAccountDisconnectedEvent](/api/v2/core/events/event-types?api-version=2026-12-16.endive#v2_event_types-v2.core.account.disconnected) |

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

- [Adds settlement currency management to the Balance Settings API](https://docs.stripe.com/changelog/endive/2026-12-16/settlement-currency-management-via-balance-settings-ga.md)
- [Adds reject and unreject methods to Accounts v2](https://docs.stripe.com/changelog/endive/2026-12-16/v2-reject-unreject-apis.md)
- [Adds support for proof of registration when creating v1 Accounts](https://docs.stripe.com/changelog/endive/2026-12-16/enable-proof-of-registration-submission-upon-account-creation.md)
- [Makes the Signals API generally available](https://docs.stripe.com/changelog/endive/2026-12-16/account-signals-api.md)
