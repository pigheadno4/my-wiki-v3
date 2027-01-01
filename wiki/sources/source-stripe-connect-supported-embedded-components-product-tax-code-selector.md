---
title: "November 2026 Connect embedded product tax code selector"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/product-tax-code-selector"
raw_files:
  - "stripe-connect-supported-embedded-components-product-tax-code-selector-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-product-tax-code-selector-2026-11-07.md"
tags: [stripe, connect, embedded-components, tax]
---

## December 29, 2026 · Product tax code selector

The private-preview Connect selector lets connected accounts classify products on a software platform or marketplace. The platform uses the selection event to update the product’s tax code, which Stripe Tax needs for correct calculation. Either party can be liable for tax collection.

- Request access to the component and separately to Account Sessions v2 if using that preview. Enable `components.product_tax_code_selector.enabled` for the connected account, initialize `Connect.js` and render the selector.
- The optional `setOnTaxCodeSelect` or `onTaxCodeSelect` callback accepts `null` when the user clears the selection. Use `analyticsName` only for analytics because it can change or disappear. Retrieve the tax code by ID for details.

On 2026-11-07, the guide showed only `/v1/account_sessions` with `2026-10-28.preview` (lines 19–29). On 2026-12-29, it labels that route v1 and adds a separate private-preview `/v2/core/account_sessions` example. Both December examples use `2026-12-16.preview`, with `embedded_connect_beta=v2` retained on v1 (lines 19–51). The selector enablement and frontend sequence are unchanged.

Evidence — [[raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-12-29|Product tax code selector, December 29]] · Lines 9–15 cover classification and demo limitations, 19–51 compare Account Sessions versions, 78–94 describe callbacks and options, and 96–98 cover component access.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect embedded product tax code selector

The private-preview selector lets connected accounts choose a product tax code in a software platform or marketplace. It displays Tax Codes API entries translated into supported Connect embedded languages. The guide says the platform must specify a product tax code for [[stripe|Stripe]] Tax to calculate correctly. The platform handles the selection event and updates the product. Tax collection liability can belong to the platform or the connected account. The capture shows classification input and leaves product persistence and tax calculation to the surrounding integration. [Classification and liability scope](../../raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-11-07.md#L5-L15)

Request preview access through Stripe. Enable `components.product_tax_code_selector.enabled` in the connected account’s Account Session. The request example uses `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. Initialize Connect.js, then render the selector. The demo differs from production and gives Custom accounts without Dashboard access as a production example that needs no user authentication. The capture supplies no observed access, product update or tax result. [Demo and session](../../raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-11-07.md#L15-L29) · [Private-preview access](../../raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-11-07.md#L74-L76)

The JavaScript setter `setOnTaxCodeSelect` and React prop `onTaxCodeSelect` accept the selected ID and metadata, and allow null when the user clears a selection. Use the ID to classify the product and the Retrieve Tax Code API for tax code details. Use `analyticsName` only for analytics because it can change or be removed. The initial code is optional. The description is visible and the dropdown is enabled by default, with optional settings to hide it or disable the dropdown. [JavaScript and React options](../../raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-11-07.md#L56-L72)

## Related Pages

- [[stripe-tax#Key Concepts]]
- [[source-stripe-api-account-sessions#Session lifecycle]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-12-29|December 29, 2026 · Product tax code selector]]

- [[raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-11-07|Connect embedded Product tax code selector]]
