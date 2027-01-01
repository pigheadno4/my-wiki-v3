<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/venmo-paysheet-details.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# VenmoPaysheetDetails

Object · GraphQL API

Details about the information to be displayed on the Venmo paysheet.

## Fields

- `collectCustomerBillingAddress` (`Boolean`): Indicates whether to collect a billing address from the customer on the paysheet.
- `collectCustomerShippingAddress` (`Boolean`): Indicates whether to collect a shipping address from the customer on the paysheet.
- `transactionDetails` (`VenmoPaysheetTransactionDetails`): The different amounts and line items belonging to the transaction.

## Used by

- [VenmoPaymentContext](/braintree/graphql/reference/types/venmo-payment-context) — Object; paysheetDetails

## GraphQL definition

```graphql
type VenmoPaysheetDetails {
  collectCustomerBillingAddress: Boolean
  collectCustomerShippingAddress: Boolean
  transactionDetails: VenmoPaysheetTransactionDetails
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
