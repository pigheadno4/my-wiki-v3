> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/document-upload/java/) · Java · HTML recovery preview · 2026-12-26

# Document Upload

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/java) from the following requests:

- [`Document Upload: Create`](https://developer.paypal.com/braintree/docs/reference/request/document-upload/create/java)

##### Attributes

#### `getContentType()` · string

The content type of the uploaded document.

#### `getExpiresAt()` · Calendar

Uploaded documents are not stored permanently. The file will be deleted after this date.

#### `getId()` · string

The unique ID used to identify the uploaded document.

#### `getKind()` · multiple

The type of uploaded document. Value will always be EVIDENCE_DOCUMENT.

#### `getName()` · string

The filename (including extension) of the uploaded document.

#### `getSize()` · int

The size of the uploaded document in bytes.
