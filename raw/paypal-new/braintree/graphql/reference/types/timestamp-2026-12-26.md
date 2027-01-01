<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/timestamp.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# Timestamp

Scalar · GraphQL API

An [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Times) timestamp with microsecond precision, in UTC.

## Used by

- [AuthorizationAdjustment](/braintree/graphql/reference/types/authorization-adjustment) — Object; timestamp
- [AuthorizationExpiredEvent](/braintree/graphql/reference/types/authorization-expired-event) — Object; timestamp
- [AuthorizedEvent](/braintree/graphql/reference/types/authorized-event) — Object; authorizationExpiresAt, timestamp
- [BusinessAccountCreationRequest](/braintree/graphql/reference/types/business-account-creation-request) — Object; completedAt, submittedAt
- [ChargeUsBankAccountOptionsInput](/braintree/graphql/reference/types/charge-us-bank-account-options-input) — Input; achMandateAcceptedAt
- [CustomActionsPaymentContext](/braintree/graphql/reference/types/custom-actions-payment-context) — Object; createdAt, updatedAt
- [Customer](/braintree/graphql/reference/types/customer) — Object; createdAt
- [Dispute](/braintree/graphql/reference/types/dispute) — Object; createdAt, responseDeadline
- [DisputeEvidence](/braintree/graphql/reference/types/dispute-evidence) — Interface; createdAt, sentToProcessorAt
- [DisputeFileEvidence](/braintree/graphql/reference/types/dispute-file-evidence) — Object; createdAt, sentToProcessorAt
- [DisputeStatusEvent](/braintree/graphql/reference/types/dispute-status-event) — Object; timestamp
- [DisputeTextEvidence](/braintree/graphql/reference/types/dispute-text-evidence) — Object; createdAt, sentToProcessorAt
- [ExchangeRateQuote](/braintree/graphql/reference/types/exchange-rate-quote) — Object; expiresAt, refreshesAt
- [FailedEvent](/braintree/graphql/reference/types/failed-event) — Object; timestamp
- [GatewayRejectedEvent](/braintree/graphql/reference/types/gateway-rejected-event) — Object; timestamp
- [InStoreCreditCardRefundOptionsInput](/braintree/graphql/reference/types/in-store-credit-card-refund-options-input) — Input; paymentInitiatedAt
- [InStoreCreditCardTransactionOptionsInput](/braintree/graphql/reference/types/in-store-credit-card-transaction-options-input) — Input; paymentInitiatedAt
- [InStoreReader](/braintree/graphql/reference/types/in-store-reader) — Object; lastSeenAt, offlineSince, pairedAt
- [LocalPaymentContext](/braintree/graphql/reference/types/local-payment-context) — Object; approvedAt, createdAt, expiredAt, transactedAt, updatedAt
- [Payment](/braintree/graphql/reference/types/payment) — Interface; createdAt
- [PaymentMethod](/braintree/graphql/reference/types/payment-method) — Object; createdAt
- [PaymentStatusEvent](/braintree/graphql/reference/types/payment-status-event) — Interface; timestamp
- [ProcessorDeclinedEvent](/braintree/graphql/reference/types/processor-declined-event) — Object; timestamp
- [RecurringBillingSubscriptionPlan](/braintree/graphql/reference/types/recurring-billing-subscription-plan) — Object; createdAt, updatedAt
- [RecurringBillingSubscriptionPlanAddOn](/braintree/graphql/reference/types/recurring-billing-subscription-plan-add-on) — Object; createdAt, updatedAt
- [RecurringBillingSubscriptionPlanDiscount](/braintree/graphql/reference/types/recurring-billing-subscription-plan-discount) — Object; createdAt, updatedAt
- [RecurringBillingSubscriptionStatusEvent](/braintree/graphql/reference/types/recurring-billing-subscription-status-event) — Object; timestamp
- [RecurringBillingSubscriptionTimeline](/braintree/graphql/reference/types/recurring-billing-subscription-timeline) — Object; createdAt, updatedAt
- [Refund](/braintree/graphql/reference/types/refund) — Object; createdAt, paymentInitiatedAt
- [SearchTimestampInput](/braintree/graphql/reference/types/search-timestamp-input) — Input; greaterThanOrEqualTo, lessThanOrEqualTo
- [SettledEvent](/braintree/graphql/reference/types/settled-event) — Object; timestamp
- [SettlementConfirmedEvent](/braintree/graphql/reference/types/settlement-confirmed-event) — Object; timestamp
- [SettlementDeclinedEvent](/braintree/graphql/reference/types/settlement-declined-event) — Object; timestamp
- [SettlementPendingEvent](/braintree/graphql/reference/types/settlement-pending-event) — Object; timestamp
- [SettlingEvent](/braintree/graphql/reference/types/settling-event) — Object; timestamp
- [SubmitDisputeFeedbackInput](/braintree/graphql/reference/types/submit-dispute-feedback-input) — Input; disputeCreatedAt
- [SubmittedForSettlementEvent](/braintree/graphql/reference/types/submitted-for-settlement-event) — Object; timestamp
- [ThreeDSecureLookupTransactionInformationInput](/braintree/graphql/reference/types/three-d-secure-lookup-transaction-information-input) — Input; purchaseDate
- [ThreeDSecurePriorAuthenticationDetailsInput](/braintree/graphql/reference/types/three-d-secure-prior-authentication-details-input) — Input; authenticationTime
- [Transaction](/braintree/graphql/reference/types/transaction) — Object; createdAt, paymentInitiatedAt
- [UsBankAccountAchMandate](/braintree/graphql/reference/types/us-bank-account-ach-mandate) — Object; acceptedAt
- [UsBankAccountVerificationDetails](/braintree/graphql/reference/types/us-bank-account-verification-details) — Object; verificationDeterminedAt
- [VaultUsBankAccountInput](/braintree/graphql/reference/types/vault-us-bank-account-input) — Input; achMandateAcceptedAt
- [VenmoPaymentContext](/braintree/graphql/reference/types/venmo-payment-context) — Object; createdAt, expiresAt, updatedAt
- [Verification](/braintree/graphql/reference/types/verification) — Object; createdAt
- [VoidedEvent](/braintree/graphql/reference/types/voided-event) — Object; timestamp

## GraphQL definition

```graphql
scalar Timestamp
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
