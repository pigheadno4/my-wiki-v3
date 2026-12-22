---
title: "Stripe: Supported Payment Methods"
type: concept
category: technology
tags: [stripe, payment-methods, cards, bank-debits, bank-redirects, bnpl, wallets, vouchers]
---

## Definition

The May 1, 2026 overview groups eight payment method families. The November 7, 2026 overview lists ten, with separate stablecoin and closed-loop gift card families. The regional tables describe common use, and each method has its own eligibility and integration requirements. Adding another method in the same family usually needs minimal changes. See [[source-stripe-payment-methods-overview]].

## May 2026 family examples

The regional examples below preserve the May 1, 2026 classification. See [[source-stripe-payment-methods-overview]] for November's family placement, dated preview labels and common-use tables.

### Cards

Global: Visa, Mastercard, American Express, Diners. US/CA: Discover, Interac (in-person only). Europe: Cartes Bancaires. APAC: eftpos (AU), JCB, China Union Pay, South Korean cards.

### Bank Debits

Direct bank account debits — lower fees than cards.

- US/CA: ACH Direct Debit, Instant Bank Payments (Link), Canadian PADs
- EU: Bacs Direct Debit (UK), SEPA Direct Debit
- APAC: AU BECS Direct Debit, NZ BECS Direct Debit

### Bank Redirects

Secure online bank payment flows — popular in EU and Asia.

- EU: Bancontact, BLIK, EPS, iDEAL/Wero, P24, TWINT
- APAC: FPX (MY), PayNow (SG), UPI (IN)

### Bank Transfers

Bank transfers are common for large business payments and for consumers in certain countries. The May overview describes sending funds directly to the merchant's bank account. The November overview says the merchant gives the payer a virtual account number, the payer pushes funds, and Stripe reconciles using the virtual number without exposing the merchant's account details. See [[source-stripe-payment-methods-overview]].

- USD Bank Transfer, SEPA Bank Transfer, UK Bank Transfer, Japan Furikomi, Mexico Bank Transfer

### Buy Now Pay Later (BNPL)

Merchant paid upfront; customer pays in installments.

| Method | Regions |
| --- | --- |
| Affirm | US/CA |
| Afterpay / Clearpay | US/CA, EU, APAC |
| Klarna | US/CA, EU, APAC |
| Meses sin intereses | Mexico |
| Zip | US, APAC (AU) |

### Real-Time Payments

Instant account-to-account transfers via intermediary.

- EU: Swish (invite only, SE)
- APAC: PayTo (AU), PayNow (SG), PromptPay (TH)
- LATAM: Pix (BR)

### Vouchers

Digital voucher → customer pays in-person at local stores.

- EU: Multibanco (PT)
- Asia: Konbini (JP)
- LATAM: OXXO (MX), Boleto (BR)

### Wallets

Fast checkout with saved cards or stored balances.

- **Global**: Apple Pay (not India), Google Pay (not India), Link, Stablecoins/crypto
- **US**: Cash App Pay. The May 8 and November 7, 2026 Stripe Secure Remote Commerce guides describe US-only availability for Stripe SRC. See [[source-stripe-secure-remote-commerce]].
- **EU**: PayPal, MobilePay, Revolut Pay, Satispay
- **APAC**: Alipay, WeChat Pay, GrabPay, Kakao Pay, Naver Pay, Samsung Pay, PayCo

## Integration Options

5 paths from no-code to advanced (see [[source-stripe-payment-method-integration-options]]):

- **Payment Links / Hosted Checkout / Embedded**: Checkout Sessions API; limited UI customization
- **Elements + Checkout Sessions**: more coding; Appearance API
- **Advanced (PaymentIntents)**: most coding, with Appearance API. The May 2026 comparison listed custom payment methods only on the advanced web path. The November comparison says support varies by integration. The separate product guide lists Checkout support, Express Checkout Element private preview and Payment Links unsupported. See [[source-stripe-custom-payment-methods]].

**Dynamic payment methods.** In the November 2026 overview, merchants using dynamic Checkout, Payment Element, Payment Links or hosted invoices can enable most methods in the Dashboard without code changes. Stripe displays eligible methods, and individual methods can have additional prerequisites. An integration that explicitly lists `payment_method_types` must change its code to add a method.

