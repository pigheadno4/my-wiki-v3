<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/mutations/delete-payment-method-from-single-use-token.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# deletePaymentMethodFromSingleUseToken

Mutation · GraphQL API

Delete a payment method referenced by a single-use token.

> Deprecated since 2019-01-22: Use `deletePaymentMethodFromVault` instead.

## Authentication

- CLIENT

## Input

- `input` (`DeletePaymentMethodFromSingleUseTokenInput!`) — required

## Returns [DeletePaymentMethodFromSingleUseTokenPayload](/braintree/graphql/reference/types/delete-payment-method-from-single-use-token-payload)

Top-level output field from deleting a payment method referenced by a single-use token.

### Returned fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Examples

### Delete payment method from single use token

Top-level input fields for deleting a payment method referenced by a single-use token.

```graphql
mutation deletePaymentMethodFromSingleUseToken($input: DeletePaymentMethodFromSingleUseTokenInput!) {
  deletePaymentMethodFromSingleUseToken(input: $input) {
    clientMutationId
  }
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
