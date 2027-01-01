<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-09-30/checkout-name-collection -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for collecting business and individual names in Checkout Sessions

## What’s new

Adds the [name_collection](https://docs.stripe.com/api/checkout/sessions/object.md?api-version=2025-09-30.clover#checkout_session_object-name_collection) parameter to [Checkout Sessions](https://docs.stripe.com/api/checkout/sessions.md?api-version=2025-09-30.clover). With this parameter, you can collect [business names](https://docs.stripe.com/api/checkout/sessions/object.md?api-version=2025-09-30.clover#checkout_session_object-name_collection-business) and [full individual names](https://docs.stripe.com/api/checkout/sessions/object.md?api-version=2025-09-30.clover#checkout_session_object-name_collection-individual) as optional or required fields during checkout.

## Impact

You can now collect business and individual names from customers during a [Checkout Session](https://docs.stripe.com/api/checkout/sessions.md?api-version=2025-09-30.clover). You can specify whether you want to collect a customer’s full name, business name, or both. You can also mark the name fields as optional or required.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `name_collection` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [Checkout.Session#create](/api/checkout/sessions/create?api-version=2025-09-30.clover) |
| `business_name`, `individual_name` | Added | [Checkout.Session.collected_information](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-collected_information), [Checkout.Session.customer_details](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-customer_details) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `name_collection` | Added | [Checkout::Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [Checkout::Session::CreateParams](/api/checkout/sessions/create?api-version=2025-09-30.clover) |
| `business_name`, `individual_name` | Added | [Checkout::Session::CollectedInformation](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-collected_information), [Checkout::Session::CustomerDetail](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-customer_details) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `name_collection` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [checkout.Session.CreateParams](/api/checkout/sessions/create?api-version=2025-09-30.clover) |
| `business_name`, `individual_name` | Added | [Checkout.Session.CollectedInformation](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-collected_information), [Checkout.Session.CustomerDetail](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-customer_details) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `name_collection` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [Checkout\Session.create().$params](/api/checkout/sessions/create?api-version=2025-09-30.clover) |
| `business_name`, `individual_name` | Added | [Checkout.Session.collected_information](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-collected_information), [Checkout.Session.customer_details](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-customer_details) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `nameCollection` | Added | [checkout.Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2025-09-30.clover) |
| `businessName`, `individualName` | Added | [checkout.Session.collected_information](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-collected_information), [checkout.Session.customer_details](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-customer_details) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `name_collection` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [Checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2025-09-30.clover) |
| `business_name`, `individual_name` | Added | [Checkout.Session.collected_information](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-collected_information), [Checkout.Session.customer_details](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-customer_details) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `NameCollection` | Added | [CheckoutSession](/api/checkout/sessions/object?api-version=2025-09-30.clover), [CheckoutSessionParams](/api/checkout/sessions/create?api-version=2025-09-30.clover) |
| `BusinessName`, `IndividualName` | Added | [CheckoutSessionCollectedInformation](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-collected_information), [CheckoutSessionCustomerDetails](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-customer_details) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `NameCollection` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2025-09-30.clover), [Checkout.SessionCreateOptions](/api/checkout/sessions/create?api-version=2025-09-30.clover) |
| `BusinessName`, `IndividualName` | Added | [Checkout.Session.CollectedInformation](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-collected_information), [Checkout.Session.CustomerDetails](/api/checkout/sessions/object?api-version=2025-09-30.clover#checkout_session_object-customer_details) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-09-30.clover`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v16.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v16.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v13.0.1](https://github.com/stripe/stripe-python/releases/tag/v13.0.1)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v18.0.0](https://github.com/stripe/stripe-php/releases/tag/v18.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v30.0.0](https://github.com/stripe/stripe-java/releases/tag/v30.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v19.1.0](https://github.com/stripe/stripe-node/releases/tag/v19.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v83.0.0](https://github.com/stripe/stripe-go/releases/tag/v83.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v49.0.0](https://github.com/stripe/stripe-dotnet/releases/tag/v49.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Removes postal code for card payments in certain regions on Checkout and Payment Element](https://docs.stripe.com/changelog/clover/2025-09-30/postal_code_in_card_form_for_non_us_countries.md)
- [Removes currency conversion field from Checkout Sessions](https://docs.stripe.com/changelog/clover/2025-09-30/remove-checkout-session-currency-conversion-field.md)
- [Removes support for the redirectToCheckout method](https://docs.stripe.com/changelog/clover/2025-09-30/remove-redirect-to-checkout.md)
- [Updates initCheckout to be synchronous](https://docs.stripe.com/changelog/clover/2025-09-30/update-init-checkout-synchronous.md)
- [Adds the ability to exclude payment methods from Checkout Sessions and Payment Intents](https://docs.stripe.com/changelog/clover/2025-09-30/exclude-payment-methods-checkout-sessions.md)
- [Adds support for setting the capture method for specific payment methods with the Checkout Sessions API](https://docs.stripe.com/changelog/clover/2025-09-30/checkout-capture-method-per-payment-method.md)
- [Adds support for configuring branding settings for Checkout Sessions](https://docs.stripe.com/changelog/clover/2025-09-30/checkout-sessions-branding-settings.md)
- [Enables specifying units of measurement for Products](https://docs.stripe.com/changelog/clover/2025-09-30/product-data-unit-label.md)
