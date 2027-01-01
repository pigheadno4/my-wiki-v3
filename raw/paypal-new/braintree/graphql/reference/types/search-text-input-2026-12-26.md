<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-text-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchTextInput

Input · GraphQL API

Input fields for searching text fields.

## Fields

- `is` (`String`): Field is exactly this value.
- `isNot` (`String`): Field is not this value.
- `startsWith` (`String`): Field starts with this value.
- `endsWith` (`String`): Field ends with this value.
- `contains` (`String`): Field contains this value.

## Used by

- [CustomerSearchInput](/braintree/graphql/reference/types/customer-search-input) — Input; company, email, firstName, lastName, phoneNumber
- [DisputeSearchInput](/braintree/graphql/reference/types/dispute-search-input) — Input; caseNumber, referenceNumber
- [MonetaryAmountSearchInput](/braintree/graphql/reference/types/monetary-amount-search-input) — Input; currencyCode, currencyIsoCode
- [PaymentSearchInput](/braintree/graphql/reference/types/payment-search-input) — Input; orderId, processorAuthorizationId, settlementBatchId
- [RecurringBillingSubscriptionSearchInput](/braintree/graphql/reference/types/recurring-billing-subscription-search-input) — Input; transactionId
- [RefundSearchInput](/braintree/graphql/reference/types/refund-search-input) — Input; orderId, processorAuthorizationId, settlementBatchId
- [SearchAddressInput](/braintree/graphql/reference/types/search-address-input) — Input; addressLine1, addressLine2, adminArea1, adminArea2, company, countryName, firstName, lastName, postalCode
- [SearchPaymentCreditCardDetailsInput](/braintree/graphql/reference/types/search-payment-credit-card-details-input) — Input; cardholderName, uniqueNumberIdentifier
- [SearchPaymentCustomerInput](/braintree/graphql/reference/types/search-payment-customer-input) — Input; company, email, fax, firstName, lastName, phone, website
- [SearchPaymentPayPalDetailsInput](/braintree/graphql/reference/types/search-payment-pay-pal-details-input) — Input; authorizationId, email, payerEmail, paymentId
- [TransactionSearchInput](/braintree/graphql/reference/types/transaction-search-input) — Input; orderId, processorAuthorizationId, settlementBatchId

## GraphQL definition

```graphql
input SearchTextInput {
  is: String
  isNot: String
  startsWith: String
  endsWith: String
  contains: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
