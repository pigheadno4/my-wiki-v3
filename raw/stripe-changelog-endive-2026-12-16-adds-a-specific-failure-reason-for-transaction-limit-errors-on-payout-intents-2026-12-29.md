<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/adds-a-specific-failure-reason-for-transaction-limit-errors-on-payout-intents -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds a specific failure reason for transaction limit errors on Payout Intents

## What’s new

Adds the `transaction_limit_exceeded` value to [failure_reason](https://docs.stripe.com/api/v2/money-management/payout-intents/object.md?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure-failure_reason) in the `next_action.handle_failure` property on the [PayoutIntent](https://docs.stripe.com/api/v2/money-management/payout-intents/object.md?api-version=2026-12-16.endive) object. This value indicates that a payout exceeds the sender’s amount limit for the selected rail. Previously, the API returned this condition as an unknown failure.

Also adds the optional [failure_message](https://docs.stripe.com/api/v2/money-management/payout-intents/object.md?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure-failure_message) property to `next_action.handle_failure`. It explains why a payout failed and how to resolve the failure.

## Impact

If your integration handles `PayoutIntent` failures, check `failure_reason` for `transaction_limit_exceeded` to identify transaction limit errors instead of handling them as unknown failures. Use `failure_message` to show your users the limit details they need to resolve the failure.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `failure_message` | Added | [V2.MoneyManagement.PayoutIntent.next_action.handle_failure](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure) |

| Value | Change | Enum |
| --- | --- | --- |
| `transaction_limit_exceeded` | Added | [V2.MoneyManagement.PayoutIntent.next_action.handle_failure.failure_reason](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure-failure_reason) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `failure_message` | Added | [V2::MoneyManagement::PayoutIntent::NextAction::HandleFailure](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `failure_message` | Added | [V2.MoneyManagement.PayoutIntent.NextAction.HandleFailure](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure) |

| Value | Change | Enum |
| --- | --- | --- |
| `transaction_limit_exceeded` | Added | [V2.MoneyManagement.PayoutIntent.NextAction.HandleFailure.failure_reason](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure-failure_reason) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `failure_message` | Added | [V2.MoneyManagement.PayoutIntent.next_action.handle_failure](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure) |

| Value | Change | Enum |
| --- | --- | --- |
| `transaction_limit_exceeded` | Added | [V2.MoneyManagement.PayoutIntent.next_action.handle_failure.failure_reason](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure-failure_reason) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `failureMessage` | Added | [v2.moneymanagement.PayoutIntent.next_action.handle_failure](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `failure_message` | Added | [V2.MoneyManagement.PayoutIntent.next_action.handle_failure](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure) |

| Value | Change | Enum |
| --- | --- | --- |
| `transaction_limit_exceeded` | Added | [V2.MoneyManagement.PayoutIntent.next_action.handle_failure.failure_reason](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure-failure_reason) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `FailureMessage` | Added | [V2MoneyManagementPayoutIntentNextActionHandleFailure](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure) |

| Value | Change | Enum |
| --- | --- | --- |
| `transaction_limit_exceeded` | Added | [V2MoneyManagementPayoutIntentNextActionHandleFailure.FailureReason](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure-failure_reason) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `FailureMessage` | Added | [V2.MoneyManagement.PayoutIntent.NextAction.HandleFailure](/api/v2/money-management/payout-intents/object?api-version=2026-12-16.endive#v2_payout_intent_object-next_action-handle_failure) |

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

- [Adds SEPA Instant network support for Global Payouts](https://docs.stripe.com/changelog/endive/2026-12-16/global-payouts-sepa-instant-network-support.md)
- [Makes card Payout Method creation using Outbound Setup Intents generally available](https://docs.stripe.com/changelog/endive/2026-12-16/adds-card-parameters-to-osi-and-pom-api.md)
