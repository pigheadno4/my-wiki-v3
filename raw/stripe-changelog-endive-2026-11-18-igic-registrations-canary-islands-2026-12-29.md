<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/igic-registrations-canary-islands -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds IGIC registrations for the Canary Islands

## What’s new

Adds `igic` (Impuesto General Indirecto Canario) as a supported value for the [country_options.es.type](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-11-18.endive#tax_registration_create-country_options-es-type) parameter when you [create a Tax Registration](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-11-18.endive). Use [country_options.es.igic.place_of_supply_scheme](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-11-18.endive#tax_registration_create-country_options-es-igic-place_of_supply_scheme) to set the place of supply scheme to `standard` or `inbound_goods`. The [Tax Registration](https://docs.stripe.com/api/tax/registrations/object.md?api-version=2026-11-18.endive#tax_registration_object-country_options-es) object also includes the `igic` property.

For more information, see [Manage tax registrations](https://docs.stripe.com/tax/registrations-api.md).

## Impact

If you’re registered to collect IGIC in the Canary Islands, you can add your registration using the API by setting `country_options.es.type` to `igic`. Stripe Tax then calculates and collects IGIC on eligible transactions in the Canary Islands.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `igic` | Added | [Tax.Registration#create.country_options.es](/api/tax/registrations/create?api-version=2026-11-18.endive#tax_registration_create-country_options-es), [Tax.Registration.country_options.es](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es) |

| Value | Change | Enums |
| --- | --- | --- |
| `igic` | Added | [Tax.Registration#create.country_options.es.type](/api/tax/registrations/create?api-version=2026-11-18.endive#tax_registration_create-country_options-es-type), [Tax.Registration.country_options.es.type](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es-type) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `igic` | Added | [Tax::Registration::CountryOption::E](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es), [Tax::RegistrationCreateParams::CountryOption::E](/api/tax/registrations/create?api-version=2026-11-18.endive#tax_registration_create-country_options-es) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `igic` | Added | [Tax.Registration.CountryOption.E](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es), [tax.RegistrationCreateParamsCountryOptionE](/api/tax/registrations/create?api-version=2026-11-18.endive#tax_registration_create-country_options-es) |

| Value | Change | Enums |
| --- | --- | --- |
| `igic` | Added | [tax.RegistrationCreateParamsCountryOptionE.type](/api/tax/registrations/create?api-version=2026-11-18.endive#tax_registration_create-country_options-es-type), [Tax.Registration.CountryOption.E.type](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es-type) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `igic` | Added | [Tax.Registration.country_options.es](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es), [Tax\Registration.create().$params.country_option.e](/api/tax/registrations/create?api-version=2026-11-18.endive#tax_registration_create-country_options-es) |

| Value | Change | Enum |
| --- | --- | --- |
| `igic` | Added | [Tax.Registration.country_options.es.type](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es-type) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `igic` | Added | [tax.Registration.country_options.es](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es), [tax.RegistrationCreateParams.country_options.es](/api/tax/registrations/create?api-version=2026-11-18.endive#tax_registration_create-country_options-es) |

| Value | Change | Enum |
| --- | --- | --- |
| `igic` | Added | [tax.RegistrationCreateParams.country_options.es.type](/api/tax/registrations/create?api-version=2026-11-18.endive#tax_registration_create-country_options-es-type) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `igic` | Added | [Tax.Registration.country_options.es](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es), [Tax.RegistrationCreateParams.country_options.es](/api/tax/registrations/create?api-version=2026-11-18.endive#tax_registration_create-country_options-es) |

| Value | Change | Enums |
| --- | --- | --- |
| `igic` | Added | [Tax.RegistrationCreateParams.country_options.es.type](/api/tax/registrations/create?api-version=2026-11-18.endive#tax_registration_create-country_options-es-type), [Tax.Registration.country_options.es.type](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es-type) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Igic` | Added | [TaxRegistrationCountryOptionsEs](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es), [TaxRegistrationCountryOptionsEsParams](/api/tax/registrations/create?api-version=2026-11-18.endive#tax_registration_create-country_options-es) |

| Value | Change | Enum |
| --- | --- | --- |
| `igic` | Added | [TaxRegistrationCountryOptionsEs.Type](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es-Type) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Igic` | Added | [Tax.Registration.CountryOptions.Es](/api/tax/registrations/object?api-version=2026-11-18.endive#tax_registration_object-country_options-es), [TaxRegistrationCountryOptionsEsOptions](/api/tax/registrations/create?api-version=2026-11-18.endive#tax_registration_create-country_options-es) |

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
