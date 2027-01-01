<!-- Source URL: https://docs.stripe.com/api/files/list -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# List all files

Returns a list of the files that your account has access to. Stripe sorts and returns the files by their creation dates, placing the most recently created files at the top.

## Request

```curl
curl -G https://api.stripe.com/v1/files \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d limit=3
```

### Response

```json
{
  "object": "list",
  "url": "/v1/files",
  "has_more": false,
  "data": [
    {
      "id": "file_1Mr4LDLkdIwHu7ixFCz0dZiH",
      "object": "file",
      "created": 1680116847,
      "expires_at": 1703444847,
      "filename": "file.png",
      "links": {
        "object": "list",
        "data": [],
        "has_more": false,
        "url": "/v1/file_links?file=file_1Mr4LDLkdIwHu7ixFCz0dZiH"
      },
      "purpose": "dispute_evidence",
      "size": 8429,
      "title": null,
      "type": "png",
      "url": "https://files.stripe.com/v1/files/file_1Mr4LDLkdIwHu7ixFCz0dZiH/contents"
    }
  ]
}
```

## Parameters

- [`created`](https://docs.stripe.com/api/files/list.md?query=created) (object | integer, optional)
  Only return files that were created during the given date interval.

- `ending_before` (string, optional)
  A cursor for use in pagination. `ending_before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with `obj_bar`, your subsequent call can include `ending_before=obj_bar` in order to fetch the previous page of the list.

- `limit` (integer, optional)
  A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 10.

- `purpose` (enum, optional)
  Filter queries by the file purpose. If you don’t provide a purpose, the queries return unfiltered files.
Possible enum values:
  - `account_requirement`
  - `additional_verification`
  - `business_icon`
  - `business_logo`
  - `customer_signature`
  - `dispute_evidence`
  - `document_provider_identity_document`
  - `finance_report_run`
  - `financial_account_statement`
  - `identity_document`
  - `identity_document_downloadable`
  - `issuing_regulatory_reporting`
  - `pci_document`
  - `platform_terms_of_service`
  - `selfie`
  - `sigma_scheduled_query`
  - `tax_document_user_upload`
  - `terminal_android_apk`
  - `terminal_reader_splashscreen`
  - `terminal_wifi_certificate`
  - `terminal_wifi_private_key`

- `starting_after` (string, optional)
  A cursor for use in pagination. `starting_after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with `obj_foo`, your subsequent call can include `starting_after=obj_foo` in order to fetch the next page of the list.

## Returns

A dictionary with a `data` property that contains an array of up to `limit` files, starting after the `starting_after` file. Each entry in the array is a separate file object. If there aren’t additional available files, the resulting array is empty.
