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
- **Advanced (PaymentIntents)**: most coding, with Appearance API. The May 2026 comparison listed custom payment methods only on the advanced web path. The November comparison says support varies by integration. On December 29, 2026 the matrix lists Checkout only for redirects, and Express Checkout Element only in private preview for payment-form display. Neither route supports Payment Links. See [[source-stripe-payment-method-support#December 29, 2026 · Payment method support|payment method support]] and [[source-stripe-custom-payment-methods#December 29, 2026 · Custom payment methods|the private-preview redirect guide]].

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

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-one-time-vipps-payments-public-preview#December 29, 2026 · Adds one-time Vipps payments|Adds one-time Vipps payments]] — Stripe `2026-12-16.preview` changelog for the one-time Vipps public preview, business eligibility, capture options and separate recurring private preview.
- [[source-stripe-js-payment-methods#December 29, 2026 · Payment Methods|Payment Methods]] — December 2026 Stripe.js browser reference for both `stripe.createPaymentMethod` forms and changes to the documented FPX and iDEAL inputs.

- [[source-stripe-payment-methods#December 29, 2026 · Create a PaymentMethod|Create a PaymentMethod]] — December 2026 Stripe Create a PaymentMethod REST reference covering `vipps` as a type and optional request object, with a `2026-12-16.endive` US bank account example.

- [[source-stripe-payments-gcash#December 29, 2026 · GCash payments|GCash payments]] — December 29, 2026 Stripe guide to the one-time GCash preview for US businesses serving Philippine customers, five-minute app authorization and alternative repayment after a failed refund.
- [[source-stripe-payments-jaywan#December 29, 2026 · Jaywan|Jaywan]] — December 2026 Stripe Jaywan guide covering the UAE online private preview, reuse of existing card integrations, Charge network identification and the exclusion of card-present payments.
- [[source-stripe-payments-swish-set-up-future-payments#December 29, 2026 · Save Swish details for future payments|Save Swish details for future payments]] — December 2026 private preview guide to Swish through Banking Circle, covering customer mandate approval and saving payment details with or without an initial payment for off-session charges.
- [[source-stripe-payments-touch-n-go#December 29, 2026 · Touch 'n Go payments|Touch 'n Go payments]] — December 2026 Stripe Touch 'n Go eWallet preview guide for Malaysian and US Stripe accounts covering waitlist eligibility, MYR checkout, off-session-only mandate setup and asynchronous refund outcomes.
- [[source-stripe-payments-touch-n-go-save-during-payment#December 29, 2026 · Save payment details during a Touch 'n Go payment|Save payment details during a Touch 'n Go payment]] — December 2026 Stripe server-side guide for Accounts v2 and Customers v1 on saving Touch 'n Go details during an MYR payment, separate recurring access and active mandate checks before off-session charges.
- [[source-stripe-payments-touch-n-go-set-up-future-payments#December 29, 2026 · Set up future Touch 'n Go payments|Set up future Touch 'n Go payments]] — December 29, 2026 Stripe server-side Touch 'n Go guide for Accounts v2 and Customers v1 covering separate recurring access beyond preview, off-session SetupIntents and active mandate checks before charging.
- [[source-stripe-payments-truemoney#December 29, 2026 · TrueMoney payments|TrueMoney payments]] — December 29, 2026 Stripe TrueMoney guide for US accounts accepting THB from Thai customers, covering wallet approval, required separate preview access for recurring payments, saved mandates and asynchronous refunds.

- [[source-stripe-payment-method-support#December 29, 2026 · Payment method support|Payment method support]] — December 2026 Stripe payment method matrix for geography, Checkout modes, product and API support, and custom payment form versus redirect integrations.
- [[source-stripe-payment-method-connect-support#December 29, 2026 · Payment method support for Connect platforms and marketplaces|Payment method support for Connect platforms and marketplaces]] — December 2026 Connect guide to Alma onboarding for marketplaces and platforms and MB WAY connected-account requirements for direct and `on_behalf_of` charges.
- [[source-stripe-api-payment-methods-object#December 29, 2026 · The PaymentMethod object|The PaymentMethod object]] — December 2026 PaymentMethod response schema covering type-specific details, Vipps and sandbox `livemode`.
- [[source-stripe-payment-methods-overview#December 29, 2026 · Add payment methods|Add payment methods]] — December 2026 Add payment methods overview covering Dashboard activation, explicit `payment_method_types` and regional preview listings
- [[source-stripe-payment-method-integration-options#December 29, 2026 · Payment method integration options|Payment method integration options]] — December 2026 web integration guide covering Checkout recommendations, custom payment method support across five paths and versioned payment method restrictions
- [[source-stripe-api-payment-methods-list#December 29, 2026 · List PaymentMethods|List PaymentMethods]] — December 2026 List PaymentMethods API for optional Customer or Account scope and type filtering, including `vipps`.

- [[source-stripe-payments-payment-methods-migrate-from-legacy-cards-sources#December 29, 2026 · Migrate a card payments integration from the legacy Cards or Sources APIs|Migrate a card payments integration from the legacy Cards or Sources APIs]] — December 2026 Stripe legacy card migration guide covering PaymentIntent confirmation, event mapping and private-preview conversion of saved Cards and Sources.
- [[source-stripe-payments-unionpay#December 29, 2026 · UnionPay|UnionPay]] — December 2026 Stripe UnionPay guide covering Apple Pay eligibility, payment restrictions and EMV configuration on the web and iOS.
- [[source-stripe-open-banking#December 29, 2026 · Open banking support|Open banking support]] — December 2026 Stripe open banking overview covering PSD2 access roles and EU and UK API documentation for Payments, Issuing and `FinancialAccounts`-based products.

- [[source-stripe-cards#December 29, 2026 · Cards|Cards]] — December 2026 Stripe online card guide covering brand and country restrictions, Jaywan’s UAE private preview and UnionPay through Apple Pay on the web and iOS.
