<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-credit-card-refund-options-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStoreCreditCardRefundOptionsInput

Input · GraphQL API

Input fields for creating an in-store credit card refund.

## Fields

- `paymentInitiatedAt` (`Timestamp`): The refund date and time as reported by the in-store payment terminal.
- `merchantCategoryCode` (`MerchantCategoryCode`): Merchant Category Code (MCC) used to classify the type of business associated with this transaction. Defaults to merchant account's configured MCC unless explicitly overridden during transaction creation.

## Used by

- [RefundInStoreCreditCardInput](/braintree/graphql/reference/types/refund-in-store-credit-card-input) — Input; options

## GraphQL definition

```graphql
input InStoreCreditCardRefundOptionsInput {
  paymentInitiatedAt: Timestamp
  merchantCategoryCode: MerchantCategoryCode
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
