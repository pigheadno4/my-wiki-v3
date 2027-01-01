<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/in-store-print-image-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# InStorePrintImageInput

Input · GraphQL API

Input fields for image content to be printed on the in-store reader.

## Fields

- `value` (`String!`) — required: The base64-encoded string representation of the image. The image must be in PNG format and cannot exceed 76,800 bytes in size.
- `endOfLineFlag` (`Boolean`): A boolean flag indicating whether this is the last item on the current line. Defaults to `true`. Also, it offers the option for the caller to print two or more items side-by-side.
- `alignment` (`InStorePrintAlignment`): The alignment of the image on the printed paper. Defaults to `CENTER`.

## Used by

- [InStorePrintContentInput](/braintree/graphql/reference/types/in-store-print-content-input) — Input; image

## GraphQL definition

```graphql
input InStorePrintImageInput {
  value: String!
  endOfLineFlag: Boolean
  alignment: InStorePrintAlignment
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
