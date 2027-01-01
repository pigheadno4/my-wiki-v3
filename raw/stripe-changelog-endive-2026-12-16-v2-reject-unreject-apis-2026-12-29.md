<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/v2-reject-unreject-apis -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds reject and unreject methods to Accounts v2

## What’s new

Adds the [Reject](https://docs.stripe.com/api/v2/core/accounts/reject.md?api-version=2026-12-16.endive) and [Unreject](https://docs.stripe.com/api/v2/core/accounts/unreject.md?api-version=2026-12-16.endive) methods and the [rejection](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-12-16.endive#v2_account_object-rejection) property to [Accounts v2](https://docs.stripe.com/connect/accounts-v2.md). If your platform is responsible for losses on its connected accounts, you can [reject a connected account](https://docs.stripe.com/radar/account-fraud-prevention.md#reject-a-connected-account) to stop it from accepting payments and moving money out of its balance. Use Unreject to reverse your platform’s rejection.

- You can still update a rejected account.
- To keep payouts from the Stripe balance enabled on a rejected account, set [preserve_operations](https://docs.stripe.com/api/v2/core/accounts/reject.md?api-version=2026-12-16.endive#v2_reject_accounts-preserve_operations) to `["payouts"]`. Other payout restrictions still apply.
- To change [reason](https://docs.stripe.com/api/v2/core/accounts/reject.md?api-version=2026-12-16.endive#v2_reject_accounts-reason) or [preserve_operations](https://docs.stripe.com/api/v2/core/accounts/reject.md?api-version=2026-12-16.endive#v2_reject_accounts-preserve_operations), call Reject again. Each call replaces the previous values, so include `payouts` every time you want to preserve payouts.
- Unreject reverses only your platform’s rejection. Restrictions that Stripe applied stay in place. You can unreject accounts that you rejected with either the v1 or v2 API.
- You can’t reject [Global Payouts](https://docs.stripe.com/global-payouts.md) recipients that don’t have the `merchant` configuration.

## Impact

If your connected accounts use Accounts v2, you can reject and unreject them with the v2 API instead of the v1 [Reject](https://docs.stripe.com/api/account/reject.md?api-version=2026-12-16.endive) method. The v1 method continues to work, so existing integrations don’t need to change.

## Changes

#### REST API

| Endpoints | Change | Resource |
| --- | --- | --- |
| `reject`, `unreject` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `rejection` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

#### Ruby

| Methods | Change | Resource |
| --- | --- | --- |
| `reject`, `unreject` | Added | [V2::Core::Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `rejection` | Added | [V2::Core::Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

#### Python

| Methods | Change | Resource |
| --- | --- | --- |
| `reject`, `unreject` | Added | [v2.core.Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `rejection` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

#### PHP

| Methods | Change | Resource |
| --- | --- | --- |
| `reject`, `unreject` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `rejection` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

#### Java

| Methods | Change | Resource |
| --- | --- | --- |
| `reject`, `unreject` | Added | [v2.core.Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `rejection` | Added | [v2.core.Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

#### Node.js

| Methods | Change | Resource |
| --- | --- | --- |
| `reject`, `unreject` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `rejection` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

#### Go

| Methods | Change | Resource |
| --- | --- | --- |
| `Reject`, `Unreject` | Added | [V2CoreAccount](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Rejection` | Added | [V2CoreAccount](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

#### .NET

| Methods | Change | Resource |
| --- | --- | --- |
| `Reject`, `Unreject` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Rejection` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-12-16.endive#v2_account_object) |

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
- [Adds support for proof of registration when creating v1 Accounts](https://docs.stripe.com/changelog/endive/2026-12-16/enable-proof-of-registration-submission-upon-account-creation.md)
- [Adds support for non-controlled connected accounts in the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-12-16/non-controlled-accounts-in-accounts-v2.md)
- [Makes the Signals API generally available](https://docs.stripe.com/changelog/endive/2026-12-16/account-signals-api.md)
