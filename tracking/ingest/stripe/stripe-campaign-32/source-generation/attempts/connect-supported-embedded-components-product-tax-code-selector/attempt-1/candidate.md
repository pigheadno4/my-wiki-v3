---
title: "November 2026 Connect embedded product tax code selector"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/product-tax-code-selector"
raw_files:
  - "stripe-connect-supported-embedded-components-product-tax-code-selector-2026-11-07.md"
tags: [stripe, connect, embedded-components, tax]
---

## November 2026 Connect embedded product tax code selector

The private-preview selector lets connected accounts choose a product tax code in a software platform or marketplace. It displays Tax Codes API entries translated into supported Connect embedded languages. The guide says the platform must specify a product tax code for [[stripe|Stripe]] Tax to calculate correctly. The platform handles the selection event and updates the product. Tax collection liability can belong to the platform or the connected account. The capture shows classification input and leaves product persistence and tax calculation to the surrounding integration. [Classification and liability scope](../../raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-11-07.md#L5-L15)

Request preview access through Stripe. Enable `components.product_tax_code_selector.enabled` in the connected account’s Account Session. The request example uses `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. Initialize Connect.js, then render the selector. The demo differs from production and gives Custom accounts without Dashboard access as a production example that needs no user authentication. The capture supplies no observed access, product update or tax result. [Demo and session](../../raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-11-07.md#L15-L29) · [Private-preview access](../../raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-11-07.md#L74-L76)

The JavaScript setter `setOnTaxCodeSelect` and React prop `onTaxCodeSelect` accept the selected ID and metadata, and allow null when the user clears a selection. Use the ID to classify the product and the Retrieve Tax Code API for tax code details. Use `analyticsName` only for analytics because it can change or be removed. The initial code is optional. The description is visible and the dropdown is enabled by default, with optional settings to hide it or disable the dropdown. [JavaScript and React options](../../raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-11-07.md#L56-L72)

## Related Pages

- [[stripe-tax#Key Concepts]]
- [[source-stripe-api-account-sessions#Session lifecycle]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-11-07|Connect embedded Product tax code selector]]
