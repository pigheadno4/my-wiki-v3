<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/request-text-prompt-from-in-store-reader-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RequestTextPromptFromInStoreReaderInput

Input · GraphQL API

Input fields for requesting a text on an in-store reader.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `readerId` (`ID!`) — required: ID of the in-store reader to request a text prompt from.
- `title` (`String`): Title to be displayed on the in-store reader. 1000 character maximum.
- `text` (`String`): Text to be displayed on the in-store reader. 65536 character maximum. '\n' line breaks will be respected.
- `alignment` (`InStoreReaderDisplayAlignment`): The way the text is aligned when displayed on an in-store reader. Defaults to CENTER.
- `waitForNextRequest` (`Boolean`): Once the customer submits a response, a loading screen should be displayed on the in-store reader until the next request comes in. The screen saver is displayed by default.
- `displayTimeout` (`Int`): Display timeout in seconds. This is the time allotted for the user to complete their input. Defaults to 120 seconds.
- `inputType` (`InStoreReaderTextPromptType!`) — required: The input types available for user input.
- `inputPlaceholder` (`String`): Placeholder text in the input box to indicate to the user the expected input format.
- `inputFormat` (`String`): Custom format used for text input, where the '*' symbol indicates a mandatory input character, and all other characters are treated as literals. For instance, a phone number format in the US would be '(***) ***-****', while a zip code format would be '*****'.
- `cancellationText` (`String`): Text for the cancellation button to be displayed on the in-store reader. 20 character maximum. Defaults to 'Cancel'.
- `confirmationText` (`String`): Text for the confirmation button to be displayed on the in-store reader. 20 character maximum. Defaults to 'Submit'.

## Used by

- [requestTextPromptFromInStoreReader](/braintree/graphql/reference/mutations/request-text-prompt-from-in-store-reader) — Mutation; input

## GraphQL definition

```graphql
input RequestTextPromptFromInStoreReaderInput {
  clientMutationId: String
  readerId: ID!
  title: String
  text: String
  alignment: InStoreReaderDisplayAlignment
  waitForNextRequest: Boolean
  displayTimeout: Int
  inputType: InStoreReaderTextPromptType!
  inputPlaceholder: String
  inputFormat: String
  cancellationText: String
  confirmationText: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
