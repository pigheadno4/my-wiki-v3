---
title: "Stripe: Billing Credits (Overview)"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/billing-credits"
raw_files:
  - "stripe-billing-subscriptions-usage-based-billing-credits-2026-12-29.md"
  - "stripe-changelog-acacia-2024-12-18-billing-credits-invoice-voiding-2026-11-07.md"
  - "stripe-billing-subscriptions-usage-based-billing-credits-2026-11-07.md"
  - "stripe-usage-based-billing-credits-overview-2025.md"
tags: [stripe, billing, usage-based, credits, credit-grants, invoicing]
---

## December 29, 2026 · Billing credits

Stripe Credit Grants let merchants allocate prepaid or promotional credits toward eligible metered subscription usage. The December guide distinguishes these credits from the customer invoice balance used for invoice adjustments and the cash balance holding bank transfer funds.

- The invoice `period_end` must be on or after `effective_at` and before `expires_at` if set. Currency must match and the grant must have available balance at finalization. Only metered subscription items reporting through Meters qualify.
- Credits apply at finalization after discounts and before taxes and `invoice_credit_balance`. Preview and draft amounts can change if another invoice finalizes first.
- Voiding an invoice reinstates applied credits, which expire immediately if the grant is past expiry. Restoring credits after a Credit Note requires a new grant. Track grant-funded and monetary portions separately.

On 2026-11-07, the guide described prepaid and promotional grants, named `invoice_credit_balance` in the application order and explained voids and Credit Notes (lines 7–14, 73, 112–119). On 2026-12-29, it explicitly distinguishes usage credits, invoice adjustments and bank transfer funds, identifies `invoice_credit_balance` as the customer invoice balance and links to reconciliation examples (lines 14, 75, 114–121). The application order and grant restoration rules remain unchanged.

Evidence — [[raw/stripe-billing-subscriptions-usage-based-billing-credits-2026-12-29|Billing credits, December 29]] · 2026-12-29 lines 14, 55–79, 97–103 and 114–121

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe describes Credit Grants for prepaid or promotional billing credits allocated to a customer for usage-based merchant offerings. The 2026-05-05 capture labels the feature **Public preview**; the 2026-11-07 capture omits that banner. Omission does not establish general availability or eligibility for an account. Both captures retain the same core eligibility, finalization, priority, ledger, and 100-unused-grant rules. The November capture also renders the customer → Meter events → meter/price → invoice and Credit Grant → invoice relationship as text, where the old capture had no diagram rendering. See [[stripe-usage-based-billing]] and [[stripe]].

- [[raw/stripe-changelog-acacia-2024-10-28-billing-credits-apis-2026-11-07]] — 2024-10-28.acacia reference. Dated introduction of Credit Grant and related Billing Credits APIs.

## Approved and prohibited use

The guide permits free or paid credits for memberships, pay-as-you-go plans, subscriptions, or specific products and services offered by the merchant. It prohibits gift cards or gift certificates, stored value **not intended for those approved merchant offerings**, payments to third parties, and digital-wallet linking. The older source phrase “stored value for non-subscription spending” was too narrow: the approved list includes merchant products and services beyond subscriptions.

## Grant states

| State | Captured meaning |
| --- | --- |
| Pending | Available balance is not yet usable |
| Granted | Eligible based on `effective_at`; omitted `effective_at` makes the grant effective immediately |
| Depleted | Balance fully used |
| Expired | Reached `expires_at` or manually expired; credits do not expire without this field unless manually expired |
| Voided | Only grants never applied to an invoice can be voided; voided grants cannot apply to future invoices |

> [!warning] Contradiction
> Both captures' Granted row says `effective_at` “must occur in the future” and also says omitting it makes the grant effective immediately (new line 48; old line 40). This page does not resolve exact timestamp validation, so do not infer a universal future-only requirement.

## Eligibility and application

A grant applies only when the invoice `period_end` is on or after `effective_at`, before `expires_at` if set, the grant has available balance **at invoice finalization**, and currency matches. Eligible charges must be subscription items using metered prices with usage reported through **Meters**. One-off invoices, one-time setup items, licensed-price items, and metered items using legacy Usage Records are excluded. Price-level applicability can further restrict a grant to specified metered prices.

