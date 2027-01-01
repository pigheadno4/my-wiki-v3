<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/account-signals-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Makes the Signals API generally available

## What’s new

Adds the [Signals API](https://docs.stripe.com/signals.md) with support for four signals: account sharing abuse, multi-account abuse, fraudulent merchant, and fraudulent website. This includes three API v2 resource families:

- [Account Evaluations](https://docs.stripe.com/radar/customer-account-evaluations.md) let you assess multi-accounting and account-sharing risk during registration and login for your customers, or assess connected account fraud for businesses on your platform.
- [Account Activities](https://docs.stripe.com/radar/customer-account-activity.md) let you record registration and login attempts, along with your decisions, to improve signal accuracy.
- [Account Signals](https://docs.stripe.com/radar/account-risk-signals.md) let you retrieve evaluation results and signal snapshots, including [fraudulent_merchant](https://docs.stripe.com/radar/fraudulent-merchant.md) and [fraudulent_website](https://docs.stripe.com/radar/fraudulent-website.md) signals.

Also adds three webhook [event types](https://docs.stripe.com/api/v2/core/events/event-types.md?api-version=2026-12-16.endive): `v2.signals.account_evaluation.complete`, `v2.signals.account_signal.fraudulent_merchant_ready`, and `v2.signals.account_signal.fraudulent_website_ready`. You can receive these events through [event destinations](https://docs.stripe.com/events/how-events-work.md#event-destinations).

The GA release includes the following changes from the preview version:

- **Required `account_details` parameter:** The `account_details` parameter on the Account Signals list endpoint is required.
- **Additional list filters:** The list Account Signals endpoint adds optional [latest_per_type](https://docs.stripe.com/api/v2/signals/account-signals/list.md?api-version=2026-12-16.endive#v2_list_account_signals-latest_per_type) and [created](https://docs.stripe.com/api/v2/signals/account-signals/list.md?api-version=2026-12-16.endive#v2_list_account_signals-created) filter parameters and supports historical signal retrieval. By default, the endpoint returns only the latest signal for each requested type. To include historical signals, set `latest_per_type` to false. Use `created` to filter results by creation time. The endpoint omits signals more than 180 days old.
- **Restructured `fraudulent_website` signal:** The `fraudulent_website` signal replaces the `details` property with the `additional_details.explanation` property.
- **Create Account Evaluations endpoint:** Removes the `login_decision` and `registration_decision` values from [account_activity_details.data.type](https://docs.stripe.com/api/v2/signals/account-evaluations/create.md?api-version=2026-12-16.endive#v2_create_signals_account_evaluations-account_activity_details-data-type). The [create Account Activity](https://docs.stripe.com/api/v2/signals/account-activities/create.md?api-version=2026-12-16.endive#v2_create_signals_account_activity-type) endpoint still accepts `login_decision` and `registration_decision`.
- **Account Activities:** Removes the `account_details.data.identity` property.

## Impact

You can now use the Signals API to identify and evaluate fraud, account abuse, and delinquency risk.

If you use the preview version of the Signals API, review the changes listed above before upgrading. In particular:

- If your integration reads the `details` property on `fraudulent_website` signals, you must update it to instead read [additional_details.explanation](https://docs.stripe.com/api/v2/signals/account-signals/object.md?api-version=2026-12-16.endive#v2_account_signal_object-fraudulent_website-additional_details-explanation).
- If your integration passes `login_decision` or `registration_decision` in `account_activity_details.data.type` when creating Account Evaluations, remove those activities from your requests. Requests that include them return an error.
- If your integration sends or reads the `account_details.data.identity` property on Account Activities, remove it from your requests and from code that reads it.

Existing preview versions continue to be supported alongside GA.

## Changes

#### REST API

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Signals.AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object), [V2.Signals.AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object), [V2.Signals.AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |

| Endpoints | Change | Resources |
| --- | --- | --- |
| `list`, `retrieve` | Added | [V2.Signals.AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |
| `create`, `retrieve` | Added | [V2.Signals.AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object) |
| `create`, `delete`, `retrieve` | Added | [V2.Signals.AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2SignalsAccountEvaluationCompleteEvent` | Added | `V2.Signals.AccountEvaluation` |
| `V2SignalsAccountSignalFraudulentMerchantReadyEvent`, `V2SignalsAccountSignalFraudulentWebsiteReadyEvent` | Added | `V2.Signals.AccountSignal` |

#### Ruby

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2::Signals::AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object), [V2::Signals::AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object), [V2::Signals::AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `list`, `retrieve` | Added | [V2::Signals::AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |
| `create`, `retrieve` | Added | [V2::Signals::AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object) |
| `create`, `delete`, `retrieve` | Added | [V2::Signals::AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2SignalsAccountEvaluationCompleteEvent` | Added | `V2::Signals::AccountEvaluation` |
| `V2SignalsAccountSignalFraudulentMerchantReadyEvent`, `V2SignalsAccountSignalFraudulentWebsiteReadyEvent` | Added | `V2::Signals::AccountSignal` |

#### Python

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.signals.AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object), [v2.signals.AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object), [v2.signals.AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `list`, `retrieve` | Added | [v2.signals.AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |
| `create`, `retrieve` | Added | [v2.signals.AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object) |
| `create`, `delete`, `retrieve` | Added | [v2.signals.AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2SignalsAccountEvaluationCompleteEvent` | Added | `v2.signals.AccountEvaluation` |
| `V2SignalsAccountSignalFraudulentMerchantReadyEvent`, `V2SignalsAccountSignalFraudulentWebsiteReadyEvent` | Added | `v2.signals.AccountSignal` |

#### PHP

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Signals.AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object), [V2.Signals.AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object), [V2.Signals.AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `all`, `retrieve` | Added | [V2.Signals.AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |
| `create`, `retrieve` | Added | [V2.Signals.AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object) |
| `create`, `delete`, `retrieve` | Added | [V2.Signals.AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2SignalsAccountEvaluationCompleteEvent` | Added | `V2.Signals.AccountEvaluation` |
| `V2SignalsAccountSignalFraudulentMerchantReadyEvent`, `V2SignalsAccountSignalFraudulentWebsiteReadyEvent` | Added | `V2.Signals.AccountSignal` |

#### Java

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.signals.AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object), [v2.signals.AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object), [v2.signals.AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `list`, `retrieve` | Added | [v2.signals.AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |
| `create`, `retrieve` | Added | [v2.signals.AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object) |
| `create`, `delete`, `retrieve` | Added | [v2.signals.AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2SignalsAccountEvaluationCompleteEvent` | Added | `v2.signals.AccountEvaluation` |
| `V2SignalsAccountSignalFraudulentMerchantReadyEvent`, `V2SignalsAccountSignalFraudulentWebsiteReadyEvent` | Added | `v2.signals.AccountSignal` |

#### Node.js

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Signals.AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object), [V2.Signals.AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object), [V2.Signals.AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `list`, `retrieve` | Added | [V2.Signals.AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |
| `create`, `retrieve` | Added | [V2.Signals.AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object) |
| `create`, `del`, `retrieve` | Added | [V2.Signals.AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2SignalsAccountEvaluationCompleteEvent` | Added | `V2.Signals.AccountEvaluation` |
| `V2SignalsAccountSignalFraudulentMerchantReadyEvent`, `V2SignalsAccountSignalFraudulentWebsiteReadyEvent` | Added | `V2.Signals.AccountSignal` |

#### Go

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2SignalsAccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object), [V2SignalsAccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object), [V2SignalsAccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Get`, `List` | Added | [V2SignalsAccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |
| `Get`, `New` | Added | [V2SignalsAccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object) |
| `Del`, `Get`, `New` | Added | [V2SignalsAccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2SignalsAccountEvaluationCompleteEvent` | Added | `V2SignalsAccountEvaluation` |
| `V2SignalsAccountSignalFraudulentMerchantReadyEvent`, `V2SignalsAccountSignalFraudulentWebsiteReadyEvent` | Added | `V2SignalsAccountSignal` |

#### .NET

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Signals.AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object), [V2.Signals.AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object), [V2.Signals.AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Get`, `List` | Added | [V2.Signals.AccountSignal](/api/v2/signals/account-signals/object?api-version=2026-12-16.endive#v2_account_signal_object) |
| `Create`, `Get` | Added | [V2.Signals.AccountEvaluation](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.endive#v2_signals_account_evaluation_object) |
| `Create`, `Delete`, `Get` | Added | [V2.Signals.AccountActivity](/api/v2/signals/account-activities/object?api-version=2026-12-16.endive#v2_signals_account_activity_object) |

|  | Change | Event types |
| --- | --- | --- |
| `V2SignalsAccountEvaluationCompleteEvent` | Added | `V2.Signals.AccountEvaluation` |
| `V2SignalsAccountSignalFraudulentMerchantReadyEvent`, `V2SignalsAccountSignalFraudulentWebsiteReadyEvent` | Added | `V2.Signals.AccountSignal` |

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

- [Adds settlement currency management to the Balance Settings API](https://docs.stripe.com/changelog/endive/2026-12-16/settlement-currency-management-via-balance-settings-ga.md)
- [Adds reject and unreject methods to Accounts v2](https://docs.stripe.com/changelog/endive/2026-12-16/v2-reject-unreject-apis.md)
- [Adds support for proof of registration when creating v1 Accounts](https://docs.stripe.com/changelog/endive/2026-12-16/enable-proof-of-registration-submission-upon-account-creation.md)
- [Adds support for non-controlled connected accounts in the Accounts v2 API](https://docs.stripe.com/changelog/endive/2026-12-16/non-controlled-accounts-in-accounts-v2.md)
