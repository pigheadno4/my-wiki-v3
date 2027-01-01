<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-value-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchValueInput

Input · GraphQL API

Input fields for searching for specific values.

## Fields

- `is` (`String`): Field is exactly this value.
- `in` (`[String!]`): Field is one of these values.

## Used by

- [BusinessAccountCreationRequestSearchInput](/braintree/graphql/reference/types/business-account-creation-request-search-input) — Input; externalId, id
- [CustomerSearchInput](/braintree/graphql/reference/types/customer-search-input) — Input; id
- [DisputeSearchInput](/braintree/graphql/reference/types/dispute-search-input) — Input; id
- [DisputeTransactionSearchInput](/braintree/graphql/reference/types/dispute-transaction-search-input) — Input; customerId, facilitatorOAuthApplicationClientId, transactionId
- [InStoreLocationConditionInput](/braintree/graphql/reference/types/in-store-location-condition-input) — Input; id
- [InStoreReaderConditionInput](/braintree/graphql/reference/types/in-store-reader-condition-input) — Input; id
- [InStoreReaderSearchInput](/braintree/graphql/reference/types/in-store-reader-search-input) — Input; locationId
- [MerchantAccountSearchInput](/braintree/graphql/reference/types/merchant-account-search-input) — Input; id, paypalAccountId
- [PaymentSearchInput](/braintree/graphql/reference/types/payment-search-input) — Input; facilitatorOAuthApplicationClientId, id, readerId, storeId, userId
- [RecurringBillingSubscriptionSearchInput](/braintree/graphql/reference/types/recurring-billing-subscription-search-input) — Input; id, merchantAccountId
- [RefundSearchInput](/braintree/graphql/reference/types/refund-search-input) — Input; facilitatorOAuthApplicationClientId, id, readerId, storeId, userId
- [RoleSearchInput](/braintree/graphql/reference/types/role-search-input) — Input; id
- [SearchPaymentCustomerInput](/braintree/graphql/reference/types/search-payment-customer-input) — Input; id
- [SearchPaymentPaymentMethodInput](/braintree/graphql/reference/types/search-payment-payment-method-input) — Input; paymentMethodId
- [SearchPaymentSEPADirectDebitDetailsInput](/braintree/graphql/reference/types/search-payment-sepa-direct-debit-details-input) — Input; paymentId
- [TransactionSearchInput](/braintree/graphql/reference/types/transaction-search-input) — Input; facilitatorOAuthApplicationClientId, id, readerId, storeId, userId
- [VerificationSearchInput](/braintree/graphql/reference/types/verification-search-input) — Input; id

## GraphQL definition

```graphql
input SearchValueInput {
  is: String
  in: [String!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
