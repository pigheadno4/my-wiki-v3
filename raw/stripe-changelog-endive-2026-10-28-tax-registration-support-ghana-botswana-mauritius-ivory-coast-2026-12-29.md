<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-10-28/tax-registration-support-ghana-botswana-mauritius-ivory-coast -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds tax registration support for Botswana, Ghana, Ivory Coast, and Mauritius

## What’s new

Adds support for four countries to the [Stripe Tax](https://docs.stripe.com/tax.md) Registrations API. Each country uses the `simplified` registration type to collect tax on digital services.

When you [create a tax registration](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-10-28.endive), you can pass the following country options. The corresponding properties also appear on the [Tax Registration](https://docs.stripe.com/api/tax/registrations/object.md?api-version=2026-10-28.endive) object:

- **Botswana (BW)**: [country_options.bw](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-10-28.endive#tax_registration_create-country_options-bw)
- **Ghana (GH)**: [country_options.gh](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-10-28.endive#tax_registration_create-country_options-gh)
- **Ivory Coast (CI)**: [country_options.ci](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-10-28.endive#tax_registration_create-country_options-ci)
- **Mauritius (MU)**: [country_options.mu](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-10-28.endive#tax_registration_create-country_options-mu)

The [country](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-10-28.endive#tax_registration_create-country) parameter now accepts `BW`, `GH`, `CI`, and `MU`.

For more information, see [Manage tax registrations](https://docs.stripe.com/tax/registrations-api.md).

## Impact

If you’re a remote seller that collects tax on digital services in Botswana, Ghana, Ivory Coast, or Mauritius, you can [add tax registrations using the API](https://docs.stripe.com/tax/registrations-api.md) to calculate and collect tax with Stripe.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `bw`, `ci`, `gh`, `mu` | Added | [Tax.Registration#create.country_options](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options), [Tax.Registration.country_options](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `bw`, `ci`, `gh`, `mu` | Added | [Tax::Registration::CountryOption](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options), [Tax::RegistrationCreateParams::CountryOption](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `bw`, `ci`, `gh`, `mu` | Added | [Tax.Registration.CountryOption](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options), [tax.RegistrationCreateParamsCountryOption](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `bw`, `ci`, `gh`, `mu` | Added | [Tax.Registration.country_options](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options), [Tax\Registration.create().$params.country_option](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `bw`, `ci`, `gh`, `mu` | Added | [tax.Registration.country_options](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options), [tax.RegistrationCreateParams.country_options](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `bw`, `ci`, `gh`, `mu` | Added | [Tax.Registration.country_options](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options), [Tax.RegistrationCreateParams.country_options](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Bw`, `Ci`, `Gh`, `Mu` | Added | [TaxRegistrationCountryOptions](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options), [TaxRegistrationCountryOptionsParams](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Bw`, `Ci`, `Gh`, `Mu` | Added | [Tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2026-10-28.endive#tax_registration_object-country_options), [TaxRegistrationCountryOptionsOptions](/api/tax/registrations/create?api-version=2026-10-28.endive#tax_registration_create-country_options) |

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

- [Adds Ghana levy tax types](https://docs.stripe.com/changelog/endive/2026-10-28/ghana-levy-tax-types.md)
- [Adds customer tax ID types](https://docs.stripe.com/changelog/endive/2026-10-28/customer-tax-id-types.md)
- [Adds tax ID support for Botswana, Ghana, and Ivory Coast](https://docs.stripe.com/changelog/endive/2026-10-28/tax-id-support-botswana-ghana-ivory-coast.md)
- [Adds tax type values for events and ticketing to the Tax Rate object](https://docs.stripe.com/changelog/endive/2026-10-28/tax-type-values-events-ticketing.md)
- [Adds digital excise tax and utility users tax as supported US registration types](https://docs.stripe.com/changelog/endive/2026-10-28/digital-excise-tax-utility-users-tax-registration-types.md)
