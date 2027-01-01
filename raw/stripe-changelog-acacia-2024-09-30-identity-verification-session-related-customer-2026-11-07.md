<!-- Source URL: https://docs.stripe.com/changelog/acacia/2024-09-30/identity-verification-session-related-customer -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds parameter to link Verification Sessions to Customers

## What’s new

Adds `related_customer` to the Identity [Verification Session](https://docs.stripe.com/api/identity/verification_sessions.md?api-version=2024-09-30.acacia) resource. When you [create](https://docs.stripe.com/api/identity/verification_sessions/create.md?api-version=2024-09-30.acacia) or [update](https://docs.stripe.com/api/identity/verification_sessions/update.md?api-version=2024-09-30.acacia) a Verification Session, you can optionally include a token to reference an existing [Customer](https://docs.stripe.com/api/customers.md?api-version=2024-09-30.acacia).

## Impact

Linking [Customers](https://docs.stripe.com/api/customers.md?api-version=2024-09-30.acacia) to their identity verifications provides a more visibility into the risk profile of your customer base, helping you make more informed decisions about onboarding, monitoring, and risk mitigation.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `related_customer` | Added | [Identity.VerificationSession#create](/api/identity/verification_sessions/create?api-version=2024-09-30.acacia), [Identity.VerificationSession#list](/api/identity/verification_sessions/list?api-version=2024-09-30.acacia), [Identity.VerificationSession](/api/identity/verification_sessions/object?api-version=2024-09-30.acacia) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

This change doesn’t affect the Python SDK.

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `related_customer` | Added | [Identity.VerificationSession](/api/identity/verification_sessions/object?api-version=2024-09-30.acacia) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `related_customer` | Added | [Identity.VerificationSession](/api/identity/verification_sessions/object?api-version=2024-09-30.acacia), [identity.VerificationSessionCreateParams](/api/identity/verification_sessions/create?api-version=2024-09-30.acacia), [identity.VerificationSessionListParams](/api/identity/verification_sessions/list?api-version=2024-09-30.acacia) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `related_customer` | Added | [Identity.VerificationSessionCreateParams](/api/identity/verification_sessions/create?api-version=2024-09-30.acacia), [Identity.VerificationSessionListParams](/api/identity/verification_sessions/list?api-version=2024-09-30.acacia), [Identity.VerificationSession](/api/identity/verification_sessions/object?api-version=2024-09-30.acacia) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `RelatedCustomer` | Added | [IdentityVerificationSessionListParams](/api/identity/verification_sessions/list?api-version=2024-09-30.acacia), [IdentityVerificationSessionParams](/api/identity/verification_sessions/create?api-version=2024-09-30.acacia), [IdentityVerificationSession](/api/identity/verification_sessions/object?api-version=2024-09-30.acacia) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `RelatedCustomer` | Added | [Identity.VerificationSessionCreateOptions](/api/identity/verification_sessions/create?api-version=2024-09-30.acacia), [Identity.VerificationSessionListOptions](/api/identity/verification_sessions/list?api-version=2024-09-30.acacia), [IdentityVerificationSession](/api/identity/verification_sessions/object?api-version=2024-09-30.acacia) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2024-09-30.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.0.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.0.0](https://github.com/stripe/stripe-python/releases/tag/v11.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.0.0](https://github.com/stripe/stripe-php/releases/tag/v16.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v27.0.0](https://github.com/stripe/stripe-java/releases/tag/v27.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.0.0](https://github.com/stripe/stripe-node/releases/tag/v17.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v80.0.0](https://github.com/stripe/stripe-go/releases/tag/v80.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v46.0.0](https://github.com/stripe/stripe-dotnet/releases/tag/v46.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
