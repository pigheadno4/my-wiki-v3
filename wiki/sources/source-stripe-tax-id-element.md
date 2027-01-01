---
title: "Stripe Tax ID Element"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/elements/tax-id-element"
raw_files:
  - "stripe-elements-tax-id-element-2026-12-29.md"
  - "stripe-elements-tax-id-element-2026-11-07.md"
  - "stripe-js-custom-checkout-create-tax-id-element-2026-11-07.md"
  - "stripe-tax-id-element-2025.md"
tags: [stripe, elements, tax-id, vat, invoicing, address-element, checkout-sessions, payment-intents, beta]
---

## December 29, 2026 · Tax ID Element

Checkout Sessions integrations must set `tax_id_collection.enabled` to `true` on the server even when the Tax ID Element uses `visibility: 'always'`. For Payment Intents, Stripe shows how to create and mount the Element and requires a `CustomerSession` to save and redisplay the tax ID.

- The Element collects customer business tax IDs for tax calculation and invoice display. An optional business name appears as the customer name on invoices.
- The December guide lists 95 country and region codes across six regions. Default `auto` visibility is limited to supported locations where tax ID collection is common. Stripe checks the customer’s IP address and the country from a shipping or billing Address Element. Without an Address Element, it uses the IP address. `always` displays the Element even where collection is uncommon.
- The Payment Intents example obtains a client secret from a server-created PaymentIntent, initializes `stripe.elements`, creates `taxId` with `visibility: 'always'` and mounts it. The example shows no beta flag and establishes no change in beta requirements.

November 7, 2026 retained the purpose of collecting business tax IDs for invoices and VAT refunds and linked to Checkout Sessions and Payment Intents variants without implementation instructions (lines 5–14). December 29, 2026 retains that purpose and both paths, specifies Checkout Sessions server enablement even with `always`, lists supported locations and explains visibility, then shows Payment Intents setup and the `CustomerSession` condition for saving and redisplaying IDs (lines 5–16, 24–30, 32–151 and 153–187). The expanded capture documents how to integrate the Element without establishing when service behavior changed or whether beta flags remain required.

Evidence — [[raw/stripe-elements-tax-id-element-2026-12-29|Tax ID Element, December 29]] · December 29, 2026 lines 9–16 for API paths and server enablement, 20–26 for demo options, 28–145 for supported regions and address handling, 147–151 for visibility and 153–187 for creation and save/redisplay.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The Tax ID Element is an embeddable UI component for collecting customer business tax IDs for tax calculation and invoice display. The April 21, 2026 capture documents both Checkout Sessions and Payment Intents paths, lists **95 country and region codes** across six sections, and shows separate beta flags in its two examples. The November 7, 2026 same-URL capture is only a variant index. It does not verify current country coverage, beta status, flag requirements, visibility rules, or CustomerSession behavior.

> [!warning] Contradiction: the earlier source summary said "100+ countries" and "currently in beta"; the paired April guide enumerates 95 codes and shows beta flags only in dated examples. The November index does not resolve current coverage or beta status.

## April 21 Guide: Visibility and Tax ID Collection

The captured guide describes `auto` visibility as the default: the element appears where tax ID collection is common. It uses country from an Address Element in shipping or billing mode, and falls back to customer IP address when that element is absent. The guide says `always` displays the element even where collection is uncommon. With Address Element, tax ID type and format adapt to the customer's address. These are descriptions from the April guide; the November variant bodies were not captured.

The guide's demo also lets a user change theme and desktop or mobile parent width, choose a customer location, and enable optional business-name collection. It says the collected business name appears as the customer name on invoices. The element collects information; this capture does not demonstrate a completed tax calculation or VAT refund.

## April 21 Guide: API Path Examples

The Checkout Sessions embedded-components example initializes Stripe with `betas: ["custom_checkout_tax_id_1"]`, initializes the Checkout Elements SDK with a client secret, creates a Tax ID Element with `visibility: "always"`, and mounts it. The Payment Intents Elements example instead uses `betas: ["elements_tax_id_1"]`, creates an Elements instance with a PaymentIntent client secret, then creates and mounts `taxId`. The beta flags are **shown in those April examples**; this same-URL November index does not establish whether they remain required.

