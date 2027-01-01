<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/makes-the-signals-api-generally-available -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Updates the Signals API preview

## What’s new

Updates the preview version of the [Signals API](https://docs.stripe.com/signals.md) to match the generally available version released in `2026-12-16.endive`. This release removes or restructures several properties of [Account Activities](https://docs.stripe.com/api/v2/signals/account-activities.md?api-version=2026-12-16.preview), [Account Evaluations](https://docs.stripe.com/api/v2/signals/account-evaluations.md?api-version=2026-12-16.preview), and [Account Signals](https://docs.stripe.com/api/v2/signals/account-signals.md?api-version=2026-12-16.preview):

- **List Account Signals endpoint:** Now requires either the existing [account_details.account](https://docs.stripe.com/api/v2/signals/account-signals/list.md?api-version=2026-12-16.preview#v2_list_account_signals-account_details-account) parameter or the existing [account_details.customer](https://docs.stripe.com/api/v2/signals/account-signals/list.md?api-version=2026-12-16.preview#v2_list_account_signals-account_details-customer) parameter. Also adds the optional [latest_per_type](https://docs.stripe.com/api/v2/signals/account-signals/list.md?api-version=2026-12-16.preview#v2_list_account_signals-latest_per_type) and [created](https://docs.stripe.com/api/v2/signals/account-signals/list.md?api-version=2026-12-16.preview#v2_list_account_signals-created) filters. By default, the endpoint returns only the latest signal for each requested type. To include historical signals, set `latest_per_type` to false. The endpoint always omits signals more than 180 days old.
- **Fraudulent website signals:** On Account Signals where [type](https://docs.stripe.com/api/v2/signals/account-signals/object.md?api-version=2026-12-16.preview#v2_account_signal_object-type) is `fraudulent_website`, replaces the `fraudulent_website.details` property with the [fraudulent_website.additional_details.explanation](https://docs.stripe.com/api/v2/signals/account-signals/object.md?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website-additional_details) property. Also, on Account Evaluations that include [evaluated_signals.fraudulent_website](https://docs.stripe.com/api/v2/signals/account-evaluations/object.md?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), replaces the `evaluated_signals.fraudulent_website.details` property with the [evaluated_signals.fraudulent_website.additional_details.explanation](https://docs.stripe.com/api/v2/signals/account-evaluations/object.md?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website-additional_details-explanation) property.
- **Account Activities:** Removes the `account_details.data.identity` property.
- **Create Account Evaluations endpoint:** Removes the `login_decision` and `registration_decision` values from [account_activity_details.data.type](https://docs.stripe.com/api/v2/signals/account-evaluations/create.md?api-version=2026-12-16.preview#v2_create_signals_account_evaluations-account_activity_details-data-type). The [create Account Activity](https://docs.stripe.com/api/v2/signals/account-activities/create.md?api-version=2026-12-16.preview#v2_create_signals_account_activity-type) endpoint still accepts `login_decision` and `registration_decision`.

## Why is this a breaking change?

The following changes can cause errors in existing integrations:

- Requests to list Account Signals that don’t provide [account_details.account](https://docs.stripe.com/api/v2/signals/account-signals/list.md?api-version=2026-12-16.preview#v2_list_account_signals-account_details-account) or [account_details.customer](https://docs.stripe.com/api/v2/signals/account-signals/list.md?api-version=2026-12-16.preview#v2_list_account_signals-account_details-customer) return an error. Provide a v2 Account ID or a Customer ID in every list request.
- The `fraudulent_website` signal no longer includes a `details` property. Read `fraudulent_website.additional_details.explanation` instead, on both Account Signals and Account Evaluations.
- Account Activities no longer include an `account_details.data.identity` property. Remove it from your requests and from code that reads it.
- Requests to create Account Evaluations that provide `login_decision` or `registration_decision` in [account_activity_details.data.type](https://docs.stripe.com/api/v2/signals/account-evaluations/create.md?api-version=2026-12-16.preview#v2_create_signals_account_evaluations-account_activity_details-data-type) return an error. Remove those activities from your requests.

## Impact

Before upgrading from an earlier preview version, you need to update the following:

- List Account Signals requests
  - Always include a v2 Account ID or a Customer ID
  - If you rely on results that include historical signals, set `latest_per_type` to false
- Fraudulent website signal parsing
  - Replace references to `details` with references to `fraudulent_website.additional_details.explanation`, on both Account Signals and Account Evaluations
- Account Activity requests
  - Remove references to the `account_details.data.identity` property
- Account Evaluation creation requests that pass inline activity types
  - Remove `login_decision` and `registration_decision` activities from your requests

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `identity` | Removed | [V2.Signals.AccountActivity#create.account_details.data](/api/v2/signals/account-activities/create?api-version=2026-12-16.preview#v2_create_signals_account_activity-account_details-data), [V2.Signals.AccountActivity.account_details.data](/api/v2/signals/account-activities/object?api-version=2026-12-16.preview#v2_signals_account_activity_object-account_details-data) |
| `additional_details` | Added | [V2.Signals.AccountEvaluation.evaluated_signals.fraudulent_website](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2.Signals.AccountSignal.fraudulent_website](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `details` | Removed | [V2.Signals.AccountEvaluation.evaluated_signals.fraudulent_website](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2.Signals.AccountSignal.fraudulent_website](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `created`, `latest_per_type` | Added | [V2.Signals.AccountSignal#list](/api/v2/signals/account-signals/list?api-version=2026-12-16.preview#v2_list_account_signals) |

| Values | Change | Enum |
| --- | --- | --- |
| `login_decision`, `registration_decision` | Removed | [V2.Signals.AccountEvaluation#create.account_activity_details.data.type](/api/v2/signals/account-evaluations/create?api-version=2026-12-16.preview#v2_create_signals_account_evaluations-account_activity_details-data-type) |

| Field | Change | From → to |
| --- | --- | --- |
| `V2.Signals.AccountSignal#list.account_details` | Changed | `optional → required` |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `identity` | Removed | [V2::Signals::AccountActivity::AccountDetail::Datum](/api/v2/signals/account-activities/object?api-version=2026-12-16.preview#v2_signals_account_activity_object-account_details-data), [V2::Signals::AccountActivityCreateParams::AccountDetail::Data](/api/v2/signals/account-activities/create?api-version=2026-12-16.preview#v2_create_signals_account_activity-account_details-data) |
| `additional_details` | Added | [V2::Signals::AccountEvaluation::EvaluatedSignal::FraudulentWebsite](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2::Signals::AccountSignal::FraudulentWebsite](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `details` | Removed | [V2::Signals::AccountEvaluation::EvaluatedSignal::FraudulentWebsite](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2::Signals::AccountSignal::FraudulentWebsite](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `created`, `latest_per_type` | Added | [V2::Signals::AccountSignalListParams](/api/v2/signals/account-signals/list?api-version=2026-12-16.preview#v2_list_account_signals) |

| Field | Change | From → to |
| --- | --- | --- |
| `V2::Signals::AccountSignalListParams.account_details` | Changed | `optional → required` |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `identity` | Removed | [V2.Signals.AccountActivity.AccountDetail.Datum](/api/v2/signals/account-activities/object?api-version=2026-12-16.preview#v2_signals_account_activity_object-account_details-data), [v2.signals.AccountActivityCreateParamsAccountDetailData](/api/v2/signals/account-activities/create?api-version=2026-12-16.preview#v2_create_signals_account_activity-account_details-data) |
| `additional_details` | Added | [V2.Signals.AccountEvaluation.EvaluatedSignal.FraudulentWebsite](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2.Signals.AccountSignal.FraudulentWebsite](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `details` | Removed | [V2.Signals.AccountEvaluation.EvaluatedSignal.FraudulentWebsite](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2.Signals.AccountSignal.FraudulentWebsite](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `created`, `latest_per_type` | Added | [v2.signals.AccountSignalListParams](/api/v2/signals/account-signals/list?api-version=2026-12-16.preview#v2_list_account_signals) |

| Values | Change | Enum |
| --- | --- | --- |
| `login_decision`, `registration_decision` | Removed | [v2.signals.AccountEvaluationCreateParamsAccountActivityDetailData.type](/api/v2/signals/account-evaluations/create?api-version=2026-12-16.preview#v2_create_signals_account_evaluations-account_activity_details-data-type) |

| Field | Change | From → to |
| --- | --- | --- |
| `v2.signals.AccountSignalListParams.account_details` | Changed | `optional → required` |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `identity` | Removed | [V2.Signals.AccountActivity.account_details.data](/api/v2/signals/account-activities/object?api-version=2026-12-16.preview#v2_signals_account_activity_object-account_details-data), [V2\Signals\AccountActivity.create().$params.account_detail.datum](/api/v2/signals/account-activities/create?api-version=2026-12-16.preview#v2_create_signals_account_activity-account_details-data) |
| `additional_details` | Added | [V2.Signals.AccountEvaluation.evaluated_signals.fraudulent_website](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2.Signals.AccountSignal.fraudulent_website](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `details` | Removed | [V2.Signals.AccountEvaluation.evaluated_signals.fraudulent_website](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2.Signals.AccountSignal.fraudulent_website](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `created`, `latest_per_type` | Added | [V2\Signals\AccountSignal.all().$params](/api/v2/signals/account-signals/list?api-version=2026-12-16.preview#v2_list_account_signals) |

| Field | Change | From → to |
| --- | --- | --- |
| `V2\Signals\AccountSignal.all().$params.account_details` | Changed | `optional → required` |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `identity` | Removed | [v2.signals.AccountActivity.account_details.data](/api/v2/signals/account-activities/object?api-version=2026-12-16.preview#v2_signals_account_activity_object-account_details-data), [v2.signals.AccountActivityCreateParams.account_details.data](/api/v2/signals/account-activities/create?api-version=2026-12-16.preview#v2_create_signals_account_activity-account_details-data) |
| `additionalDetails` | Added | [v2.signals.AccountEvaluation.evaluated_signals.fraudulent_website](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [v2.signals.AccountSignal.fraudulent_website](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `details` | Removed | [v2.signals.AccountEvaluation.evaluated_signals.fraudulent_website](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [v2.signals.AccountSignal.fraudulent_website](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `created`, `latestPerType` | Added | [v2.signals.AccountSignalListParams](/api/v2/signals/account-signals/list?api-version=2026-12-16.preview#v2_list_account_signals) |

| Values | Change | Enum |
| --- | --- | --- |
| `login_decision`, `registration_decision` | Removed | [v2.signals.AccountEvaluationCreateParams.account_activity_details.data.type](/api/v2/signals/account-evaluations/create?api-version=2026-12-16.preview#v2_create_signals_account_evaluations-account_activity_details-data-type) |

| Field | Change | From → to |
| --- | --- | --- |
| `v2.signals.AccountSignalListParams.accountDetails` | Changed | `optional → required` |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `identity` | Removed | [V2.Signals.AccountActivity.account_details.data](/api/v2/signals/account-activities/object?api-version=2026-12-16.preview#v2_signals_account_activity_object-account_details-data), [V2.Signals.AccountActivityCreateParams.account_details.data](/api/v2/signals/account-activities/create?api-version=2026-12-16.preview#v2_create_signals_account_activity-account_details-data) |
| `additional_details` | Added | [V2.Signals.AccountEvaluation.evaluated_signals.fraudulent_website](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2.Signals.AccountSignal.fraudulent_website](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `details` | Removed | [V2.Signals.AccountEvaluation.evaluated_signals.fraudulent_website](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2.Signals.AccountSignal.fraudulent_website](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `created`, `latest_per_type` | Added | [V2.Signals.AccountSignalListParams](/api/v2/signals/account-signals/list?api-version=2026-12-16.preview#v2_list_account_signals) |

| Values | Change | Enum |
| --- | --- | --- |
| `login_decision`, `registration_decision` | Removed | [V2.Signals.AccountEvaluationCreateParams.account_activity_details.data.type](/api/v2/signals/account-evaluations/create?api-version=2026-12-16.preview#v2_create_signals_account_evaluations-account_activity_details-data-type) |

| Field | Change | From → to |
| --- | --- | --- |
| `V2.Signals.AccountSignalListParams.account_details` | Changed | `optional → required` |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Identity` | Removed | [V2SignalsAccountActivityAccountDetailsData](/api/v2/signals/account-activities/object?api-version=2026-12-16.preview#v2_signals_account_activity_object-account_details-data), [V2SignalsAccountActivityAccountDetailsDataParams](/api/v2/signals/account-activities/create?api-version=2026-12-16.preview#v2_create_signals_account_activity-account_details-data) |
| `AdditionalDetails` | Added | [V2SignalsAccountEvaluationEvaluatedSignalsFraudulentWebsite](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2SignalsAccountSignalFraudulentWebsite](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `Details` | Removed | [V2SignalsAccountEvaluationEvaluatedSignalsFraudulentWebsite](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2SignalsAccountSignalFraudulentWebsite](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `Created`, `LatestPerType` | Added | [V2SignalsAccountSignalListParams](/api/v2/signals/account-signals/list?api-version=2026-12-16.preview#v2_list_account_signals) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `Identity` | Removed | [V2.Signals.AccountActivity.AccountDetails.Data](/api/v2/signals/account-activities/object?api-version=2026-12-16.preview#v2_signals_account_activity_object-account_details-data), [V2SignalsAccountActivityAccountDetailsDataOptions](/api/v2/signals/account-activities/create?api-version=2026-12-16.preview#v2_create_signals_account_activity-account_details-data) |
| `AdditionalDetails` | Added | [V2.Signals.AccountEvaluation.EvaluatedSignals.FraudulentWebsite](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2.Signals.AccountSignal.FraudulentWebsite](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `Details` | Removed | [V2.Signals.AccountEvaluation.EvaluatedSignals.FraudulentWebsite](/api/v2/signals/account-evaluations/object?api-version=2026-12-16.preview#v2_signals_account_evaluation_object-evaluated_signals-fraudulent_website), [V2.Signals.AccountSignal.FraudulentWebsite](/api/v2/signals/account-signals/object?api-version=2026-12-16.preview#v2_account_signal_object-fraudulent_website) |
| `Created`, `LatestPerType` | Added | [V2.Signals.AccountSignalListOptions](/api/v2/signals/account-signals/list?api-version=2026-12-16.preview#v2_list_account_signals) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-12-16.preview`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v22.1.0-beta.2](https://github.com/stripe/stripe-ruby/releases/tag/v22.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.3.0b2](https://github.com/stripe/stripe-python/releases/tag/v17.3.0b2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v24.1.0-beta.2](https://github.com/stripe/stripe-php/releases/tag/v24.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v35.1.0-beta.2](https://github.com/stripe/stripe-java/releases/tag/v35.1.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.5.0-beta.2](https://github.com/stripe/stripe-node/releases/tag/v23.5.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.4.0-beta.2](https://github.com/stripe/stripe-go/releases/tag/v87.4.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.4.0-beta.2](https://github.com/stripe/stripe-dotnet/releases/tag/v53.4.0-beta.2)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
