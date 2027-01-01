---
title: "Sending Stripe Global Payouts"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/global-payouts/send-money"
raw_files:
  - "stripe-global-payouts-send-money-2026-12-29.md"
  - "stripe-global-payouts-send-money-2026-11-07.md"
tags: [stripe, global-payouts, payout-intents, outbound-payments, treasury]
---

## December 29, 2026 · Send payouts

Send Stripe Global Payouts from a Treasury financial account through the Dashboard or API. The December 29, 2026 guide adds domestic US RTP instructions and private-preview Verification of Payee checks with a five-minute deadline for covered European payouts.

- The guide recommends `PayoutIntent` for US and UK senders and requires it for UK cross-border payouts. Check available funds and active recipient capabilities. Live requests need a limited-permission secret key. Each direct `OutboundPayment` is one attempt, with the integration responsible for compliance checks, rerouting and retries (lines 63–99, 396–406).
- To request domestic US RTP, set `to.payout_method_options.bank_account.preferred_networks` to `["rtp"]`. Stripe can choose among networks if you supply several. The recipient needs active `bank_accounts.rtp` and a supporting bank. Bank support cannot be checked in advance. The `PayoutIntent` guide gives `preferred_networks_not_available` for unsupported accounts (lines 113–122, 256–288, 514–523, 561–593).
- Private-preview Dashboard VoP covers SEPA payouts within the Eurozone and requires sending within five minutes of the check. Private-preview API VoP requires a fresh `RecipientVerification` before each `OutboundPayment` or `OutboundTransfer` from an EU financial account to an EU bank account. Omit `recipient` for transfers to your own account. Review and acknowledge a close match, no match or unavailable result to proceed, or correct the details and check again. Pass the verification ID in `recipient_verification` for the `OutboundPayment` before expiry five minutes after check creation. Either operation consumes the check. For GBP payouts from a UK financial account to a UK bank account, Confirmation of Payee remains reusable for future payouts from the same sender to the same recipient and bank account until the recipient’s legal name or business type changes. Proceed without a match only if confident of ownership because misdirected funds might be unrecoverable (lines 36–59, 250–252, 414, 449–510).

> [!warning] Contradiction
> The earlier chapter describes the November 7, 2026 general `OutboundPayment` Create reference as requiring a verification ID wherever name verification is mandated and listing an already-consumed error. The December 29 send guide explicitly distinguishes optional ID and reusable UK CoP from mandatory ID and single-use EU VoP for `OutboundPayment` creation (lines 462–464, 484–510). The guide alone cannot establish how the earlier general requirement applies to UK CoP.

November 7, 2026 described more than 160 recipient markets, listed neither `rtp` nor `sepa_instant` in the network tables, covered UK CoP and directed Dashboard users to contact Support for scheduling (lines 7, 32–46, 94–105, 352–423, 504–516). December 29, 2026 says more than 100 markets, adds domestic US `rtp`, Eurozone domestic and cross-border `sepa_instant`, private-preview VoP and a US Dashboard payroll checkbox, and omits the Support instruction (lines 7, 32–59, 111–122, 468–523, 638–652). These edits establish neither a market withdrawal nor universal scheduling access. The live-key instructions now describe a template and checking for missing permissions. The five permissions remain the same (November lines 56–64, December lines 71–81). Standard direct create/retrieve and both statement descriptor examples move from `2026-10-28.preview` to `2026-12-16.preview` (November lines 440–469, 568–618, December lines 540–559, 595–603, 702–752). The new VoP `OutboundPayment` creation example uses `2026-10-28.endive` (December lines 486–508). These are example headers, with no documented migration requirement.

Evidence — [[raw/stripe-global-payouts-send-money-2026-12-29|Send payouts, December 29]] · December 29, 2026 lines 32–59, 63–122, 167–191, 250–296, 331–358, 380–394, 396–414, 449–523, 561–630 and 638–686 cover payroll, keys, review, network selection, verification, recovery, events and scheduling.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 sending Stripe Global Payouts

Send from a Treasury FinancialAccount to a recipient with an active capability for the selected payout method. Dashboard supports a send or receive amount for a converted payout, an optional internal note up to 50 characters and an optional recipient confirmation email. The review screen shows the finalized FX rate when applicable (raw lines 9–30 and 68–82).

Use PayoutIntents for preparation, review, scheduling and retry orchestration. The guide lists US and UK senders and requires PayoutIntents for UK cross-border payouts. Each OutboundPayment is a single attempt. Direct OutboundPayments leave retry, rerouting and pre-payout checks to the integration. Sandbox secret keys work. Live mode requires a restricted key with Recipient Configuration Write, Financial Accounts Read, and Payout Methods, Outbound Payments and Payout Intents Write for the standard integration (raw lines 46–82 and 341–350).

### PayoutIntent review and recovery

