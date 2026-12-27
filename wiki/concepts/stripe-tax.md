---
title: "Stripe Tax"
type: concept
category: technology
tags: [stripe, tax, automatic-tax, stripe-tax, tax-codes, tax-behavior, checkout, invoicing, accounts-v2, manual-tax-rates, tax-rates-api]
---

## Stripe Tax

Stripe's automated tax calculation and collection product. Handles sales tax, VAT, and GST across 50+ countries. Integrates natively with Checkout, Payment Intents, Invoicing, and Subscriptions.

## How It Works

- **Enable**: `automatic_tax: { enabled: true }` on a Checkout Session, Invoice, or Payment Intent

> [!warning] Contradiction
> The concept’s PaymentIntent automatic_tax enablement claim is unsupported by this guide, which documents a separate Tax API calculation and simplified or custom transaction handling. See [[source-stripe-tax-payment-intent]].

- **Location**: Stripe uses the customer's address to determine applicable tax jurisdiction
  - Priority: shipping address > billing address (fallback)

> [!warning] Contradiction
> The general shipping-to-billing fallback omits the Customer v1 invalid-address stopping condition and does not describe the separate Checkout, Payment Links and Tax API rules. See [[source-stripe-tax-customer-locations]].


  For a performance venue, the November Tax Location object describes sourcing tax from the performance or event location. See [[source-stripe-api-tax-location-object]] and the [[source-stripe-api-tax-calculations-line-items-object|Calculation Line Item object]] for the separately documented conditions.

- **Rates**: Stripe maintains and updates tax rates; no manual rate management needed
- **Tax codes**: product/price-level `tax_code` field categorizes goods/services for correct rates; defaults to Tax Settings dashboard default if unset
- **Tax behavior**: `inclusive` (price includes tax) or `exclusive` (tax added on top)

A Tax Registration records regional registration in Stripe for automatic tax collection. Creating it does not register the business with the relevant tax authorities.

`tax.settings.status` describes whether configuration is sufficient for calculation. `pending` means a setting is missing and calculations fail until intervention. `active` alone does not establish readiness to collect tax.

