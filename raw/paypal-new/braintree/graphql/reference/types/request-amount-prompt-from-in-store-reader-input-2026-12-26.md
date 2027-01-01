<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-amount-prompt-from-in-store-reader-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestAmountPromptFromInStoreReaderInput

Input · GraphQL API

Input fields for requesting an amount on an in-store reader.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `readerId` (`ID!`) — required: ID of the in-store reader to request an amount from.
- `title` (`String`): Title to be displayed on the in-store reader. 1000 character maximum.
- `text` (`String`): Text to be displayed on the in-store reader. 65536 character maximum. '\n' line breaks will be respected.
- `alignment` (`InStoreReaderDisplayAlignment`): The way the text is aligned when displayed on an in-store reader. Defaults to CENTER.
- `waitForNextRequest` (`Boolean`): Once the customer submits a response, a loading screen should be displayed on the in-store reader until the next request comes in. The screen saver is displayed by default.
- `displayTimeout` (`Int`): Display timeout in seconds. This is the time allotted for the user to complete their input. Defaults to 120 seconds.
- `decimalPlaces` (`DecimalPlaces`): The number of digits that appear after the decimal point in the amount. Defaults to TWO. Allowed to be ZERO, TWO, or THREE.
- `cancellationText` (`String`): Text for the cancellation button to be displayed on the in-store reader. 20 character maximum. Defaults to 'Cancel'.
- `confirmationText` (`String`): Text for the confirmation button to be displayed on the in-store reader. 20 character maximum. Defaults to 'Submit'.

## Used by

- [requestAmountPromptFromInStoreReader](/braintree/graphql/reference/mutations/request-amount-prompt-from-in-store-reader) — Mutation; input

## GraphQL definition

```graphql
input RequestAmountPromptFromInStoreReaderInput {
  clientMutationId: String
  readerId: ID!
  title: String
  text: String
  alignment: InStoreReaderDisplayAlignment
  waitForNextRequest: Boolean
  displayTimeout: Int
  decimalPlaces: DecimalPlaces
  cancellationText: String
  confirmationText: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
