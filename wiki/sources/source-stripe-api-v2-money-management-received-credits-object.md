---
title: "November 2026 Stripe Money Management v2 Received Credit Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/money-management/received-credits/object"
raw_files:
  - "stripe-api-v2-money-management-received-credits-object-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-05-27-chaps-support-financial-addresses-and-received-credits-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-received-credit-bank-transfers-account-holder-name-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-received-credit-payout-v1-deprecation-2026-11-07.md"
  - "stripe-changelog-clover-2025-12-15-transfers-to-financial-accounts-2026-11-07.md"
  - "stripe-api-v2-money-management-received-credits-object-2026-11-07.md"
tags: [stripe, money-management, api-v2]
---

## December 29, 2026 · The Received Credit object

A Stripe Money Management v2 Received Credit records funds credited to a Financial Account. A `succeeded` credit updates the balance, but delayed availability can still prevent use of the funds.

- Use `amount` for the credit to the Financial Account and `amount_received` for what Stripe received externally before conversion or fees. Read the nullable origin details matching `type`, either `balance_transfer` for an internal Stripe transfer or `bank_transfer` for external bank rails.
- A `pending` credit is still processing. Stripe’s rejection leaves the balance unchanged, while a return to the originator bank deducts the original credit amount.

On November 7, 2026, the ACH example used `bank_transfer.origin_type=us_bank_account` and placed `network` inside `bank_transfer.us_bank_account` (lines 14–29). On December 29, 2026, it uses `bank_transfer.originating_bank_account.type=aba`, puts account details including a null `account_holder_name` under `aba`, and shows `bank_transfer.network=ach` (lines 23–36). The example now includes `amount_received` and `livemode=true` (November lines 9–41, December lines 9–49). Both attributes were already documented, and the attribute definitions remain unchanged (November lines 43–103, December lines 51–111).

Evidence — [[raw/stripe-api-v2-money-management-received-credits-object-2026-12-29|The Received Credit object, December 29]] · The Received Credit object, lines 9–49 for the ACH example. Attributes, lines 59–69, 77–81 and 83–111 for amounts, origin, receiving account, mode and status effects.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Credited amount and originating flow

A `v2.money_management.received_credit` identifies the receiving Financial Account. `amount` is the amount and currency credited to that account. `amount_received` is what Stripe received externally before any conversion or fees. The nullable `balance_transfer` details accompany an internal Stripe balance transfer and the nullable `bank_transfer` details accompany an external transfer such as ACH, wire or RTP (raw lines 43–73, 96–103).