The May 2026 comparison described “40+” dynamically displayed methods and used writable `payment_method_types` in its manual examples. The November guide uses the `allowed_payment_method_types` request allowlist for Checkout Session and PaymentIntent creation and returns eligible types in the computed `payment_method_types` response. See [[source-stripe-payment-method-integration-options]] for earlier GA Checkout, Dahlia Intent and Endive endpoint conditions.

Some wallets, such as Apple Pay, require domain registration for Elements or embedded Checkout. See [[source-stripe-pmd-registration]].

See [[stripe-dynamic-payment-methods]] for the AI-driven dynamic selection system.

## Sources

- [[source-stripe-payments-payment-methods-migrate-from-legacy-cards-sources]] — November 2026 legacy card migration guide covering the transition to PaymentIntents and PaymentMethods, mixed billing defaults, Connect cloning and private-preview Card migration.

> [!warning] Contradiction
> The migration guide required explicit selection of the default source despite the PaymentIntent Create API fallback. Its general Customer attachment rule was qualified by automatic attachment and a one-off payment example. See [[source-stripe-payments-payment-methods-migrate-from-legacy-cards-sources]].

- [[source-stripe-payments-unionpay]] — November 2026 UnionPay guide covering Apple Pay on the web, eligible Stripe account locations, managed and custom wallet requests, and the setup-only exclusion.

> [!warning] Contradiction
> The November 7 guide qualifies automatic handling. Stripe stores and returns a TLID when Mastercard supplies it. The automatic merchant-initiated transmission guidance covers cards originally saved on Stripe. See [[source-stripe-mastercard-tlid]].


- [[source-stripe-open-banking]] — Related navigation — November 2026 open banking overview covering PSD2 account access, AISP and PISP permissions, and regional API documentation for Payments, Issuing and FinancialAccounts-based products.
- [[source-stripe-payments-aeon-pay]] — November 7, 2026 early-access guide for AEON Pay, a digital wallet in Japan, covering eligibility review and conditional waitlisting.
- [[source-stripe-payments-au-pay]] — November 7, 2026 overview of Japan’s au PAY digital wallet and Stripe’s eligibility-based early-access waitlist.
- [[source-stripe-mastercard-tlid]] — November 2026 Mastercard TLID guide covering processor deadlines, Charge retrieval and automatic MIT transmission for cards originally saved on Stripe. Users might need to supply TLIDs that Stripe lacks.


- [[source-stripe-payment-methods-overview]] — May and November payment method families, regional use and dated Dashboard activation, with exact eligibility routed to method guides
- [[source-stripe-payment-methods]] — April and November Payment Methods API guides on PaymentMethod roles, customer actions, immediate versus delayed outcomes, and verified webhook handling
- [[source-stripe-payment-method-integration-options]] — Dated web comparison, Dashboard and code boundaries, versioned allowlists, compatibility, order and wallet registration
- [[source-stripe-automatic-payment-methods]] — Aug 2023 API change: omit payment_method_types → Dashboard methods; allow_redirects: never option; Elements migration
- [[source-stripe-legacy-apis]] — Dedicated April and November 2026 Sources notices and historical payment mechanics. The separate paired transition guides cover April local-method migration and November’s planned Sources card and legacy Cards cutoff. See the distinct detailed legacy card migration for that procedure.
- [[source-stripe-cards]] — May and November 2026 cards guide: account-country and customer-country brand matrix, conditional SCA/3DS, EU co-badged choice, and November's qualified UnionPay Apple Pay on the web, eftpos Apple Pay in AUD without manual capture, and Payment Element brand/funding filter
- [[source-stripe-how-cards-work]] — How cards work: 4-step flow, manual update limits, change default payment method, automatic card updates + fingerprint change
- [[source-stripe-card-product-codes]] — Earlier Visa and Mastercard `brand_product` reference tables and test cards.
- [[source-stripe-bank-debits]] — Bank debits: 6 methods (ACH/Bacs/AU-BECS/NZ-BECS/ACSS/SEPA), API enums, product/API support matrices, caveats
- [[source-stripe-ach-direct-debit]] — ACH Direct Debit: T+4/T+2 settlement, mandates, disputes (final), blocked accounts, 180-day refunds, Connect cloning
- [[source-stripe-secure-remote-commerce]] — May and November 2026 US-only Stripe SRC guide, Masterpass onboarding limits and a dated Confirm example with type `card` and nested `card.masterpass` data.
- [[source-stripe-payment-method-support]] — May and November 2026 matrices for geography and currency, product and Checkout modes, and Intent, capture, saving and redirect support. Compare method-specific qualifications and documented disagreements.
- [[source-stripe-payment-method-connect-support]] — May and November 2026 Connect reference for method-specific activation, charge types, descriptors and mandates. See dated BLIK, SEPA, ACH and PayPal qualifications.

