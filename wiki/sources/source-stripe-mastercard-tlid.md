---
title: "Stripe: Mastercard Transaction Link ID (TLID)"
type: source
date_ingested: 2026-05-01
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/cards/mastercard-tlid"
raw_files:
  - "stripe-payments-cards-mastercard-tlid-2026-11-07.md"
  - "stripe-mastercard-tlid-2025.md"
tags: [stripe, mastercard, tlid, cit, mit, network-transaction-id, compliance]
date_updated: 2026-12-20
---

## November 2026 · payments/cards/mastercard-tlid

The November 7, 2026 guide confirms Mastercard’s June 2 retention and October 23 transmission requirements for 2026. It qualifies the earlier description of automatic handling. Stripe stores and returns TLIDs when Mastercard supplies them and sends them for merchant-initiated transactions when the customer originally saved the card on Stripe. Users might need to supply missing TLIDs.

- **Identifier and network transaction IDs** (`Mastercard Transaction Link ID`, L9 and `Review the timeline`, L20). Mastercard generates a unique 22-character, case-sensitive alphanumeric TLID for each transaction. It can include `-` and `_` and links authorization and clearing messages. Network transaction IDs continue in parallel, with no changes expected.
- **June 2, 2026** (`Review the timeline`, L16 and L24). Mastercard requires payment processors to retain TLIDs from cardholder-initiated transactions (CITs) and make them available to users. The timeline table specifically identifies CITs that set up future card use.
- **October 23, 2026** (`Review the timeline`, L18 and L25). Mastercard requires processors to send the original CIT’s retained TLID with all subsequent merchant-initiated transactions (MITs). Users might need to provide the TLID if Stripe lacks it.
- **Automatic handling and retrieval** (`Understand the impact`, L29–L33). Stripe stores and returns TLIDs for all businesses when Mastercard provides them. The Charge field is `payment_method_details.card.transaction_link_id`.
- **Earlier CITs** (`Understand the impact`, L31). For a CIT processed before June 2, 2026, Stripe follows Mastercard’s recommendation and sends the TLID from the earliest authorized MIT after June 2, 2026.

> [!warning] Contradiction
> The May 1 summary describes automatic MIT transmission when Stripe processed the original CIT. The November guide specifies that the customer originally saved the card on Stripe (`Understand the impact`, L29). Processing the original CIT alone is insufficient evidence for that condition. The May summary’s Account Status Inquiry (ASI) coverage and “economically related TLID” terminology remain historical details. The November timeline does not explicitly mention either.

See [[stripe-payment-methods]].

## Summary

Mastercard is introducing a Transaction Link ID (TLID) requirement in 2026, linking CITs and MITs. Stripe handles TLID storage and propagation automatically.

## Key Details

**TLID**: 22-char alphanumeric case-sensitive identifier (A-Z, a-z, 0-9, `-`, `_`). Links authorization and clearing messages. Runs in parallel with NTID (no NTID changes).

**Timeline**:
- **June 2, 2026**: must retain TLIDs from CITs that store card credentials + Account Status Inquiry (ASI) requests
- **October 23, 2026**: must send the retained TLID with all subsequent MITs as "economically related TLID"

**Stripe handling**: stores TLIDs for all businesses automatically; populates on MITs if Stripe processed the original CIT. For CITs before June 2, 2026 → sends TLID from earliest authorized MIT after that date.

- [[source-stripe-api-charges-object#June 2026 Dahlia Mastercard and Maestro Charge transaction link ID]] — 2026-06-24.dahlia reference. Dated Charge transaction link ID and separate network transaction ID.

## Related

- [[stripe]]

## Raw Sources
- [[raw/stripe-payments-cards-mastercard-tlid-2026-11-07|payments/cards/mastercard-tlid · 2026-11-07]]

- [[stripe-mastercard-tlid-2025]] — verbatim webpage content