- [[source-stripe-api-v2-money-management-financial-addresses#September 2026 preview Financial Address and Received Credit shapes]] — September preview migration for Received Credit amount and originating-flow readback. Its field definitions and the separately documented later fixture have different coverage.

- [[source-stripe-api-changelog#June 2025 Money Management v2 preview migration]] — 2025-06-30.preview reference. Preview Financial Account, ReceivedCredit and outbound error changes.

### December 2025 preview connected-account Transfer reconciliation

The December 15, 2025 preview documents the platform-side Received Credit for a Transfer from a connected account’s Stripe Balance to the platform’s Financial Account. For reconciliation, handle the nested enum `balance_transfer.type=transfer` and read `balance_transfer.transfer` for the related Transfer ID. Stripe says the ID can be used to access additional transfer details. The note does not document how to create the originating Transfer, account eligibility, timing, availability, or settlement. (December changelog lines 9–20 and 24–28.)

The nested `transfer` enum is separate from the top-level Received Credit `type`. The November 7, 2026 object capture documents top-level `balance_transfer` and `bank_transfer` and illustrates a bank-transfer fixture. It does not enumerate the preview's nested enum or associated Transfer ID. That omission supplies no evidence of removal. (November object lines 9–41, 57–61 and 96–103.)

The REST table lists both additions under the Received Credit object. Python, PHP, Node.js and Go also link their binding rows to the nested type anchor. Ruby, Java and .NET list the balance-transfer binding. The direct REST upgrade uses `Stripe-Version: 2025-12-15.preview`. See [[stripe-money-management-v2#Received Credits|Received Credits]] and [[stripe-connect-transfers#Related routes|Connect Transfer routes]]. (December lines 24–81.)

### May 2026 preview CHAPS financial addresses and received credits

The May 27, 2026 preview announces CHAPS alongside FPS for UK bank-account Financial Addresses and Received Credits. The Received Credit object changes `bank_transfer.gb_bank_account.network` from the literal `fps` to the enum `chaps` or `fps`. Stripe directs UK bank-transfer integrations to handle `chaps` in webhook events and API responses, with existing FPS behavior preserved. The direct REST upgrade uses `Stripe-Version: 2026-05-27.preview`.

The Financial Addresses prose describes accepting CHAPS with GB bank-account credentials. The named REST request enum addition is `network=chaps` on `V2.FinancialAddressCreditSimulation#credit`. See [[source-stripe-api-v2-money-management-financial-addresses-credit#Simulate a Sandbox credit|the Sandbox credit simulation]] for that operation. The changelog leaves a live Financial Address Create input, account access, rail thresholds and hours, and settlement timing unspecified. See [[stripe-money-management-v2#Received Credits]] for the related credit lifecycle.

### June 2026 preview Received Credit bank account holder name

The June 24, 2026 preview adds `bank_transfer.us_bank_account.account_holder_name` to the Money Management v2 Received Credit object. For an inbound US bank transfer, the field returns the originating bank’s account holder name if available. Stripe describes using the reported name to track where the funds came from. The REST row places the field on the US bank account response branch; the direct upgrade uses `Stripe-Version: 2026-06-24.preview` (changelog raw lines 9–21 and 67–74).

The note leaves coverage by network, population timing, null versus omission and the identity verification status of the reported name unspecified. See [[stripe-money-management-v2#Received Credits|Received Credits]] for the operation routes and [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]].

### July 2026 preview Received Credit payout field deprecation

The July 29, 2026 preview changelog changes v2 Received Credit readback for payout-initiated balance transfers. Read `balance_transfer.type=payout` and the accompanying `balance_transfer.payout`. This is the nested discriminator, separate from the top-level Received Credit `type` and the December preview’s `transfer` case above. Stripe directs consumers of `payout_v1` to migrate and says earlier API versions are unaffected. Direct REST uses `Stripe-Version: 2026-07-29.preview`. See [[stripe-money-management-v2#Received Credits|Received Credits]]. (Changelog raw lines 9–26 and 93–104.)

The prose deprecates both the `payout_v1` property and enum value. The REST table marks the property removed, lists the new enum `payout`, and has no row explicitly removing the old enum. The capture gives no fixture, new property shape, nullability, legacy enum coexistence or observed payout outcome. (Changelog raw lines 9–26.)

## Balance and availability by status

| Status | Documented effect |
| --- | --- |
| `pending` | Stripe is still processing the credit. |
| `failed` | Stripe rejected the credit and the existing balance did not change. |
| `returned` | The credit went back to the originator bank and the original amount was deducted from the balance. |
| `succeeded` | The balance reflects the received funds. With delayed availability, the funds might still be unavailable. |

Nullable `status_details` provides details about the status and nullable `status_transitions` gives transition timestamps. The fixture illustrates a succeeded ACH transfer with a success timestamp and omits `amount_received`. The capture leaves actual availability timing and a complete fee schedule unspecified (raw lines 9–41, 51–55, 75–94).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-money-management-v2#Received Credits]]
- [[source-stripe-api-v2-money-management-received-credits-list]]
- [[source-stripe-api-v2-money-management-financial-addresses-credit]]
- [[stripe-treasury-money-movement#Received Credits and Debits]]
- [[source-stripe-api-treasury-received-credits-object]] for the separate v1 object.

- [[raw/stripe-api-v2-money-management-received-credits-2026-11-07]] — Received Credits API family and operation map.

- [[raw/stripe-api-v2-money-management-received-credits-event-types-2026-11-07]] — Received Credits event identifiers and trigger descriptions.

- [[raw/stripe-api-v2-money-management-received-credits-retrieve-2026-11-07]] — Received Credits Retrieve reference.

## Raw Sources

- [[raw/stripe-api-v2-money-management-received-credits-object-2026-12-29|December 29, 2026 · The Received Credit object]]

- [[raw/stripe-changelog-dahlia-2026-05-27-chaps-support-financial-addresses-and-received-credits-2026-11-07|May 2026 CHAPS Financial Addresses and Received Credits changelog]]
- [[raw/stripe-changelog-dahlia-2026-06-24-received-credit-bank-transfers-account-holder-name-2026-11-07|June 2026 preview Received Credit bank account holder name changelog]]
- [[raw/stripe-changelog-dahlia-2026-07-29-received-credit-payout-v1-deprecation-2026-11-07|July 29, 2026 preview Received Credit payout field deprecation changelog]]
- [[raw/stripe-changelog-clover-2025-12-15-transfers-to-financial-accounts-2026-11-07|December 15, 2025 preview connected-account Transfer reconciliation changelog]]
- [[raw/stripe-api-v2-money-management-received-credits-object-2026-11-07|Received Credit object API reference]]
