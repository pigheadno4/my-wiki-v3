---
title: "Adyen Salesforce Composable Storefront payment-method setup"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/plugins/salesforce-commerce-cloud/composable-storefront/set-up-payment-methods"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/plugins/salesforce-commerce-cloud/composable-storefront/set-up-payment-methods/2026-12-27.md"
  - "adyen/docs/plugins/salesforce-commerce-cloud/composable-storefront/set-up-payment-methods/2026-09-15.md"
tags: [adyen, salesforce-commerce-cloud, composable-storefront, payment-methods, express-checkout]
---

## Overview

Adyen’s 2026-12-27 Salesforce Composable Storefront guide covers payment-method setup in the Retail React App. Add methods in Adyen’s Customer Area first. In Salesforce Business Manager, enable AdyenComponent and CREDIT_CARD and assign Adyen_Component to both. Most methods then need no further configuration (lines 23–38). Follow the required go-live checklist before accepting live payments (lines 709–713).

## Key takeaways

Apple Pay requires HTTPS, valid SSL and website URLs in the test Customer Area. Testing excludes http://localhost (lines 49–59). Apple Pay express supports product-detail checkout from v4.2.0. Earlier versions require basket items first (lines 61–65, 138–160). From v4.7.0, merchants using their own certificate for cart or product-detail Apple Pay express must keep credentials server-side and pass onValidateMerchant directly to ApplePayExpress. Omit it for Adyen’s certificate. Live instructions differ by certificate (lines 287–323, 331–351).

Click to Pay requires CSP configuration from v4.1.0 (lines 353–372). Regular-card installments from v4.3.0 require test enablement per merchant account, scheme and country and are limited to BR/BRL, MX/MXN and JP/JPY (lines 391–411). PayPal express from v4.2.0 offers optional order review (lines 482–493, 534–552). Google Pay express from v4.3.0 requires Salesforce shipping methods per market and a storefront locale identifying a Google Pay-supported country (lines 613–620).

> [!warning] Contradiction
> Conflict within the 2026-09-15 guide affected Apple Pay express. The introduction ruled out product-detail display generally (lines 61–63), while the v4.2.0-and-later tab explicitly allowed it (lines 190–194, 257–279). The 2026-10-16 wiki said the tab superseded the restriction (wiki line 20). That was the wiki’s interpretation of the conflicting passages. The 2026-12-27 guide explicitly confines the basket-first condition to versions before v4.2.0 and retains the product-detail inputs and limitations (lines 63–65, 71–75, 138–160).
>
> The 2026-10-16 wiki said the package uses Adyen’s Apple Pay certificate path (wiki line 20). That wording could imply a fixed choice, although the wiki did not explicitly claim exclusivity. The 2026-09-15 guide established support for Adyen’s certificate without establishing exclusivity (lines 40–45, 287–307). The 2026-12-27 guide adds instructions for using a merchant-owned certificate with cart and product-detail Apple Pay express on v4.7.0 or later, including server-side merchant validation and separate go-live guidance (lines 42, 67, 287–323, 331–351). The captures do not establish when the option became available.
>
> Processor setup, Click to Pay, installment restrictions, PayPal express, Google Pay and the required live checklist remain substantively unchanged (2026-09-15 lines 21–36, 309–328, 351–367, 436, 438–449, 490–508, 565–585, 635–652, 664–668 and 2026-12-27 lines 23–38, 353–372, 395–411, 480, 482–493, 534–552, 609–629, 679–696, 709–713). Neither PayPal example defines which address changes trigger acceptance, shipping-cost recalculation or rejection (2026-09-15 lines 451–478 and 2026-12-27 lines 495–522). December adds a navigation reference for payment-method disclaimer messages without imposing a new setup requirement (2026-09-15 lines 654–656 and 2026-12-27 lines 698–701).

## Related

