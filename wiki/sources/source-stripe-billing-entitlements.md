---
title: "Stripe Billing — Entitlements"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/entitlements"
raw_files:
  - "stripe-api-entitlements-feature-updates-2026-12-29.md"
  - "stripe-api-entitlements-feature-object-2026-12-29.md"
  - "stripe-api-product-feature-list-2026-11-07.md"
  - "stripe-api-entitlements-feature-object-2026-11-07.md"
  - "stripe-api-entitlements-feature-updates-2026-11-07.md"
  - "stripe-billing-entitlements-2026.md"
tags: [stripe, billing, entitlements, subscriptions, feature-flags, provisioning]
---

## December 29, 2026 · Updates a feature

The Features list includes inactive Features by default unless the caller sets `archived=false`. Inactive Features cannot be attached to new Products.

Updating a Feature requires its `id`. The optional inputs are `active`, `metadata` and `name`. Deactivation is permanent. The internal name is limited to 80 characters. The reference lists neither `lookup_key` nor `archived` as an update input and specifies no defaults for omitted update fields. The endpoint returns the updated Feature.

The 2026-11-07 Update reference said the Features list omitted inactive Features (lines 39–40). The 2026-12-29 Update reference explicitly includes them unless the caller sets `archived=false` (lines 39–40), agreeing with the December Feature object guidance below. Both captures prohibit attaching inactive Features to new Products. The revised wording resolves default list visibility without establishing that inactive and archived are equivalent in every context or dating a runtime change.

Evidence — [[raw/stripe-api-entitlements-feature-updates-2026-12-29|Updates a feature, December 29]] · Updates a feature, line 7 for permanent deactivation, Request and Response lines 9–32 for the metadata example, Parameters lines 34–48 for update inputs and list visibility, Returns lines 50–52 for the result.

## December 29, 2026 · The Feature object

The 2026-12-29 Feature object reference says the Features list endpoint returns inactive Features by default. Setting `archived=false` excludes them.

Inactive Features still cannot be attached to new Products. The `livemode` attribute is `true` for live objects and `false` otherwise, including for sandbox objects. The reference does not establish that inactive and archived are equivalent in every context.

The 2026-11-07 Feature object reference said the Features list endpoint omitted inactive Features without specifying a filter exception (lines 29–30). The 2026-12-29 reference explicitly documents default inclusion and exclusion with `archived=false` (lines 29–30). This resolves the default visibility question left open in both earlier wiki passages on Feature visibility and deactivation. Both captures prohibit attaching inactive Features to new Products. The November reference described `livemode=false` for test mode, while the December reference explicitly includes sandbox objects (2026-11-07 and 2026-12-29, lines 32–33). The captures establish a documentation change without identifying a runtime rollout or API version change.

Evidence — [[raw/stripe-api-entitlements-feature-object-2026-12-29|The Feature object, December 29]] · The Feature object, Attributes, lines 29–33 for `active` and `livemode`, lines 35–44 for `lookup_key`, `metadata` and `name`.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

As documented in Stripe's 2026-05-13 Dashboard and API guide, Stripe Entitlements maps internal product features to Stripe Products and tracks customer entitlements through subscriptions. The guide assumes Stripe Subscription and Customer resources; the application uses entitlement events or a list check to provision access.

## Key concepts

- **Feature**: a named capability with a unique `lookup_key` (e.g. `premium-support`, `advanced-reporting`). The lookup key is the stable identifier used to gate access in application code.
- **Product-feature attachment**: a feature can be attached to multiple products. When a customer subscribes to a product, they gain entitlements to all attached features.
- **Active entitlement**: an `entitlements.active_entitlement` object that is live as long as the customer maintains an active subscription for the corresponding product.

- [[raw/stripe-api-product-feature-2026-11-07]] — Product Feature attachment and its List, Attach, and Remove operations.

- [[raw/stripe-api-product-feature-object-2026-11-07]] — ProductFeature object fields for the individual Product-to-Feature attachment.

## Billing period lag

In the 2026-05-13 Dashboard and API guide, existing subscriptions pick up product-feature mapping changes at the **start of the next billing period**, not immediately.

## Provisioning workflow

1. Create features via API (`stripe.entitlements.features.create`) or Dashboard.
2. Attach features to products (`stripe.products.createFeature`).
3. Listen for `entitlements.active_entitlement_summary.updated` webhook to drive provisioning:
   - **Grant access**: feature appears in `entitlements.data`
   - **Revoke access**: reconcile against the complete active-entitlement list before disabling a feature absent from `entitlements.data` when the summary may be truncated (up to 10 entries); use `entitlements.url` to fetch all pages for a customer with more than 10 active entitlements. Absence from a capped summary alone is not proof of revocation.

- [[raw/stripe-api-product-feature-attach-2026-11-07]] — Attach a feature to a Product using `entitlement_feature`.

## Webhook: `entitlements.active_entitlement_summary.updated`

In the 2026-05-13 API variant, this event is used when entitlements change through subscription creation, updates, or cancellation. Its `entitlements.active_entitlement_summary` payload contains a current summary, but `entitlements.data` is capped at 10 items and may omit active features.

