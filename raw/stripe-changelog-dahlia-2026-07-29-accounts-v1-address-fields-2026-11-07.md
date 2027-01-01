<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-07-29/accounts-v1-address-fields -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds new address fields to Accounts v1 for Singapore compliance

## What’s new

Adds two new address parameters on the [company](https://docs.stripe.com/api/accounts/object.md?api-version=2026-07-29.dahlia#account_object-company) hash of the [Account](https://docs.stripe.com/api/accounts/object.md?api-version=2026-07-29.dahlia) object:

- `principal_place_of_business`: The primary location where the company conducts its business operations.
- `administrative_address`: The company’s administrative or mailing address, which might differ from its principal place of business.

Both parameters accept a standard address object.

## Impact

If you use API-based onboarding for Singapore connected accounts, update your integration to pass these properties when creating or updating an [Account](https://docs.stripe.com/api/accounts/object.md?api-version=2026-07-29.dahlia). For implementation guidance, see [upcoming requirement updates for Singapore](https://docs.stripe.com/connect/upcoming-requirements-updates.md?program=sg-2026).

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `administrative_address`, `principal_place_of_business` | Added | [Account#create.company](/api/accounts/create?api-version=2026-07-29.dahlia#create_account-company), [Account#update.company](/api/accounts/update?api-version=2026-07-29.dahlia#update_account-company), [Account.company](/api/accounts/object?api-version=2026-07-29.dahlia#account_object-company), [Token#create.account.company](/api/tokens/create_account?api-version=2026-07-29.dahlia#create_account_token-account-company) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `administrative_address`, `principal_place_of_business` | Added | [Account::Company](/api/accounts/object?api-version=2026-07-29.dahlia#account_object-company), [Account::CreateParams::Company](/api/accounts/create?api-version=2026-07-29.dahlia#create_account-company), [Account::UpdateParams::Company](/api/accounts/update?api-version=2026-07-29.dahlia#update_account-company), [Token::CreateParams::Account::Company](/api/tokens/create_account?api-version=2026-07-29.dahlia#create_account_token-account-company) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `administrative_address`, `principal_place_of_business` | Added | [Account.Company](/api/accounts/object?api-version=2026-07-29.dahlia#account_object-company), [Account.CreateParamsCompany](/api/accounts/create?api-version=2026-07-29.dahlia#create_account-company), [Account.ModifyParamsCompany](/api/accounts/update?api-version=2026-07-29.dahlia#update_account-company), [Token.CreateParamsAccountCompany](/api/tokens/create_account?api-version=2026-07-29.dahlia#create_account_token-account-company) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `administrative_address`, `principal_place_of_business` | Added | [Account.company](/api/accounts/object?api-version=2026-07-29.dahlia#account_object-company), [Account.create().$params.company](/api/accounts/create?api-version=2026-07-29.dahlia#create_account-company), [Account.update().$params.company](/api/accounts/update?api-version=2026-07-29.dahlia#update_account-company), [Token.create().$params.account.company](/api/tokens/create_account?api-version=2026-07-29.dahlia#create_account_token-account-company) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `administrativeAddress`, `principalPlaceOfBusiness` | Added | [Account.company](/api/accounts/object?api-version=2026-07-29.dahlia#account_object-company), [AccountCreateParams.company](/api/accounts/create?api-version=2026-07-29.dahlia#create_account-company), [AccountUpdateParams.company](/api/accounts/update?api-version=2026-07-29.dahlia#update_account-company), [TokenCreateParams.account.company](/api/tokens/create_account?api-version=2026-07-29.dahlia#create_account_token-account-company) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `administrative_address`, `principal_place_of_business` | Added | [Account.company](/api/accounts/object?api-version=2026-07-29.dahlia#account_object-company), [AccountCreateParams.company](/api/accounts/create?api-version=2026-07-29.dahlia#create_account-company), [AccountUpdateParams.company](/api/accounts/update?api-version=2026-07-29.dahlia#update_account-company), [TokenCreateParams.account.company](/api/tokens/create_account?api-version=2026-07-29.dahlia#create_account_token-account-company) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `AdministrativeAddress`, `PrincipalPlaceOfBusiness` | Added | [AccountCompany](/api/accounts/object?api-version=2026-07-29.dahlia#account_object-company), [AccountCompanyParams](/api/accounts/create?api-version=2026-07-29.dahlia#create_account-company), [TokenAccountCompanyParams](/api/tokens/create_account?api-version=2026-07-29.dahlia#create_account_token-account-company) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `AdministrativeAddress`, `PrincipalPlaceOfBusiness` | Added | [AccountCompany](/api/accounts/object?api-version=2026-07-29.dahlia#account_object-company), [AccountCompanyOptions](/api/accounts/create?api-version=2026-07-29.dahlia#create_account-company), [TokenAccountCompanyOptions](/api/tokens/create_account?api-version=2026-07-29.dahlia#create_account_token-account-company) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-07-29.dahlia`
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

- [Adds the ability to show who initiated a top-up](https://docs.stripe.com/changelog/dahlia/2026-07-29/top-up-initiated-by-property.md)
- [Adds Payment Method support to Top-ups](https://docs.stripe.com/changelog/dahlia/2026-07-29/adds-payment-method-support-to-top-ups.md)
- [Adds a new Smart Disputes management feature to Account Session embedded components](https://docs.stripe.com/changelog/dahlia/2026-07-29/account-session-embedded-components-smart-disputes-management.md)
- [Adds new address fields to Accounts v2 for Singapore compliance](https://docs.stripe.com/changelog/dahlia/2026-07-29/accounts-v2-address-fields.md)
- [Enables rejecting connected accounts with non-zero balances and controlling whether to pause payouts](https://docs.stripe.com/changelog/dahlia/2026-07-29/reject-connected-accounts-with-non-zero-balances.md)
- [Adds the ability to reverse platform rejections on connected accounts](https://docs.stripe.com/changelog/dahlia/2026-07-29/unreject-connected-account-endpoint.md)