- [[source-stripe-api-customers-update#October 2024 Acacia automatic tax location validation|October 2024 Acacia automatic tax location validation]] — 2024-10-28.acacia changelog for automatic Customer Update validation and the separate Create-time option.

- [[source-stripe-billing-taxes-collect#April 2025 preview automatic tax providers|April 2025 preview automatic tax providers]] — See the April 2025 preview automatic tax providers for the application setup order and the object fields that reported the provider.

- [[source-stripe-invoicing-taxes]] — November 2026 invoice-tax guide for finalization-time rates, automatic tax setup and filing-currency PDF display.

## Checkout Integration

- **New customers**: Checkout auto-creates customer + saves collected address; no extra config needed

> [!warning] Contradiction
> The concept describes automatic new customer creation without configuration, while the November Checkout page guide specifies customer_creation=always to create the customer record with collected addresses. See [[source-stripe-tax-checkout-page]].

- **Existing customers — use saved address**: verify address validity first
  - Accounts v2: check `automatic_indirect_tax.status = 'active'`
  - Customers v1: check `tax.automatic_tax = 'supported'` or `'not_collecting'`
- **Existing customers — use checkout-entered address**: `customer_update.shipping: 'auto'` or `customer_update.address: 'auto'` to propagate address to customer record
- **Wallet constraints**: Google Pay requires shipping address collection or existing customer with saved shipping; Apple Pay requires browser with Apple Pay v12+
- **Result**: `total_details.amount_tax` on Checkout Session

- [[source-stripe-checkout-collect-taxes#September 2024 Acacia required Tax IDs|September 2024 Acacia required Tax IDs]] — Dated supported-country condition for required Tax ID collection on Checkout Sessions and ordinary Payment Links.

## Accounts v2 vs Customers v1

Stripe Tax supports both the newer Accounts v2 API (GA for Connect, public preview for others) and the legacy Customers v1 API:

| | Accounts v2 | Customers v1 |
| --- | --- | --- |
| Session param | `customer_account` | `customer` |
| Validate address | `automatic_indirect_tax.status = 'active'` | `tax.automatic_tax = 'supported'/'not_collecting'` |
| Recommended | Yes (for new integrations) | Legacy |

- [[source-stripe-api-v2-core-accounts-update#October 2025 preview Stripe Tax payment method location|October 2025 preview Stripe Tax payment method location]] — October 2025 preview `location_source` enum addition and default PaymentMethod priority for Accounts v2 tax location.
- [[source-stripe-api-customers-object#October 2025 preview Customer tax location provider|October 2025 preview Customer tax location provider]] — October 2025 preview Customer v1 response field that identifies the provider used to resolve a tax location.

- [[source-stripe-invoicing-taxes]] — November 2026 invoice-tax guide with distinct Accounts v2 and Customers v1 location setup.

## Key Concepts

- **Tax codes**: categorize products for correct tax treatment (e.g., `txcd_92010001` = Shipping, `txcd_00000000` = Nontaxable); set on Product or inline `price_data.product_data`
- **Tax behavior**: `exclusive` = tax added on top of price; `inclusive` = tax embedded in price
- **Stripe-managed rates**: Stripe maintains rate database across jurisdictions; no manual updates required

- [[source-stripe-api-tax-registrations]] — Tax Registrations API family and operation map.

- [[source-stripe-api-tax-registrations-create]] — Create a Tax Registration through the dated endpoint.

- [[source-stripe-api-tax-registrations-object]] — Tax Registration object and status fields.

- [[source-stripe-api-tax-registrations-update]] — Update a Tax Registration through the dated endpoint.

- [[source-stripe-api-tax-settings-object]] — Stripe Tax Settings object and its defaults.

- [[source-stripe-api-tax-settings]] — Tax Settings API family, independent operation map and event context.

- [[source-stripe-api-tax-settings-update]] — Update Tax Settings and consult the separately documented Checkout defaults.

- [[source-stripe-api-tax-codes-list|November 2026 List Tax Codes API]] — pagination and code-specific performance location examples.
- [[source-stripe-api-tax-codes-object|November 2026 Tax Code object]] — classification fields and the nullable location requirements object.

- [[source-stripe-api-tax-ids]] — Tax IDs API family. Billing Customer Tax IDs covers verification and owner-specific examples separately.

- [[raw/stripe-api-tax-codes-retrieve-2026-11-07]] — Retrieve a Tax Code by ID. The With requirements response is an example.

- [[raw/stripe-api-tax-codes-2026-11-07]] — Tax Codes family and List, Retrieve, and object lookups.

- [[source-stripe-api-tax-settings-object#September 2025 Clover default Tax calculation provider|September 2025 Clover default Tax calculation provider]] — The September 30, 2025 Clover note adds the account-default tax calculation provider field on the Tax Settings object.

- [[source-stripe-api-tax-registrations-create#July 2026 Dahlia US parking Tax Registration types|July 2026 Dahlia US parking Tax Registration types]] — Dated US parking and mass-transit parking Tax Registration Create and readback, with type-specific FIPS jurisdiction input.

- [[source-stripe-connect-supported-embedded-components-product-tax-code-selector#November 2026 Connect embedded product tax code selector]] — Embedded product tax code selector, initialization and reporting scope.

- [[source-stripe-connect-supported-embedded-components-tax-threshold-monitoring#November 2026 Connect embedded tax threshold monitoring]] — Embedded tax threshold monitoring, permission and separate Tax coverage.

## Metronome invoice integration

Avalara AvaTax is a separate tax engine for Metronome-created Stripe invoices. It runs through Stripe's third-party tax-app framework, uses `invoiceitem.metadata.TaxCode`, and requires the invoice to remain in draft while Avalara calculates tax. Stripe's **Use automatic tax** setting is enabled for that framework, but this wording does not make Avalara a Stripe Tax calculation. The native Stripe Tax setup instead maps a Stripe product ID and derives classification from that Stripe product's tax code.

For Metronome-created Stripe invoices, Stripe Tax calculates and applies tax when the Stripe invoice is finalized. The integration requires Stripe Tax activation and registration, a linked Stripe customer with an address and Taxable status, and a mapped Stripe product with the appropriate tax code.

Metronome stores the Stripe product ID in `stripe_product_id` and maps it to `invoiceitem.price.product`. Multiple Metronome products can reuse one Stripe product when they share a tax code, so the custom field must not enforce uniqueness. Threshold and one-off payment-gated flows require explicit Stripe tax settings rather than account-level enablement alone.

## Anrok compliance-only coexistence

A Metronome integration guide documents a separate mode in which Stripe Tax performs the tax calculation while Anrok picks up Stripe transaction data for compliance, filing, and reporting. This differs from selecting Anrok as Stripe's third-party automatic-tax calculation provider. The guide does not establish that both engines calculate one invoice, nor does it define transaction-transfer timing, completeness, reconciliation, corrections, filing cadence, remittance, or failure handling.

## Payment Intents: Full Tax API

The April 2026 guide uses the standalone custom Tax API for this Calculate, Record and Reverse workflow. The November PaymentIntent Tax Association references below cover a separate lookup and linkage workflow.

For maximum control — especially line-item level reversals:

```js
// 1. Calculate
const calc = await stripe.tax.calculations.create({
  currency: 'usd',
  line_items: [{ amount: 1000, reference: 'L1', tax_code: 'txcd_99999999' }],
  customer_details: { address: { ... }, address_source: 'shipping' },
  shipping_cost: { amount: 500 },
});

// 2. Take payment, then record transaction
await stripe.tax.transactions.createFromCalculation({
  calculation: calc.id, reference: 'order_123',
});

// 3. Reversal (full or partial)
await stripe.tax.transactions.createReversal({
  original_transaction: 'tax_txn_...', reference: 'refund_123',
  mode: 'full', // or 'partial' for line-item level
});
```

**Choose PI Tax API over `automatic_tax`** when: you need line-item level reversals, work with multiple payment processors, or need full control over recording timing. See [[source-stripe-checkout-collect-taxes#Choose PI Tax Integration]] for the April 2026 guide’s separate custom Tax API decision and PaymentIntent attachment context.

Supports: IP-based initial estimate, quantity-based exemptions (e.g. NY clothing), EU inclusive pricing, ship-from address (beta for Illinois-origin rules).


- [[source-stripe-api-tax-calculations-create]] — Create API, customer input alternatives, item limits and tax date caveats.
- [[source-stripe-api-tax-calculations-object]] — Calculation totals, expiry, and line-item expansion.
- [[source-stripe-checkout-collect-taxes#November 2026 Create Tax Transaction from Calculation API]] — Recording API, unique references and liability posting time.
- [[source-stripe-api-tax-transactions-create-reversal]] — Tax Transaction reversal API, full and partial inputs and response fixture qualification.
- [[source-stripe-api-tax-transactions-line-items-object|Tax Transaction line item fields]] covers tax-inclusive and exclusive amounts, and reversal line quantity and details.
- [[source-stripe-api-tax-transactions-object|Tax Transaction object]] explains the liability timestamp and tax-rule date, line-item expansion, and the sale and reversal types.

- [[raw/stripe-api-tax-calculations-2026-11-07]] — Tax Calculations v1 operation map for Calculate, Retrieve and List lines.

- [[raw/stripe-api-tax-location-2026-11-07]] — Tax Locations operation map for creating, retrieving and listing performance venues.

- [[raw/stripe-api-tax-transactions-retrieve-2026-11-07]] — Retrieve a recorded Tax Transaction by ID. List its transaction line items through the separate operation.

- [[source-stripe-api-tax-calculations-line-items-object]] — Tax Calculation Line Item object, distinct from a recorded Tax Transaction Line Item.

### PaymentIntent Tax Association (November 2026)

The November API exposes the Tax Association linked to a PaymentIntent. Use the exact object and Find references for the associated Calculation and transaction-attempt scope.

- [[source-stripe-api-tax-associations-object]] — November 2026 Tax Association, linking the tracked PaymentIntent, its calculation and transaction attempts.

- [[raw/stripe-api-tax-associations-2026-11-07]] — Tax Associations family map for PaymentIntent tax integration.

- [[source-stripe-api-tax-associations-find]] — Find a Tax Association through the dated lookup endpoint.

- [[source-stripe-api-tax-associations-object#May 2025 preview Tax Association transaction attempts|May 2025 preview Tax Association transaction attempts]] — See the May 2025 preview Tax Association transaction attempts for the historical object-field replacement behind the separately documented November lookup.

- [[source-stripe-checkout-collect-taxes#November 2025 Clover automatic PaymentIntent tax commitment|November 2025 Clover automatic PaymentIntent tax commitment]] — The dated Clover release documents automatic commitment at capture for integrated Stripe Tax and the association lookup route.
- [[source-stripe-api-tax-associations-object#November 2025 preview Tax Association transaction attempt presence|November 2025 preview Tax Association transaction attempt presence]] — The dated preview makes the returned attempts field always present. Its list contents and the outcome of any attempt remain separate.

## Checkout Sessions: Display Tax Amounts

```js
// React: from checkoutState.checkout.total
checkout.total.taxExclusive.amount  // or taxInclusive — match your tax_behavior
checkout.total.subtotal.amount
checkout.total.total.amount

// HTML+JS: from session.total on 'change' event
session.total.taxExclusive.amount
```

## Manual Tax Rates (Legacy Alternative)

Use `stripe.taxRates.create()` when you need hard-coded rates instead of automatic calculation. **Stripe Tax is recommended** for most integrations.

- **TaxRate object**: `display_name`, `inclusive`, `percentage` (required); `country`, `state`, `jurisdiction` (optional); `percentage`/`country`/`state` are **immutable** — archive + create new to change

  The April 2026 Checkout guide calls `percentage`, `country`, and `state` immutable. The November Update reference lists optional `country` and `state`, omits `percentage`, and illustrates only changing `active`. Country and state mutability remains unresolved. See [[source-stripe-checkout-manual-tax-rates#November 2026 Update Tax Rate API|the dated authorities and archive effects]].

- **Fixed rates**: `line_items.tax_rates` (payment) or `subscription_data.default_tax_rates` (subscription)
- **Dynamic rates**: `line_items.dynamic_tax_rates` — Stripe matches customer shipping/billing address to rate; 30 supported countries (EU + AU + US); billing address auto-collected
- `tax_rates` and `dynamic_tax_rates` are **mutually exclusive** per line item
- Apple Pay + Google Pay disabled with dynamic rates unless `shipping_address_collection` is set
- **Tax reporting**: Dashboard exports; payment mode needs 2 exports (line item + totals); subscription mode uses Stripe Billing exports

- [[source-stripe-checkout-manual-tax-rates#November 2026 Create Tax Rate API]] — required creation fields, invoice-visible jurisdiction label, and inactive-rate scope.
- [[source-stripe-api-tax-rates-object|November 2026 Tax Rate object]] — automatic tax rate fields, manual jurisdiction scope, and archived-rate behavior.

- [[source-stripe-invoicing-taxes-tax-rates]] — November 2026 Invoicing guide for manual rates on draft invoice lines and invoice defaults.

## Sources

- [[source-stripe-tax-payment-links]] — November 2026 Payment Links guide to automatic tax setup, country-dependent tax ID requirements and Dashboard verification visibility.
- [[source-stripe-tax-physical-goods]] — November 2026 physical goods guide covering pickup eligibility, shipping origins, retail delivery fees and cross-border tax registrations.

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-tax-physical-goods|physical goods guide]] used **less than 150 EUR** for IOSS (L43). The [[source-stripe-tax-registering|registration guide]] (L228) and [[source-stripe-tax-supported-countries-european-union|EU guide]] (L66, L82, L141) included consignments worth **exactly 150 EUR**. The captures disagree at the boundary.

> [!warning] Contradiction
> The general customer-address priority overlooks eligible in-store and pickup sales that could use the store performance location. In-person purchases shipped to the customer used the ship-to address (L25–27). See [[source-stripe-tax-physical-goods]].

- [[source-stripe-tax-products-prices-tax-codes-tax-behavior]] — November 2026 guide to product and shipping tax code presets, currency-specific Price behavior, reverse-charge pricing and itemized exports.

> [!warning] Contradiction
> The concept describes tax_code as a Product or Price field. The guide documented it on Products or inline product_data and assigned tax_behavior to Prices (L27, L74–81, L107–110, L115–125). See [[source-stripe-tax-products-prices-tax-codes-tax-behavior]].

- [[source-stripe-tax-registering]] — November 2026 sales tax, VAT and GST registration guide covering assistance eligibility, collection schedules, Dashboard location statuses and regional registration types.

> [!warning] Contradiction
> The registration guide referred to deleting and re-adding an active registration (L69), while the Tax Registrations Update API entry described deletion as prohibited. The guide documented expiration and a new registration for temporary stops (L54–67). See [[source-stripe-tax-registering]].

- [[source-stripe-tax-remittance]] — November 2026 remittance guide covering collected tax, ordinary payouts, filing payment methods and the limited US tax account private preview.
- [[source-stripe-tax-reports]] — November 2026 Tax reporting guide covering CSV reconciliation, US and Canadian location reports, refund periods and changes to reported tax balances.
- [[source-stripe-tax-reports-choosing-a-report]] — November 2026 guide to choosing Stripe Tax reports for filing, audits and multichannel reconciliation, including location report exclusions.
- [[source-stripe-tax-reports-tax-amounts]] — November 2026 Stripe Tax reporting guide to payment collection status, filing liability, estimated tax due and remittance.
- [[source-stripe-tax-set-up]] — November 2026 setup guide covering configuration defaults, registration requirements, Dashboard and API activation, filing options and shutdown.

> [!warning] Contradiction
> The concept’s PaymentIntent automatic_tax instruction conflicts with the setup guide’s separate Tax API calculation and recording workflow for custom PaymentIntents (L81–83). See [[source-stripe-tax-set-up]].

- [[source-stripe-tax-ship-from-address]] — November 2026 standalone Tax API guide to ship-from address requirements, jurisdiction-specific origin selection, IOSS and transaction splitting.

> [!warning] Contradiction
> The concept’s Illinois-origin beta description conflicts with the November guide’s standalone Tax API scope and documented US state rules. The guide offered preview requests for other integrations. See [[source-stripe-tax-ship-from-address]].

- [[source-stripe-tax-standalone-tax-api]] — November 2026 standalone Tax APIs guide for PaymentIntents and off-Stripe payments, covering calculation input precedence, reverse charges, retail delivery fees and tax code error recovery.

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-tax-standalone-tax-api|standalone Tax API example]] used Naperville, Illinois as the origin for a Florida business shipping to Springfield, Illinois (L222–243). For a Florida head office, the [[source-stripe-tax-ship-from-address|ship-from guide]] would default to the head office because its US exceptions did not list Illinois (L79–88). The sourcing conflict remains unresolved.

> [!warning] Contradiction
> The Illinois example reported exclusive tax but marked it inclusive in the breakdown (L230, L248–255). The Colorado example changed shipping from 400 in the request to zero in the response (L306, L319–323). Both discrepancies remain unresolved. See [[source-stripe-tax-standalone-tax-api]].

- [[source-stripe-tax-subscription-schedules-automatic-tax-default]] — November 2026 private-preview guide to subscription schedule tax defaults, phase compatibility checks, downstream inheritance and enablement diagnostics.
- [[source-stripe-billing-taxes-collect#November 2026 · tax/subscriptions]] — November 2026 Tax subscriptions guide for first-time Customer v1 automatic tax setup, registration, first-invoice payment, location failures and refund allocation.
- [[source-stripe-tax-subscriptions-automatic-tax-default]] — November 2026 private-preview guide to Subscriptions API automatic tax defaults, invoice inheritance, update conflict recovery and enablement diagnostics.
- [[source-stripe-tax-subscriptions-pricing-plans-tax-codes-behavior]] — November 2026 Billing Meters pricing plan guide covering rate-card tax codes, automatic tax configuration and tax behavior defaults.
- [[source-stripe-tax-subscriptions-rate-card-tax-codes-tax-behavior]] — November 2026 Billing Meters rate card guide covering item-level tax codes, preview automatic rules, currency-based tax defaults and rate card overrides.
- [[source-stripe-tax-subscriptions-rate-cards]] — November 2026 Billing Meters rate card tax guide covering customer location, v2 preview billing cadences, collection methods and rate card version selection.
- [[source-stripe-tax-supported-countries]] — November 2026 country coverage guide distinguishing business and customer locations, product tax code restrictions, jurisdiction-specific taxes and support dates.
- [[source-stripe-tax-supported-countries-africa]] — November 2026 Africa guide covering remote seller eligibility, registration monitoring, country-specific product coverage, transaction exclusions and filing responsibilities.
- [[source-stripe-tax-supported-countries-asia-pacific]] — November 2026 Asia Pacific tax guide covering regional seller and product eligibility, registration monitoring, cross-border treatment, and filing responsibilities.
- [[source-stripe-tax-supported-countries-canada]] — November 2026 Canada tax guide covering provincial registration, threshold monitoring, cross-border calculations and simplified GST/HST filing eligibility.
- [[source-stripe-tax-supported-countries-europe]] — November 2026 guide to non-EU European tax coverage, remote seller restrictions, registration monitoring and filing assistance.
- [[source-stripe-tax-supported-countries-european-union]] — November 2026 EU VAT guide covering domestic, OSS and IOSS registrations, calculation assumptions, reverse charge, marketplace liability and filing.
- [[source-stripe-tax-supported-countries-latin-america-and-caribbean]] — November 2026 regional tax guide covering Mexico’s distinct coverage, remote seller eligibility, registration monitoring, cross-border treatment and filing responsibility in Latin America and the Caribbean.
- [[source-stripe-tax-supported-countries-united-states]] — November 2026 US sales tax guide covering nexus monitoring limits, regional registration, sourcing exceptions, tax holidays and marketplace facilitator liability.
- [[source-stripe-tax-tax-codes]] — November 2026 product tax code catalog covering category selection, preset defaults, performance location restrictions and product-specific conditions.

> [!warning] Contradiction
> Codes requiring performance_location could not be set on Product tax_code or Tax Settings defaults.tax_code (L26–31). The leased vehicle warranty and maintenance labels also conflicted with their descriptions (L235–238). See [[source-stripe-tax-tax-codes]].

- [[source-stripe-tax-tax-customizations]] — November 2026 Dashboard guide to product tax code customizations, rule maintenance and precedence, reporting exclusions and Connect eligibility.

> [!warning] Contradiction
> The concept’s general claim that no manual rate management was needed did not cover merchant-maintained taxability and custom rates. Rules using Stripe’s standard rate still received rate updates (L17, L42–43, L60). See [[source-stripe-tax-tax-customizations]].

- [[source-stripe-tax-tax-for-marketplaces]] — November 2026 marketplace guide to platform tax liability, Connect charge types, withholding deadlines, refund responsibilities and itemized reporting.

> [!warning] Contradiction
> The concept’s general PaymentIntent automatic_tax instruction does not describe the marketplace guide’s separate Tax Calculation, metadata and explicit transaction recording and refund accounting (L451–525). See [[source-stripe-tax-tax-for-marketplaces]].

- [[source-stripe-tax-tax-for-platforms]] — November 2026 software platform guide to connected-account tax readiness, charge-specific collection, reporting and country rollout.

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-tax-tax-for-platforms|platform guide]] directed platforms to check the connected account’s active registration for a zero amount with `not_collecting` (L756–776). The [[source-stripe-tax-zero-tax|zero-tax guide]] also identified an explicit Nontaxable product code (`txcd_00000000`) as a cause and advised checking it first (L55–60). The reason alone cannot establish that a registration is missing.

> [!warning] Contradiction
> The guide documented separate Tax Calculations for PaymentIntents, used CHARGE_ID in transfer examples despite Payment Intent wording, and checked different country fields in its rollout diagram and Ruby example (L604–730, L832–857). See [[source-stripe-tax-tax-for-platforms]].

- [[source-stripe-tax-tax-rates]] — November 2026 manual tax rates guide covering invoices, subscriptions, Checkout payments, remittance exports and migration from deprecated tax fields.

> [!warning] Contradiction
> The guide described country and state as creation-only (L65), while the November Update Tax Rate reference listed both as optional update parameters. The guide’s mixed-tax discount instructions also disagreed with its table’s inclusive tax formula (L195, L201–204). See [[source-stripe-tax-tax-rates]].

- [[source-stripe-tax-testing]] — November 2026 sandbox testing guide covering registration prerequisites, integration-specific tests, calculation review and reporting delays.
- [[source-stripe-tax-third-party-apps]] — November 2026 guide to choosing Avalara or Anrok for account-wide automatic tax, migrating existing items and handling provider outages and credential rotation.
- [[source-stripe-tax-third-party-apps-agentic-commerce]] — November 2026 agentic commerce guide covering third-party tax app setup, product feed classification, Anrok defaults and Avalara preview access.
- [[source-stripe-tax-third-party-apps-supported-integrations]] — November 2026 comparison of Stripe Tax, Anrok and Avalara integration support, feature restrictions and preview access.
- [[source-stripe-tax-use-stripe-to-register-outside-united-states]] — November 2026 Tax Complete registration guide covering EU Non-Union OSS and Canadian simplified GST/HST eligibility, authority applications, effective dates and earlier liabilities.

> [!warning] Contradiction
> The Canadian guide gave different effective-date instructions for applicants below the threshold, naming the expected crossing date at L207 and the day the expectation became reasonable at L211. See [[source-stripe-tax-use-stripe-to-register-outside-united-states]].

- [[source-stripe-tax-use-stripe-to-register-united-states]] — November 2026 US sales tax registration guide covering Tax Complete eligibility, state fees and grace periods, application processing, late registration and collection start dates.
- [[source-stripe-tax-use-taxually-to-register]] — November 2026 Taxually guide to requesting tax registration outside the US, regional subscription requirements and automatic addition of completed registrations to Stripe Tax.
- [[source-stripe-tax-zero-tax]] — November 2026 guide to zero tax reasons, reverse charges, exemption documentation, inclusive pricing and excluded territory rules.

- [[source-stripe-tax]] — November 2026 product overview covering compliance management, Stripe and off-Stripe payment integrations, Connect collection, and pricing options.
- [[source-stripe-tax-address-resolution]] — November 2026 Address Resolution API preview guide covering tax-rate precision, address issues and country-specific validation before calculation.

> [!warning] Contradiction
> The Spanish `38003` example returned no issues without a state, conflicting with the claim that Spanish postal codes supplied without a state always trigger a `state` issue (L324–339, L378–395). See [[source-stripe-tax-address-resolution]].

- [[source-stripe-tax-ai]] — November 2026 AI services tax guide covering product classification, US code selection, EU VAT registration and B2B reverse charge.
- [[source-stripe-tax-calculating]] — November 2026 calculation guide covering registration-dependent zero tax, location rules, discounts, automatic tax rounding and jurisdictional breakdowns.
- [[source-stripe-tax-calculating-adaptive-pricing]] — November 2026 Adaptive Pricing guide to indirect tax assessment, presentment and filing currencies, refunds and currency-based tax behavior.

> [!warning] Contradiction
> The German tax-exclusive example lists 17.90 EUR in tax and a 112.66 EUR total, while the stated rate yields 18.00 EUR and 112.76 EUR after rounding (L39–44). See [[source-stripe-tax-calculating-adaptive-pricing]].

- [[source-stripe-tax-checkout]] — November 2026 Checkout tax guide covering calculation prerequisites, integration choices and Managed Payments liability for digital products.
- [[source-stripe-tax-checkout-automatic-tax-default]] — November 2026 private-preview guide to Checkout Session tax defaults, subscription inheritance, compatibility checks and debugging.
- [[source-stripe-tax-checkout-elements]] — November 2026 Checkout Elements guide to automatic tax, address precedence, field errors, React and JavaScript tax display, and real-time tax ID verification.
- [[source-stripe-tax-checkout-page]] — November 2026 hosted and full embedded Checkout guide covering tax registrations, customer address precedence, payment methods and calculation verification.
- [[source-stripe-tax-checkout-tax-ids]] — November 2026 Checkout guide to business tax ID collection, Customer and Account storage, guest limitations, verification events and tax treatment.
- [[source-stripe-tax-connect]] — November 2026 Connect guide to determining tax responsibility, with software platform and marketplace examples.
- [[source-stripe-tax-customer-locations]] — November 2026 customer address guide covering integration-specific location selection, Customer v1 validation, regional accuracy and invoice recovery.
- [[source-stripe-tax-digital-products]] — November 2026 digital products guide covering tax code selection, reader payments, US and EU considerations and conditional B2B reverse charges.
- [[source-stripe-tax-exemptions]] — November 2026 private-preview guide to customer exemption management, jurisdiction and date rules, and calculation results across the Tax API, Invoices, Subscriptions and Checkout.
- [[source-stripe-tax-file-with-stripe]] — November 2026 US sales tax filing guide covering TaxJar enrollment, remittance, transaction exclusions, refund carryforwards and change deadlines.
- [[source-stripe-tax-file-with-stripe-outside-us]] — November 2026 merchant filing guide for Canadian simplified GST/HST and Irish Non-Union OSS, including eligibility, quarterly review, payment and corrections.
- [[source-stripe-tax-file-with-taxually]] — November 2026 Taxually filing guide covering regional subscription requirements, jurisdiction selection, onboarding and application review before filing returns.
- [[source-stripe-tax-filing]] — November 2026 filing and remittance guide covering merchant responsibilities, regional registration restrictions, partner credits and the global filing private preview.
- [[source-stripe-tax-how-tax-works]] — November 2026 compliance guide covering registration, subscription migration, filing options, integration-specific tax fees and Connect fee payers.

> [!warning] Contradiction
> The November 2026 guide left zero-amount Tax API fees unresolved. L81 allowed a possible fee, while L83 excluded fees for all zero-amount transactions. See [[source-stripe-tax-how-tax-works]].

- [[source-stripe-tax-imports]] — November 2026 public preview guide to external sales CSV imports, versioned corrections and tax reporting reconciliation.
- [[source-stripe-tax-invoicing-automatic-tax-default]] — November 2026 private-preview guide to standalone Invoices API tax defaults, Connect caller precedence, draft conflict recovery and enablement diagnostics.
- [[source-stripe-tax-invoicing-refunds]] — November 2026 Invoicing guide to refund allocation, credit notes and tax reporting after failed or canceled refunds.
- [[source-stripe-tax-invoicing-tax-ids]] — November 2026 Invoicing guide to account ID selection, customer tax ID verification events and tax treatment.
- [[source-stripe-tax-location-sales]] — November 2026 guide to venue sourcing for event tickets, optional in-person location overrides, business-country coverage and Tax Location creation limits.
- [[source-stripe-tax-manual-rules-fallback]] — November 2026 private preview guide to manual fallback rules for unsupported jurisdictions, matching conditions and invoice attribution.

> [!warning] Contradiction
> The concept’s general statement that no manual rate management is needed does not cover this private preview. Merchants determined fallback rates and identified rules needing updates when rates changed (L62, L198–202). See [[source-stripe-tax-manual-rules-fallback]].

- [[source-stripe-tax-monitoring]] — November 2026 merchant guide to tax registration threshold monitoring, location attribution, Connect liability, Dashboard statuses and notification eligibility.

> [!warning] Contradiction
> The monitoring guide gave different transaction inclusion timings at L19 and L65, and its country-only attribution example contradicted its explanation at L124. See [[source-stripe-tax-monitoring]].

- [[source-stripe-tax-off-stripe]] — November 2026 Tax API guide for externally processed payments, sale recording, refund allocation and reversal corrections.
- [[source-stripe-tax-optional-tax-location-integration-guide]] — November 2026 integration guide for optional in-person tax locations, mixed-cart sourcing and Connect liability.
- [[source-stripe-tax-payment-intent]] — November 2026 PaymentIntents guide covering Tax API calculations, payment amounts, simplified transaction recording and custom line-item reversals.
- [[source-stripe-tax-payment-intent-custom]] — November 2026 custom PaymentIntents Tax API guide covering post-payment recording, calculation expiry, refund allocation and reversal corrections.

> [!warning] Contradiction
> The concept’s general PaymentIntent `automatic_tax` instruction does not describe this custom calculation and manual recording workflow. The separate India address minimum in the [[source-stripe-tax-payment-intent|PaymentIntents overview]] remains unresolved against the custom guide. See [[source-stripe-tax-payment-intent-custom]].

- [[source-stripe-tax-payment-intent-simplified]] — November 2026 basic PaymentIntents tax guide covering calculation linkage, automatic recording, refund reversals and Connect account restrictions.

> [!warning] Contradiction
> The concept lists automatic_tax enablement on PaymentIntents, but the November basic integration documented a Tax Calculation linked through hooks[inputs][tax][calculation] and did not establish support for Checkout’s automatic_tax setting on PaymentIntents. See [[source-stripe-tax-payment-intent-simplified]].

- [[source-stripe-tax-payment-intent-tax-ids]] — November 2026 Payment Intents guide to Tax ID Element collection, CustomerSession permissions, owner-specific verification events and tax calculation treatment.

- [[source-metronome-integrations-tax-integrations-avalara]] — boundary between native Stripe Tax and Avalara through Stripe's third-party tax-app framework

- [[source-metronome-integrations-tax-integrations-anrok]] — distinction between Anrok as third-party calculator and Stripe Tax calculation with Anrok compliance, filing, and reporting

- [[source-stripe-managed-payments-tax-compliance]] — April and November 2026 guides identify Stripe Tax as the sole integrated tax solution for seller-responsible Managed Payments cases. Calculation fees receive no additional charge for Managed Payments transactions.
- [[source-stripe-checkout-taxes]] — Stripe Tax + Checkout: automatic_tax param, new/existing customer flows, Accounts v2 + Customers v1, customer_update, wallet constraints
- [[source-stripe-checkout-shipping]] — Shipping tax: `tax_code: 'txcd_92010001'` for ShippingRate objects
- [[source-stripe-checkout-manual-tax-rates]] — Manual Tax Rates: TaxRate API, fixed + dynamic rates, 30-country list, wallet constraints, Dashboard reporting exports
- [[source-stripe-checkout-collect-taxes]] — April 21, 2026 full guide for Checkout Sessions automatic tax, Tax ID Element preview flows, and the Payment Intents choice between Stripe-managed tax handling and custom Tax API calculation, transaction recording, and reversals. Its tax-ID tables enumerate 107 country/type rows, 96 distinct country codes, and 80 distinct enum types; the November 7, 2026 capture is a variant index only.
- [[source-stripe-billing-taxes-collect]] — May 2026 Billing tax guide with Stripe Tax and Tax Rates subscription variants; November 2026 same-URL capture is a navigation index only, and its variant bodies were not read here.
- [[source-stripe-billing-customer-tax-ids]] — Stripe Billing Customer Tax IDs guide (2026-05-13 and 2026-11-07 captures): dated type tables, qualified tax-impact footnote, AU ABN/EU VAT/GB VAT government checks, and object-specific validation events
- [[source-stripe-billing-taxes-migration]] — May and November 2026 subscription migration guide: live-mode automated tool, conditional inferred-location eligibility, manual tax-rate clearing, immutable price `tax_behavior`, schedules and preview checks
- [[source-metronome-integrations-tax-integrations-stripe-tax]] — Metronome customer/product mapping, finalization-time calculation, and threshold override

- [[source-stripe-api-tax-associations-find]] — Find API keyed by PaymentIntent ID, with versioned beta fixture.
- [[source-stripe-api-tax-calculations-line-items-object]] — Calculation line amounts, venue sourcing and tax breakdown expansion.
- [[source-stripe-api-tax-calculations-retrieve]] — Calculation lookup, required ID, expiry and the not-found response.
- [[source-stripe-api-tax-location-create]] — Tax Location Create API for performance addresses and venue sourcing.
- [[source-stripe-api-tax-location-object]] — November 2026 performance venue location schema and related Product field.
- [[source-stripe-api-tax-registrations]] — Registration API family, regional scope and the separate legal registration step.
- [[source-stripe-api-tax-registrations-create]] — Create API, effective date and expiry for a registration record.
- [[source-stripe-api-tax-registrations-object]] — Tax Registration object, activation, expiry and derived status.
- [[source-stripe-api-tax-registrations-update]] — Update API, expiration and the prohibition on deletion.
- [[source-stripe-api-tax-settings]] — Tax Settings API family and the `tax.settings.updated` event trigger.
- [[source-stripe-api-tax-settings-object]] — Tax Settings object, calculation readiness and `status_details`.
- [[source-stripe-api-tax-settings-update]] — Tax Settings Update API, parameter editability and returned status validation.

- [[source-stripe-api-tax-ids|November 2026 Tax IDs API family]] — Customer-nested and top-level operations, Customer event names, and document display scope.
- [[source-stripe-billing-customer-tax-ids#November 2026 Create Tax ID API]] — required inputs and the top-level create endpoint’s owner default.
- [[source-stripe-billing-customer-tax-ids#November 2026 Delete Customer Tax ID API]] — Customer-nested deletion, missing-object error, and the example’s ownership gap.
- [[source-stripe-billing-customer-tax-ids#November 2026 Tax ID Object]] — owner, Customer and Account fields, and nullable verification.
- [[source-stripe-billing-customer-tax-ids#November 2026 Retrieve Tax ID API]] — top-level lookup by Tax ID and the account and Customer scope.

- [[source-stripe-api-tax-calculations-retrieve#September 2024 Acacia Tax Calculation retrieval window|September 2024 Acacia Tax Calculation retrieval window]] — Dated Tax Calculation lookup by ID and expiry window.
- [[source-stripe-api-account-sessions-object#September 2024 Acacia tax embedded components|September 2024 Acacia tax embedded components]] — Dated Connect Account Session request and response support for Tax Settings and Tax Registrations embedded components.

- [[source-stripe-api-tax-rates-object#October 2024 Acacia retail delivery fee tax type|October 2024 Acacia retail delivery fee tax type]] — 2024-10-28.acacia changelog for the retail delivery fee enum and separate flat-rate representation.
- [[source-stripe-api-tax-rates-object#November 2024 Acacia service tax type|November 2024 Acacia service tax type]] — 2024-11-20.acacia changelog for the Malaysia Service Tax enum and the Calculation/Transaction link mismatch.
- [[source-stripe-api-invoices-object#December 2024 Acacia automatic tax disabled reason|December 2024 Acacia automatic tax disabled reason]] — 2024-12-18.acacia changelog for the invoice-finalization tax diagnostic and related response paths.
- [[source-stripe-billing-customer-tax-ids#December 2024 Acacia tax IDs for 19 countries|December 2024 Acacia tax IDs for 19 countries]] — 2024-12-18.acacia changelog for the 19 added tax ID types and their listed API surfaces.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded tax transaction export]] — Embedded tax transaction export, scoped data and Account Session permissions.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded tax registrations]] — Embedded tax registration listing, creation scope and Account Session permissions.

- [[source-stripe-data-query-tax-data#November 2026 Stripe Tax data queries]] — November 2026 Sigma and Data Pipeline guide to tax transaction, item and jurisdiction joins, currency-safe aggregation, and reporting examples.

