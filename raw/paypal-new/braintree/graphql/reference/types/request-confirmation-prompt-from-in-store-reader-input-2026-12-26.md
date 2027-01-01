<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-confirmation-prompt-from-in-store-reader-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestConfirmationPromptFromInStoreReaderInput

Input · GraphQL API

Input fields for requesting a confirmation prompt on an in-store reader.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `readerId` (`ID!`) — required: ID of the Reader to request a confirmation prompt from.
- `title` (`String!`) — required: Title to be displayed on the in-store reader. 50 character maximum.
- `text` (`String!`) — required: Text to be displayed on the in-store reader. 65536 character maximum. '\n' line breaks will be respected.
- `alignment` (`InStoreReaderDisplayAlignment`): The way the text is aligned when displayed on an in-store reader. Defaults to CENTER.
- `waitForNextRequest` (`Boolean`): Once the customer submits a response, a loading screen should be displayed on the in-store reader until the next request comes in. The screen saver is displayed by default. Only supported on payment application versions >= 5.2.0.
- `displayTimeout` (`Int`): Display timeout in seconds. This is the time allotted for the user to complete their input. Defaults to 120 seconds. Only supported on payment application versions >= 5.2.0.
- `cancellationText` (`String`): Text for the cancellation option to be displayed on the in-store reader. 20 character maximum.
- `confirmationText` (`String`): Text for the confirmation option to be displayed on the in-store reader. 20 character maximum.

## Used by

- [requestConfirmationPromptFromInStoreReader](/braintree/graphql/reference/mutations/request-confirmation-prompt-from-in-store-reader) — Mutation; input

## GraphQL definition

```graphql
input RequestConfirmationPromptFromInStoreReaderInput {
  clientMutationId: String
  readerId: ID!
  title: String!
  text: String!
  alignment: InStoreReaderDisplayAlignment
  waitForNextRequest: Boolean
  displayTimeout: Int
  cancellationText: String
  confirmationText: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
