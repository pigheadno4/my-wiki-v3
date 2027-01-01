<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/automatic-tax-address-collection-precision -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds address collection precision for automatic tax

## What’s new

Adds the [address_collection_precision](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-11-18.endive#create_checkout_session-automatic_tax-address_collection_precision) parameter to [automatic_tax](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-11-18.endive#create_checkout_session-automatic_tax) on Checkout Sessions. It controls how much address information Checkout collects from customers when automatic tax is enabled, and is available for Checkout Sessions with [ui_mode](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-11-18.endive#create_checkout_session-ui_mode) set to `form`. It accepts two values:

- `minimal`: Checkout collects only the address fields required to calculate tax in the customer’s country. See the [supported address formats](https://docs.stripe.com/tax/customer-locations.md#supported-formats) for the requirements in each country.
- `full` (default): Checkout collects whatever address fields give the most accurate tax calculation. In countries where it improves accuracy, such as the US, that means a full address.

The value you set is returned on the Checkout Session’s [automatic_tax.address_collection_precision](https://docs.stripe.com/api/checkout/sessions/object.md?api-version=2026-11-18.endive#checkout_session_object-automatic_tax-address_collection_precision) property.

## Impact

You can now choose between a shorter checkout form and the most precise tax calculation. Use `minimal` to reduce the number of fields customers fill in and lower friction during payment, while still collecting enough to calculate tax automatically. Use `full` when you need maximum tax accuracy, for example when you sell in jurisdictions where tax rates vary below the postal-code level.

If you set [billing_address_collection](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-11-18.endive#create_checkout_session-billing_address_collection) to `required`, Checkout always collects the customer’s full billing address, so you can’t combine it with `minimal`. To collect less address information, remove `billing_address_collection: required` or set it to `auto`.

Learn how to [configure address collection for tax](https://docs.stripe.com/payments/checkout/taxes.md?ui=checkout-form) in the embedded form.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `address_collection_precision` | Added | [Checkout.Session#create.automatic_tax](/api/checkout/sessions/create?api-version=2026-11-18.endive#create_checkout_session-automatic_tax), [Checkout.Session.automatic_tax](/api/checkout/sessions/object?api-version=2026-11-18.endive#checkout_session_object-automatic_tax) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `address_collection_precision` | Added | [Checkout::Session::AutomaticTax](/api/checkout/sessions/object?api-version=2026-11-18.endive#checkout_session_object-automatic_tax), [Checkout::SessionCreateParams::AutomaticTax](/api/checkout/sessions/create?api-version=2026-11-18.endive#create_checkout_session-automatic_tax) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `address_collection_precision` | Added | [Checkout.Session.AutomaticTax](/api/checkout/sessions/object?api-version=2026-11-18.endive#checkout_session_object-automatic_tax), [checkout.SessionCreateParamsAutomaticTax](/api/checkout/sessions/create?api-version=2026-11-18.endive#create_checkout_session-automatic_tax) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `address_collection_precision` | Added | [Checkout.Session.automatic_tax](/api/checkout/sessions/object?api-version=2026-11-18.endive#checkout_session_object-automatic_tax), [Checkout\Session.create().$params.automatic_tax](/api/checkout/sessions/create?api-version=2026-11-18.endive#create_checkout_session-automatic_tax) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `addressCollectionPrecision` | Added | [checkout.Session.automatic_tax](/api/checkout/sessions/object?api-version=2026-11-18.endive#checkout_session_object-automatic_tax), [checkout.SessionCreateParams.automatic_tax](/api/checkout/sessions/create?api-version=2026-11-18.endive#create_checkout_session-automatic_tax) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `address_collection_precision` | Added | [Checkout.Session.automatic_tax](/api/checkout/sessions/object?api-version=2026-11-18.endive#checkout_session_object-automatic_tax), [Checkout.SessionCreateParams.automatic_tax](/api/checkout/sessions/create?api-version=2026-11-18.endive#create_checkout_session-automatic_tax) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `AddressCollectionPrecision` | Added | [CheckoutSessionAutomaticTax](/api/checkout/sessions/object?api-version=2026-11-18.endive#checkout_session_object-automatic_tax), [CheckoutSessionAutomaticTaxParams](/api/checkout/sessions/create?api-version=2026-11-18.endive#create_checkout_session-automatic_tax) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `AddressCollectionPrecision` | Added | [Checkout.Session.AutomaticTax](/api/checkout/sessions/object?api-version=2026-11-18.endive#checkout_session_object-automatic_tax), [CheckoutSessionAutomaticTaxOptions](/api/checkout/sessions/create?api-version=2026-11-18.endive#create_checkout_session-automatic_tax) |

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
