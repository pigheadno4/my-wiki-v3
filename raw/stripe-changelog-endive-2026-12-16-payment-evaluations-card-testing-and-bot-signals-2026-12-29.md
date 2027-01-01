<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/payment-evaluations-card-testing-and-bot-signals -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds card testing and bot signals to the Payment Evaluations API

## What’s new

Adds card testing and bot detection to the Payment Evaluations API with the [card_testing](https://docs.stripe.com/api/radar/payment-evaluation/object.md?api-version=2026-12-16.endive#radar_payment_evaluation_object-signals-card_testing) and [bot](https://docs.stripe.com/api/radar/payment-evaluation/object.md?api-version=2026-12-16.endive#radar_payment_evaluation_object-signals-bot) signals.

To request these signals, include them in the [requested_signals](https://docs.stripe.com/api/radar/payment-evaluation/create.md?api-version=2026-12-16.endive#create_radar_payment_evaluation-requested_signals) parameter when you create a Payment Evaluation. You must also include `fraudulent_payment`. To request the `bot` signal, you must also provide a [Radar Session](https://docs.stripe.com/radar/radar-session.md) in the [client_device_metadata_details.radar_session](https://docs.stripe.com/api/radar/payment-evaluation/create.md?api-version=2026-12-16.endive#create_radar_payment_evaluation-client_device_metadata_details-radar_session) parameter, and must be on the Radar Pro plan.

## Impact

You can identify potential card testing attacks and automated payment activity before sending payments to your processor by requesting the `bot` and `card_testing` signals with Payment Evaluations. For more details, see [Radar risk signals for any payment processor](https://docs.stripe.com/radar/multiprocessor.md).

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `requested_signals` | Added | [Radar.PaymentEvaluation#create](/api/radar/payment-evaluation/create?api-version=2026-12-16.endive#create_radar_payment_evaluation) |
| `bot`, `card_testing` | Added | [Radar.PaymentEvaluation.signals](/api/radar/payment-evaluation/object?api-version=2026-12-16.endive#radar_payment_evaluation_object-signals) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `requested_signals` | Added | [Radar::PaymentEvaluationCreateParams](/api/radar/payment-evaluation/create?api-version=2026-12-16.endive#create_radar_payment_evaluation) |
| `bot`, `card_testing` | Added | [Radar::PaymentEvaluation::Signal](/api/radar/payment-evaluation/object?api-version=2026-12-16.endive#radar_payment_evaluation_object-signals) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `requested_signals` | Added | [radar.PaymentEvaluationCreateParams](/api/radar/payment-evaluation/create?api-version=2026-12-16.endive#create_radar_payment_evaluation) |
| `bot`, `card_testing` | Added | [Radar.PaymentEvaluation.Signal](/api/radar/payment-evaluation/object?api-version=2026-12-16.endive#radar_payment_evaluation_object-signals) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `requested_signals` | Added | [Radar\PaymentEvaluation.create().$params](/api/radar/payment-evaluation/create?api-version=2026-12-16.endive#create_radar_payment_evaluation) |
| `bot`, `card_testing` | Added | [Radar.PaymentEvaluation.signals](/api/radar/payment-evaluation/object?api-version=2026-12-16.endive#radar_payment_evaluation_object-signals) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `requestedSignals` | Added | [radar.PaymentEvaluationCreateParams](/api/radar/payment-evaluation/create?api-version=2026-12-16.endive#create_radar_payment_evaluation) |
| `bot`, `cardTesting` | Added | [radar.PaymentEvaluation.signals](/api/radar/payment-evaluation/object?api-version=2026-12-16.endive#radar_payment_evaluation_object-signals) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `requested_signals` | Added | [Radar.PaymentEvaluationCreateParams](/api/radar/payment-evaluation/create?api-version=2026-12-16.endive#create_radar_payment_evaluation) |
| `bot`, `card_testing` | Added | [Radar.PaymentEvaluation.signals](/api/radar/payment-evaluation/object?api-version=2026-12-16.endive#radar_payment_evaluation_object-signals) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `RequestedSignals` | Added | [RadarPaymentEvaluationParams](/api/radar/payment-evaluation/create?api-version=2026-12-16.endive#create_radar_payment_evaluation) |
| `Bot`, `CardTesting` | Added | [RadarPaymentEvaluationSignals](/api/radar/payment-evaluation/object?api-version=2026-12-16.endive#radar_payment_evaluation_object-signals) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `RequestedSignals` | Added | [Radar.PaymentEvaluationCreateOptions](/api/radar/payment-evaluation/create?api-version=2026-12-16.endive#create_radar_payment_evaluation) |
| `Bot`, `CardTesting` | Added | [Radar.PaymentEvaluation.Signals](/api/radar/payment-evaluation/object?api-version=2026-12-16.endive#radar_payment_evaluation_object-signals) |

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