- `entitlements.data` max 10 items in summary payload — use `entitlements.url` for the complete paginated list if the customer has more than 10 active entitlements.
- `previous_attributes.entitlements.data` shows what changed (useful for diffing).

## Polling API

```js
stripe.entitlements.activeEntitlements.list({ customer: '{{CUSTOMER_ID}}' })
```

In the 2026-05-13 API variant, this returns paginated `entitlements.active_entitlement` objects. Use for startup checks, authorization gates, or reconciliation after webhook delivery failure. Stripe recommends persisting entitlements locally for faster resolution.

## Feature management

The following management limits come from the 2026-05-13 Dashboard variant.

| Action | Notes |
|---|---|
| Edit feature | Can change name and metadata; **lookup key cannot be changed after creation** |
| Remove from product | Detaches feature; existing subscribers unaffected until next billing period |
| Archive feature | Irreversible: archived features cannot be edited, attached to new products, or unarchived. Existing product attachments still create entitlements; the archived lookup key can be reused. |

- [[raw/stripe-api-product-feature-remove-2026-11-07]] — Remove the Product Feature attachment by Product ID and attachment ID.

### Feature object and list visibility

The separate [2026-11-07 Feature object API reference](https://docs.stripe.com/api/entitlements/feature/object) defines `entitlements.feature`. Its caller-provided, unique `lookup_key` and internal-use `name` each accept up to 80 characters. The fixture shows an active test-mode Feature (Object API lines 9–19, 23–44).

The Object reference says inactive Features cannot be attached to new Products and are omitted from the Features list endpoint (Object API lines 29–30). The same-date [[raw/stripe-api-entitlements-feature-list-2026-11-07|List Features reference]] documents an optional `archived` filter by archive status (List API lines 41–42). Its `2026-10-28.endive` example omits the filter and shows one active test-mode Feature (List API lines 9–37). The captures do not resolve the relation between inactive and archived Features, default list coverage, direct retrieval of inactive Features, or effects on existing attachments. The separate 2026-05-13 Dashboard archive guidance above remains the source for existing attachments.

### Update or deactivate a Feature API

The separate [2026-11-07 Feature Update API reference](https://docs.stripe.com/api/entitlements/feature/updates) documents `POST /v1/entitlements/features/:id` with a required Feature ID. It lists `metadata`, `name`, and `active` as optional inputs and returns the updated Feature. The API describes deactivation as permanent. `name` is internal-facing and limited to 80 characters. The `2026-10-28.endive` test fixture changes metadata and returns an active Feature, without demonstrating deactivation (Update API lines 5–15, 18–32, 34–52).

Update and the [[raw/stripe-api-entitlements-feature-object-2026-11-07|Feature object reference]] say inactive Features cannot be attached to new Products and are omitted by the Features list endpoint (Update API lines 39–40, Object API lines 29–30). The same-date [[raw/stripe-api-entitlements-feature-list-2026-11-07|List Features reference]] documents an optional `archived` filter and illustrates a single active row with that filter omitted (List API lines 9–37, 41–42). The captures do not resolve the relationship between inactive and archived or default list coverage. The 2026-05-13 Dashboard guidance above separately describes existing attachments.

The [[raw/stripe-api-entitlements-feature-2026-11-07|Features API family]] gives separate routes for Create, List, and Update at lines 7–19.

### List Features attached to a Product API

The [2026-11-07 Product Feature List reference](https://docs.stripe.com/api/product-feature/list) documents `GET /v1/products/{id}/features` with a required Product ID. Use `starting_after` or `ending_before` to page through the collection. `limit` ranges from 1 to 100 and defaults to 10 (lines 16–23 and 50–66).

The `2026-10-28.endive` example shows a non-live `product_feature` attachment containing an `entitlements.feature` object, with distinct IDs for the attachment and the Feature. Its prerequisite shows only Product creation. The attached row in the response illustrates response shape without establishing that Product creation attaches a Feature (lines 9–14 and 25–48). This endpoint enumerates a Product’s feature attachments. The customer-scoped provisioning lookup is described separately in [[#Polling API]].

## Related pages

- [[stripe-entitlements]] — concept page
- [[stripe]] — company page
- [[stripe-subscriptions]] — subscriptions overview

## Related raw API references

- [[raw/stripe-billing-entitlements-2026-11-07|2026-11-07 variant index]] — links to Dashboard and API variants; their current contents were not captured here.

## Raw Sources

- [[raw/stripe-api-entitlements-feature-updates-2026-12-29|December 29, 2026 · Updates a feature]]

- [[raw/stripe-api-entitlements-feature-object-2026-12-29|December 29, 2026 · The Feature object]]

- [[raw/stripe-api-product-feature-list-2026-11-07|November List Product Features API, 2026-11-07]]
- [[raw/stripe-api-entitlements-feature-object-2026-11-07|2026-11-07 Entitlements Feature object API reference]]
- [[raw/stripe-api-entitlements-feature-updates-2026-11-07|2026-11-07 Update an Entitlements Feature API reference]]
- [[raw/stripe-billing-entitlements-2026|2026-05-13 Entitlements guide]] — fully captured Dashboard and API variants behind the dated summary above.
