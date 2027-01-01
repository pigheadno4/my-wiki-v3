---
title: "Stripe — Use Stripe Tax for California software tax (SB 122)"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-tax]
canonical_url: "https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax"
raw_files:
  - "stripe-tax-supported-countries-united-states-california-software-tax-2026-12-29.md"
---

## December 29, 2026 · Use Stripe Tax for California software tax (SB 122)

Stripe’s December 29, 2026 guide describes how sellers can prepare Stripe Tax for California SB 122 rules covering qualifying prewritten software, including downloads and many SaaS products, from January 1, 2027. It covers collection setup, customer exemptions, multiple points of use (MPU), buyer direct payment and reconciliation.

- Confirm applicability with a tax advisor. Activate Stripe Tax, verify the head office address, classify products by delivery and use, maintain an active California registration and enable calculation in each sales flow. An accurate preset can cover products without explicit codes. The taxability table does not establish exemption eligibility. Stripe describes PaaS codes as nontaxable by default pending clarification. If the offering is taxable and the code remains accurate, a California-only customization can apply the standard rate.
- Exclusive prices add applicable tax to the customer’s total. Inclusive prices reduce the seller’s proceeds excluding tax. Explicit `inclusive` or `exclusive` behavior is immutable. Create a replacement price and update affected integrations, subscriptions and payment links when changing it.
- Adding an existing registration to Stripe does not register the business with California. Avoid duplicate registrations and do not collect in live mode before legal registration takes effect. Configure sandbox registrations separately.
- California billing-address priority requires Stripe-configured private-preview access and a billing address resolving to California. It can affect other products. Checkout needs both addresses available to choose between them. The Tax Calculations API uses the single address supplied in `customer_details`. Review covered sales with only an out-of-state address against the customer’s previous 12 months of address records. The guide calls for an exemption certificate if the customer previously supplied a California address during that period and describes a California presumption without it. The address-change CSV neither determines location nor captures all records.
- Record documented, dated software exemptions in the Dashboard. API creation requires private-preview access. Global Exempt or Reverse charge status takes precedence, followed by all-California exemptions, then software-specific Legacy contract, Other, Direct pay permit and MPU treatments in that order. A pre-2027 signature alone does not qualify a contract. Deleting an exemption also deletes its attached certificate record. Stripe stores certificates without verifying them.
- For percentage MPU allocations, the Dashboard accepts California-use percentages from 0.0001% to 99.9999%. A customer cannot have overlapping MPU periods or different percentages by product, invoice or line item. The allocation reduces the California taxable basis and leaves other states’ obligations to the seller to assess. Blanket MPU produces no California tax on covered purchases. Exemption changes do not recalculate finalized invoices.
- Review buyer purchase volume alongside your own records. Monitoring and exports do not change collection. Automatic buyer direct payment requires a separate private preview and does not stop collection on the transaction that crosses the threshold.
- Reconcile recorded lines using itemized exports or Sigma. The Tax Calculations API returns `not_subject_to_tax` for both direct pay and blanket MPU. Reporting distinguishes `direct_payment_exempt` from `mpu_taxable_basis_exempt`. Verify calculated tax, successful test payment and recorded transactions separately.

Evidence — [[raw/stripe-tax-supported-countries-united-states-california-software-tax-2026-12-29|Use Stripe Tax for California software tax (SB 122), December 29]] · L9–45 and L47–74 cover applicability, settings, affected codes and the PaaS qualification. L76–107 cover prices, registration and integration-specific collection. L109–143 cover address priority and the address-change export. L145–173 cover buyer volume, annual thresholds, exports and automatic direct payment. L175–203 cover exemption creation and direct pay permits. L205–252 cover legacy contracts, Dashboard MPU percentages, certificates and exemption precedence. L254–265 and L284–339 distinguish reporting from calculation results. L267–282 and L341–345 cover sandbox testing and export-year limits. L347–349 identify official guidance and regulatory uncertainty.

## Related

[[stripe]] · [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-supported-countries-united-states-california-software-tax-2026-12-29|December 29, 2026 · Use Stripe Tax for California software tax (SB 122)]]

