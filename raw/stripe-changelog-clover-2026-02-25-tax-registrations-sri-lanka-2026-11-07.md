<!-- Source URL: https://docs.stripe.com/changelog/clover/2026-02-25/tax-registrations-sri-lanka -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for tax collection in Sri Lanka for digital services

## What’s new

Adds the [lk](https://docs.stripe.com/api/tax/registrations/object.md?api-version=2026-02-25.clover#tax_registration_object-country_options-lk) parameter to the [country_options](https://docs.stripe.com/api/tax/registrations/object.md?api-version=2026-02-25.clover#tax_registration_object-country_options) hash on the [Tax Registration](https://docs.stripe.com/api/tax/registrations/object.md?api-version=2026-02-25.clover) object to support tax collection in Sri Lanka (LK) for digital services. The [type](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-02-25.clover#tax_registration_create-country_options-lk-type) must be set to `simplified` when [creating](https://docs.stripe.com/api/tax/registrations/create.md?api-version=2026-02-25.clover) a Tax Registration for Sri Lanka.

## Impact

If you sell digital products to customers in Sri Lanka, you can now use [Stripe Tax](https://docs.stripe.com/tax.md) to automatically manage tax registration for this jurisdiction. This change allows you to comply with local tax obligations while automating the tax collection process.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `lk` | Added | [Tax.Registration#create.country_options](/api/tax/registrations/create?api-version=2026-02-25.clover#tax_registration_create-country_options), [Tax.Registration.country_options](/api/tax/registrations/object?api-version=2026-02-25.clover#tax_registration_object-country_options) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `lk` | Added | [Tax::Registration::CountryOption](/api/tax/registrations/object?api-version=2026-02-25.clover#tax_registration_object-country_options), [Tax::RegistrationCreateParams::CountryOption](/api/tax/registrations/create?api-version=2026-02-25.clover#tax_registration_create-country_options) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `lk` | Added | [Tax.Registration.CountryOption](/api/tax/registrations/object?api-version=2026-02-25.clover#tax_registration_object-country_options), [tax.RegistrationCreateParamsCountryOption](/api/tax/registrations/create?api-version=2026-02-25.clover#tax_registration_create-country_options) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `lk` | Added | [Tax.Registration.country_options](/api/tax/registrations/object?api-version=2026-02-25.clover#tax_registration_object-country_options), [Tax\Registration.create().$params.country_option](/api/tax/registrations/create?api-version=2026-02-25.clover#tax_registration_create-country_options) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `lk` | Added | [tax.Registration.country_options](/api/tax/registrations/object?api-version=2026-02-25.clover#tax_registration_object-country_options), [tax.RegistrationCreateParams.country_options](/api/tax/registrations/create?api-version=2026-02-25.clover#tax_registration_create-country_options) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `lk` | Added | [Tax.Registration.country_options](/api/tax/registrations/object?api-version=2026-02-25.clover#tax_registration_object-country_options), [Tax.RegistrationCreateParams.country_options](/api/tax/registrations/create?api-version=2026-02-25.clover#tax_registration_create-country_options) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Lk` | Added | [TaxRegistrationCountryOptions](/api/tax/registrations/object?api-version=2026-02-25.clover#tax_registration_object-country_options), [TaxRegistrationCountryOptionsParams](/api/tax/registrations/create?api-version=2026-02-25.clover#tax_registration_create-country_options) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `Lk` | Added | [Tax.Registration.CountryOptions](/api/tax/registrations/object?api-version=2026-02-25.clover#tax_registration_object-country_options), [TaxRegistrationCountryOptionsOptions](/api/tax/registrations/create?api-version=2026-02-25.clover#tax_registration_create-country_options) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-02-25.clover`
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

- [Adds support for Sri Lanka VAT numbers](https://docs.stripe.com/changelog/clover/2026-02-25/sri-lanka-tax-id.md)
