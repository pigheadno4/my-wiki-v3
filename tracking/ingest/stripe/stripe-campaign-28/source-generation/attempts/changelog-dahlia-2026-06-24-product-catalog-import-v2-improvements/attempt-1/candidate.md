---
title: "Stripe — Use Stripe to manage agentic retail checkout"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/checkout"
raw_files:
  - "stripe-changelog-dahlia-2026-06-24-product-catalog-import-v2-improvements-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-introduces-product-catalog-import-api-v2-2026-11-07.md"
  - "stripe-agentic-commerce-sellers-use-cases-retail-checkout-2026-11-07.md"
tags: [stripe, agentic-commerce, retail, checkout, product-catalog, fulfillment]
---

## Summary

The November 7, 2026 Stripe-managed retail checkout guide says Agentic Commerce Suite is available in the US, Canada, and select European countries, with the country list at raw lines 9–46. Stripe manages checkout and payments by default. Sellers upload a CSV catalog and fulfill orders from a verified webhook or the Dashboard. The guide separately places handling every checkout event through seller-hosted hooks in US private preview (raw lines 54–64).

## Account, catalog, and agent setup

Use an active Stripe account with a Stripe profile and a way to fulfill orders. The guide covers payout and security setup, customer-facing profile policies, and tax configuration. It describes Stripe Tax with `stripe_product_tax_code` or Anrok with `third_party_tax_code` and warns that incomplete tax configuration can cause checkout failures.

Upload through the Dashboard or Product Catalog Imports API. An `upsert` leaves omitted products alone and removes rows explicitly marked `delete=true`. A full product-feed `replace` permanently removes products omitted from that upload. Uploads run independently and may finish out of order. Incremental price and inventory feeds support only `upsert` (raw lines 122–143 and 269–301). The pricing guidance calls for uploads as prices change and says a product price and availability hook can override feed `price` or `sale_price`. See [[stripe-agentic-commerce-product-feed]] for field definitions.

In the Dashboard, request connection to an agent after reviewing its terms. The agent must accept the request before its status shows Enabled. Sellers can disable the connection on the same page.

## API import and error handling

A restricted API key needs Product Catalog Imports write permission. The create example uses `POST /v2/commerce/product_catalog/imports` and `Stripe-Version: 2026-10-28.preview`. While the import is `awaiting_upload`, PUT the CSV to the presigned URL with a 4 GB maximum. The URL expires after five minutes. Create a new import for a fresh upload URL if needed. Stripe then processes the upload asynchronously (raw lines 139–196).

Terminal outcomes are `succeeded`, `succeeded_with_errors` for a structurally valid feed with row errors, and `failed`. The webhook introduction says it includes the import object. The thin-event example and the retrieval instructions show `related_object.url` and direct you to retrieve the full object separately (raw lines 202–239). For row errors, retrieve `status_details.succeeded_with_errors.error_file.download_url.url`. The CSV contains failed rows with `stripe_error_message`. The download URL expires after five minutes. Retrieve the existing import again to refresh it (raw lines 241–267).

### April 2026 Dahlia Product Catalog Import v2

The April 22, 2026 Dahlia changelog introduces `V2.Commerce.ProductCatalogImport`. REST lists Create, Retrieve, and List. Stripe describes a single-step upload for various feed types, with CSV files up to 4 GB, and says large catalogs need not be split across separate uploads. This describes the catalog-upload workflow. The announcement leaves the number and sequence of HTTP requests unspecified. The separately dated November guide above shows its own REST request and upload sequence.

| Webhook event | Trigger described in the changelog |
| --- | --- |
| `v2.commerce.product_catalog.imports.processing` | Stripe received the file and began processing it. |
| `v2.commerce.product_catalog.imports.succeeded` | The import completed without validation errors. |
| `v2.commerce.product_catalog.imports.succeeded_with_errors` | The import completed with validation errors. |
| `v2.commerce.product_catalog.imports.failed` | The import could not complete processing. |

The SDK tables list Create and Retrieve equivalents and four event classes. The REST table also lists List. Stripe presents inventory synchronization and catalog validation as possible downstream actions after completion. The release leaves delivery, ordering, and retry behavior unspecified. The direct REST upgrade uses `Stripe-Version: 2026-04-22.dahlia`. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### June 2026 Dahlia Product Catalog Import v2 improvements

The June 24, 2026 Dahlia changelog says the Product Catalog Import v2 object returns `mode`, either `replace` or `upsert`, to indicate the mode used at creation. The prose says you can create an import with `feed_type=promotion` to import discounts and offers through the same workflow as product feeds. The REST rows list `mode` on the object and `promotion` in its `feed_type` enum. The Create behavior is described in prose. The SDK change sections mark the listed bindings unaffected and the direct REST upgrade uses `Stripe-Version: 2026-06-24.dahlia` (changelog raw lines 9–29, 31–57 and 61–68).

The capture gives no Create payload, modes allowed for each feed type, default, promotion replacement or deletion behavior, validation response, or completed promotion import. See the separately documented [[source-stripe-agentic-commerce-sellers-use-cases-retail-catalog#Promotions|promotion feed guidance]], the [[#April 2026 Dahlia Product Catalog Import v2|April rollout]], and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Fulfillment

Verify `checkout.session.completed` webhook signatures. The guide shows retrieving an expanded Checkout Session with `Stripe-Version: 2025-12-15.preview` for order details such as SKU, tax and shipping address. GTIN, MPN and agent details are marked private preview. The Dashboard's Transactions page can filter by originating agent. The batch example filters Checkout Sessions by creation time and `status=complete` and uses `starting_after` as its pagination cursor. In a sandbox, the Dashboard's product feed offers a Test action (raw lines 319–325 and 381–441).

## Related Pages

- [[stripe]]
- [[stripe-agentic-commerce]]
- [[stripe-agentic-commerce-product-feed]]
- [[source-stripe-agentic-commerce-for-sellers]] — May 2026 seller guide

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-06-24-product-catalog-import-v2-improvements-2026-11-07|June 2026 Dahlia Product Catalog Import v2 improvements changelog]]
- [[raw/stripe-changelog-dahlia-2026-04-22-introduces-product-catalog-import-api-v2-2026-11-07|April 2026 Dahlia Product Catalog Import v2 changelog]]
- [[raw/stripe-agentic-commerce-sellers-use-cases-retail-checkout-2026-11-07|Stripe-managed retail checkout guide, captured 2026-11-07]]
