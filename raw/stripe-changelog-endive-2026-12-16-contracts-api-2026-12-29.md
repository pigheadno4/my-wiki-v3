<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/contracts-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds the Contracts API for negotiated billing agreements

## What’s new

Adds the [Contracts API](https://docs.stripe.com/api/v2/billing-contracts.md?api-version=2026-12-16.preview) in public preview. Use [contracts](https://docs.stripe.com/billing/contracts.md) to bill a customer for a negotiated agreement. Each [contract](https://docs.stripe.com/api/v2/billing-contracts/contracts/object.md?api-version=2026-12-16.preview) contains [terms](https://docs.stripe.com/api/v2/billing-contracts/contract-terms/object.md?api-version=2026-12-16.preview) that define what you bill:

- [recurring_price](https://docs.stripe.com/api/v2/billing-contracts/contract-terms/object.md?api-version=2026-12-16.preview): Bills an existing price at a set quantity, starting on a date you choose and continuing until an end date or indefinitely.
- [scheduled_fee](https://docs.stripe.com/api/v2/billing-contracts/contract-terms/object.md?api-version=2026-12-16.preview): Bills a product in one or more installments on dates you choose.
- [pricing_override](https://docs.stripe.com/api/v2/billing-contracts/contract-terms/object.md?api-version=2026-12-16.preview): Adjusts the unit amounts of selected terms, either by multiplying them by a factor or by replacing them with per-unit or tiered pricing.

[Create](https://docs.stripe.com/api/v2/billing-contracts/contracts/create.md?api-version=2026-12-16.preview) a contract in `draft` status, then [activate](https://docs.stripe.com/api/v2/billing-contracts/contracts/activate.md?api-version=2026-12-16.preview) it to start billing. You can delete a contract only while it’s a draft. When you [cancel](https://docs.stripe.com/api/v2/billing-contracts/contracts/cancel.md?api-version=2026-12-16.preview) an active contract, Stripe prorates its charges by default. Set [proration_behavior](https://docs.stripe.com/api/v2/billing-contracts/contracts/cancel.md?api-version=2026-12-16.preview) to `none` to cancel without proration. After a contract’s remaining billing completes, its status changes to `ended`.

Contract responses include terms only when you request them using `include`. If [terms.has_more](https://docs.stripe.com/api/v2/billing-contracts/contracts/object.md?api-version=2026-12-16.preview) is `true`, use [List contract terms](https://docs.stripe.com/api/v2/billing-contracts/contract-terms/list.md?api-version=2026-12-16.preview) to retrieve the remaining terms. You can also [list a term’s quantity changes](https://docs.stripe.com/api/v2/billing-contracts/contract-term-quantity-changes/list.md?api-version=2026-12-16.preview) and listen for [contract](https://docs.stripe.com/api/v2/billing-contracts/contracts/event-types.md?api-version=2026-12-16.preview) and [term](https://docs.stripe.com/api/v2/billing-contracts/contract-terms/event-types.md?api-version=2026-12-16.preview) events, such as `v2.billing.contract.activated` and `v2.billing.contract_term.recurring_price_started`.

## Impact

Manage a negotiated agreement on a single contract. For example, one contract can hold an annual per-seat price, a one-time onboarding fee, and a customer-specific rate. Pricing overrides apply negotiated rates to your existing prices, so you don’t need to create a separate price for each customer. To get started, see the [contracts guide](https://docs.stripe.com/billing/contracts.md).

## Changes

#### REST API

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Billing.Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object), [V2.Billing.ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object), [V2.Billing.ContractTermQuantityChange](/api/v2/billing-contracts/contract-term-quantity-changes/object?api-version=2026-12-16.preview#v2_contract_term_quantity_change_object) |

| Endpoints | Change | Resources |
| --- | --- | --- |
| `activate`, `cancel`, `create`, `delete`, `list`, `retrieve`, `update` | Added | [V2.Billing.Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object) |
| `list_contract_terms`, `retrieve_contract_term` | Added | [V2.Billing.ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object) |

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `test_clock` | Added | [cannot_proceed](/api/errors?api-version=2026-12-16.preview) |

|  | Change | Event types |
| --- | --- | --- |
| `V2BillingContractActivatedEvent`, `V2BillingContractCanceledEvent`, `V2BillingContractCollectionBlockedEvent`, `V2BillingContractCollectionCurrentEvent`, `V2BillingContractCollectionPastDueEvent`, `V2BillingContractCollectionUnpaidEvent`, `V2BillingContractCreatedEvent`, `V2BillingContractEndedEvent`, `V2BillingContractUpdatedEvent` | Added | `V2.Billing.Contract` |
| `V2BillingContractTermCreatedEvent`, `V2BillingContractTermDeletedEvent`, `V2BillingContractTermPricingOverrideEndedEvent`, `V2BillingContractTermPricingOverrideStartedEvent`, `V2BillingContractTermRecurringPriceEndedEvent`, `V2BillingContractTermRecurringPriceStartedEvent`, `V2BillingContractTermScheduledFeeServicePeriodEndedEvent`, `V2BillingContractTermScheduledFeeServicePeriodStartedEvent`, `V2BillingContractTermUpdatedEvent` | Added | `V2.Billing.ContractTerm` |

| Codes | Change |  |
| --- | --- | --- |
| `contract_number_already_exists` | Added | `already_exists` |
| `contract_test_clock_advancing`, `scheduled_cancellation_conflicts_with_updated_terms` | Added | `cannot_proceed` |
| `billing_contract_rate_limit_exceeded` | Added | `rate_limit` |

#### Ruby

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2::Billing::Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object), [V2::Billing::ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object), [V2::Billing::ContractTermQuantityChange](/api/v2/billing-contracts/contract-term-quantity-changes/object?api-version=2026-12-16.preview#v2_contract_term_quantity_change_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `activate`, `cancel`, `create`, `delete`, `list`, `retrieve`, `update` | Added | [V2::Billing::Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object) |
| `list_contract_terms`, `retrieve_contract_term` | Added | [V2::Billing::ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `test_clock` | Added | [CannotProceedError](/api/errors?api-version=2026-12-16.preview) |

|  | Change | Event types |
| --- | --- | --- |
| `V2BillingContractActivatedEvent`, `V2BillingContractCanceledEvent`, `V2BillingContractCollectionBlockedEvent`, `V2BillingContractCollectionCurrentEvent`, `V2BillingContractCollectionPastDueEvent`, `V2BillingContractCollectionUnpaidEvent`, `V2BillingContractCreatedEvent`, `V2BillingContractEndedEvent`, `V2BillingContractUpdatedEvent` | Added | `V2::Billing::Contract` |
| `V2BillingContractTermCreatedEvent`, `V2BillingContractTermDeletedEvent`, `V2BillingContractTermPricingOverrideEndedEvent`, `V2BillingContractTermPricingOverrideStartedEvent`, `V2BillingContractTermRecurringPriceEndedEvent`, `V2BillingContractTermRecurringPriceStartedEvent`, `V2BillingContractTermScheduledFeeServicePeriodEndedEvent`, `V2BillingContractTermScheduledFeeServicePeriodStartedEvent`, `V2BillingContractTermUpdatedEvent` | Added | `V2::Billing::ContractTerm` |

#### Python

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.billing.Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object), [v2.billing.ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object), [v2.billing.ContractTermQuantityChange](/api/v2/billing-contracts/contract-term-quantity-changes/object?api-version=2026-12-16.preview#v2_contract_term_quantity_change_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `activate`, `cancel`, `create`, `delete`, `list`, `modify`, `retrieve` | Added | [v2.billing.Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object) |
| `list_contract_terms`, `retrieve_contract_term` | Added | [v2.billing.ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `test_clock` | Added | [CannotProceedError](/api/errors?api-version=2026-12-16.preview) |

|  | Change | Event types |
| --- | --- | --- |
| `V2BillingContractActivatedEvent`, `V2BillingContractCanceledEvent`, `V2BillingContractCollectionBlockedEvent`, `V2BillingContractCollectionCurrentEvent`, `V2BillingContractCollectionPastDueEvent`, `V2BillingContractCollectionUnpaidEvent`, `V2BillingContractCreatedEvent`, `V2BillingContractEndedEvent`, `V2BillingContractUpdatedEvent` | Added | `v2.billing.Contract` |
| `V2BillingContractTermCreatedEvent`, `V2BillingContractTermDeletedEvent`, `V2BillingContractTermPricingOverrideEndedEvent`, `V2BillingContractTermPricingOverrideStartedEvent`, `V2BillingContractTermRecurringPriceEndedEvent`, `V2BillingContractTermRecurringPriceStartedEvent`, `V2BillingContractTermScheduledFeeServicePeriodEndedEvent`, `V2BillingContractTermScheduledFeeServicePeriodStartedEvent`, `V2BillingContractTermUpdatedEvent` | Added | `v2.billing.ContractTerm` |

| Codes | Change |  |
| --- | --- | --- |
| `contract_number_already_exists` | Added | `AlreadyExistsError` |
| `contract_test_clock_advancing`, `scheduled_cancellation_conflicts_with_updated_terms` | Added | `CannotProceedError` |
| `billing_contract_rate_limit_exceeded` | Added | `RateLimitError` |

#### PHP

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Billing.Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object), [V2.Billing.ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object), [V2.Billing.ContractTermQuantityChange](/api/v2/billing-contracts/contract-term-quantity-changes/object?api-version=2026-12-16.preview#v2_contract_term_quantity_change_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `activate`, `all`, `cancel`, `create`, `delete`, `retrieve`, `update` | Added | [V2.Billing.Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object) |
| `list_contract_terms`, `retrieve_contract_term` | Added | [V2.Billing.ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `test_clock` | Added | [CannotProceedException](/api/errors?api-version=2026-12-16.preview) |

|  | Change | Event types |
| --- | --- | --- |
| `V2BillingContractActivatedEvent`, `V2BillingContractCanceledEvent`, `V2BillingContractCollectionBlockedEvent`, `V2BillingContractCollectionCurrentEvent`, `V2BillingContractCollectionPastDueEvent`, `V2BillingContractCollectionUnpaidEvent`, `V2BillingContractCreatedEvent`, `V2BillingContractEndedEvent`, `V2BillingContractUpdatedEvent` | Added | `V2.Billing.Contract` |
| `V2BillingContractTermCreatedEvent`, `V2BillingContractTermDeletedEvent`, `V2BillingContractTermPricingOverrideEndedEvent`, `V2BillingContractTermPricingOverrideStartedEvent`, `V2BillingContractTermRecurringPriceEndedEvent`, `V2BillingContractTermRecurringPriceStartedEvent`, `V2BillingContractTermScheduledFeeServicePeriodEndedEvent`, `V2BillingContractTermScheduledFeeServicePeriodStartedEvent`, `V2BillingContractTermUpdatedEvent` | Added | `V2.Billing.ContractTerm` |

#### Java

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [v2.billing.Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object), [v2.billing.ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object), [v2.billing.ContractTermQuantityChange](/api/v2/billing-contracts/contract-term-quantity-changes/object?api-version=2026-12-16.preview#v2_contract_term_quantity_change_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `activate`, `cancel`, `create`, `delete`, `list`, `retrieve`, `update` | Added | [v2.billing.Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object) |
| `list_contract_terms`, `retrieve_contract_term` | Added | [v2.billing.ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `testClock` | Added | [CannotProceedException](/api/errors?api-version=2026-12-16.preview) |

|  | Change | Event types |
| --- | --- | --- |
| `V2BillingContractActivatedEvent`, `V2BillingContractCanceledEvent`, `V2BillingContractCollectionBlockedEvent`, `V2BillingContractCollectionCurrentEvent`, `V2BillingContractCollectionPastDueEvent`, `V2BillingContractCollectionUnpaidEvent`, `V2BillingContractCreatedEvent`, `V2BillingContractEndedEvent`, `V2BillingContractUpdatedEvent` | Added | `v2.billing.Contract` |
| `V2BillingContractTermCreatedEvent`, `V2BillingContractTermDeletedEvent`, `V2BillingContractTermPricingOverrideEndedEvent`, `V2BillingContractTermPricingOverrideStartedEvent`, `V2BillingContractTermRecurringPriceEndedEvent`, `V2BillingContractTermRecurringPriceStartedEvent`, `V2BillingContractTermScheduledFeeServicePeriodEndedEvent`, `V2BillingContractTermScheduledFeeServicePeriodStartedEvent`, `V2BillingContractTermUpdatedEvent` | Added | `v2.billing.ContractTerm` |

#### Node.js

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Billing.Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object), [V2.Billing.ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object), [V2.Billing.ContractTermQuantityChange](/api/v2/billing-contracts/contract-term-quantity-changes/object?api-version=2026-12-16.preview#v2_contract_term_quantity_change_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `activate`, `cancel`, `create`, `del`, `list`, `retrieve`, `update` | Added | [V2.Billing.Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object) |
| `list_contract_terms`, `retrieve_contract_term` | Added | [V2.Billing.ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `test_clock` | Added | [CannotProceedError](/api/errors?api-version=2026-12-16.preview) |

|  | Change | Event types |
| --- | --- | --- |
| `V2BillingContractActivatedEvent`, `V2BillingContractCanceledEvent`, `V2BillingContractCollectionBlockedEvent`, `V2BillingContractCollectionCurrentEvent`, `V2BillingContractCollectionPastDueEvent`, `V2BillingContractCollectionUnpaidEvent`, `V2BillingContractCreatedEvent`, `V2BillingContractEndedEvent`, `V2BillingContractUpdatedEvent` | Added | `V2.Billing.Contract` |
| `V2BillingContractTermCreatedEvent`, `V2BillingContractTermDeletedEvent`, `V2BillingContractTermPricingOverrideEndedEvent`, `V2BillingContractTermPricingOverrideStartedEvent`, `V2BillingContractTermRecurringPriceEndedEvent`, `V2BillingContractTermRecurringPriceStartedEvent`, `V2BillingContractTermScheduledFeeServicePeriodEndedEvent`, `V2BillingContractTermScheduledFeeServicePeriodStartedEvent`, `V2BillingContractTermUpdatedEvent` | Added | `V2.Billing.ContractTerm` |

| Codes | Change |  |
| --- | --- | --- |
| `contract_number_already_exists` | Added | `AlreadyExistsError` |
| `contract_test_clock_advancing`, `scheduled_cancellation_conflicts_with_updated_terms` | Added | `CannotProceedError` |
| `billing_contract_rate_limit_exceeded` | Added | `RateLimitError` |

#### Go

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2BillingContract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object), [V2BillingContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object), [V2BillingContractTermQuantityChange](/api/v2/billing-contracts/contract-term-quantity-changes/object?api-version=2026-12-16.preview#v2_contract_term_quantity_change_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Activate`, `Cancel`, `Del`, `Get`, `List`, `New`, `Update` | Added | [V2BillingContract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object) |
| `ListContractTerms`, `RetrieveContractTerm` | Added | [V2BillingContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `TestClock` | Added | [CannotProceedError](/api/errors?api-version=2026-12-16.preview) |

|  | Change | Event types |
| --- | --- | --- |
| `V2BillingContractActivatedEvent`, `V2BillingContractCanceledEvent`, `V2BillingContractCollectionBlockedEvent`, `V2BillingContractCollectionCurrentEvent`, `V2BillingContractCollectionPastDueEvent`, `V2BillingContractCollectionUnpaidEvent`, `V2BillingContractCreatedEvent`, `V2BillingContractEndedEvent`, `V2BillingContractUpdatedEvent` | Added | `V2BillingContract` |
| `V2BillingContractTermCreatedEvent`, `V2BillingContractTermDeletedEvent`, `V2BillingContractTermPricingOverrideEndedEvent`, `V2BillingContractTermPricingOverrideStartedEvent`, `V2BillingContractTermRecurringPriceEndedEvent`, `V2BillingContractTermRecurringPriceStartedEvent`, `V2BillingContractTermScheduledFeeServicePeriodEndedEvent`, `V2BillingContractTermScheduledFeeServicePeriodStartedEvent`, `V2BillingContractTermUpdatedEvent` | Added | `V2BillingContractTerm` |

| Codes | Change |  |
| --- | --- | --- |
| `contract_number_already_exists` | Added | `AlreadyExistsError` |
| `contract_test_clock_advancing`, `scheduled_cancellation_conflicts_with_updated_terms` | Added | `CannotProceedError` |
| `billing_contract_rate_limit_exceeded` | Added | `RateLimitError` |

#### .NET

|  | Change | Resources |
| --- | --- | --- |
|  | Added | [V2.Billing.Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object), [V2.Billing.ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object), [V2.Billing.ContractTermQuantityChange](/api/v2/billing-contracts/contract-term-quantity-changes/object?api-version=2026-12-16.preview#v2_contract_term_quantity_change_object) |

| Methods | Change | Resources |
| --- | --- | --- |
| `Activate`, `Cancel`, `Create`, `Delete`, `Get`, `List`, `Update` | Added | [V2.Billing.Contract](/api/v2/billing-contracts/contracts/object?api-version=2026-12-16.preview#v2_contract_object) |
| `ListContractTerms`, `RetrieveContractTerm` | Added | [V2.Billing.ContractTerm](/api/v2/billing-contracts/contract-terms/object?api-version=2026-12-16.preview#v2_contract_term_object) |

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `TestClock` | Added | [CannotProceedException](/api/errors?api-version=2026-12-16.preview) |

|  | Change | Event types |
| --- | --- | --- |
| `V2BillingContractActivatedEvent`, `V2BillingContractCanceledEvent`, `V2BillingContractCollectionBlockedEvent`, `V2BillingContractCollectionCurrentEvent`, `V2BillingContractCollectionPastDueEvent`, `V2BillingContractCollectionUnpaidEvent`, `V2BillingContractCreatedEvent`, `V2BillingContractEndedEvent`, `V2BillingContractUpdatedEvent` | Added | `V2.Billing.Contract` |
| `V2BillingContractTermCreatedEvent`, `V2BillingContractTermDeletedEvent`, `V2BillingContractTermPricingOverrideEndedEvent`, `V2BillingContractTermPricingOverrideStartedEvent`, `V2BillingContractTermRecurringPriceEndedEvent`, `V2BillingContractTermRecurringPriceStartedEvent`, `V2BillingContractTermScheduledFeeServicePeriodEndedEvent`, `V2BillingContractTermScheduledFeeServicePeriodStartedEvent`, `V2BillingContractTermUpdatedEvent` | Added | `V2.Billing.ContractTerm` |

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

## Related changes

- [Adds contract details to invoices, invoice items, and line items](https://docs.stripe.com/changelog/endive/2026-12-16/invoice-parent-contract-details.md)
- [Adds Vipps as a payment method type for invoices](https://docs.stripe.com/changelog/endive/2026-12-16/adds-vipps-as-a-payment-method-type-for-invoices.md)
- [Adds timestamp support to Subscription billing cycle anchor updates](https://docs.stripe.com/changelog/endive/2026-12-16/billing-cycle-anchor-timestamp-update.md)
