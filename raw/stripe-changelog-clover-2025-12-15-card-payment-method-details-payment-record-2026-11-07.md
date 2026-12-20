<!-- Source URL: https://docs.stripe.com/changelog/clover/2025-12-15/card-payment-method-details-payment-record -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds additional card payment method details to Payment Records

## What’s new

[Payment Records](https://docs.stripe.com/api/payment-record.md?api-version=2025-12-15.clover) now contain additional card payment method details in the [payment_method_details.card](https://docs.stripe.com/api/payment-record/object.md?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card) hash:

- [authorization_code](https://docs.stripe.com/api/payment-record/object.md?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card-authorization_code): contains the authorization code of the payment.
- [description](https://docs.stripe.com/api/payment-record/object.md?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card-description): provides a high-level description of the card types issued in this range.
- [iin](https://docs.stripe.com/api/payment-record/object.md?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card-iin): contains the Issuer Identification Number of the card.
- [installments](https://docs.stripe.com/api/payment-record/object.md?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card-installments): includes the installment details for this payment.
- [issuer](https://docs.stripe.com/api/payment-record/object.md?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card-issuer): specifies the name of the card’s issuing bank.
- [network_advice_code](https://docs.stripe.com/api/payment-record/object.md?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card-network_advice_code): contains a two-digit code indicating the network’s advice for how to proceed with a payment declined error.
- [network_decline_code](https://docs.stripe.com/api/payment-record/object.md?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card-network_decline_code): contains an alphanumeric code indicating the reason why the payment failed after the network declined the payment.
- [stored_credential_usage](https://docs.stripe.com/api/payment-record/object.md?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card-stored_credential_usage): contains an enum value (`recurring` or `unscheduled`) that indicates the transaction type passed for an off-session, Merchant-Initiated Transaction.

## Impact

These new properties provide access to more detailed information about card payments when reviewing Payment Records. Properties previously available only on the [Charge](https://docs.stripe.com/api/charges/object.md?api-version=2025-12-15.clover) object are now accessible from the Payment Record object when you analyze and process card payment data.

## Changes

#### REST API

| Parameters | Change | Resources or endpoints |
| --- | --- | --- |
| `authorization_code`, `description`, `iin`, `installments`, `issuer`, `network_advice_code`, `network_decline_code`, `stored_credential_usage` | Added | [PaymentAttemptRecord.payment_method_details.card](/api/payment-attempt-record/object?api-version=2025-12-15.clover#payment_attempt_record_object-payment_method_details-card), [PaymentRecord.payment_method_details.card](/api/payment-record/object?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card) |

#### Ruby

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `authorization_code`, `description`, `iin`, `installments`, `issuer`, `network_advice_code`, `network_decline_code`, `stored_credential_usage` | Added | [PaymentAttemptRecord::PaymentMethodDetail::Card](/api/payment-attempt-record/object?api-version=2025-12-15.clover#payment_attempt_record_object-payment_method_details-card), [PaymentRecord::PaymentMethodDetail::Card](/api/payment-record/object?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card) |

#### Python

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `authorization_code`, `description`, `iin`, `installments`, `issuer`, `network_advice_code`, `network_decline_code`, `stored_credential_usage` | Added | [PaymentAttemptRecord.PaymentMethodDetail.Card](/api/payment-attempt-record/object?api-version=2025-12-15.clover#payment_attempt_record_object-payment_method_details-card), [PaymentRecord.PaymentMethodDetail.Card](/api/payment-record/object?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card) |

#### PHP

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `authorization_code`, `description`, `iin`, `installments`, `issuer`, `network_advice_code`, `network_decline_code`, `stored_credential_usage` | Added | [PaymentAttemptRecord.payment_method_details.card](/api/payment-attempt-record/object?api-version=2025-12-15.clover#payment_attempt_record_object-payment_method_details-card), [PaymentRecord.payment_method_details.card](/api/payment-record/object?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card) |

#### Java

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `authorizationCode`, `description`, `iin`, `installments`, `issuer`, `networkAdviceCode`, `networkDeclineCode`, `storedCredentialUsage` | Added | [PaymentAttemptRecord.payment_method_details.card](/api/payment-attempt-record/object?api-version=2025-12-15.clover#payment_attempt_record_object-payment_method_details-card), [PaymentRecord.payment_method_details.card](/api/payment-record/object?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card) |

#### Node.js

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `authorization_code`, `description`, `iin`, `installments`, `issuer`, `network_advice_code`, `network_decline_code`, `stored_credential_usage` | Added | [PaymentAttemptRecord.payment_method_details.card](/api/payment-attempt-record/object?api-version=2025-12-15.clover#payment_attempt_record_object-payment_method_details-card), [PaymentRecord.payment_method_details.card](/api/payment-record/object?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card) |

#### Go

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `AuthorizationCode`, `Description`, `IIN`, `Installments`, `Issuer`, `NetworkAdviceCode`, `NetworkDeclineCode`, `StoredCredentialUsage` | Added | [PaymentAttemptRecordPaymentMethodDetailsCard](/api/payment-attempt-record/object?api-version=2025-12-15.clover#payment_attempt_record_object-payment_method_details-card), [PaymentRecordPaymentMethodDetailsCard](/api/payment-record/object?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card) |

#### .NET

| Parameters | Change | Resources or methods |
| --- | --- | --- |
| `AuthorizationCode`, `Description`, `Iin`, `Installments`, `Issuer`, `NetworkAdviceCode`, `NetworkDeclineCode`, `StoredCredentialUsage` | Added | [PaymentAttemptRecord.PaymentMethodDetails.Card](/api/payment-attempt-record/object?api-version=2025-12-15.clover#payment_attempt_record_object-payment_method_details-card), [PaymentRecord.PaymentMethodDetails.Card](/api/payment-record/object?api-version=2025-12-15.clover#payment_record_object-payment_method_details-card) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2025-12-15.clover`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v18.2.0](https://github.com/stripe/stripe-ruby/releases/tag/v18.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v14.2.0](https://github.com/stripe/stripe-python/releases/tag/v14.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v19.2.0](https://github.com/stripe/stripe-php/releases/tag/v19.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v31.2.0](https://github.com/stripe/stripe-java/releases/tag/v31.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v20.2.0](https://github.com/stripe/stripe-node/releases/tag/v20.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v84.2.0](https://github.com/stripe/stripe-go/releases/tag/v84.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v50.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v50.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

## Related changes

- [Adds Mollie as a supported iDEAL issuer](https://docs.stripe.com/changelog/clover/2025-12-15/mollie-ideal-issuer.md)
- [Adds expected debit date for bank debit payments](https://docs.stripe.com/changelog/clover/2025-12-15/expected-debit-date-on-charges.md)
- [Adds support for the PayTo payment method](https://docs.stripe.com/changelog/clover/2025-12-15/payto.md)
