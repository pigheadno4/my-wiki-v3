<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/arabic-and-hebrew -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Arabic and Hebrew locales to hosted Checkout

## What’s new

Adds support for Arabic (`ar`) and Hebrew (`he`) locales to hosted Checkout.

## Impact

To display hosted Checkout in Arabic or Hebrew, set [locale](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-12-16.endive#create_checkout_session-locale) to `ar` or `he`, respectively, when you [create a Checkout Session](https://docs.stripe.com/api/checkout/sessions/create.md?api-version=2026-12-16.endive). See [Localization and supported languages](https://docs.stripe.com/payments/checkout/custom-components.md#localization) for implementation guidance.

## Changes

#### REST API

| Values | Change | Enums |
| --- | --- | --- |
| `ar`, `he` | Added | [Checkout.Session#create.locale](/api/checkout/sessions/create?api-version=2026-12-16.endive#create_checkout_session-locale), [Checkout.Session.locale](/api/checkout/sessions/object?api-version=2026-12-16.endive#checkout_session_object-locale) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Values | Change | Enums |
| --- | --- | --- |
| `ar`, `he` | Added | [checkout.SessionCreateParams.locale](/api/checkout/sessions/create?api-version=2026-12-16.endive#create_checkout_session-locale), [Checkout.Session.locale](/api/checkout/sessions/object?api-version=2026-12-16.endive#checkout_session_object-locale) |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Values | Change | Enum |
| --- | --- | --- |
| `ar`, `he` | Added | [checkout.SessionCreateParams.locale](/api/checkout/sessions/create?api-version=2026-12-16.endive#create_checkout_session-locale) |

#### Node.js

| Values | Change | Enums |
| --- | --- | --- |
| `ar`, `he` | Added | [Checkout.SessionCreateParams.locale](/api/checkout/sessions/create?api-version=2026-12-16.endive#create_checkout_session-locale), [Checkout.Session.locale](/api/checkout/sessions/object?api-version=2026-12-16.endive#checkout_session_object-locale) |

#### Go

| Values | Change | Enum |
| --- | --- | --- |
| `ar`, `he` | Added | [CheckoutSession.Locale](/api/checkout/sessions/object?api-version=2026-12-16.endive#checkout_session_object-locale) |

#### .NET

This change doesn’t affect the .NET SDK.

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

## Related changes

- [Makes us_bank_account.token parameter generally available](https://docs.stripe.com/changelog/endive/2026-12-16/bank-account-token-to-payment-method.md)
- [Adds appeal method to the Dispute object](https://docs.stripe.com/changelog/endive/2026-12-16/adds-appeal-method-to-the-dispute-object.md)
- [Adds the Klarna dispute ID to the Dispute object](https://docs.stripe.com/changelog/endive/2026-12-16/klarna-dispute-id.md)
- [Adds documented bank transfer types](https://docs.stripe.com/changelog/endive/2026-12-16/additional-ga-bank-transfer-types.md)
- [Adds the Link card funding source group to the Charge, PaymentAttemptRecord, and PaymentRecord objects](https://docs.stripe.com/changelog/endive/2026-12-16/link-card-funding-source-group.md)
- [Adds Wero payment capability to the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-12-16/wero-v2-accounts.md)
- [Adds support for Wero, a pan-European payment method](https://docs.stripe.com/changelog/endive/2026-12-16/adds-support-for-wero-a-pan-european-payment-method.md)