Create with the FinancialAccount and source currency, recipient, and amount with currency in minor units. Payout method, preferred network and confirmation method are optional. Stripe chooses among the supplied preferred bank networks, or selects based on recipient method and capabilities if omitted. Automatic confirmation is the default and the method cannot change after creation. Manual confirmation or a regulatory requirement leads to `requires_action` with `next_action.type=confirm`. Review `fields_to_review`, including the applicable estimated fees, FX quote and recipient verification. Confirming moves the Intent to `pending`. If confirmation fails with `payout_intent_fx_quote_expired`, refresh the quote and review the new quote, amounts and fees before confirming again (raw lines 84–180).

Stripe does not retry or reroute failed payouts automatically. For `next_action.type=handle_failure`, read `next_action.handle_failure.failure_reason`. Update an eligible Intent while `pending` or `requires_action`, or confirm it to retry unchanged after any needed FX refresh. Each retry creates a new OutboundPayment. A failed scheduled payout requires a new PayoutIntent. Direct failed or returned OutboundPayments require correcting the cause and creating a new OutboundPayment (raw lines 276–311 and 477–496).

### UK Confirmation of Payee

For GBP payouts from a UK FinancialAccount to a UK bank account, compare the recipient's legal name and business type. Dashboard has a verification flow. PayoutIntents run the check and expose `recipient_verification`. An unacknowledged `close_match`, `no_match`, or `unavailable` result requires action. Confirm to acknowledge after reviewing the recipient, or correct the Account and refresh the verification, or cancel. The guide describes reuse for the same recipient and bank account until legal name or business type changes. Use `status` and `next_action` to decide whether to confirm again (raw lines 32–44 and 182–235).

For a direct GBP OutboundPayment from a UK FinancialAccount to a UK bank account with account number and sort code, complete standalone RecipientVerification before creation. A missing completed check returns `outbound_payment_recipient_verification_missing`. An exact match is `verified`. A close match, no match or unavailable result needs acknowledgement if proceeding. The guide says omitting the verification ID uses the latest CoP check for this recipient and method. It says the check remains reusable until a relevant legal-name or business-type change (raw lines 352–410).

> [!warning] Verification scope
> For the UK Confirmation of Payee flow above, the send guide says Stripe selects the latest check for the recipient and payout method when the verification ID is omitted. It describes reuse for the same recipient and bank account (send guide raw lines 404–408). The separate general Outbound Payment Create reference says a verification ID is required where recipient-name verification is mandated and lists an already-consumed error. The captures leave how these descriptions reconcile unresolved. Reuse in other verification flows is outside this evidence. [Create field description](../../raw/stripe-api-v2-money-management-outbound-payments-create-2026-11-07.md#L96-L97) and [Create error table](../../raw/stripe-api-v2-money-management-outbound-payments-create-2026-11-07.md#L155-L158).
>
> The send guide's direct OutboundPayment Create example uses `2026-10-28.preview` (send guide raw lines 440–459). The separate Create reference example uses `2026-10-28.endive`. The captures give no evidence that these headers explain the difference in wording. [Create request example](../../raw/stripe-api-v2-money-management-outbound-payments-create-2026-11-07.md#L11-L31).

### Scheduling, events and payout options

Dashboard scheduling requires Support access. For the API, set `schedule_options.execute_on` from tomorrow through 180 days out. Stripe does not reserve funds in advance. The Intent stays `pending` until Stripe begins execution at 09:00 in the sender country's local time zone on the scheduled date, creates an OutboundPayment and moves the Intent to `processing`. Arrival can be later. Scheduling is unavailable for Intents requiring confirmation, including manual, UK cross-border and unacknowledged relevant domestic UK CoP. Insufficient funds on the scheduled date moves the Intent to `requires_action` with `next_action.handle_failure.failure_reason=insufficient_funds`. Add funds and create a new Intent to send it (raw lines 504–552).

Verify webhook signatures and retrieve the current object after a thin event. Intent-level state events and attempt-level `under_review` serve different purposes. Posting means funds left the source FinancialAccount. It does not establish recipient receipt (raw lines 313–339 and 481–496).

The guide gives ACH payroll via `preferred_networks` containing `ach` and `preferred_network_options.ach.transaction_purpose=payroll` under bank account payout options. Its statement descriptor examples use `statement_descriptor` at creation. The versioned PayoutIntent core examples, including review and scheduling, use `2026-10-28.endive`. The direct OutboundPayment create/retrieve and both descriptor fixtures shown use `2026-10-28.preview` (raw lines 237–274, 425–475, 526–548 and 554–618).

## Related Pages

- [[stripe]]
- [[stripe-money-management-v2#Outbound Payments]]
- [[source-stripe-global-payouts-recipient-creation#November 2026 Global Payouts recipient creation]]
- [[source-stripe-global-payouts-manage-payouts#November 2026 managing Stripe Global Payouts]]
- [[source-stripe-global-payouts-payout-methods#Sending and receiving amount limits]]
- [[source-stripe-api-v2-money-management-outbound-payments-create#Verification, quotes and approval]]

## Raw Sources

- [[raw/stripe-global-payouts-send-money-2026-12-29|December 29, 2026 · Send payouts]]

- [[raw/stripe-global-payouts-send-money-2026-11-07|November 2026 Global Payouts sending guide]]
