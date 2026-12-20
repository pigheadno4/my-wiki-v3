<!-- Source URL: https://docs.stripe.com/changelog/clover/2026-01-28/accounts-contact-phone -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the contact phone parameter to the Accounts API

## What’s new

Adds the optional [contact_phone](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-01-28.clover#v2_create_accounts-contact_phone) parameter to the [Account](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-01-28.clover#v2_account_object) resource and its [create](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-01-28.clover) and [update](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=2026-01-28.clover) methods, as well as the [create](https://docs.stripe.com/api/v2/core/account-tokens/create.md?api-version=2026-01-28.clover) method for [Account Tokens](https://docs.stripe.com/api/v2/core/account-tokens/object.md?api-version=2026-01-28.clover). You can use this parameter to specify a default contact phone number for the account.

The [contact_phone](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-01-28.clover#v2_create_accounts-contact_phone) parameter accepts phone numbers in E.164 format.

## Impact

You can provide a contact phone number when creating or updating accounts. This parameter is optional and doesn’t affect existing integrations.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `contact_phone` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-01-28.clover), [V2.Core.Account#create](/api/v2/core/accounts/create?api-version=2026-01-28.clover), [V2.Core.Account#update](/api/v2/core/accounts/update?api-version=2026-01-28.clover), [V2.Core.AccountToken#create](/api/v2/core/account-tokens/create?api-version=2026-01-28.clover) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `contact_phone` | Added | [V2::Core::Account](/api/v2/core/accounts/object?api-version=2026-01-28.clover), [V2::Core::AccountCreateParams](/api/v2/core/accounts/create?api-version=2026-01-28.clover), [V2::Core::AccountTokenCreateParams](/api/v2/core/account-tokens/create?api-version=2026-01-28.clover), [V2::Core::AccountUpdateParams](/api/v2/core/accounts/update?api-version=2026-01-28.clover) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `contact_phone` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-01-28.clover), [v2.core.AccountCreateParams](/api/v2/core/accounts/create?api-version=2026-01-28.clover), [v2.core.AccountModifyParams](/api/v2/core/accounts/update?api-version=2026-01-28.clover), [v2.core.AccountTokenCreateParams](/api/v2/core/account-tokens/create?api-version=2026-01-28.clover) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `contact_phone` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-01-28.clover), [V2\Core\Account.create().$params](/api/v2/core/accounts/create?api-version=2026-01-28.clover), [V2\Core\Account.update().$params](/api/v2/core/accounts/update?api-version=2026-01-28.clover), [V2\Core\AccountToken.create().$params](/api/v2/core/account-tokens/create?api-version=2026-01-28.clover) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `contactPhone` | Added | [v2.core.Account](/api/v2/core/accounts/object?api-version=2026-01-28.clover), [v2.core.AccountCreateParams](/api/v2/core/accounts/create?api-version=2026-01-28.clover), [v2.core.AccountTokenCreateParams](/api/v2/core/account-tokens/create?api-version=2026-01-28.clover), [v2.core.AccountUpdateParams](/api/v2/core/accounts/update?api-version=2026-01-28.clover) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `contact_phone` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-01-28.clover), [V2.Core.AccountCreateParams](/api/v2/core/accounts/create?api-version=2026-01-28.clover), [V2.Core.AccountTokenCreateParams](/api/v2/core/account-tokens/create?api-version=2026-01-28.clover), [V2.Core.AccountUpdateParams](/api/v2/core/accounts/update?api-version=2026-01-28.clover) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ContactPhone` | Added | [V2CoreAccount](/api/v2/core/accounts/object?api-version=2026-01-28.clover), [V2CoreAccountParams](/api/v2/core/accounts/create?api-version=2026-01-28.clover), [V2CoreAccountTokenParams](/api/v2/core/account-tokens/create?api-version=2026-01-28.clover) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `ContactPhone` | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2026-01-28.clover), [V2.Core.AccountCreateOptions](/api/v2/core/accounts/create?api-version=2026-01-28.clover), [V2.Core.AccountTokenCreateOptions](/api/v2/core/account-tokens/create?api-version=2026-01-28.clover), [V2.Core.AccountUpdateOptions](/api/v2/core/accounts/update?api-version=2026-01-28.clover) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-01-28.clover`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v18.2.0](https://github.com/stripe/stripe-ruby/releases/tag/v18.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v14.2.0](https://github.com/stripe/stripe-python/releases/tag/v14.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v19.2.0](https://github.com/stripe/stripe-php/releases/tag/v19.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v31.2.0](https://github.com/stripe/stripe-java/releases/tag/v31.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v20.2.0](https://github.com/stripe/stripe-node/releases/tag/v20.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v84.2.0](https://github.com/stripe/stripe-go/releases/tag/v84.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v50.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v50.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
