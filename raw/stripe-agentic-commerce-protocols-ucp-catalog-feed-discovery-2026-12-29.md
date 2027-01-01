<!-- Source URL: https://docs.stripe.com/agentic-commerce/protocols/ucp/catalog-feed-discovery -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Catalog Feed Discovery

Find the sellers your agent has an agreement with and download their full product catalogs through UCP.

Use catalog feeds to find the sellers that have an agreement with your agent on Stripe and download each seller’s full catalog as a file. This page is for agents and platforms that implement the [Universal Commerce Protocol](https://ucp.dev) (UCP) as a platform. It covers the complete flow, from finding sellers to reading product records.

## Before you begin

To follow this guide, you need:

- A Stripe account for your agent with a [Stripe profile](https://docs.stripe.com/get-started/account/profile.md), and a restricted or secret API key from that account. Use a sandbox API key to read sellers in that sandbox and a live mode API key to read live mode sellers. You can’t mix environments.
- A confirmed orchestrated commerce agreement between your agent’s Stripe profile and each seller. See [Confirm an orchestrated commerce agreement](https://docs.stripe.com/agentic-commerce/protocols/ucp/stripe-payments-handler.md#seller-agreement). The directory lists only sellers that have a confirmed agreement with you, and the feed endpoints return catalogs only for those sellers.

## Key concepts 

| Term | Meaning |
| --- | --- |
| Seller profile ID | The seller’s Stripe profile ID, which starts with `profile_`. Every seller URL in this flow includes it. |
| Directory | The `com.stripe.ucp.directory` capability. It lists the seller profiles your agent can access. |
| Seller UCP profile | The per-seller discovery document at `/.well-known/ucp/{profile_id}`. It lists the seller’s services, capabilities, and payment handlers. |
| Feed | A complete snapshot of a seller’s catalog for one market. Stripe regenerates feeds on a schedule. |
| Manifest | A document that describes one feed snapshot and lists the files to download. |

Follow the links in each response instead of building URLs yourself. Every URL you need appears in a previous response.

## Read the top-level UCP profile

The top-level profile isn’t specific to a seller. It declares the capabilities that apply to all sellers on Stripe. This request doesn’t need authentication.

```curl
curl https://ucp.stripe.com/.well-known/ucp
```

The response declares `com.stripe.ucp.directory` under `ucp.services`. Read the `endpoint` value of that service. It’s the URL you call to list sellers.

```json
{
  "ucp": {
    "version": "2026-01-23",
    "services": {
      "com.stripe.ucp.directory": [
        {
          "version": "2026-04-08",
          "spec": "https://ucp.stripe.com/extensions/directory",
          "transport": "rest",
          "schema": "https://ucp.stripe.com/extensions/directory.json",
          "endpoint": "https://commerce.stripe.com/api/ucp/list_profiles"
        }
      ]
    },
    "capabilities": {
      "com.stripe.ucp.directory": [
        {
          "version": "2026-04-08",
          "spec": "https://ucp.stripe.com/extensions/directory",
          "schema": "https://ucp.stripe.com/extensions/directory.json"
        }
      ]
    },
    "payment_handlers": {}
  }
}
```

## List sellers with the directory

Send a `POST` request to the directory `endpoint` with your API key as a bearer token. The body is optional. To page through results, send a `pagination` object.

> #### Protect your API key
> 
> Don’t embed API keys in code. Load your key from an environment variable or a secrets manager, and use a restricted API key when possible. See [best practices for managing secret API keys](https://docs.stripe.com/keys-best-practices.md).

| Request field | Type | Description |
| --- | --- | --- |
| `pagination.limit` | integer, optional | The maximum number of profiles to return, from 1 to 100. Defaults to 10. |
| `pagination.cursor` | string, optional | The `pagination.cursor` value from the previous response. Omit it for the first page. |

```curl
curl https://commerce.stripe.com/api/ucp/list_profiles \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Content-Type: application/json" \
  -d '{"pagination": {"limit": 25}}'
```

```json
{
  "profiles": [
    {
      "id": "profile_61Tj0SEFua41AeYnfA6Tj0SE7ISQWsBxpnIADL2foCz2",
      "well_known_url": "https://ucp.stripe.com/.well-known/ucp/profile_61Tj0SEFua41AeYnfA6Tj0SE7ISQWsBxpnIADL2foCz2",
      "metadata": []
    }
  ],
  "pagination": {
    "has_next_page": true,
    "cursor": "oca_1AbCdEf"
  }
}
```

| Response field | Description |
| --- | --- |
| `profiles[].id` | The seller profile ID. |
| `profiles[].well_known_url` | The URL of the seller’s UCP profile. Fetch it in the next step. |
| `profiles[].metadata[]` | Optional `type` and `value` string pairs that Stripe associates with the seller for your agent. The array is empty if none apply. |
| `pagination.has_next_page` | Whether more profiles are available. |
| `pagination.cursor` | Pass this value as `pagination.cursor` in the next request. Keep requesting pages while `has_next_page` is `true`. |

If the cursor is invalid or expired, the API returns a validation error for `pagination.cursor`. Restart the listing from the first page.

## Read the seller UCP profile

Fetch each `well_known_url`. This request doesn’t need authentication. The profile is a standard UCP profile, and the `ucp.capabilities` object lists what the seller supports.

```curl
curl https://ucp.stripe.com/.well-known/ucp/profile_61Tj0SEFua41AeYnfA6Tj0SE7ISQWsBxpnIADL2foCz2
```

```json
{
  "ucp": {
    "version": "2026-01-23",
    "services": {...},
    "capabilities": {
      "dev.ucp.shopping.checkout": [...],
      "dev.ucp.shopping.catalog.lookup": [...],
      "dev.ucp.common.feed": [
        {
          "version": "2027-01-07",
          "spec": "https://ucp.dev/draft/specification/common/feed",
          "schema": "https://ucp.dev/draft/schemas/common/feed.json",
          "config": {
            "endpoint": "https://commerce.stripe.com/api/ucp/profile_61Tj0SEFua41AeYnfA6Tj0SE7ISQWsBxpnIADL2foCz2/catalog/feeds"
          }
        }
      ],
      "dev.ucp.shopping.catalog.feed": [
        {
          "version": "2027-01-07",
          "spec": "https://ucp.dev/draft/specification/shopping/catalog/feed",
          "schema": "https://ucp.dev/draft/schemas/shopping/catalog_feed.json",
          "extends": "dev.ucp.common.feed"
        }
      ],
      "com.stripe.ucp.shopping.catalog.feed": [
        {
          "version": "2027-01-07",
          "spec": "https://docs.stripe.com/agentic-commerce/protocols/ucp/catalog-feed-discovery#feed-format",
          "schema": "https://ucp.stripe.com/extensions/catalog.json",
          "extends": "dev.ucp.shopping.catalog.feed"
        }
      ]
    },
    "payment_handlers": {...}
  },
  "signing_keys": [...]
}
```

To check whether the seller supports catalog feeds:

1. Check that `ucp.capabilities` contains the `dev.ucp.shopping.catalog.feed` key.
2. To get the URL for listing feeds, read `ucp.capabilities["dev.ucp.common.feed"][0].config.endpoint`.

If the key is missing, the seller doesn’t support catalog feeds. If the seller has the `dev.ucp.shopping.catalog.lookup` capability, use the [UCP catalog lookup specification](https://ucp.dev/2026-04-08/specification/catalog/lookup) to retrieve individual products instead.

## List the seller's feeds

The `dev.ucp.shopping.catalog.feed` capability extends `dev.ucp.common.feed`. Stripe also declares `com.stripe.ucp.shopping.catalog.feed`, which extends `dev.ucp.shopping.catalog.feed` with additional variant metadata fields. The feed endpoints use the same bearer API key as the directory.

Send a `GET` request to the `config.endpoint` URL from the seller profile.

```curl
curl https://commerce.stripe.com/api/ucp/profile_61Tj0SEFua41AeYnfA6Tj0SE7ISQWsBxpnIADL2foCz2/catalog/feeds \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>"
```

```json
{
  "ucp": {
    "version": "2027-01-07",
    "capabilities": {...}
  },
  "feeds": [
    {
      "id": "us-en-usd",
      "context": {
        "address_country": "US",
        "language": "en-US",
        "currency": "USD"
      },
      "format": "dev.ucp.shopping.catalog.jsonl",
      "interval": "PT1H",
      "generated_at": "2026-12-10T14:00:00Z",
      "manifest": "https://commerce.stripe.com/api/ucp/profile_61Tj0SEFua41AeYnfA6Tj0SE7ISQWsBxpnIADL2foCz2/catalog/feeds/us-en-usd/42.json"
    }
  ]
}
```

| Feed field | Description |
| --- | --- |
| `id` | The feed ID. Read it from the response instead of hardcoding it. |
| `context.address_country` | The ISO 3166-1 alpha-2 country that the catalog applies to. It’s the seller’s country. |
| `context.language` | The BCP 47 language tag for product text. |
| `context.currency` | The uppercase ISO 4217 currency code for prices. |
| `format` | The file format of the feed. Stripe publishes `dev.ucp.shopping.catalog.jsonl`, which is gzip-compressed newline-delimited JSON. Skip feeds with a format you don’t support. |
| `interval` | An ISO 8601 duration that describes how often Stripe refreshes the feed. `PT1H` is 1 hour. |
| `generated_at` | When Stripe generated this snapshot. |
| `manifest` | The URL of the manifest for this snapshot. It includes the snapshot’s sequence number. |

The `feeds` array is empty if the seller has no current snapshot. Check again after the next refresh interval. Stripe publishes one feed for each seller, scoped to the seller’s country, default language, and currency. If the array contains more than one feed, select the feed whose `context` matches your market.

## Retrieve the manifest

Send a `GET` request to the feed’s `manifest` URL, with the same bearer key.

```curl
curl https://commerce.stripe.com/api/ucp/profile_61Tj0SEFua41AeYnfA6Tj0SE7ISQWsBxpnIADL2foCz2/catalog/feeds/us-en-usd/42.json \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>"
```

```json
{
  "ucp": {
    "version": "2027-01-07",
    "capabilities": {...}
  },
  "id": "us-en-usd",
  "format": "dev.ucp.shopping.catalog.jsonl",
  "context": {
    "address_country": "US",
    "language": "en-US",
    "currency": "USD"
  },
  "generated_at": "2026-12-10T14:00:00Z",
  "expires_at": "2026-12-11T14:00:00Z",
  "files": [
    {
      "url": "https://files.stripe.com/example-presigned-download-url",
      "digest": "sha-256=:q1MKE+RZFJgrocOQNxM1uQ6nnhCpmhRwpCuMhGkB6GY=:"
    }
  ]
}
```

| Manifest field | Description |
| --- | --- |
| `generated_at` | When Stripe generated this snapshot. |
| `expires_at` | When the snapshot expires, 24 hours after `generated_at`. After this time, the manifest and the files return `404`. Download before this time. |
| `files[].url` | The URL of one feed file. Download it in the next step. |
| `files[].digest` | The [RFC 9530](https://www.rfc-editor.org/rfc/rfc9530) `Content-Digest` of the file in the form `sha-256=:<base64>:`. |

## Download and verify the files

Download each file in `files`. The manifest returns presigned download URLs, so the download request doesn’t need your API key. If a download URL stops working before `expires_at`, request the manifest again to get a fresh URL.

```curl
curl -o catalog.jsonl.gz "https://files.stripe.com/example-presigned-download-url"
```

After the download completes:

1. Compute the SHA-256 digest of the downloaded file’s bytes, before decompression.
2. Base64-encode the digest and compare it with the value between the colons in `digest`. Discard the file and download it again if they don’t match.
3. Decompress the file with gzip and read it one line at a time. Each line is one JSON product object.

To keep your copy of the catalog current, request the list feeds endpoint every `interval`, compare `generated_at` with the snapshot you already hold, and download it only if it’s newer. Each snapshot is complete, so replace your stored catalog with the new one instead of merging changes.

## Feed file format 

Each line of the decompressed file contains one product that conforms to the [UCP catalog product schema](https://ucp.dev/draft/schemas/shopping/types/product.json). In the [Stripe catalog extension schema](https://ucp.stripe.com/extensions/catalog.json), `$defs["dev.ucp.shopping.catalog.feed"].$defs.record` defines the Stripe-specific fields added to each variant’s `metadata` object.

Prices are integers in the currency’s minor unit, such as cents for USD, in `amount`. For example, `{"amount": 2500, "currency": "USD"}` is 25.00 USD. The `amount` fields inside `metadata` objects, such as `free_shipping_threshold`, are strings.

```json
{
  "id": "sku:SKU-TRAIL-10",
  "title": "Trail running shoe",
  "description": {"plain": "Lightweight shoe for trail running."},
  "url": "https://example.com/products/trail-shoe",
  "categories": [],
  "price_range": {
    "min": {"amount": 8900, "currency": "USD"},
    "max": {"amount": 8900, "currency": "USD"}
  },
  "options": [{"name": "Size", "values": [{"label": "10"}]}],
  "variants": [
    {
      "id": "SKU-TRAIL-10",
      "sku": "SKU-TRAIL-10",
      "title": "Trail running shoe, size 10",
      "description": {"plain": "Lightweight shoe for trail running."},
      "url": "https://example.com/products/trail-shoe?size=10",
      "price": {"amount": 8900, "currency": "USD"},
      "availability": {"available": true, "status": "in_stock"},
      "options": [{"name": "Size", "label": "10"}],
      "media": [{"type": "image", "url": "https://example.com/images/trail-shoe.jpg", "alt_text": "Trail running shoe"}],
      "metadata": {
        "checkout_eligible": true,
        "brand": "Example",
        "inventory_quantity": 12
      }
    }
  ]
}
```

The top-level `id` has the prefix `sku:` for a product with a single variant, or `group:` followed by the item group ID for a product with multiple variants. The `id` of a variant is its SKU, without a prefix. Use the variant `id` with the UCP checkout capability, but only create a checkout for a variant whose `metadata.checkout_eligible` is `true`.

Stripe adds fields such as `checkout_eligible` to each variant’s `metadata` object. For the meaning of each catalog field, see the [product feed field reference](https://docs.stripe.com/agentic-commerce/concepts/catalog-feed.md#product-feed-field-reference).

## See also

- [Universal Commerce Protocol](https://docs.stripe.com/agentic-commerce/protocols/ucp.md)
- [Stripe Payments handler for UCP](https://docs.stripe.com/agentic-commerce/protocols/ucp/stripe-payments-handler.md)
- [UCP specification](https://ucp.dev)
