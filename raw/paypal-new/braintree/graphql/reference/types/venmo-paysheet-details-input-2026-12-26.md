<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/venmo-paysheet-details-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VenmoPaysheetDetailsInput

Input · GraphQL API

Input fields for paysheet details.

## Fields

- `collectCustomerBillingAddress` (`Boolean`): Indicates whether to collect a billing address from the customer on the paysheet.
- `collectCustomerShippingAddress` (`Boolean`): Indicates whether to collect a shipping address from the customer on the paysheet.
- `transactionDetails` (`VenmoPaysheetTransactionDetailsInput`): Input fields for transaction details to be displayed on the Venmo Paysheet.

## Used by

- [CreateVenmoPaymentContextInput](/braintree/graphql/reference/types/create-venmo-payment-context-input) — Input; paysheetDetails

## GraphQL definition

```graphql
input VenmoPaysheetDetailsInput {
  collectCustomerBillingAddress: Boolean
  collectCustomerShippingAddress: Boolean
  transactionDetails: VenmoPaysheetTransactionDetailsInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
