---
title: "Agentic Selling for Connect SaaS Platforms"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/saas/tasks/enable-in-context-selling-on-ai-agents"
raw_files:
  - "stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md"
tags: [stripe, connect, agentic-commerce, saas, checkout, catalog]
---

## November 2026 agentic selling for Connect SaaS platforms

The November 7, 2026 [[stripe|Stripe]] guide describes [[stripe-agentic-commerce#How It Works|agentic commerce]] for platform businesses in the US with waitlist approval. Set up the platform Stripe Profile, charge type, agent channels and seller policies in the Dashboard. Stripe creates the in-context Checkout Session using direct charges or destination charges with `on_behalf_of`. The connected account is the seller in both. Each connected account reviews agent terms and enables the agent, which must accept Stripe’s approval request. The guide describes embedded Agentic commerce settings via Account Session, full Stripe Dashboard and Express Dashboard management paths. [SaaS raw lines 5–47](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L5-L47) and [325–417.](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L325-L417)

### Connected-account catalog import and export

Upload a separate CSV for each connected account. In `upsert`, omissions leave products unchanged, and `delete=true` removes a product explicitly. In `replace`, omitted products are permanently removed from that account’s catalog. Loads process independently and asynchronously, so a later submission can finish earlier. Incremental inventory, pricing and promotions use `upsert`. [SaaS raw lines 49–84](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L49-L84), [956–991](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L956-L991) and [1016–1022.](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L1016-L1022)

The `2026-10-28.preview` import fixture uses `Stripe-Account`. A restricted key needs Product Catalog Imports write access or requests return 403. The initial `awaiting_upload` object returns a five-minute presigned URL for a CSV up to 4 GB. Receipt moves the import to `processing`. Watch the terminal import events and use `related_object.id` or poll the object. `succeeded` indicates no errors, `succeeded_with_errors` indicates row-level failures in a structurally valid file, and `failed` indicates import failure. The rejected-row CSV includes `stripe_error_message` and has a five-minute URL. Catalog exports are also scoped to the connected account. Imports can take up to 15 minutes to appear in that report, whose run can end in `succeeded` or `failed`. [SaaS raw lines 86–165](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L86-L165) and [1030–1075.](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L1030-L1075)

> [!warning] Sale price window
> The SaaS price update guidance requires `sale_price_effective_date` with `sale_price`. The same-date [[source-stripe-agentic-commerce-product-feed#November product fields and pricing differences|Catalog Feed specification]] marks the product and price feed window optional. Omitting it makes the sale price active immediately until changed or removed, according to the specification. The captures leave the applicability of those rules unresolved. [SaaS raw lines 992–996](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L992-L996) and [Catalog Feed raw lines 157–159](../../raw/stripe-agentic-commerce-concepts-catalog-feed-2026-11-07.md#L157-L159) and [328–330.](../../raw/stripe-agentic-commerce-concepts-catalog-feed-2026-11-07.md#L328-L330)

### Checkout hooks, tax and fees

The guide describes Stripe Tax or custom tax calculations through the checkout customization hook. Agentic Checkout applies no application fee by default. The guide calls for an application fee when the platform pays Stripe fees and describes the finalize hook or Platform Pricing Tool as ways to set it. [SaaS raw lines 167–189](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L167-L189) and [250–323.](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L250-L323)

| Hook | Documented behavior |
| --- | --- |
| Order approval `v1.delegated_checkout.finalize_checkout` | Return approval or decline and optionally Connect application fee details. A four-second timeout declines the payment. |
| Checkout customization `v1.delegated_checkout.customize_checkout` | Set line-item taxes or shipping. When enabled, a nonempty `allowed_payment_method_types` sets the seller’s declared types, with downstream capability and presentment filtering. Omission or an empty list uses the active or default configuration. |
| Product price and availability `delegated_commerce.product_price_availability` | Return SKU and a merchant ID matching request context, with availability and price as applicable. A returned price can override the feed. A four-second timeout falls back to feed data and continues checkout. |

Stripe returns an agent-facing HTTP 424 when the platform’s Finalize or Customize endpoint responds outside 2xx. Agents may retry, so the guide requires idempotent endpoints. Its Node finalize example reads `line_items_details` while the formal request schema uses `line_item_details`. The capture does not establish which example payload was delivered. See the [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout-hooks#Optional hooks in Stripe-managed checkout|separate retail hook reference]] for its schema. [SaaS raw lines 282–301](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L282-L301), [525–537](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L525-L537), [539–575](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L539-L575), [626–647](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L626-L647), [650–663](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L650-L663), [769–778](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L769-L778), [835–875](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L835-L875) and [992–1014.](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L992-L1014)

### Fulfillment, capture and agreements

The guide names `checkout.session.completed` and `payment_intent.succeeded` for fulfillment. Retrieve direct-charge Sessions in connected-account scope and destination-charge Sessions in platform scope. The expansion example pins `2025-12-15.preview`; GTIN, MPN and agent details are separately labeled private preview. Automatic capture is the default. The manual path requires enabling the setting and then capturing the PaymentIntent. The sandbox blueprint simulates a purchase, and the guide scopes refund and dispute continuity to orders associated with the PaymentIntent. [SaaS raw lines 419–523](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L419-L523) and [1024–1028.](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L1024-L1028)

Seller–agent Agreement events and the retrieval example with `2025-12-19-17.internal` are private preview. The capture gives no live approval, purchase or hook delivery result. [SaaS raw lines 932–954.](../../raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07.md#L932-L954)

## Related Pages

- [[stripe-agentic-commerce#How It Works|Agentic commerce workflow]]
- [[stripe-agentic-commerce#Optional Hooks|Agentic commerce hook routes]]
- [[source-stripe-agentic-commerce-product-feed#Feed processing|Catalog Feed processing]]
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout-hooks#Optional hooks in Stripe-managed checkout|Separate retail hook reference]]

## Raw Sources

- [[raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-11-07|November 7, 2026 Connect SaaS in-context agentic selling capture]]