- [[source-stripe-legacy-apis#Legacy Cards API expiry event|Legacy Cards API expiry event]] — November 2026 Cards API reference for the Card/Source scope of `customer.source.expiring`.
- [[source-stripe-legacy-apis#Create a legacy card and choose the default|Create a legacy card]] — November 2026 deprecated Cards API reference for its owner and default-card rules.
- [[source-stripe-legacy-apis#Delete a legacy card and update the default|Delete a legacy card]] — November 2026 Cards API reference for Customer and Recipient defaults after deleting a Card.
- [[source-stripe-legacy-apis#List a Customer's legacy cards|List a Customer's legacy cards]] — November 2026 API reference for paginated legacy Card inventory beyond the Customer preview.
- [[source-stripe-api-cards-object|Card object]] — November 2026 API object reference for legacy Card ownership, fingerprints and saved-checkout display.

- [[source-stripe-payment-methods#PaymentMethod REST routes and events]] — November 2026 family map for direct and Customer-scoped operations and PaymentMethod events.
- [[source-stripe-payment-methods#Create a PaymentMethod directly]] — November 2026 direct creation API, card-data and redisplay conditions, and custom-method scope.
- [[source-stripe-api-payment-methods-list]] — November 2026 List API for optional Customer or Account filters, redisplay and type scope.
- [[source-stripe-api-payment-methods-object]] — November 2026 API object schema for type-specific fields, Customer identity and redisplay.
- [[source-stripe-payment-methods#Retrieve an account-scoped PaymentMethod]] — November 2026 Retrieve API and its separate Customer route.

- [[source-stripe-legacy-apis#November 2026 Attach a Source API]] — Legacy Source attachment eligibility and Customer scope.
- [[source-stripe-legacy-apis#November 2026 Create a Source API]] — Legacy creation inputs, flow-specific requirements and cloning exception.
- [[source-stripe-legacy-apis#November 2026 Detach a Source API]] — Legacy detachment and transition to `consumed`.
- [[source-stripe-legacy-apis#November 2026 Source Object]] — Legacy Source lifecycle, Charge eligibility and object fields.
- [[source-stripe-legacy-apis#November 2026 Retrieve a Source API]] — Legacy Source retrieval and publishable-key client-secret requirement.
- [[source-stripe-legacy-apis#November 2026 Update a Source API]] — Legacy partial updates and the transactional-credit order prerequisite.

- [[source-stripe-card-product-codes#November 2026 card product codes]] — Card Product Codes.

- [[source-stripe-api-payment-methods-object#August 2023 platform-scoped bank PaymentMethod fingerprints|August 2023 platform-scoped bank PaymentMethod fingerprints]] — Dated platform-viewer fingerprint rendering for five bank PaymentMethod types.

- [[source-stripe-api-mandates-object#August 2025 preview Mandates List and latest active mandate|August 2025 preview Mandates List and latest active mandate]] — August 2025 preview changelog for listing attached mandates and reading the latest active mandate on a PaymentMethod.
- [[source-stripe-api-charges-object#August 2025 Basil Charge payment-method transaction IDs|August 2025 Basil Charge payment-method transaction IDs]] — The August 27, 2025 Basil note maps the payment-method `transaction_id` on Charge to ten response branches for matching identifiers customers might provide.

- [[source-stripe-api-payment-methods-object#January 2026 preview Stripe Balance PaymentMethod source type|January 2026 preview Stripe Balance PaymentMethod source type]] — January 2026 preview Stripe balance creation input removal and nullable `source_type` response fields.