- [[adyen]] · [[adyen-salesforce-commerce-cloud]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Salesforce **Composable Storefront** package guide configures payment methods for the Retail React App and Salesforce Business Manager. It is scoped to the Composable Storefront integration, not an SFRA cartridge. It describes setup and version-qualified UI paths; it does not establish that a method is currently eligible for a merchant or that a payment, order, refund or settlement completed.

### Key takeaways · 2026-09-15

- First add desired methods in Adyen Customer Area, then in Salesforce Business Manager enable `AdyenComponent` and `CREDIT_CARD` under **Merchant tools > Ordering > Payment Methods** and set **Payment Processor** to `Adyen_Component` for both. The guide says most enabled Customer Area methods then appear without extra configuration, while its named methods need additional steps. The page does not specify Business Manager or Customer Area user roles, API credentials or webhook roles; follow the linked installation/account guides for those prerequisites.
- **Go-live gate:** Under `## Next steps`, Adyen marks the Composable Storefront go-live checklist as required and directs merchants to follow it before accepting live payments. This page links to that checklist but does not provide its steps; method setup and checklist navigation do not prove a live payment or order.
- **Apple Pay:** the package uses Adyen's Apple Pay certificate path. Web pages with Apple Pay require HTTPS and a valid SSL certificate; add Apple Pay in the test Customer Area with website URLs, and `http://localhost` cannot be used for testing. Live domain-association-variable instructions differ between package v1.2.0 and v2.0.0+. Apple Pay express is shown on cart/mini-cart in earlier tabs; the earlier blanket product-detail restriction is superseded by a separate **v4.2.0+** tab permitting product-detail launch with `isExpressPdp` and product `id`/`quantity`. That component does not handle product-detail quantity or variant changes. Use the matching version tab, not another tab's code.
- **Click to Pay** starts at package v4.1.0 and needs a Content Security Policy allowing listed Visa/Mastercard domains for script, image, frame and connect sources; merchant display name is optional. This is a browser-resource configuration step, not confirmation of method eligibility or transaction success.
- **Card installments** start at v4.3.0 for regular card payments, not Apple Pay, Google Pay or PayPal express. The test Customer Area must enable each merchant-account/card-scheme/country combination; otherwise `/payments` can reject even a valid storefront value. The guide restricts country/currency combinations to BR/BRL, MX/MXN and JP/JPY with different value rules. The PWA package gates the `installments` field server-side using the country in `locale` and removes it for other countries. The selected count is saved as `c_cardInstallments` on the Salesforce payment instrument after a successful payment and displayed on confirmation when present; configuration alone does not prove that outcome.
- **PayPal express** starts at v4.2.0 for cart or product detail; product detail requires product `id`, `price` and `quantity` to create a temporary basket and cannot handle quantity/variant changes there. An optional review page must retrieve payment data and call `submitPaymentDetails()` on shopper confirmation; the sample callbacks and redirect code are examples, not an order or payment guarantee.
- **Google Pay:** after test Customer Area enablement, the standard flow needs no additional page-specific setup; live setup requires a Google Merchant ID and registered storefront origins. Google Pay express starts at v4.3.0, requires applicable Salesforce shipping methods and a Google Pay-supported country from `locale.id`, and supports cart or product detail with different basket inputs. Its product-detail flow creates a temporary basket and does not handle quantity/variant changes; unsupported browsers/devices silently do not mount the component.

### Detail locators · 2026-09-15

- `## Requirements` / `## Enable Adyen as your payment processor` — Composable integration scope, Customer Area enablement first, Business Manager IDs and processor mapping.
- `## Apple Pay` through `### Go live` — HTTPS/certificate/test-domain conditions; Apple Pay express tabs for v1.2.0, v2.0.0+, v4.0.0+, v4.2.0+; product-detail limit and version-specific domain association.
- `## Click to Pay` — v4.1.0+ and CSP directives/domains.
- `## Credit card installments` — v4.3.0+, Customer Area gate, country/currency/value table, locale-based server filtering, configuration and conditional order-display field.
- `## PayPal express` — v4.2.0+, cart/PDP product inputs and optional review-page handoff.
- `## Google Pay` — standard test/live setup and v4.3.0+ express shipping, locale, basket, browser and product-detail conditions.

- `## Next steps`, lines 664-668 — required Composable Storefront go-live checklist route before accepting live payments; checklist contents are outside this source.

### Related · 2026-09-15

- Company: [[adyen]]
- Salesforce Commerce Cloud integration concept: [[adyen-salesforce-commerce-cloud]]

## Raw Sources

- [[raw/adyen/docs/plugins/salesforce-commerce-cloud/composable-storefront/set-up-payment-methods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/plugins/salesforce-commerce-cloud/composable-storefront/set-up-payment-methods/2026-09-15|2026-09-15 Composable Storefront payment-method setup]]

## Related raw API references

- [[raw/adyen/docs/plugins/salesforce-commerce-cloud/composable-storefront/go-live-checklist/2026-09-15|Composable Storefront go-live checklist (unread navigation)]]
