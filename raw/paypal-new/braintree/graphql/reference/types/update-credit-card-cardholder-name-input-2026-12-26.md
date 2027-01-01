<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-credit-card-cardholder-name-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdateCreditCardCardholderNameInput

Input · GraphQL API

Top-level input fields for updating a multi-use credit card to use a new cardholder name.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethodId` (`ID!`) — required: The multi-use credit card for which the expiration date will be updated or added.
- `cardholderName` (`String!`) — required: The new cardholder name that will be added to the multi-use credit card.
- `verification` (`CreditCardVerificationOptionsInput`): Input fields that specify options for verifying the credit card with the new billing address. By default, a verification will be performed. If the verification fails, the update will not be performed.

## Used by

- [updateCreditCardCardholderName](/braintree/graphql/reference/mutations/update-credit-card-cardholder-name) — Mutation; input

## GraphQL definition

```graphql
input UpdateCreditCardCardholderNameInput {
  clientMutationId: String
  paymentMethodId: ID!
  cardholderName: String!
  verification: CreditCardVerificationOptionsInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
