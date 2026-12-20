<!-- Source URL: https://docs.stripe.com/changelog/acacia/2024-12-18/tax-registration-21-new-countries -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for 21 new countries to the Tax Registration API

## What’s new

Adds support for Albania, Angola, Armenia, Bahamas, Barbados, Bosnia and Herzegovina, Cambodia, Congo (DR), Guinea, Mauritania, Montenegro, Nepal, North Macedonia, Peru, Senegal, Suriname, Tajikistan, Uganda, Uruguay, Zambia and Zimbabwe in the [Tax Registration API](https://docs.stripe.com/api/tax/registrations.md?api-version=2024-12-18.acacia).

## Impact

This change expands the geographic coverage of the Tax Registration resource to include 21 additional countries. It allows businesses operating in or selling to these countries to register and manage their tax information through Stripe.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `al`, `am`, `ao`, `ba`, `bb`, `bs`, `cd`, `gn`, `kh`, `me`, `mk`, `mr`, `np`, `pe`, `sn`, `sr`, `tj`, `ug`, `uy`, `zm`, `zw` | Added | [Tax.Registration#create.country_options](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options), [Tax.Registration.country_options](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `al` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `am` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `ao` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `ba` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `bb` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `bs` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `cd` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `gn` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `kh` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `me` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `mk` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `mr` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `np` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `pe` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `sn` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `sr` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `tj` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `ug` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `uy` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `zm` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |
| `zw` | Added | [stripe.tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [stripe.tax.Registration.CreateParamsCountryOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `al`, `am`, `ao`, `ba`, `bb`, `bs`, `cd`, `gn`, `kh`, `me`, `mk`, `mr`, `np`, `pe`, `sn`, `sr`, `tj`, `ug`, `uy`, `zm`, `zw` | Added | [Tax.Registration.country_options](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [tax.RegistrationCreateParams.country_options](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `al`, `am`, `ao`, `ba`, `bb`, `bs`, `cd`, `gn`, `kh`, `me`, `mk`, `mr`, `np`, `pe`, `sn`, `sr`, `tj`, `ug`, `uy`, `zm`, `zw` | Added | [Tax.Registration.country_options](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options), [Tax.RegistrationCreateParams.country_options](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Al`, `Am`, `Ao`, `Ba`, `Bb`, `Bs`, `Cd`, `Gn`, `Kh`, `Me`, `Mk`, `Mr`, `Np`, `Pe`, `Sn`, `Sr`, `Tj`, `Ug`, `Uy`, `Zm`, `Zw` | Added | [TaxRegistrationCountryOptionsParams](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options), [TaxRegistrationCountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Al`, `Am`, `Ao`, `Ba`, `Bb`, `Bs`, `Cd`, `Gn`, `Kh`, `Me`, `Mk`, `Mr`, `Np`, `Pe`, `Sn`, `Sr`, `Tj`, `Ug`, `Uy`, `Zm`, `Zw` | Added | [TaxRegistrationCountryOptionsOptions](/api/tax/registrations/create?api-version=2024-12-18.acacia#tax_registration_create-country_options), [TaxRegistrationCountryOptions](/api/tax/registrations/object?api-version=2024-12-18.acacia#tax_registration_object-country_options) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2024-12-18.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.3.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.4.0](https://github.com/stripe/stripe-python/releases/tag/v11.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.4.0](https://github.com/stripe/stripe-php/releases/tag/v16.4.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v28.2.0](https://github.com/stripe/stripe-java/releases/tag/v28.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.5.0](https://github.com/stripe/stripe-node/releases/tag/v17.5.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v81.2.0](https://github.com/stripe/stripe-go/releases/tag/v81.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v47.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v47.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds disabled reason to invoices, subscriptions, and schedules](https://docs.stripe.com/changelog/acacia/2024-12-18/add-disabled-reason.md)
- [Adds support for tax ID types in 19 new countries](https://docs.stripe.com/changelog/acacia/2024-12-18/tax-ids-19-new-countries.md)
