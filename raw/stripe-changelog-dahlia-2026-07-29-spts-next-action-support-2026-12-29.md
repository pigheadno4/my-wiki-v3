<!-- Source URL: https://docs.stripe.com/changelog/dahlia/2026-07-29/spts-next-action-support -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds additional next action support for Shared Payment Tokens

## What’s new

Adds the [redirect_to_url](https://docs.stripe.com/api/shared-payment/issued-token/object.md?api-version=2026-07-29.preview#shared_payment_issued_token_object-next_action-redirect_to_url) next action type to the [SharedPaymentToken](https://docs.stripe.com/api/shared-payment/issued-token/object.md?api-version=2026-07-29.preview) object.

This change also adds the optional `use_stripe_sdk` boolean parameter to the [Create a SharedPaymentToken](https://docs.stripe.com/api/shared-payment/issued-token/create.md?api-version=2026-07-29.preview#create_shared_payment_issued_token-use_stripe_sdk) endpoint, the [SharedPaymentToken](https://docs.stripe.com/api/shared-payment/issued-token/object.md?api-version=2026-07-29.preview#shared_payment_issued_token_object-use_stripe_sdk) object, and the [Confirm a requested Delegated Checkout Session](https://docs.stripe.com/api/delegated-checkout/requested-session/confirm.md?api-version=2026-07-29.preview#confirm_delegated_checkout_requested_session-use_stripe_sdk) endpoint.

Set `use_stripe_sdk` to `true` to indicate that you’re using [Stripe.js](https://docs.stripe.com/sdks/stripejs-esmodule.md), the [iOS SDK](https://docs.stripe.com/sdks/ios.md), or the [Android SDK](https://docs.stripe.com/sdks/android.md) to handle next actions on the client side.

If you set `use_stripe_sdk` to `false`, you must also provide a [return_url](https://docs.stripe.com/api/shared-payment/issued-token/object.md?api-version=2026-07-29.preview#shared_payment_issued_token_object-return_url), and the API returns a [redirect_to_url](https://docs.stripe.com/api/shared-payment/issued-token/object.md?api-version=2026-07-29.preview#shared_payment_issued_token_object-next_action-redirect_to_url) next action for 3DS authentication flows.

## Why is this a breaking change?

Previously, [next_action.type](https://docs.stripe.com/api/shared-payment/issued-token/object.md?api-version=2026-07-29.preview#shared_payment_issued_token_object-next_action-type) on the [SharedPaymentToken](https://docs.stripe.com/api/shared-payment/issued-token/object.md?api-version=2026-07-29.preview) only returned `use_stripe_sdk`. Now, either `use_stripe_sdk` or `redirect_to_url` can be returned. If you have an integration that validates or switches on `next_action.type` and only handles `use_stripe_sdk`, you might need to update your logic to also handle the new `redirect_to_url` value.

## Impact

If your integration uses Stripe.js, the iOS SDK, or the Android SDK to handle next actions, set `use_stripe_sdk` to `true` when [creating a Shared Payment Token](https://docs.stripe.com/api/shared-payment/issued-token/create.md?api-version=2026-07-29.preview) or [confirming a requested Delegated Checkout Session](https://docs.stripe.com/api/delegated-checkout/requested-session/confirm.md?api-version=2026-07-29.preview#confirm_delegated_checkout_requested_session-use_stripe_sdk). If you handle next actions outside of a Stripe client-side SDK, set `use_stripe_sdk` to `false` and include a `return_url` to redirect your customers back to your application after completing 3DS authentication.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `use_stripe_sdk` | Added | [SharedPayment.IssuedToken](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object), [SharedPayment.IssuedToken#create](/api/shared-payment/issued-token/create?api-version=2026-07-29.preview#create_shared_payment_issued_token) |
| `redirect_to_url` | Added | [SharedPayment.IssuedToken.next_action](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object-next_action) |

| Field | Change | From → to |
| --- | --- | --- |
| `SharedPayment.IssuedToken.next_action.type` | Changed | `literal('use_stripe_sdk') → enum('redirect_to_url'\|'use_stripe_sdk')` |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `use_stripe_sdk` | Added | [SharedPayment::IssuedToken](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object), [SharedPayment::IssuedTokenCreateParams](/api/shared-payment/issued-token/create?api-version=2026-07-29.preview#create_shared_payment_issued_token) |
| `redirect_to_url` | Added | [SharedPayment::IssuedToken::NextAction](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object-next_action) |

| Field | Change | From → to |
| --- | --- | --- |
| `SharedPayment::IssuedToken::NextAction.type` | Changed | `literal('use_stripe_sdk') → enum('redirect_to_url'\|'use_stripe_sdk')` |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `use_stripe_sdk` | Added | [shared_payment.IssuedToken](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object), [shared_payment.IssuedTokenCreateParams](/api/shared-payment/issued-token/create?api-version=2026-07-29.preview#create_shared_payment_issued_token) |
| `redirect_to_url` | Added | [shared_payment.IssuedToken.NextAction](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object-next_action) |

| Field | Change | From → to |
| --- | --- | --- |
| `shared_payment.IssuedToken.NextAction.type` | Changed | `literal('use_stripe_sdk') → enum('redirect_to_url'\|'use_stripe_sdk')` |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `use_stripe_sdk` | Added | [SharedPayment.IssuedToken](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object), [SharedPayment\IssuedToken.create().$params](/api/shared-payment/issued-token/create?api-version=2026-07-29.preview#create_shared_payment_issued_token) |
| `redirect_to_url` | Added | [SharedPayment.IssuedToken.next_action](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object-next_action) |

| Field | Change | From → to |
| --- | --- | --- |
| `SharedPayment.IssuedToken.next_action.type` | Changed | `literal('use_stripe_sdk') → enum('redirect_to_url'\|'use_stripe_sdk')` |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `useStripeSdk` | Added | [sharedpayment.IssuedToken](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object), [sharedpayment.IssuedTokenCreateParams](/api/shared-payment/issued-token/create?api-version=2026-07-29.preview#create_shared_payment_issued_token) |
| `redirectToUrl` | Added | [sharedpayment.IssuedToken.next_action](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object-next_action) |

| Field | Change | From → to |
| --- | --- | --- |
| `sharedpayment.IssuedToken.next_action.type` | Changed | `literal('use_stripe_sdk') → enum('redirect_to_url'\|'use_stripe_sdk')` |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `use_stripe_sdk` | Added | [SharedPayment.IssuedToken](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object), [SharedPayment.IssuedTokenCreateParams](/api/shared-payment/issued-token/create?api-version=2026-07-29.preview#create_shared_payment_issued_token) |
| `redirect_to_url` | Added | [SharedPayment.IssuedToken.next_action](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object-next_action) |

| Field | Change | From → to |
| --- | --- | --- |
| `SharedPayment.IssuedToken.next_action.type` | Changed | `literal('use_stripe_sdk') → enum('redirect_to_url'\|'use_stripe_sdk')` |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `UseStripeSDK` | Added | [SharedPaymentIssuedToken](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object), [SharedPaymentIssuedTokenParams](/api/shared-payment/issued-token/create?api-version=2026-07-29.preview#create_shared_payment_issued_token) |
| `RedirectToURL` | Added | [SharedPaymentIssuedTokenNextAction](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object-next_action) |

| Field | Change | From → to |
| --- | --- | --- |
| `SharedPaymentIssuedTokenNextAction.Type` | Changed | `literal('use_stripe_sdk') → enum('redirect_to_url'\|'use_stripe_sdk')` |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `UseStripeSdk` | Added | [SharedPayment.IssuedToken](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object), [SharedPayment.IssuedTokenCreateOptions](/api/shared-payment/issued-token/create?api-version=2026-07-29.preview#create_shared_payment_issued_token) |
| `RedirectToUrl` | Added | [SharedPayment.IssuedToken.NextAction](/api/shared-payment/issued-token/object?api-version=2026-07-29.preview#shared_payment_issued_token_object-next_action) |

| Field | Change | From → to |
| --- | --- | --- |
| `SharedPayment.IssuedToken.NextAction.Type` | Changed | `literal('use_stripe_sdk') → enum('redirect_to_url'\|'use_stripe_sdk')` |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-07-29.preview`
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
