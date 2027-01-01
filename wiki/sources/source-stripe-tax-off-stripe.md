---
title: "Stripe — Collect tax on off-Stripe payments"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/off-stripe"
raw_files:
  - "stripe-tax-off-stripe-2026-12-29.md"
  - "stripe-tax-off-stripe-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Collect tax on off-Stripe payments

Merchants processing payments through a third party or their own systems can use the Stripe Tax API to calculate tax server-side and record successful sales for reporting and filing. Recorded transactions count toward threshold monitoring by default in live mode.

- Add registrations in the Dashboard for jurisdictions where you collect tax. Each calculation call incurs a fee. Charge `amount_total` and create a Tax Transaction with a unique reference before the calculation expires. Store the transaction ID with the order for refunds.
- Record refunds as uniquely referenced reversals. Fully reversing a sale’s Tax Transaction leaves earlier partial reversals intact, so fully reverse each of those separately to avoid duplicate refunds. Disproportionate partial line-item tax refunds can make reports unreliable. Stripe recommends fully reversing the Tax Transaction and creating a new Tax Transaction with corrected inputs (L425–427).

November 7, 2026 called ship-from sourcing a beta and used `{{TAX_CALCULATION}}` in the sale example (L147, L212). December 29, 2026 calls it a preview and quotes the `calculation` argument with `{{CALCULATION_ID}}` (L147, L212). Both captures retain the same origin and physical-goods conditions, calculation ID and 90-day expiry (L147, L203). The December introduction restates the same US service prerequisites, and the Basic and Custom API links have new labels but unchanged destinations (both dates L11, L702–703).

Evidence — [[raw/stripe-tax-off-stripe-2026-12-29|Collect tax on off-Stripe payments, December 29]] · L9–44, L145–149, L172–178, L199–217, L229–254, L345–349, L417–431, L615–635, L685–695, L701–705

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how merchants using third-party processors or in-house payment and invoicing systems could calculate tax server-side, record externally processed sales for reporting and filing, and record or correct refunds through the Stripe Tax API.

## Key takeaways and detail locators

- Recorded off-Stripe transactions counted toward threshold monitoring by default in live mode and were available for reporting and filing. US tax registration and automated US filing services required eligibility, a Tax Complete subscription and completion of the required setup. The guide listed separate integrations for payments processed by Stripe (L9–18).
- Merchants had to add registrations in the Dashboard. Stripe Tax calculated tax only where the merchant was registered to collect it. Minimum customer address inputs were a postal code in the US, a postal code or province in Canada, and a country code elsewhere. The guide recommended full addresses, allowed preliminary IP-based estimates and described a fee per calculation call (L20–44).
- The captured New York clothing example treated three items totaling 150 USD as exempt because each cost 50 USD, below the example’s 110 USD threshold. Irish examples illustrated tax-inclusive ebook pricing and a 59.99 EUR item with 5 EUR shipping totaling 64.99 EUR (L90–143).
- The ship-from beta applied when a supplied origin was in certain states, such as Illinois, and the shipment contained physical goods. For mixed shipments, the origin determined tax on both goods and services. The example used Naperville as the origin (L145–170).
- The guide used `amount_total` as the customer charge. Exclusive tax increased that total, while inclusive tax was already included. An invalid or insufficiently precise address could produce `customer_tax_location_invalid`, prompting the customer to check their address (L172–197).
- After successful external payment, the merchant could create a Tax Transaction from the calculation ID until `expires_at`, 90 days after calculation creation. Later attempts returned an error. The transaction took effect on its creation date, and subsequent rate changes did not recalculate its tax. A unique reference supported export reconciliation, and the merchant stored the transaction ID with the order for refunds. The sample itemized export was dated February 23, 2023 (L199–227).
- Issuing a refund required recording a reversal with a unique reference and opposite-signed amounts. A full refund used `mode=full`. A partial refund used `mode=partial`, with up to 30 partial reversals per sale. Reversing more tax than collected returned an error (L229–238, L252–265, L345–365).
- Each reversed line required `amount` and `amount_tax`, preserving the original line’s inclusive treatment. Entire refunded lines used the original amounts with negative signs. The half-line example reversed `5000` and `500` as `-2500` and `-250` (L417–423).
- Disproportionate tax refunds could make reports unreliable because taxable and nontaxable amounts would not adjust automatically and reports would omit the reversal reason. Stripe recommended fully reversing and recreating the transaction with corrected inputs instead of refunding partial line-item tax amounts (L425–427).
- A flat after-tax partial refund allocated the negative amount across items and shipping according to their remaining refundable balances, then split each allocation according to remaining tax. In the 33 USD example, after the 10 USD item had been fully refunded, a further 16.50 USD refund went entirely to the 20 USD item as `-15.00 USD` and `-1.50 USD` tax. Flat tax-only refunds had a separate preview requiring an email access request (L240–250, L429–444, L513–519, L536–546, L613).
- Tax transactions were immutable. To undo an incorrect or obsolete partial refund, the merchant created a full reversal targeting that partial reversal. Fully reversing the original sale left earlier partial reversals intact, so each also needed a full reversal to avoid duplicate refunds (L345, L615–635).
- Sandbox responses matched live-mode structure, but tax results were not guaranteed to be current. The documented limit was 1,000 calculations per day, with higher limits available by contacting support. The Dashboard Tax Transactions page showed recorded transactions and excluded calculations (L685–695).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-off-stripe-2026-12-29|December 29, 2026 · Collect tax on off-Stripe payments]]

- [[raw/stripe-tax-off-stripe-2026-11-07|tax/off-stripe · 2026-11-07]]
