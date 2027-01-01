---
title: "Collect Taxes — Checkout Sessions and Payment Intents"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/advanced/tax"
raw_files:
  - "stripe-payments-advanced-tax-2026-12-29.md"
  - "stripe-payments-advanced-tax-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-payment-intents-tax-support-2026-11-07.md"
  - "stripe-changelog-basil-2025-05-28-rename-async-workflows-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-requiring-customer-tax-id-checkout-session-paymentlink-2026-11-07.md"
  - "stripe-api-tax-transactions-create-from-calculation-2026-11-07.md"
  - "stripe-checkout-collect-taxes-2025.md"
tags: [stripe, tax, checkout-sessions, payment-intents, stripe-tax, tax-api, tax-calculations, tax-id, reversal, automatic-tax]
---

## December 29, 2026 · Collect taxes

In a custom Elements payment flow, calculate tax on the server and create a separate `Tax Transaction` after payment succeeds so the sale appears in Stripe Tax reporting. The custom Tax API supports multiple payment processors and gives the integration control over recording time and line-item reversals.

- Add registrations in the Dashboard for jurisdictions where you collect tax. For address-based calculations, provide at least a US postal code, a Canadian postal code or province, or a country code elsewhere. Stripe recommends a full address for accuracy and charges per calculation call.
- Charge `amount_total` and retain the calculation ID. Create the transaction with a unique reference before `expires_at`, 90 days after calculation creation. An expired calculation returns an error. Save the transaction ID for refunds. Calculations alone never appear on the Tax Transactions page.
- After issuing a refund, record it through a tax reversal with a unique reference. A full reversal of the sale leaves earlier partial reversals intact. Fully reverse each previous partial reversal separately to cancel its tax record and avoid duplicate refunds. Tax transactions are immutable.
- Record up to 30 partial reversals per sale. Reversing more tax than collected returns an error. Supply `amount` and `amount_tax` for each reversed line, preserving inclusive pricing where applicable. Disproportionate tax refunds can make reports unreliable. Stripe recommends fully reversing and recreating the transaction with corrected inputs instead.
- A flat after-tax partial refund distributes proportionally across remaining refundable line-item and shipping balances. Flat tax-only refunds have a separate preview access request.
- Sandbox responses have the same structure as live responses, but tax results can be outdated. The sandbox limit is 1,000 calculations per day. Contact Stripe support for a higher limit.

November 7, 2026 retained the Elements tax collection purpose and listed Checkout Sessions API and Payment Intents API variants without implementation text (lines 5–14). December 29, 2026 retained that purpose and supplied a custom Tax API guide covering processor choice, registrations, calculation, recording after payment, refund handling and sandbox testing (lines 5–39, 51–61, 216–234, 246–271, 362–366, 434–448, 530–536, 632–650 and 702–712). The earlier April wiki chapter already described the partial reversal limit and the effect of a full reversal. December explicitly explains how to cancel earlier partial reversal records and allocate flat refunds against remaining balances. The captures establish expanded documentation without establishing a product launch, a change in API defaults or withdrawal of the earlier Checkout and Tax ID Element flows.

Evidence — [[raw/stripe-payments-advanced-tax-2026-12-29|Collect taxes, December 29]] · December 29, 2026 lines 7–39 for integration choice and registrations, 41–61 and 162–214 for location inputs, ship-from preview and calculation results, 216–234 for recording, 246–271, 362–366, 434–448, 530–536 and 632–650 for reversals, 702–712 for testing and reporting, and 718–833 for PaymentIntent examples.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The April 21, 2026 full guide covers custom Elements tax collection through Checkout Sessions and Payment Intents. Its Checkout Sessions example uses `automatic_tax`; its Payment Intents section presents a choice between Stripe-managed Payment Intents tax handling and a custom Tax API flow (`stripe.tax.calculations.create`) for greater reversal and recording control. It also covers path-specific Tax ID Element collection and preview verification. The November 7 capture is a variant index only and does not establish current behavior or beta status.

> See also [[source-stripe-checkout-taxes]] for existing CS tax coverage.

## Capture boundary

