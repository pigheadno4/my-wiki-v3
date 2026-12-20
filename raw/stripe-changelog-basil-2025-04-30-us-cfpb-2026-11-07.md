<!-- Source URL: https://docs.stripe.com/changelog/basil/2025-04-30/us_cfpb -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds registration date to the Accounts API

## What’s new

Adds the `registration_date` attribute to the [company](https://docs.stripe.com/api/accounts/object.md?api-version=2025-04-30.basil#account_object-company) object of the [Accounts](https://docs.stripe.com/api/accounts.md?api-version=2025-04-30.basil) resource. The `registration_date` indicates when the business was incorporated or registered. This was previously only available in the Dashboard.

## Impact

You can now specify the company’s registration date directly within the [Accounts](https://docs.stripe.com/api/accounts.md?api-version=2025-04-30.basil) resource.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `registration_date` | Added | [Account#create.company](/api/accounts/create?api-version=2025-04-30.basil#create_account-company), [Account#update.company](/api/accounts/update?api-version=2025-04-30.basil#update_account-company), [Account.company](/api/accounts/object?api-version=2025-04-30.basil#account_object-company), [Token#create.account.company](/api/tokens/create_account?api-version=2025-04-30.basil#create_account_token-account-company) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `registration_date` | Added | `Account::Company`, `Account::CreateParams::Company`, `Account::UpdateParams::Company`, `Token::CreateParams::Account::Company` |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `registration_date` | Added | `Account.Company`, `Account.CreateParamsCompany`, `Account.UpdateParamsCompany`, `Token.CreateParamsAccountCompany` |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `registrationDate` | Added | [Account.company](/api/accounts/object?api-version=2025-04-30.basil#account_object-company), [AccountCreateParams.company](/api/accounts/create?api-version=2025-04-30.basil#create_account-company), [AccountUpdateParams.company](/api/accounts/update?api-version=2025-04-30.basil#update_account-company), [TokenCreateParams.account.company](/api/tokens/create_account?api-version=2025-04-30.basil#create_account_token-account-company) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `registration_date` | Added | [Account.company](/api/accounts/object?api-version=2025-04-30.basil#account_object-company), [AccountCreateParams.company](/api/accounts/create?api-version=2025-04-30.basil#create_account-company), [AccountUpdateParams.company](/api/accounts/update?api-version=2025-04-30.basil#update_account-company), [TokenCreateParams.account.company](/api/tokens/create_account?api-version=2025-04-30.basil#create_account_token-account-company) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `RegistrationDate` | Added | [AccountCompanyParams](/api/accounts/create?api-version=2025-04-30.basil#create_account-company), [AccountCompany](/api/accounts/object?api-version=2025-04-30.basil#account_object-company) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `RegistrationDate` | Added | [AccountCompanyOptions](/api/accounts/create?api-version=2025-04-30.basil#create_account-company), [AccountCompany](/api/accounts/object?api-version=2025-04-30.basil#account_object-company), [TokenAccountCompanyOptions](/api/tokens/create_account?api-version=2025-04-30.basil#create_account_token-account-company) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-04-30.basil`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v15.1.0](https://github.com/stripe/stripe-ruby/releases/tag/v15.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v12.1.0](https://github.com/stripe/stripe-python/releases/tag/v12.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v17.2.0](https://github.com/stripe/stripe-php/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v29.1.0](https://github.com/stripe/stripe-java/releases/tag/v29.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v18.1.0](https://github.com/stripe/stripe-node/releases/tag/v18.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v82.1.0](https://github.com/stripe/stripe-go/releases/tag/v82.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v48.1.0](https://github.com/stripe/stripe-dotnet/releases/tag/v48.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
