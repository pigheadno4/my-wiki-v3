<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/add-browser-binding-to-billing-portal-configurations -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds browser binding to Customer Portal Configurations

## What’s new

You can now enable browser binding for customer portal sessions by setting `features.browser_binding.enabled` to true when you [create](https://docs.stripe.com/api/customer_portal/configurations/create.md?api-version=2026-12-16.endive#create_portal_configuration-features-browser_binding-enabled) or [update](https://docs.stripe.com/api/customer_portal/configurations/update.md?api-version=2026-12-16.endive#update_portal_configuration-features-browser_binding-enabled) a Customer Portal Configuration. Browser binding is false by default.

When you enable browser binding, each session is bound to the browser that first opens it. If someone opens the same session URL in another browser, the portal shows the session as expired.

Updating the Configuration doesn’t affect existing sessions.

## Impact

Browser binding prevents someone who obtains a customer portal session URL from using it in another browser to view or change the customer’s billing details. However, customers who switch browsers might need a new session. Depending on your integration, they can use an existing recovery flow or return to your site and sign in to create a new session.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `browser_binding` | Added | [BillingPortal.Configuration#create.features](/api/customer_portal/configurations/create?api-version=2026-12-16.endive#create_portal_configuration-features), [BillingPortal.Configuration#update.features](/api/customer_portal/configurations/update?api-version=2026-12-16.endive#update_portal_configuration-features), [BillingPortal.Configuration.features](/api/customer_portal/configurations/object?api-version=2026-12-16.endive#portal_configuration_object-features) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `browser_binding` | Added | [BillingPortal::Configuration::Feature](/api/customer_portal/configurations/object?api-version=2026-12-16.endive#portal_configuration_object-features), [BillingPortal::ConfigurationCreateParams::Feature](/api/customer_portal/configurations/create?api-version=2026-12-16.endive#create_portal_configuration-features), [BillingPortal::ConfigurationUpdateParams::Feature](/api/customer_portal/configurations/update?api-version=2026-12-16.endive#update_portal_configuration-features) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `browser_binding` | Added | [BillingPortal.Configuration.Feature](/api/customer_portal/configurations/object?api-version=2026-12-16.endive#portal_configuration_object-features), [billing_portal.ConfigurationCreateParamsFeature](/api/customer_portal/configurations/create?api-version=2026-12-16.endive#create_portal_configuration-features), [billing_portal.ConfigurationModifyParamsFeature](/api/customer_portal/configurations/update?api-version=2026-12-16.endive#update_portal_configuration-features) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `browser_binding` | Added | [BillingPortal.Configuration.features](/api/customer_portal/configurations/object?api-version=2026-12-16.endive#portal_configuration_object-features), [BillingPortal\Configuration.create().$params.feature](/api/customer_portal/configurations/create?api-version=2026-12-16.endive#create_portal_configuration-features), [BillingPortal\Configuration.update().$params.feature](/api/customer_portal/configurations/update?api-version=2026-12-16.endive#update_portal_configuration-features) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `browserBinding` | Added | [billingportal.Configuration.features](/api/customer_portal/configurations/object?api-version=2026-12-16.endive#portal_configuration_object-features), [billingportal.ConfigurationCreateParams.features](/api/customer_portal/configurations/create?api-version=2026-12-16.endive#create_portal_configuration-features), [billingportal.ConfigurationUpdateParams.features](/api/customer_portal/configurations/update?api-version=2026-12-16.endive#update_portal_configuration-features) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `browser_binding` | Added | [BillingPortal.Configuration.features](/api/customer_portal/configurations/object?api-version=2026-12-16.endive#portal_configuration_object-features), [BillingPortal.ConfigurationCreateParams.features](/api/customer_portal/configurations/create?api-version=2026-12-16.endive#create_portal_configuration-features), [BillingPortal.ConfigurationUpdateParams.features](/api/customer_portal/configurations/update?api-version=2026-12-16.endive#update_portal_configuration-features) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `BrowserBinding` | Added | [BillingPortalConfigurationFeatures](/api/customer_portal/configurations/object?api-version=2026-12-16.endive#portal_configuration_object-features), [BillingPortalConfigurationFeaturesParams](/api/customer_portal/configurations/create?api-version=2026-12-16.endive#create_portal_configuration-features) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `BrowserBinding` | Added | [BillingPortal.Configuration.Features](/api/customer_portal/configurations/object?api-version=2026-12-16.endive#portal_configuration_object-features), [BillingPortalConfigurationFeaturesOptions](/api/customer_portal/configurations/create?api-version=2026-12-16.endive#create_portal_configuration-features) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v22.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.2.0](https://github.com/stripe/stripe-python/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.0.0](https://github.com/stripe/stripe-php/releases/tag/v24.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.0.0](https://github.com/stripe/stripe-java/releases/tag/v35.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.3.0](https://github.com/stripe/stripe-node/releases/tag/v23.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.3.0](https://github.com/stripe/stripe-go/releases/tag/v87.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.3.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
