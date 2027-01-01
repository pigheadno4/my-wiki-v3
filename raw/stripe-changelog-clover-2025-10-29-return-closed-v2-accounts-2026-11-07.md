<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-10-29/return-closed-v2-accounts -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for retrieving and listing closed v2 Accounts

## What’s new

You can now [retrieve](https://docs.stripe.com/api/v2/accounts/retrieve.md?api-version=2025-10-29.preview) and [list](https://docs.stripe.com/api/v2/accounts/list.md?api-version=2025-10-29.preview)  [v2 Accounts](https://docs.stripe.com/connect/accounts-v2.md?api-version=2025-10-29.preview) that have been [closed](https://docs.stripe.com/api/v2/accounts/close.md?api-version=2025-10-29.preview). Only limited, non-personally-identifiable information is returned for closed accounts.

To denote if an account is closed, we’ve introduced a [closed](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2025-10-29.preview#v2_account_object-closed) field on the [Account v2](https://docs.stripe.com/api/v2/accounts.md?api-version=2025-10-29.preview) object. This field is set to `true` for closed accounts and `false` otherwise. Only accounts that aren’t closed are returned by default when you [List](https://docs.stripe.com/api/v2/accounts/list.md?api-version=2025-10-29.preview) accounts. To list closed accounts, specify [closed](https://docs.stripe.com/api/v2/core/accounts/list.md?api-version=2025-10-29.preview#v2_list_accounts-closed) in your request.

## Impact

You can now retrieve closed accounts using the [Accounts v2 API](https://docs.stripe.com/api/v2/accounts.md?api-version=2025-10-29.preview). Previously, you couldn’t retrieve an account after it was [closed](https://docs.stripe.com/api/v2/accounts/close.md?api-version=2025-10-29.preview) API. Now, we return limited information for closed accounts, which lets you to track their history. You can’t perform any other operations on closed accounts.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `closed` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2025-10-29.preview), [V2.Core.Account#list](/api/v2/core/accounts/list?api-version=2025-10-29.preview) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `closed` | Added | [V2::Core::Account](/api/v2/core/accounts/object?api-version=2025-10-29.preview), [V2::Core::Account::ListParams](/api/v2/core/accounts/list?api-version=2025-10-29.preview) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `closed` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2025-10-29.preview), [v2.core.Account.ListParams](/api/v2/core/accounts/list?api-version=2025-10-29.preview) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `closed` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2025-10-29.preview), [V2\Core\Account.all().$params](/api/v2/core/accounts/list?api-version=2025-10-29.preview) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `closed` | Added | [v2.core.Account](/api/v2/core/accounts/object?api-version=2025-10-29.preview), [v2.core.AccountListParams](/api/v2/core/accounts/list?api-version=2025-10-29.preview) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `closed` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2025-10-29.preview), [V2.Core.AccountListParams](/api/v2/core/accounts/list?api-version=2025-10-29.preview) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Closed` | Added | [V2CoreAccount](/api/v2/core/accounts/object?api-version=2025-10-29.preview), [V2CoreAccountListParams](/api/v2/core/accounts/list?api-version=2025-10-29.preview) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Closed` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2025-10-29.preview), [V2.Core.AccountListOptions](/api/v2/core/accounts/list?api-version=2025-10-29.preview) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-10-29.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v17.2.0-beta.1](https://github.com/stripe/stripe-ruby/releases/tag/v17.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v13.2.0b1](https://github.com/stripe/stripe-python/releases/tag/v13.2.0b1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v18.2.0-beta.1](https://github.com/stripe/stripe-php/releases/tag/v18.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v30.2.0-beta.1](https://github.com/stripe/stripe-java/releases/tag/v30.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v19.3.0-beta.1](https://github.com/stripe/stripe-node/releases/tag/v19.3.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v83.1.0-beta.3](https://github.com/stripe/stripe-go/releases/tag/v83.1.0-beta.3)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v49.2.0-beta.1](https://github.com/stripe/stripe-dotnet/releases/tag/v49.2.0-beta.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds new error code for missing verification data from connected accounts](https://docs.stripe.com/changelog/clover/2025-10-29/accounts-verification-data-error.md)
- [Adds support for using Accounts v2 payment method billing details for Stripe Tax location](https://docs.stripe.com/changelog/clover/2025-10-29/payment-method-location-source.md)
- [Adds the ability to attest to the authorized company representative for Accounts v2](https://docs.stripe.com/changelog/clover/2025-10-29/v2-representative-declaration.md)
