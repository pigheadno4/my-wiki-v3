<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/digital-excise-tax-utility-users-tax-registration-types -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds digital excise tax and utility users tax as supported US registration types

## What’s new

Adds two US tax registration types to [Stripe Tax](https://docs.stripe.com/tax.md): [digital_excise_tax](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-10-28.endive#tax_registration_create-country_options-us-type) and [utility_users_tax](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-10-28.endive#tax_registration_create-country_options-us-type). Specify either value in the [type](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-10-28.endive#tax_registration_create-country_options-us-type) parameter when you [create a Tax Registration](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-10-28.endive).

Use `digital_excise_tax` for registrations in Utah. Use `utility_users_tax` for registrations in California and provide a [utility_users_tax](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-10-28.endive#tax_registration_create-country_options-us-utility_users_tax) object with a [jurisdiction](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-10-28.endive#tax_registration_create-country_options-us-utility_users_tax-jurisdiction) parameter that identifies the local jurisdiction.

## Impact

Use the [Tax Registrations](https://docs.stripe.com/tax/registrations-api.md) API to register for digital excise tax in Utah and utility users tax in California. To create a `utility_users_tax` registration, include the `utility_users_tax` object with a valid local `jurisdiction` code.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `utility_users_tax` | Added | [Tax.Registration#create.country_options.us](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options-us), [Tax.Registration.country_options.us](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us) |

| Values | Change | Enums |
| --- | --- | --- |
| `digital_excise_tax`, `utility_users_tax` | Added | [Tax.Registration#create.country_options.us.type](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options-us-type), [Tax.Registration.country_options.us.type](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us-type) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `utility_users_tax` | Added | [Tax::Registration::CountryOption::Us](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us), [Tax::RegistrationCreateParams::CountryOption::Us](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options-us) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `utility_users_tax` | Added | [Tax.Registration.CountryOption.Us](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us), [tax.RegistrationCreateParamsCountryOptionUs](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options-us) |

| Values | Change | Enums |
| --- | --- | --- |
| `digital_excise_tax`, `utility_users_tax` | Added | [tax.RegistrationCreateParamsCountryOptionUs.type](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options-us-type), [Tax.Registration.CountryOption.Us.type](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us-type) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `utility_users_tax` | Added | [Tax.Registration.country_options.us](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us), [Tax\Registration.create().$params.country_options.us](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options-us) |

| Values | Change | Enum |
| --- | --- | --- |
| `digital_excise_tax`, `utility_users_tax` | Added | [Tax.Registration.country_options.us.type](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us-type) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `utilityUsersTax` | Added | [tax.Registration.country_options.us](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us), [tax.RegistrationCreateParams.country_options.us](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options-us) |

| Values | Change | Enum |
| --- | --- | --- |
| `digital_excise_tax`, `utility_users_tax` | Added | [tax.RegistrationCreateParams.country_options.us.type](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options-us-type) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `utility_users_tax` | Added | [Tax.Registration.country_options.us](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us), [Tax.RegistrationCreateParams.country_options.us](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options-us) |

| Values | Change | Enums |
| --- | --- | --- |
| `digital_excise_tax`, `utility_users_tax` | Added | [Tax.RegistrationCreateParams.country_options.us.type](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options-us-type), [Tax.Registration.country_options.us.type](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us-type) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `UtilityUsersTax` | Added | [TaxRegistrationCountryOptionsUs](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us), [TaxRegistrationCountryOptionsUsParams](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options-us) |

| Values | Change | Enum |
| --- | --- | --- |
| `digital_excise_tax`, `utility_users_tax` | Added | [TaxRegistrationCountryOptionsUs.Type](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us-type) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `UtilityUsersTax` | Added | [Tax.Registration.CountryOptions.Us](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options-us), [TaxRegistrationCountryOptionsUsOptions](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options-us) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-10-28.endive`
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

- [Adds tax registration support for Botswana, Ghana, Ivory Coast, and Mauritius](https://docs.stripe.com/changelog/endive/2026-10-28/tax-registration-support-ghana-botswana-mauritius-ivory-coast.md)
- [Adds Ghana levy tax types](https://docs.stripe.com/changelog/endive/2026-10-28/ghana-levy-tax-types.md)
- [Adds customer tax ID types](https://docs.stripe.com/changelog/endive/2026-10-28/customer-tax-id-types.md)
- [Adds tax ID support for Botswana, Ghana, and Ivory Coast](https://docs.stripe.com/changelog/endive/2026-10-28/tax-id-support-botswana-ghana-ivory-coast.md)
- [Adds tax type values for events and ticketing to the Tax Rate object](https://docs.stripe.com/changelog/endive/2026-10-28/tax-type-values-events-ticketing.md)
