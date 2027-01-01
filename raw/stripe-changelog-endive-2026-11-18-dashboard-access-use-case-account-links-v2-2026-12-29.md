<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/dashboard-access-use-case-account-links-v2 -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds dashboard access to the Account Links v2 API

## What’s new

We’ve added the [account_dashboard](https://docs.stripe.com/api/v2/core/account-links/create.md?api-version=2026-11-18.endive#v2_create_account_links-use_case-account_dashboard) type to the [Account Links v2 API](https://docs.stripe.com/api/v2/core/account-links.md?api-version=2026-11-18.endive). You can now generate single-use links to redirect connected accounts to their Stripe hosted Dashboard, for both [Standard](https://docs.stripe.com/connect/stripe-dashboard.md) and [Express](https://docs.stripe.com/connect/express-dashboard.md) v2 Accounts.

Dashboard Account Links are single-use and expire after 5 minutes. After a link is consumed or expires, the link redirects the account to the [refresh_url](https://docs.stripe.com/api/v2/core/account-links/create.md?api-version=2026-11-18.endive#v2_create_account_links-use_case-account_dashboard-refresh_url) provided in the request.

## Impact

You can now direct Express and Standard v2 Accounts to their Stripe-hosted dashboard using the Accounts Links v2 API. This is an improvement over the Login Links v1 API, which only supports Express accounts.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `account_dashboard` | Added | [V2.Core.AccountLink#create.use_case](/api/v2/core/account-links/create?api-version=2026-11-18.endive#v2_create_account_links-use_case), [V2.Core.AccountLink.use_case](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case) |

| Value | Change | Enums |
| --- | --- | --- |
| `account_dashboard` | Added | [V2.Core.AccountLink.use_case.type](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case-type), [V2.Core.AccountLink#create.use_case.type](/api/v2/core/account-links/create?api-version=2026-11-18.endive#v2_create_account_links-use_case-type) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `account_dashboard` | Added | [V2::Core::AccountLink::UseCase](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case), [V2::Core::AccountLinkCreateParams::UseCase](/api/v2/core/account-links/create?api-version=2026-11-18.endive#v2_create_account_links-use_case) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `account_dashboard` | Added | [V2.Core.AccountLink.UseCase](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case), [v2.core.AccountLinkCreateParamsUseCase](/api/v2/core/account-links/create?api-version=2026-11-18.endive#v2_create_account_links-use_case) |

| Value | Change | Enums |
| --- | --- | --- |
| `account_dashboard` | Added | [V2.Core.AccountLink.UseCase.type](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case-type), [v2.core.AccountLinkCreateParamsUseCase.type](/api/v2/core/account-links/create?api-version=2026-11-18.endive#v2_create_account_links-use_case-type) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `account_dashboard` | Added | [V2.Core.AccountLink.use_case](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case), [V2\Core\AccountLink.create().$params.use_case](/api/v2/core/account-links/create?api-version=2026-11-18.endive#v2_create_account_links-use_case) |

| Value | Change | Enum |
| --- | --- | --- |
| `account_dashboard` | Added | [V2.Core.AccountLink.use_case.type](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case-type) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `accountDashboard` | Added | [v2.core.AccountLink.use_case](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case), [v2.core.AccountLinkCreateParams.use_case](/api/v2/core/account-links/create?api-version=2026-11-18.endive#v2_create_account_links-use_case) |

| Value | Change | Enum |
| --- | --- | --- |
| `account_dashboard` | Added | [v2.core.AccountLinkCreateParams.use_case.type](/api/v2/core/account-links/create?api-version=2026-11-18.endive#v2_create_account_links-use_case-type) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `account_dashboard` | Added | [V2.Core.AccountLink.use_case](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case), [V2.Core.AccountLinkCreateParams.use_case](/api/v2/core/account-links/create?api-version=2026-11-18.endive#v2_create_account_links-use_case) |

| Value | Change | Enums |
| --- | --- | --- |
| `account_dashboard` | Added | [V2.Core.AccountLink.use_case.type](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case-type), [V2.Core.AccountLinkCreateParams.use_case.type](/api/v2/core/account-links/create?api-version=2026-11-18.endive#v2_create_account_links-use_case-type) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `AccountDashboard` | Added | [V2CoreAccountLinkUseCase](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case), [V2CoreAccountLinkUseCaseParams](/api/v2/core/account-links/create?api-version=2026-11-18.endive#v2_create_account_links-use_case) |

| Value | Change | Enum |
| --- | --- | --- |
| `account_dashboard` | Added | [V2CoreAccountLinkUseCase.Type](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case-Type) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `AccountDashboard` | Added | [V2.Core.AccountLink.UseCase](/api/v2/core/account-links/object?api-version=2026-11-18.endive#v2_account_link_object-use_case), [V2CoreAccountLinkUseCaseOptions](/api/v2/core/account-links/create?api-version=2026-11-18.endive#v2_create_account_links-use_case) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-11-18.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v21.1.0](https://github.com/stripe/stripe-ruby/releases/tag/v21.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.1.0](https://github.com/stripe/stripe-python/releases/tag/v17.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v23.1.0](https://github.com/stripe/stripe-php/releases/tag/v23.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v34.2.0](https://github.com/stripe/stripe-java/releases/tag/v34.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.2.0](https://github.com/stripe/stripe-node/releases/tag/v23.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.2.0](https://github.com/stripe/stripe-go/releases/tag/v87.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Create Express accounts with Stripe pricing and negative balance liability in Accounts v1](https://docs.stripe.com/changelog/endive/2026-11-18/express-accounts-v1-stripe-owned-pricing-negative-balance-liability.md)
- [Create Express accounts with Stripe pricing and negative balance liability in Accounts v2](https://docs.stripe.com/changelog/endive/2026-11-18/express-accounts-v2-stripe-owned-pricing-negative-balance-liability.md)
- [Adds PayPay payment method support to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-11-18/paypay-payment-method-support-accounts-v2-api.md)
- [Adds the application property to the Refund object for Connect](https://docs.stripe.com/changelog/endive/2026-11-18/adds-application-property-to-refund-object-for-connect.md)
- [Adds Billie, MB WAY, and NZ BECS Direct Debit capabilities to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-11-18/billie-mb-way-nz-becs-direct-debit-capabilities-accounts-v2-api.md)
- [Adds additional material parameter for Konbini payments to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-11-18/additional-material-parameter-for-konbini-payments-accounts-v2-api.md)
- [Adds Pix payments to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-11-18/adds-pix-payments-capability-to-the-accounts-api.md)
