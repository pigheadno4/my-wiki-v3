<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/additional-material-parameter-for-konbini-payments-accounts-v2-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds additional material parameter for Konbini payments to the Accounts v2 API

## What’s new

Adds the optional [additional_material](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-konbini_payments-additional_material) parameter to the [konbini_payments](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-konbini_payments) configuration when you [create](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=2026-11-18.endive) or [update](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=2026-11-18.endive) an Account in [API v2](https://docs.stripe.com/connect/accounts-v2.md). This parameter is also available as a property on the [v2 Account](https://docs.stripe.com/api/v2/core/accounts/object.md?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-konbini_payments-additional_material) object at `configuration.merchant.konbini_payments.additional_material`. The parameter accepts an optional string value that lets you submit additional information to remediate partner rejections during Konbini onboarding. This brings the Accounts v2 API to parity with the existing [additional_material](https://docs.stripe.com/api/accounts/create.md?api-version=2026-11-18.endive#create_account-settings-konbini_payments-additional_material) parameter available in API v1 at `settings.konbini_payments.additional_material`.

## Impact

If your integration uses the Accounts v2 API for Konbini onboarding, you can now provide `additional_material` through the API without switching to API v1. This is useful for API-based integrations that need to submit supplementary information to resolve partner rejections.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `additional_material` | Added | [V2.Core.Account#create.configuration.merchant.konbini_payments](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-konbini_payments), [V2.Core.Account#update.configuration.merchant.konbini_payments](/api/v2/core/accounts/update?api-version=2026-11-18.endive#v2_update_accounts-configuration-merchant-konbini_payments), [V2.Core.Account.configuration.merchant.konbini_payments](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-konbini_payments) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `additional_material` | Added | [V2::Core::Account::Configuration::Merchant::KonbiniPayment](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-konbini_payments), [V2::Core::AccountCreateParams::Configuration::Merchant::KonbiniPayment](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-konbini_payments), [V2::Core::AccountUpdateParams::Configuration::Merchant::KonbiniPayment](/api/v2/core/accounts/update?api-version=2026-11-18.endive#v2_update_accounts-configuration-merchant-konbini_payments) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `additional_material` | Added | [V2.Core.Account.Configuration.Merchant.KonbiniPayment](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-konbini_payments), [v2.core.AccountCreateParamsConfigurationMerchantKonbiniPayment](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-konbini_payments), [v2.core.AccountModifyParamsConfigurationMerchantKonbiniPayment](/api/v2/core/accounts/update?api-version=2026-11-18.endive#v2_update_accounts-configuration-merchant-konbini_payments) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `additional_material` | Added | [V2.Core.Account.configuration.merchant.konbini_payments](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-konbini_payments), [V2\Core\Account.create().$params.configuration.merchant.konbini_payment](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-konbini_payments), [V2\Core\Account.update().$params.configuration.merchant.konbini_payment](/api/v2/core/accounts/update?api-version=2026-11-18.endive#v2_update_accounts-configuration-merchant-konbini_payments) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `additionalMaterial` | Added | [v2.core.Account.configuration.merchant.konbini_payments](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-konbini_payments), [v2.core.AccountCreateParams.configuration.merchant.konbini_payments](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-konbini_payments), [v2.core.AccountUpdateParams.configuration.merchant.konbini_payments](/api/v2/core/accounts/update?api-version=2026-11-18.endive#v2_update_accounts-configuration-merchant-konbini_payments) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `additional_material` | Added | [V2.Core.Account.configuration.merchant.konbini_payments](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-konbini_payments), [V2.Core.AccountCreateParams.configuration.merchant.konbini_payments](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-konbini_payments), [V2.Core.AccountUpdateParams.configuration.merchant.konbini_payments](/api/v2/core/accounts/update?api-version=2026-11-18.endive#v2_update_accounts-configuration-merchant-konbini_payments) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `AdditionalMaterial` | Added | [V2CoreAccountConfigurationMerchantKonbiniPayments](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-konbini_payments), [V2CoreAccountConfigurationMerchantKonbiniPaymentsParams](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-konbini_payments) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `AdditionalMaterial` | Added | [V2.Core.Account.Configuration.Merchant.KonbiniPayments](/api/v2/core/accounts/object?api-version=2026-11-18.endive#v2_account_object-configuration-merchant-konbini_payments), [V2CoreAccountConfigurationMerchantKonbiniPaymentsOptions](/api/v2/core/accounts/create?api-version=2026-11-18.endive#v2_create_accounts-configuration-merchant-konbini_payments) |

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
- [Adds Pix payments to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-11-18/adds-pix-payments-capability-to-the-accounts-api.md)
- [Adds dashboard access to the Account Links v2 API](https://docs.stripe.com/changelog/endive/2026-11-18/dashboard-access-use-case-account-links-v2.md)