The operational details below are from the full April 21, 2026 capture. The November 7, 2026 capture at the same canonical URL gives only a purpose statement and links to Checkout Sessions and Payment Intents variants. Those variant bodies were not included in this packet. Read April details as dated guidance; the index neither renews nor withdraws their API, UI, SDK, legal, eligibility, or outcome claims.

## Checkout Sessions Path (April 21, 2026)

- [[source-stripe-api-checkout-sessions-update#September 2025 preview Checkout Session tax and invoice updates]] — 2025-09-30.preview reference. Dated Checkout Session updates to three tax and invoice settings.

### Setup

The captured example creates a Checkout Session with `mode: 'payment'` and `ui_mode: 'elements'`. Stripe Tax calculates only where the account is registered to collect tax; the guide says to enable `automatic_tax` and supply a line-item tax code and tax behavior or use Dashboard defaults. The example is a request shape, not proof of a completed payment or correct tax outcome.

```js
stripe.checkout.sessions.create({
  automatic_tax: { enabled: true },
  line_items: [{
    price_data: {
      product_data: { name: 'T-shirt', tax_code: 'txcd_99999999' },
      tax_behavior: 'exclusive', // or 'inclusive'
      unit_amount: 2000, currency: 'usd',
    },
    quantity: 1,
  }],
  billing_address_collection: 'auto', // collect minimal tax address via Payment Element
});
```

### Address Collection for Tax

| Setting | Behavior |
| --- | --- |
| `billing_address_collection: 'auto'` | Payment Element collects country + postal code (minimum) |
| `billing_address_collection: 'required'` | Must use Address Element or custom form for full address |
| `fields.billingDetails.address: 'never'` | Must collect tax address another way |
| `fields.billingDetails.address.postalCode: 'never'` | **Returns error** — postal code required for some countries |
| `fields.billingDetails.address.country: 'never'` | Customer's detected country used |

For the April guide's minimum billing-address collection path, omit `shipping_address_collection`: when supplied, Stripe uses shipping address details for tax instead. `billing_address_collection: 'required'` calls for a full billing address via Address Element or a custom form. Minimum country/postal-code input can differ from the tax result for a full address in some regions; the guide recommends full address collection where relevant. `action.updateBillingAddress` returns an error in this Payment Element path because it can conflict with that collection.

- [[source-stripe-payment-element-billing-details#September 2026 Endive Stripe.js required billing details]] — 2026-09-30.endive Stripe.js release. Dated hosted Checkout confirmation billing-details validation.

### Render Tax Amounts

```js
// React: from checkoutState.checkout.total
checkout.total.subtotal.amount
checkout.total.taxExclusive.amount  // or taxInclusive — use the right one
checkout.total.total.amount

// HTML+JS: from session.total on 'change' event
session.total.taxExclusive.amount
```

### Tax ID Collection (April preview)

`tax_id_collection: { enabled: true }` is a server-side Checkout Session setting. The separate client-side Tax ID Element is marked public preview in the April guide and uses the captured `custom_checkout_tax_id_1` flag. Collection targets business tax IDs; correct format during checkout is not government validity. For an existing Customer, `customer_update.address` or `.shipping` set to `auto` replaces previously saved address data with checkout-entered data. No November variant body was read to confirm current flag or preview status.

```js
// Enable on session
tax_id_collection: { enabled: true }

// Beta flag + element
const stripe = Stripe('PK', { betas: ['custom_checkout_tax_id_1'] });
const taxIdElement = checkout.createTaxIdElement();
// or React: <TaxIdElement /> from '@stripe/react-stripe-js/checkout'
```

After session: `session.customer_details.tax_ids[].type / .value`; saved to `customer.tax_ids` if customer attached.

- [[source-stripe-api-checkout-sessions-object#July 2026 preview Checkout collected tax ID singular field]] — 2026-07-29.preview reference. Dated Checkout collected information tax ID readback rename.

### September 2024 Acacia required Tax IDs

The `2024-09-30.acacia` changelog adds `tax_id_collection[required]` for Checkout Sessions and ordinary Payment Links. Set it to `if_supported` to require a customer tax ID during payment when the customer pays from a country where collection is supported. The note links to a supported-types reference and does not supply a country matrix or default. This API setting controls collection. The April preview below uses a separate client-side setting for real-time verification (Changelog raw lines 5–17 and 59–66).

The REST change table lists [[source-stripe-api-checkout-sessions-create|Checkout Session Create]] and the [[source-stripe-api-checkout-sessions-object|Session response object]], plus [[source-stripe-api-payment-link-create|Payment Link Create]], Update and the [[source-stripe-api-payment-link-object|Payment Link response object]]. The SDK Changes tables vary by surface. Ruby and PHP list no binding change, with package upgrade guidance provided separately (Changelog raw lines 19–55 and 70–143).

### Real-Time Tax ID Verification (April public preview)

```js
const taxIdElement = checkout.createTaxIdElement({
  verification: { taxId: { mode: 'if_supported' } },
});
// Requires beta: 'custom_checkout_tax_id_verification_1'
// 'change' event includes verification.taxId.status: 'pending'|'verified'|'unverified'|'unavailable'
// Falls back to format validation + async if government DB unavailable
// Supports: ABN (AU), EU VAT, GB VAT
```

## May 2025 PaymentIntent tax linking preview migration

The `2025-05-28.preview` change renames `async_workflows` to `hooks` for linking a tax calculation to a PaymentIntent. Stripe directs participants of the private `payment_intent_with_tax_api` preview to update the parameter name if they upgrade to this version. The direct REST upgrade header was `Stripe-Version: 2025-05-28.preview`. (May raw lines 7–17 and 77–86.)

The REST table adds `hooks` and removes `async_workflows` on the PaymentIntent object and on Capture, Confirm, Create, Decrement Authorization, Increment Authorization, and Update requests. The PHP rows list the object alone and the Go rows omit Create. These bindings have their own scopes. The changelog gives no nested `hooks` schema or transaction-recording guarantees. For separately dated response changes, see [[source-stripe-api-tax-associations-object#May 2025 preview Tax Association transaction attempts|Tax Association transaction attempts]]. The custom Tax API flow below describes explicit calculation and transaction recording. (May raw lines 19–26, 42–47, 63–68, and 167–169.)

## November 2025 Clover automatic PaymentIntent tax commitment

The November 17, 2025 Clover changelog describes automatic tax transaction commitment at PaymentIntent capture in the integrated Stripe Tax flow. The release identifies `hooks.inputs.tax.calculation` on the [[source-stripe-api-payment-intents-object#Confirmation, capture and ownership|PaymentIntent object]] for automatic tax calculation during payment processing. It announces the [[source-stripe-api-tax-associations-object#Overview|Tax Association resource]] and [[source-stripe-api-tax-associations-find#Overview|Find Tax Association]] for this Clover release. A previously manual webhook-driven integration can migrate to automatic commitment. The May preview rename above and the explicit custom Tax API recording below have their own scopes. The changelog does not define commit-failure, partial-capture, duplicate or retry behavior. (November changelog lines 9–21.)

The REST change table has an unnamed field cell, a repeated Tax Association object link and separate labels for the PaymentIntent object plus [[source-stripe-api-payment-intents-capture|Capture]], Confirm, Create, Increment Authorization and Update. These resource and operation links do not define the same hook input schema on every operation or imply tax commitment during each one. The Go table lacks a separate Update-linked binding. The direct REST upgrade uses `Stripe-Version: 2025-11-17.clover`. See [[source-stripe-api-changelog#Named release families and preview companions|Clover release navigation]]. (Lines 25–82.)

## Payment Intents Path: Tax choices and custom Tax API (April 21, 2026)

The older guide distinguishes a Payment Intents tax integration, where Stripe handles tax transactions and flat-amount refund reversals automatically, from the custom Tax API for line-item reversal control, multiple processors, or control over transaction recording. The calculations, recording and reversal examples below describe the **custom Tax API** option; they do not describe every Payment Intents tax integration. Stripe Tax calculation requires tax registrations in applicable jurisdictions.

### Calculate Tax

```js
const calculation = await stripe.tax.calculations.create({
  currency: 'usd',
  line_items: [{ amount: 1000, reference: 'L1', tax_code: 'txcd_99999999' }],
  customer_details: {
    address: { line1: '920 5th Ave', city: 'Seattle', state: 'WA', postal_code: '98104', country: 'US' },
    address_source: 'shipping',
  },
  shipping_cost: { amount: 500 },
});
```

The April examples include multiple items and shipping cost, a New York clothing quantity example, EU inclusive pricing, and a `ship_from_details` beta example for Illinois-origin rules. They illustrate dated cases, not current tax-law or account eligibility guarantees. The calculated `amount_total` can set a PaymentIntent amount; the guide stores the calculation ID in PaymentIntent metadata or the order database before taking payment. A calculation, returned `client_secret`, or browser return does not establish payment success.

- [[raw/stripe-api-tax-calculations-line-items-2026-11-07]] — Separate API for listing an unexpired Calculation’s lines. See the parent object and recording flow for their own scopes.

- [[raw/stripe-api-tax-calculations-2026-11-07]] — Tax Calculations v1 operation map for Calculate, Retrieve and List lines.

### Record Transaction

```js
await stripe.tax.transactions.createFromCalculation({
  calculation: calculation.id,
  reference: 'order_123',
});
```

After the customer pays, the April custom Tax API guide calls for a separate tax transaction from the calculation so the tax appears in Stripe Tax reporting. It suggests an order endpoint after successful submission or a `payment_intent.succeeded` webhook, with a unique transaction and line-item reference; a calculation alone does not appear on the Tax Transactions page. The calculation can be used for transaction creation until its `expires_at`, described as 90 days after creation; tax is not recalculated when the transaction is recorded.

- [[raw/stripe-api-tax-transactions-line-items-2026-11-07]] — List line items of a committed, standalone Tax Transaction by transaction ID. Calculation and Checkout line items use separate routes.

- [[raw/stripe-api-tax-transactions-2026-11-07]] — Tax Transactions API family and operation map for recording, retrieval, line items and reversals.

- [[source-stripe-api-tax-associations-find]] — Separate PaymentIntent tax-association lookup. The transaction-recording workflow above has its own endpoint.

#### November 2026 Create Tax Transaction from Calculation API

The separate [November 7 endpoint reference](https://docs.stripe.com/api/tax/transactions/create_from_calculation) documents `POST /v1/tax/transactions/create_from_calculation` for recording from an unexpired Calculation. The endpoint describes a 90-day Calculation lifetime for this operation. It requires `calculation` and a `reference` of up to 500 characters, unique across Tax Transactions and reversals. It returns a [[source-stripe-api-tax-transactions-object|Tax Transaction]] (raw lines 5–7, 18–25 and 88–106).

`posted_at` is the time the tax liability is assumed or reduced for liability reporting. It defaults to the current time and must fall between `tax_date` and the current time unless `tax_date` is scheduled in advance. The latter exception is described without a separate timing rule (raw lines 101–102). This records [[stripe-tax|tax]] independently from payment or remittance.

- [[raw/stripe-changelog-acacia-2024-09-30-tax-posting-time-on-creation-2026-11-07]] — Acacia archived Tax Transaction creation posting time.

The `2026-10-28.endive` secret-key example expands transaction line items. The setup shows a Seattle address and Music Streaming Coupon, while the test-mode response has a California address and Pepperoni Pizza. The response's `posted_at=1690932566` precedes `tax_date=1690938353`, and the request does not supply `posted_at`. The fixture does not explain this difference or demonstrate the future-date exception (raw lines 9–25, 30–86 and 101–102).

### Reversal

```js
await stripe.tax.transactions.createReversal({
  original_transaction: 'tax_txn_...',
  reference: 'refund_123',
  mode: 'full', // or 'partial' with line_items
});
```

Use `mode: 'partial'` for line-item control in this dated custom Tax API path. The guide caps partial reversals at 30 per sale, rejects reversal above collected tax, and warns that a full reversal does not undo prior partial reversals. Disproportionate partial tax refunds can make reports unreliable because taxable amounts and reasons are not adjusted automatically. Record a separate tax reversal after issuing a refund; a refund request alone is not a tax reversal.

### IP-Based Tax Estimate

The April guide offers IP geolocation for an initial estimate before address entry and advises against using it for the final tax amount because IP location can differ from the customer's actual location. See the old raw for request details.

### Choose PI Tax Integration

| Approach | Use when |
| --- | --- |
| Payment Intents tax integration | Stripe handles tax transactions and reversals automatically; flat-amount refund reversals fit |
| **Custom Tax API** | Need line-item reversal control, multiple payment processors, or control over recording timing |

## Supported Tax ID Types

The April guide's two tax-ID tables enumerate 107 country/type rows, 96 distinct country codes, and 80 distinct enum types; those counts describe the capture, not verified current coverage. Examples marked with "Impact in Tax Calculation" include:
- EU VAT (`eu_vat`) — all EU countries
- GB VAT (`gb_vat`), AU ABN (`au_abn`), IN GST (`in_gst`), CA GST/HST (`ca_gst_hst`), SG GST (`sg_gst`)
- Full tables and the tax-impact footnote are in the April raw. A listed tax ID format does not itself establish legal exemption or government validity.

## Tax ID validation boundaries (April 21, 2026)

- **Checkout Sessions Tax ID Element:** During the Session, Stripe checks format, not government validity. The guide describes later asynchronous government-database checks for AU ABN, EU VAT, and GB VAT.
- **Payment Intents Tax ID Element:** During payment or setup confirmation, Stripe checks format, not government validity, and the guide describes asynchronous government checks for the same three types. Its captured client initialization uses `elements_tax_id_1`; a `CustomerSession` is optional for collection but needed in the documented save and redisplay flow. Saving the tax ID to the Customer is conditional on successful payment and appropriate CustomerSession permissions.
- **Element real-time verification:** The dated Checkout and Payment Intents preview examples use `custom_checkout_tax_id_verification_1` and `elements_tax_id_verification_1` respectively. With `mode: 'if_supported'`, the `change` event can report `pending`, `verified`, `unverified`, or `unavailable`. If a government database is unavailable, the guide says verification falls back to synchronous format checking followed by asynchronous verification. The November index cannot confirm current preview or beta requirements.
- **Custom Tax API calculation:** `customer_details.tax_ids` can yield `tax_id_invalid` for invalid format, but the Tax API does **not** automatically check government databases. Validate through the separate customer tax ID validation route if that check is required before calculation. This is distinct from the Tax ID Element flows above.

## Related Pages

- [[stripe]] — Stripe company
- [[stripe-tax]] — Stripe Tax concept page
- [[stripe-tax-id-element]] — Tax ID Element concept page
- [[source-stripe-checkout-taxes]] — CS automatic tax (earlier source)
- [[source-stripe-tax-id-element]] — Tax ID Element source

## Raw Sources

- [[raw/stripe-payments-advanced-tax-2026-12-29|December 29, 2026 · Collect taxes]]

- [[raw/stripe-payments-advanced-tax-2026-11-07|Previous capture for comparison]]

- [[raw/stripe-changelog-clover-2025-11-17-payment-intents-tax-support-2026-11-07|November 17, 2025 Clover automatic PaymentIntent tax commitment changelog]]
- [[raw/stripe-changelog-basil-2025-05-28-rename-async-workflows-2026-11-07|May 28, 2025 PaymentIntent tax linking preview migration changelog]]
- [[raw/stripe-changelog-acacia-2024-09-30-requiring-customer-tax-id-checkout-session-paymentlink-2026-11-07|Required customer tax ID collection on Checkout Sessions and Payment Links, API 2024-09-30.acacia]]
- [[raw/stripe-api-tax-transactions-create-from-calculation-2026-11-07|Create Tax Transaction from Calculation API, captured 2026-11-07]]
- [[raw/stripe-checkout-collect-taxes-2025|April 21, 2026 full guide]] — dated Checkout Sessions and Payment Intents content, including custom Tax API and Tax ID Element flows.

## Related raw API references

- [[raw/stripe-payments-advanced-tax-2026-11-07|November 7, 2026 variant index]] — navigation only; links to Checkout Sessions and Payment Intents variant URLs, whose bodies were not captured here.
