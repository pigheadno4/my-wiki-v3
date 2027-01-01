---
title: "Stripe Connect funding for connected-account Issuing balances"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/connect/funding"
raw_files:
  - "stripe-issuing-connect-funding-2026-12-29.md"
  - "stripe-issuing-connect-funding-2026-11-07.md"
tags: [stripe, issuing, funding, connect]
---

## December 29, 2026 · Fund Issuing balances with Connect

The Connect platform must fund the connected account’s separate Issuing balance before the associated card can be used. For push funding, Stripe documents immediate availability in that balance in the specified currency once the designated bank account receives the funds.

- US pull funding requires bank verification and an ACH debit mandate. For offline mandates, retain acceptance evidence locally and provide a contact email. Store `Source` tokens locally because Stripe provides no programmatic retrieval or listing after creation. Pass the verified `source` and `destination_balance=issuing` for the top-up.
- Push funding uses reusable instructions per currency. The US route is in beta with private-preview instructions and US-bank-only wires. Euro and UK API access requires an activated Euro-area or UK account. Bank transit time varies. Each sandbox `Fund` call simulates another transfer using a positive integer in minor units and a currency. The US preview test section excludes client libraries.

Transfers from Payments require the Balance Transfer API private beta for Issuing customers. The available Stripe balance caps the transfer, and pending funds cannot be spent. Check `issuing.available` in connected-account context. To request payout to that account’s external bank, use `source_balance=issuing`.

On 2026-11-07, the push sections named the Stripe Account balance and printed a SEPA maximum of 999,999,999.99 GBP despite specifying EUR (lines 110, 116, 211, 217, 312, 318). On 2026-12-29, they explicitly name the Issuing balance and give the maximum as 999,999,999.99 EUR (same lines). Receipt still triggers immediate availability, and the SEPA estimate remains about a day. The revised account ID placeholders and curl quoting preserve the connected-account scope and transfer direction (2026-11-07 lines 416–422 and 2026-12-29 lines 414–420).

Evidence — [[raw/stripe-issuing-connect-funding-2026-12-29|Fund Issuing balances with Connect, December 29]] · Lines 9–46, 78–105, 108–132, 164–177, 209–235, 267–278, 310–336, 366–377 and 409–472.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

[[stripe|Stripe]] documents funding the connected account's separate Issuing balance before card spend. In this November 2026 guide, pull funding is the US default and is unavailable in the EU and UK. Push funding is available in the EU and UK and described as beta or private preview for the US branch. See [[stripe-issuing#Funding|Issuing funding]] (raw lines 9–20 and 108–132).

## Bank funding and sandbox simulation

- **US pull.** Verify the connected account's external bank account and obtain its ACH debit mandate. Retain offline mandate evidence locally and provide a contact email if using that collection path. The illustrated bank token and ACH debit Source belong to the connected account. Verify two microdeposits, then pass the verified Source and `destination_balance=issuing` when creating the top-up. The guide tells the platform to keep its Source tokens retrievable in its own system, stating no API retrieve/list route for those tokens after creation. The guide estimates up to five business days for transfers (raw lines 13–105).
- **Push.** Funding Instructions are reusable for a given currency. The platform's Create examples pass the connected account in `Stripe-Account`. They show ABA details for USD ACH or domestic wire, IBAN for EUR SEPA, and sort-code details for GBP FPS/BACS. Euro/UK instructions cite activated Euro-area or UK accounts. The separate [[source-stripe-issuing-adding-funds-to-your-card-program|funding options overview]] says connected accounts themselves can view routing details only using List Funding Instructions (funding options raw line 64). See [[source-stripe-api-issuing-funding-instructions-create#Inputs and returned instructions|Funding Instructions Create]] (Connect funding raw lines 108–160, 209–265 and 310–363).
- **Sandbox.** The [[source-stripe-api-issuing-funding-instructions-fund#Request and response|Fund helper]] takes a positive integer in minor units and currency and simulates a new transfer on each call. Check the separate test Issuing balance. The US preview subsection states client libraries are unsupported there (raw lines 164–205, 267–307 and 366–406).

> [!warning] Contradiction
> The Connect SEPA rows list EUR currency and print a maximum of 999,999,999.99 GBP. The separate [[source-stripe-issuing-funding-balance#Push funding and regional rails|Issuing balance guide]] prints 999,999,999.99 EUR for SEPA (Connect funding raw lines 116, 217 and 318; Issuing balance raw line 27). The currency labels remain unreconciled.

## Transfer, balance readback and payout

The Balance Transfer API is a private beta for Issuing customers in the guide. Its connected-account example transfers from Payments to Issuing, bounded by the available Stripe balance. Pending transfers are unavailable for Issuing spend. The guide describes instant US transfers available 24×7 and one business day in the UK and euro area (raw lines 409–433).

Retrieve `issuing.available` through Balance Retrieve in connected-account context. The guide's payout example passes `source_balance=issuing` with the connected-account header to pay out to that account's external bank. Keep that Issuing-specific input separate from the generic `source_type` field described in [[source-stripe-api-payouts-create#Source balance and destination|Payout Create]] (raw lines 435–474).

## Raw Sources

- [[raw/stripe-issuing-connect-funding-2026-12-29|December 29, 2026 · Fund Issuing balances with Connect]]

- [[raw/stripe-issuing-connect-funding-2026-11-07|November 7, 2026 capture]]
