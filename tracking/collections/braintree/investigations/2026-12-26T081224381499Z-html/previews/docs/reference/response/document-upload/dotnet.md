> [Original Braintree page](https://developer.paypal.com/braintree/docs/reference/response/document-upload/dotnet/) · .NET · HTML recovery preview · 2026-12-26

# Document Upload

##### Server-side response object returned directly or within a successful [result object](https://developer.paypal.com/braintree/docs/reference/general/result-objects/dotnet) from the following requests:

- [`Document Upload: Create`](https://developer.paypal.com/braintree/docs/reference/request/document-upload/create/dotnet)

##### Attributes

#### `ContentType` · string

The content type of the uploaded document.

#### `ExpiresAt` · DateTime

Uploaded documents are not stored permanently. The file will be deleted after this date.

#### `Id` · string

The unique ID used to identify the uploaded document.

#### `Kind` · multiple

The type of uploaded document. Value will always be EVIDENCE_DOCUMENT.

#### `Name` · string

The filename (including extension) of the uploaded document.

#### `Size` · int

The size of the uploaded document in bytes.
