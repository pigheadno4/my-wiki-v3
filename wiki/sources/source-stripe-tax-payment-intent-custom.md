---
title: "Stripe — Custom Tax API with PaymentIntents"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/payment-intent/custom"
raw_files:
  - "stripe-tax-payment-intent-custom-2026-12-29.md"
  - "stripe-tax-payment-intent-custom-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Custom Stripe Tax API

With the custom Stripe Tax API for PaymentIntents, your server calculates tax, uses `amount_total` for payment and records the Tax Transaction after payment succeeds. You control recording time and handle refund reversals down to individual line items.

- Add registrations in the Dashboard. Stripe Tax calculates tax only in registered jurisdictions and charges per calculation API call. Save the calculation ID and use it before `expires_at`, 90 days after calculation creation. The Tax Transaction takes effect on its creation date (L49–73, L228–246).
- Record refunds with unique reversal references. The limit is 30 partial reversals per sale. Reversing more tax than collected returns an error. A full sale reversal leaves prior partial reversals intact, so fully reverse each of those too to avoid duplicate refunds (L258–267, L374–378, L644–664).

> [!warning] Contradiction
> The earlier Stripe Tax overview extended `automatic_tax` enablement to PaymentIntents. The custom guide calculates tax separately and sets the PaymentIntent amount directly. Its Node.js example uses `automatic_payment_methods` for payment methods (L805–826). The earlier PaymentIntents overview also identified a separate India address minimum. This custom guide groups countries outside the US and Canada under a country-code minimum, leaving the India discrepancy unresolved (L57–61).

On November 7, 2026, the automatic alternative was labeled simplified and linked to `/tax/payment-intent.md` (L9, L27, L849). On December 29, 2026, it was labeled Basic Stripe Tax API and linked to `/tax/payment-intent/simplified.md` (L9, L27, L849). Ship-from changed from beta to preview, with the same qualifying states and physical-goods condition (both L176). The `calculation` example changed from `{{TAX_CALCULATION}}` to `{{CALCULATION_ID}}` (both L241). Both captures retained manual recording, the 90-day calculation lifetime and the 30-partial-reversal limit per sale (L28, L230–236, L378).

Evidence — [[raw/stripe-tax-payment-intent-custom-2026-12-29|Custom Stripe Tax API, December 29]] · L23–29 integration choice, L174–178 ship-from preview, L228–246 transaction recording, L374–378 reversal limits, L790–845 Node.js PaymentIntent example.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described a custom PaymentIntents integration in which the merchant calculated tax, recorded successful payments for tax reporting and managed reversals down to individual line items. The guide distinguished this workflow from the simplified integration, where Stripe handled tax transactions and reversals automatically. The custom Tax API could also serve multiple payment processors.

## Key takeaways and detail locators

- The guide directed Checkout, Invoicing and Subscriptions users to their built-in tax integrations. The custom flow required adding registrations in the Dashboard and calculated tax only in registered jurisdictions. Each calculation API call incurred a fee (L9–29, L49–51, L63–73).
- The guide recommended a full address for accuracy and allowed an initial IP-based estimate. It listed a postal code as the US minimum, a postal code or province for Canada and a country code for other countries. It gave no separate India minimum. An invalid or insufficiently precise address could produce `customer_tax_location_invalid` (L53–61, L210–226).
- The ship-from beta applied when the merchant supplied an origin address in certain states, including Illinois, and the shipment contained physical goods. For mixed shipments, the origin determined tax on both goods and services (L174–178).
- The Node.js example calculated tax on the server and created or updated a PaymentIntent using `amount_total`. Exclusive tax increased that total, while inclusive tax was already included. The merchant could retain the calculation ID in PaymentIntent metadata or its own database. The client received the `client_secret` for payment. Integrations using the Payment Element were instructed to fetch server updates after updating the PaymentIntent (L201–208, L730–734, L790–845).
- After successful payment, the server created a Tax Transaction from the calculation ID with a unique reference for reconciliation. The calculation expired 90 days after creation, and using it after `expires_at` returned an error. The transaction took effect on its creation date, with no recalculation for subsequent rate changes. The guide advised storing its ID with the order for refunds. The Dashboard Tax Transactions page showed recorded transactions only (L228–246, L720–724).
- Issuing a refund required a separate reversal with a unique reference and opposite-signed amounts. A full refund used `mode=full`. A partial refund used `mode=partial`, with up to 30 partial reversals per sale. Reversing more tax than collected returned an error. Flat, tax-only refunds were a separate preview requiring an access request by email (L258–294, L374–378).
- Each reversed line required `amount` and `amount_tax`, retaining the original line’s inclusive treatment where applicable. Entire refunded lines used the original values with negative signs. Merchants calculated partial-line amounts themselves. Disproportionate tax refunds could make reports unreliable because taxable and nontaxable amounts were not automatically adjusted and the reason for reversal was absent. The guide recommended fully reversing and recreating the transaction with corrected inputs (L446–456).
- A flat after-tax partial refund was allocated across items and shipping in proportion to their remaining refundable balances. Each allocation was then split according to the remaining tax share. In the example, after the first item had been fully refunded, the entire subsequent 16.50 USD refund went to the second item as `amount = -15.00 USD` and `amount_tax = -1.50 USD` (L458–470, L542–548, L642).
- Tax transactions were immutable. To undo a partial refund, the merchant created a full reversal targeting the partial reversal’s transaction ID. Fully reversing the original sale left earlier partial reversals intact, so each also needed a full reversal to avoid duplicate refunds (L374, L644–664).
- The captured sandbox guidance described the same response structure as live mode, warned that taxation results might be outdated and specified a limit of 1,000 calculations per day. Higher limits required contacting support (L714–718).

> [!warning] Contradiction
> The Stripe Tax concept’s general enablement instruction extends `automatic_tax` to PaymentIntents. This custom guide documented separate calculation and manual recording calls. Its PaymentIntent example used `automatic_payment_methods` for payment methods and supplied the calculated total directly (L9–29, L228–246, L805–826). The [[source-stripe-tax-payment-intent|PaymentIntents overview]] (L64–69) also lists a separate India address minimum, which the custom guide does not distinguish (L57–61). The India requirement remains unresolved across the two guides.

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-payment-intent-custom-2026-12-29|December 29, 2026 · Custom Stripe Tax API]]

- [[raw/stripe-tax-payment-intent-custom-2026-11-07|tax/payment-intent/custom · 2026-11-07]]
