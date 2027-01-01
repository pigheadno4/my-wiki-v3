<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-credit-card-billing-address-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdateCreditCardBillingAddressPayload

Object · GraphQL API

Top-level fields returned when updating a multi-use credit card to a new billing address.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `paymentMethod` (`PaymentMethod`): The multi-use payment method which was updated.
- `billingAddress` (`Address`) — deprecated since 2023-10-04: The new billing address. Will be `null` if a failed verification prevented the update.
- `verification` (`Verification`): The verification that was run on the payment method prior to updating the billing address, if present.

## Used by

- [updateCreditCardBillingAddress](/braintree/graphql/reference/mutations/update-credit-card-billing-address) — Mutation

## GraphQL definition

```graphql
type UpdateCreditCardBillingAddressPayload {
  clientMutationId: String
  paymentMethod: PaymentMethod
  billingAddress: Address @deprecated(reason: "Use `paymentMethod.details.billingAddress` instead.")
  verification: Verification
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
