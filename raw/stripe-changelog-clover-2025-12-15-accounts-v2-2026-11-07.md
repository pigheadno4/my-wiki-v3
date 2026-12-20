<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-12-15/accounts-v2 -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Connect platforms can now use Accounts v2 to manage connected accounts and customers

## What’s new

The [Accounts v2 API](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2025-12-15.clover) is now available for new Connect users to represent both their connected accounts and customers across Stripe. You can map all of your user’s activity to a unified Account object that can be configured as a [customer, merchant, and/or recipient](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2025-12-15.clover#v2_account_object-configuration).

Learn more about [building Connect with the Accounts v2 API](https://docs.stripe.com/connect/accounts-v2.md).

## Impact

Platforms and marketplaces on Connect often charge their connected accounts for services they provide. Previously, you used the [Accounts v1 API](https://docs.stripe.com/api/accounts.md?api-version=2025-12-15.clover) and [Customers v1 API](https://docs.stripe.com/api/customers.md?api-version=2025-12-15.clover) to create two objects that represent a single user. This split representation meant collecting KYC twice, synchronizing data between the two objects, and storing multiple IDs for the same user.

You can now use the [Accounts v2 API](https://docs.stripe.com/api/v2/core/accounts.md?api-version=2025-12-15.clover) to create a single identity to represent your user across Stripe. This improves onboarding conversion by sharing KYC across your user’s customer and connected account identities, so Connect users don’t have to build duplicate representations and custom relationship logic.

We recommend the Accounts v2 API integration path when building new Connect integrations.

Existing platforms don’t need to change their integration. If you’re interested in using the Accounts v2 API for new or existing connected accounts, register in the [Dashboard](https://dashboard.stripe.com/settings/connect/platform-setup). For example, you might want to use an Account as a Customer to collect recurring SaaS fees with [balance payments](https://docs.stripe.com/payments/pay-with-balance.md).

## Changes

#### REST API

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2025-12-15.clover), [V2.Core.AccountLink](/api/v2/core/account-links/object?api-version=2025-12-15.clover), [V2.Core.AccountPerson](/api/v2/core/persons/object?api-version=2025-12-15.clover), [V2.Core.AccountPersonToken](/api/v2/person-tokens/object?api-version=2025-12-15.clover), [V2.Core.AccountToken](/api/v2/account-tokens/object?api-version=2025-12-15.clover) |

#### Ruby

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2::Core::Account](/api/v2/core/accounts/object?api-version=2025-12-15.clover), [V2::Core::AccountLink](/api/v2/core/account-links/object?api-version=2025-12-15.clover), [V2::Core::AccountPerson](/api/v2/core/persons/object?api-version=2025-12-15.clover), [V2::Core::AccountPersonToken](/api/v2/person-tokens/object?api-version=2025-12-15.clover), [V2::Core::AccountToken](/api/v2/account-tokens/object?api-version=2025-12-15.clover) |

#### Python

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.core.Account](/api/v2/core/accounts/object?api-version=2025-12-15.clover), [v2.core.AccountLink](/api/v2/core/account-links/object?api-version=2025-12-15.clover), [v2.core.AccountPerson](/api/v2/core/persons/object?api-version=2025-12-15.clover), [v2.core.AccountPersonToken](/api/v2/person-tokens/object?api-version=2025-12-15.clover), [v2.core.AccountToken](/api/v2/account-tokens/object?api-version=2025-12-15.clover) |

#### PHP

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2025-12-15.clover), [V2.Core.AccountLink](/api/v2/core/account-links/object?api-version=2025-12-15.clover), [V2.Core.AccountPerson](/api/v2/core/persons/object?api-version=2025-12-15.clover), [V2.Core.AccountPersonToken](/api/v2/person-tokens/object?api-version=2025-12-15.clover), [V2.Core.AccountToken](/api/v2/account-tokens/object?api-version=2025-12-15.clover) |

#### Java

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.core.Account](/api/v2/core/accounts/object?api-version=2025-12-15.clover), [v2.core.AccountLink](/api/v2/core/account-links/object?api-version=2025-12-15.clover), [v2.core.AccountPerson](/api/v2/core/persons/object?api-version=2025-12-15.clover), [v2.core.AccountPersonToken](/api/v2/person-tokens/object?api-version=2025-12-15.clover), [v2.core.AccountToken](/api/v2/account-tokens/object?api-version=2025-12-15.clover) |

#### Node.js

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2025-12-15.clover), [V2.Core.AccountLink](/api/v2/core/account-links/object?api-version=2025-12-15.clover), [V2.Core.AccountPerson](/api/v2/core/persons/object?api-version=2025-12-15.clover), [V2.Core.AccountPersonToken](/api/v2/person-tokens/object?api-version=2025-12-15.clover), [V2.Core.AccountToken](/api/v2/account-tokens/object?api-version=2025-12-15.clover) |

#### Go

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2CoreAccount](/api/v2/core/accounts/object?api-version=2025-12-15.clover), [V2CoreAccountLink](/api/v2/core/account-links/object?api-version=2025-12-15.clover), [V2CoreAccountPerson](/api/v2/core/persons/object?api-version=2025-12-15.clover), [V2CoreAccountPersonToken](/api/v2/person-tokens/object?api-version=2025-12-15.clover), [V2CoreAccountToken](/api/v2/account-tokens/object?api-version=2025-12-15.clover) |

#### .NET

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Core.Account](/api/v2/core/accounts/object?api-version=2025-12-15.clover), [V2.Core.AccountLink](/api/v2/core/account-links/object?api-version=2025-12-15.clover), [V2.Core.AccountPerson](/api/v2/core/persons/object?api-version=2025-12-15.clover), [V2.Core.AccountPersonToken](/api/v2/person-tokens/object?api-version=2025-12-15.clover), [V2.Core.AccountToken](/api/v2/account-tokens/object?api-version=2025-12-15.clover) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-12-15.clover`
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

## Related changes

- [Adds the customer account property to v1 APIs for Accounts v2 interoperability](https://docs.stripe.com/changelog/clover/2025-12-15/accounts-v2-v1-api-support.md)
- [Accounts now support digital attestation for proof of registration and beneficial ownership verification](https://docs.stripe.com/changelog/clover/2025-12-15/accounts-digital-attestation.md)
