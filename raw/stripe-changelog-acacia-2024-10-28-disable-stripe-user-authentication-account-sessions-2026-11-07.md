<!-- Source URL: https://docs.stripe.com/changelog/acacia/2024-10-28/disable-stripe-user-authentication-account-sessions -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for disabling Stripe user authentication for certain embedded components

## What’s new

Adds support for `disable_stripe_user_authentication` on several `AccountSession` components.

## Impact

Previously, when using the Account Sessions API with `external_account_collection` set to `true` for an embedded component, the account would be required to authenticate through Stripe before using the component. Now, for accounts where you’re responsible for collecting requirements (such as Custom accounts), you can disable Stripe user authentication by setting the `disable_stripe_user_authentication` feature to `true`.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `disable_stripe_user_authentication` | Added | [AccountSession#create.components.account_management.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-account_management-features), [AccountSession#create.components.account_onboarding.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-account_onboarding-features), [AccountSession#create.components.balances.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-balances-features), [AccountSession#create.components.notification_banner.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-notification_banner-features), [AccountSession#create.components.payouts.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-payouts-features), [AccountSession.components.account_management.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-account_management-features), [AccountSession.components.account_onboarding.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-account_onboarding-features), [AccountSession.components.balances.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-balances-features), [AccountSession.components.notification_banner.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-notification_banner-features), [AccountSession.components.payouts.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-payouts-features) |

#### Ruby

This change doesn’t affect the Ruby SDK.

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `disable_stripe_user_authentication` | Added | [stripe.AccountSession.Components.AccountManagement.Features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-account_management-features), [stripe.AccountSession.Components.AccountOnboarding.Features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-account_onboarding-features), [stripe.AccountSession.Components.Balances.Features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-balances-features), [stripe.AccountSession.Components.NotificationBanner.Features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-notification_banner-features), [stripe.AccountSession.Components.Payouts.Features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-payouts-features), [stripe.AccountSession.CreateParamsComponentsAccountManagementFeatures](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-account_management-features), [stripe.AccountSession.CreateParamsComponentsAccountOnboardingFeatures](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-account_onboarding-features), [stripe.AccountSession.CreateParamsComponentsBalancesFeatures](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-balances-features), [stripe.AccountSession.CreateParamsComponentsNotificationBannerFeatures](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-notification_banner-features), [stripe.AccountSession.CreateParamsComponentsPayoutsFeatures](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-payouts-features) |

#### PHP

This change doesn’t affect the PHP SDK.

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `disable_stripe_user_authentication` | Added | [AccountSession.components.account_management.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-account_management-features), [AccountSession.components.account_onboarding.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-account_onboarding-features), [AccountSession.components.balances.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-balances-features), [AccountSession.components.notification_banner.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-notification_banner-features), [AccountSession.components.payouts.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-payouts-features), [AccountSessionCreateParams.components.account_management.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-account_management-features), [AccountSessionCreateParams.components.account_onboarding.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-account_onboarding-features), [AccountSessionCreateParams.components.balances.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-balances-features), [AccountSessionCreateParams.components.notification_banner.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-notification_banner-features), [AccountSessionCreateParams.components.payouts.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-payouts-features) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `disable_stripe_user_authentication` | Added | [AccountSession.components.account_management.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-account_management-features), [AccountSession.components.account_onboarding.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-account_onboarding-features), [AccountSession.components.balances.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-balances-features), [AccountSession.components.notification_banner.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-notification_banner-features), [AccountSession.components.payouts.features](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-payouts-features), [AccountSessionCreateParams.components.account_management.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-account_management-features), [AccountSessionCreateParams.components.account_onboarding.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-account_onboarding-features), [AccountSessionCreateParams.components.balances.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-balances-features), [AccountSessionCreateParams.components.notification_banner.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-notification_banner-features), [AccountSessionCreateParams.components.payouts.features](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-payouts-features) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `DisableStripeUserAuthentication` | Added | [AccountSessionComponentsAccountManagementFeaturesParams](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-account_management-features), [AccountSessionComponentsAccountManagementFeatures](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-account_management-features), [AccountSessionComponentsAccountOnboardingFeaturesParams](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-account_onboarding-features), [AccountSessionComponentsAccountOnboardingFeatures](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-account_onboarding-features), [AccountSessionComponentsBalancesFeaturesParams](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-balances-features), [AccountSessionComponentsBalancesFeatures](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-balances-features), [AccountSessionComponentsNotificationBannerFeaturesParams](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-notification_banner-features), [AccountSessionComponentsNotificationBannerFeatures](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-notification_banner-features), [AccountSessionComponentsPayoutsFeaturesParams](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-payouts-features), [AccountSessionComponentsPayoutsFeatures](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-payouts-features) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `DisableStripeUserAuthentication` | Added | [AccountSessionComponentsAccountManagementFeaturesOptions](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-account_management-features), [AccountSessionComponentsAccountManagementFeatures](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-account_management-features), [AccountSessionComponentsAccountOnboardingFeaturesOptions](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-account_onboarding-features), [AccountSessionComponentsAccountOnboardingFeatures](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-account_onboarding-features), [AccountSessionComponentsBalancesFeaturesOptions](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-balances-features), [AccountSessionComponentsBalancesFeatures](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-balances-features), [AccountSessionComponentsNotificationBannerFeaturesOptions](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-notification_banner-features), [AccountSessionComponentsNotificationBannerFeatures](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-notification_banner-features), [AccountSessionComponentsPayoutsFeaturesOptions](/api/account_sessions/create?api-version=2024-10-28.acacia#create_account_session-components-payouts-features), [AccountSessionComponentsPayoutsFeatures](/api/account_sessions/object?api-version=2024-10-28.acacia#account_session_object-components-payouts-features) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2024-10-28.acacia`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v13.1.0](https://github.com/stripe/stripe-ruby/releases/tag/v13.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v11.2.0](https://github.com/stripe/stripe-python/releases/tag/v11.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v16.2.0](https://github.com/stripe/stripe-php/releases/tag/v16.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v28.0.0](https://github.com/stripe/stripe-java/releases/tag/v28.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v17.3.0](https://github.com/stripe/stripe-node/releases/tag/v17.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v81.0.0](https://github.com/stripe/stripe-go/releases/tag/v81.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v47.0.0](https://github.com/stripe/stripe-dotnet/releases/tag/v47.0.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
