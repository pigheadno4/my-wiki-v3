<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-11-17/terminal-onboarding-links -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for using a web browser to accept Apple's terms and conditions for Tap to Pay on iPhone

## What’s new

Adds an [Onboarding Link](https://docs.stripe.com/api/terminal/onboarding-link.md?api-version=2025-11-17.clover) for Terminal. Specifying the [link_type](https://docs.stripe.com/api/terminal/onboarding-link/object.md?api-version=2025-11-17.clover#terminal_onboarding_link_object-link_type) as `apple_terms_and_conditions` generates a [redirect_url](https://docs.stripe.com/api/terminal/onboarding-link/object.md?api-version=2025-11-17.clover#terminal_onboarding_link_object-redirect_url) to accept Apple’s Tap to Pay on iPhone Terms and Conditions using a web browser.

## Impact

You can now accept Apple’s Tap to Pay on iPhone Terms and Conditions on the web. Learn more about [account linking](https://docs.stripe.com/terminal/payments/connect-reader.md?terminal-sdk-platform=ios&reader-type=tap-to-pay#account-linking-and-apple-terms-and-conditions) for Tap to Pay on iPhone.

If you were using this feature during public preview, no changes are required to your existing integration.

## Changes

#### REST API

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Terminal.OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover), [Terminal.OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover) |

#### Ruby

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Terminal::OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover), [Terminal::OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover) |

#### Python

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [terminal.OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover), [terminal.OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover) |

#### PHP

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Terminal.OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover), [Terminal.OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover) |

#### Java

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [terminal.OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover), [terminal.OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover) |

#### Node.js

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Terminal.OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover), [Terminal.OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover) |

#### Go

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [TerminalOnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover), [TerminalOnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover) |

#### .NET

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [Terminal.OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover), [Terminal.OnboardingLink](/api/terminal/onboarding-link/object?api-version=2025-11-17.clover) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-11-17.clover`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v17.2.0](https://github.com/stripe/stripe-ruby/releases/tag/v17.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v13.2.0](https://github.com/stripe/stripe-python/releases/tag/v13.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v18.2.0](https://github.com/stripe/stripe-php/releases/tag/v18.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v30.2.0](https://github.com/stripe/stripe-java/releases/tag/v30.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v19.3.0](https://github.com/stripe/stripe-node/releases/tag/v19.3.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v83.2.0](https://github.com/stripe/stripe-go/releases/tag/v83.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v49.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v49.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