For the Payment Intents path, the April guide says a `CustomerSession` must be created **to save and redisplay the tax ID**. This is a conditional save/redisplay statement for that path, not a prerequisite to every Tax ID Element use; its current behavior is unverified here. Full examples and their client/server placement are at old raw:152-236.

- [[source-stripe-api-customer-sessions-create#October 2025 preview Customer Session Tax ID Element]] — 2025-10-29.preview reference. Dated Customer Session tax_id_element component request and readback.

- [[source-stripe-js-custom-checkout-update-business-name]] — November 2026 Stripe guide — Update the Customer's business name.

- [[raw/stripe-js-elements-object-get-tax-id-element-2026-11-07]] — November 2026 raw reference — Retrieve a Tax ID Element.

- [[raw/stripe-js-react-stripe-js-elements-tax-id-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — tax id element.

## November 2026 Checkout Tax ID Element options

The November 7 method capture covers `checkout.createTaxIdElement(options?: object)` on the [[source-stripe-js-custom-checkout|Checkout Elements SDK]]. The earlier sections retain the April guide's general visibility examples and separate Payment Intents path. The product variant index, November browser method, and [[stripe-checkout#Stripe.js 10.2.0 Checkout Elements Actions|10.2.0 package action declarations]] document different surfaces.

- **Visibility.** Default `auto` is country-gated. `always` displays the Element and `never` hides it. With `name_collection.business.enabled: true` and `visibility: 'auto'`, the Element appears irrespective of country, showing only the business-name field in countries without tax ID collection (2026-11-07 factory raw lines 13–18).
- **Collection and validation.** `fields.businessName` defaults to `auto`. When business name collection is enabled on the Session, `fields.businessName: 'never'` signals that the integration provides the value through its own input and `updateBusinessName()`. If Session business-name collection is enabled and `name_collection.business.optional` is false, the SDK forces `validation.businessName.required` to `always`. Tax ID requiredness is configured separately and defaults to `auto` (factory raw lines 19–42). See [[source-stripe-js-custom-checkout-update-business-name|the updateBusinessName action]] for the `confirm()` `IntegrationError` when the mounted Tax ID Element already shows the business-name field.
- **Verification.** `verification.taxId.mode` defaults to `never`. `if_supported` enables real-time checks for supported tax ID types and requires Tax Complete or Tax Custom. The Element emits `loaderror` if the account is ineligible (factory raw lines 43–51).

- [[raw/stripe-js-react-stripe-js-checkout-tax-id-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — tax id element.

## Listed Regions in the April 21 Capture

The old guide lists 95 country and region codes: North America 6, South America 5, Europe 44, Asia 19, Oceania 2, and Africa 19. This is a count of the **April list**, not a guarantee of today's coverage. Consult the raw list for exact codes and country-specific tax ID formats.

| Region | Codes listed in April | Examples |
| --- | ---: | --- |
| North America | 6 | AW, BB, BS, CA, CR, MX |
| South America | 5 | CL, EC, PE, SR, UY |
| Europe | 44 | AT, DE, FR, GB, CH, NO, RU, UA |
| Asia | 19 | AE, IN, KR, SA, SG, TH, TR, TW |
| Oceania | 2 | AU, NZ |
| Africa | 19 | AO, EG, KE, MA, NG, ZA, ZM, ZW |

## Related Pages

- [[stripe-tax-id-element]] — concept route
- [[stripe-address-element]] — related address input
- [[stripe-tax]] — tax concepts
- [[stripe-elements]] — Elements framework
- [[stripe]] — provider

## Related raw API references

- [[stripe-elements-tax-id-element-2026-11-07]] — November 7 same-URL variant index linking Checkout Sessions embedded-components and Payment Intents elements; linked bodies are not part of this capture

- [[raw/stripe-js-elements-object-create-tax-id-element-2026-11-07]] — November 2026 raw reference — Create a Tax ID Element.

## Raw Sources

- [[raw/stripe-elements-tax-id-element-2026-12-29|December 29, 2026 · Tax ID Element]]

- [[raw/stripe-elements-tax-id-element-2026-11-07|Previous capture for comparison]]

- [[raw/stripe-js-custom-checkout-create-tax-id-element-2026-11-07|Checkout Tax ID Element factory (2026-11-07)]]
- [[stripe-tax-id-element-2025]] — April 21 captured guide with region list and both API-path examples
