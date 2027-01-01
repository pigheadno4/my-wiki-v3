---
title: "Stripe — Issuing merchant categories"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-issuing]
canonical_url: "https://docs.stripe.com/issuing/categories"
raw_files:
  - "stripe-issuing-categories-2026-12-29.md"
  - "stripe-issuing-categories-2026-11-07.md"
---

## December 29, 2026 · Issuing merchant categories

Stripe Issuing users can look up 292 merchant category names and their Merchant Category Codes (MCCs) when configuring spending controls to restrict issued cards by business type. The Authorization object reports the category name in `merchant_data.category`.

A business that fits no specific category receives `miscellaneous`. Enriched merchant data can support more granular controls. Check the table’s scope labels when choosing a category. For example, government-owned lotteries use distinct entries for the US (`7800`) and outside the US (`9406`), and Emergency Services (GCAS) (`9702`) is marked for Visa use only.

The November 7, 2026 capture ends after describing category readback, the `miscellaneous` fallback, spending controls and optional enrichment (lines 9–13). The December 29, 2026 capture retains that wording (lines 9–13) and adds a lookup table with 292 category-to-MCC mappings (lines 15–308). The addition makes individual mappings discoverable without establishing a change to authorization behavior or when the categories became available.

Evidence — [[raw/stripe-issuing-categories-2026-12-29|Issuing merchant categories, December 29]] · December 29, 2026, lines 9–13 for Authorization readback and spending controls, lines 15–308 for the Category and MCC table, and lines 133 and 156–160 for network and regional labels.

## Related

[[stripe]] · [[stripe-issuing]]

## Raw Sources

- [[raw/stripe-issuing-categories-2026-12-29|December 29, 2026 · Issuing merchant categories]]

- [[raw/stripe-issuing-categories-2026-11-07|Previous November 7 capture for comparison]]

