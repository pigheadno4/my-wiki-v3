<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-09-30/removes-igic-tax-registration-type-from-non-spain-eu-countries -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Removes IGIC tax registration type from non-Spain EU countries

## What’s new

Removes the `igic` value from the [type](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-09-30.preview#tax_registration_create-country_options-es-type) parameter for all EU countries except Spain in the [Tax Registration](https://docs.stripe.com/api/tax/registrations.md?api-version=2026-09-30.preview) API. Previously, the `igic` value (Impuesto General Indirecto Canario) appeared as a valid registration type for all EU countries, but it only applies to Spain. The `igic` type and its associated options are exclusively available under [country_options.es](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-09-30.preview#tax_registration_create-country_options-es) when you [create a Tax Registration](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-09-30.preview). This change affects the following countries:

- AT
- BE
- BG
- CY
- CZ
- DE
- DK
- EE
- FI
- FR
- GR
- HR
- HU
- IE
- IT
- LT
- LU
- LV
- MT
- NL
- PL
- PT
- RO
- SE
- SI
- SK

For more information about managing tax registrations, see [Tax registrations](https://docs.stripe.com/tax/registrations-api.md).

## Impact

If your integration references the `igic` type or `igic` options when creating or reading Tax Registrations for EU countries other than Spain, you need to remove those references. The `igic` type remains available only under `country_options.es`.

## Changes

#### REST API

| Value | Change | Enums |
| --- | --- | --- |
| `igic` | Added | [Tax.Registration#create.country_options.es.type](/api/tax/registrations/create?api-version=2026-09-30.preview#tax_registration_create-country_options-es-type), [Tax.Registration.country_options.es.type](/api/tax/registrations/object?api-version=2026-09-30.preview#tax_registration_object-country_options-es-type) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Value | Change | Enums |
| --- | --- | --- |
| `igic` | Added | [tax.RegistrationCreateParamsCountryOptionE.type](/api/tax/registrations/create?api-version=2026-09-30.preview#tax_registration_create-country_options-es-type), [Tax.Registration.CountryOption.E.type](/api/tax/registrations/object?api-version=2026-09-30.preview#tax_registration_object-country_options-es-type) |

#### PHP

| Value | Change | Enum |
| --- | --- | --- |
| `igic` | Added | [Tax.Registration.country_options.es.type](/api/tax/registrations/object?api-version=2026-09-30.preview#tax_registration_object-country_options-es-type) |

#### Java

| Value | Change | Enum |
| --- | --- | --- |
| `igic` | Added | [tax.RegistrationCreateParams.country_options.es.type](/api/tax/registrations/create?api-version=2026-09-30.preview#tax_registration_create-country_options-es-type) |

#### Node.js

| Value | Change | Enums |
| --- | --- | --- |
| `igic` | Added | [Tax.RegistrationCreateParams.country_options.es.type](/api/tax/registrations/create?api-version=2026-09-30.preview#tax_registration_create-country_options-es-type), [Tax.Registration.country_options.es.type](/api/tax/registrations/object?api-version=2026-09-30.preview#tax_registration_object-country_options-es-type) |

#### Go

| Value | Change | Enum |
| --- | --- | --- |
| `igic` | Added | [TaxRegistrationCountryOptionsEs.Type](/api/tax/registrations/object?api-version=2026-09-30.preview#tax_registration_object-country_options-es-Type) |

#### .NET

This change doesn’t affect the .NET SDK.

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-09-30.preview`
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
