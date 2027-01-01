---
title: "Stripe Custom Objects in Dashboard"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects/dashboard"
raw_files:
  - "stripe-custom-objects-dashboard-2026-11-07.md"
tags: [stripe, custom-objects, dashboard, private-preview]
---

## November 2026 Stripe custom objects in Dashboard

The November 7 [[stripe|Stripe]] guide places the built-in views at **More** → **Custom objects**. **Definitions** lists the account's object definitions. **Records** lists records for one definition and puts its primary and secondary fields first. It supports filtering, sorting, search, column selection, and saved views. References and arrays cannot be sorted. **Record detail** shows the fields of one record. The native Dashboard is read-only during private preview. Use the record API or generated SDK for writes, or build a separate full-page app. [Dashboard views and write scope](../../raw/stripe-custom-objects-dashboard-2026-11-07.md#L9-L15)

### Display and lookup behavior

- The Dashboard shows the latest definition version. Fields removed from that version are hidden, and their data remains readable and writable through the API with an older published definition version.
- A reference shows its associated object's display value, falling back to the referenced ID if unresolved. A list displays the first reference plus a count of the rest; open the record to see them all.
- New or changed records can take a few minutes to appear in lists. **Contains** filters require at least three characters for string and reference fields.

[Dashboard behavior](../../raw/stripe-custom-objects-dashboard-2026-11-07.md#L17-L25)

## Related Pages

- [[stripe-apps#Application Model]]
- [[source-stripe-custom-objects#November 2026 Stripe custom objects overview]]
- [[source-stripe-custom-objects-apps-and-workflows#November 2026 Stripe custom objects in apps and workflows]]
- [[source-stripe-custom-objects-versioning#November 2026 Stripe custom object schema versioning]]

## Raw Sources

- [[raw/stripe-custom-objects-dashboard-2026-11-07|Native Custom Objects Dashboard guide]]