Credits apply **after discounts**, but before taxes and `invoice_credit_balance`. Across invoices, the first invoice to finalize uses credits first; independently finalized subscription invoices have no guaranteed order. Within an invoice, line order controls. Among multiple applicable grants, use priority (lower number first), earlier expiry, promotional category, earlier effective date, then earlier creation date. A credit shown on a preview or draft is provisional; application occurs at finalization and another invoice can consume the grant first. This can change threshold timing. Finalization and credit application do not prove customer payment settlement.

- [[source-stripe-usage-based-billing-credits-setup#February 2025 Acacia Billing Credit price scope]] — 2025-02-24.acacia reference. Credit Grant metered prices or price_type and balance-summary applicability filter.

- [[raw/stripe-changelog-acacia-2025-02-24-billing-credits-priority-2026-11-07]] — 2025-02-24.acacia reference. Credit Grant priority order and Create and object scope.

- [[source-stripe-usage-based-billing-credits-setup#October 2025 Clover Credit Grant optional category]] — 2025-10-29.clover reference. Credit Grant Create makes category optional and defaults an omitted category to paid.

## Ledger, available balance, and unused-grant cap

The Credit Balance Summary has two different amounts. **Ledger balance** reflects the sum after recorded credit and debit transactions; the grant is backed by an immutable, append-only **ledger**, but the **balance changes** as transactions are appended. **Available balance** is the amount currently usable, described as ledger balance less expired credits or unrecorded transactions.

A customer can have up to **100 unused Credit Grants**; a further grant request fails at that limit. A grant counts while it is neither voided nor expired and is either pending before `effective_at` **or** has a positive ledger balance. A zero available balance with a positive ledger balance still counts, including when credits appear on a draft invoice. It stops counting when credits applied to a finalized invoice **deplete its ledger balance to zero**, or when the grant expires or is voided. Merely finalizing an invoice does not stop the count if its ledger balance remains positive.

- [[source-stripe-api-events-types#March 2025 Basil Billing Credit webhook types]] — 2025-03-31.basil reference. Credit Grant created and updated and Credit Balance Transaction created webhooks.

## Voids and Credit Notes

Voiding an invoice reinstates applied credits to the grant, but reinstated credits expire immediately if the grant is past `expires_at`. A Credit Note does **not** reinstate those credits; the guide says to create a new grant to restore them. Neither capture documents that any particular grant, invoice, credit transaction, refund, or payment occurred.

### December 2024 Acacia billing credits after invoice voiding

The `2024-12-18.acacia` changelog records that voiding an invoice with Billing Credits applied reinstates the applied balance to its Credit Grant. If the grant is past its expiration date, the reinstated credits expire immediately. See [[source-stripe-usage-based-billing-credits-overview#Ledger, available balance, and unused-grant cap|ledger and available balance]] for the separate meanings of those balances and the guide above for Credit Notes (changelog raw lines 5–15, 89–96).

The REST table adds `credits_application_invoice_voided` under `Billing.CreditBalanceTransaction.credit` and changes `credit.type` from the single literal `credits_granted` to an enum containing both values (changelog raw lines 19–27).

## Related pages

- [[stripe-usage-based-billing]] — usage-based billing concept
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-billing-subscriptions-usage-based-billing-credits-2026-12-29|December 29, 2026 · Billing credits]]

- [[raw/stripe-changelog-acacia-2024-12-18-billing-credits-invoice-voiding-2026-11-07|Reinstating invoice-applied Billing Credits, 2024-12-18.acacia]]
- [[raw/stripe-billing-subscriptions-usage-based-billing-credits-2026-11-07|Billing credits guide, captured 2026-11-07]] — full current assigned capture (145 lines)
- [[raw/stripe-usage-based-billing-credits-overview-2025|Billing credits guide, captured 2026-05-05]] — historical raw; reformatted from plain-text paste as documented by its prior source entry
