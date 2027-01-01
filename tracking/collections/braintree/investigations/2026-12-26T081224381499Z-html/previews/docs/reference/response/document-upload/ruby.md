> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/document-upload/ruby/) · Ruby · HTML recovery preview · 2026-12-26

# Document Upload

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/ruby) from the following requests:

- [`Document Upload: Create`](https://developer.paypal.com/braintree/docs/reference/request/document-upload/create/ruby)

##### Attributes

#### `content_type` · String

The content type of the uploaded document.

#### `expires_at` · Time

Uploaded documents are not stored permanently. The file will be deleted after this date.

#### `id` · String

The unique ID used to identify the uploaded document.

#### `kind` · multiple

The type of uploaded document. Value will always be EVIDENCE_DOCUMENT.

#### `name` · String

The filename (including extension) of the uploaded document.

#### `size` · Integer

The size of the uploaded document in bytes.
