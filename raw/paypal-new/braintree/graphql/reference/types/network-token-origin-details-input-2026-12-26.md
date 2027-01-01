<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/network-token-origin-details-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# NetworkTokenOriginDetailsInput

Input · GraphQL API

Information about the network token, such as the origin of the network token, source card details, and other token requestor data.

## Fields

- `origin` (`NetworkTokenOrigin!`) — required: The origin of the network token.
- `sourceCardDescription` (`String`): A string, suitable for display, that describes the backing card.
- `sourceCardLast4` (`CreditCardLast4`): The last 4 digits of the backing card number (FPAN).
- `sourceCardType` (`CreditCardBrandCode`): The card type of the backing card.
- `tokenRequestorId` (`String`): The token requestor ID of the entity that generated this network token.
- `transactionId` (`String`): The transaction ID for this network token.

## Used by

- [NetworkTokenInput](/braintree/graphql/reference/types/network-token-input) — Input; originDetails

## GraphQL definition

```graphql
input NetworkTokenOriginDetailsInput {
  origin: NetworkTokenOrigin!
  sourceCardDescription: String
  sourceCardLast4: CreditCardLast4
  sourceCardType: CreditCardBrandCode
  tokenRequestorId: String
  transactionId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
