> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/document-upload/python/) · Python · HTML recovery preview · 2026-12-26

# Document Upload

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/python) from the following requests:

- [`Document Upload: Create`](https://developer.paypal.com/braintree/docs/reference/request/document-upload/create/python)

##### Attributes

#### `content_type` · str

The content type of the uploaded document.

#### `expires_at` · datetime

Uploaded documents are not stored permanently. The file will be deleted after this date.

#### `id` · str

The unique ID used to identify the uploaded document.

#### `kind` · multiple

The type of uploaded document. Value will always be EVIDENCE_DOCUMENT.

#### `name` · str

The filename (including extension) of the uploaded document.

#### `size` · int

The size of the uploaded document in bytes.
