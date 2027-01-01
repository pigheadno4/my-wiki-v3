<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-03-25/adds-integration-identifier-parameter-to-checkout-sessions -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds integration identifier parameter to Checkout Sessions

## What’s new

You can now use the [integration_identifier](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-03-25.dahlia#create_checkout_session-integration_identifier) parameter when you [create a Checkout Session](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-03-25.dahlia). This parameter accepts a string of up to 200 characters that can include alphanumeric characters, dashes, underscores, and periods.

## Impact

You can now group and track your Checkout Sessions using integration identifiers, helping you analyze performance across different parts of your application or different integration patterns. This is particularly useful if you use multiple checkout flows or want to track conversions from different sources.

The `integration_identifier` parameter is optional, so existing integrations continue to work without any changes.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `integration_identifier` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2026-03-25.dahlia), [Checkout.Session#create](/api/checkout/sessions/create?api-version=2026-03-25.dahlia) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `integration_identifier` | Added | [Checkout::Session](/api/checkout/sessions/object?api-version=2026-03-25.dahlia), [Checkout::SessionCreateParams](/api/checkout/sessions/create?api-version=2026-03-25.dahlia) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `integration_identifier` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2026-03-25.dahlia), [checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2026-03-25.dahlia) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `integration_identifier` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2026-03-25.dahlia), [Checkout\Session.create().$params](/api/checkout/sessions/create?api-version=2026-03-25.dahlia) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `integrationIdentifier` | Added | [checkout.Session](/api/checkout/sessions/object?api-version=2026-03-25.dahlia), [checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2026-03-25.dahlia) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `integration_identifier` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2026-03-25.dahlia), [Checkout.SessionCreateParams](/api/checkout/sessions/create?api-version=2026-03-25.dahlia) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `IntegrationIdentifier` | Added | [CheckoutSession](/api/checkout/sessions/object?api-version=2026-03-25.dahlia), [CheckoutSessionParams](/api/checkout/sessions/create?api-version=2026-03-25.dahlia) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `IntegrationIdentifier` | Added | [Checkout.Session](/api/checkout/sessions/object?api-version=2026-03-25.dahlia), [Checkout.SessionCreateOptions](/api/checkout/sessions/create?api-version=2026-03-25.dahlia) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-03-25.dahlia`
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

- [Updates Checkout Session UI mode enum values](https://docs.stripe.com/changelog/dahlia/2026-03-25/updates-available-checkout-session-ui-modes.md)
- [Adds pending invoice item interval parameter to create Checkout Sessions](https://docs.stripe.com/changelog/dahlia/2026-03-25/adds-pending-invoice-item-interval-parameter-to-checkout-sessions.md)
