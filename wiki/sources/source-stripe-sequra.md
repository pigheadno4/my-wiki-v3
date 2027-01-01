---
title: "Stripe: SeQura Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/sequra"
raw_files:
  - "stripe-payments-sequra-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-sequra-payments-2026-11-07.md"
  - "stripe-payments-sequra-2026-11-07.md"
  - "stripe-sequra-2025.md"
tags: [stripe, bnpl, sequra, buy-now-pay-later, b2b, b2c, spain, installments, eur]
---

## December 29, 2026 · SeQura payments

Offer SeQura for single-use domestic Spanish installment purchases of €29–€3,000. For invoicing, use `send_invoice` for one-off payments on the Hosted invoice page. Subscriptions are unsupported.

- Check business eligibility even after immediate activation. MCC 5262 Marketplaces is prohibited. Accepting connected accounts need `sequra_payments` enabled.
- Buyers have 60 minutes to authorize on SeQura’s page. On expiry the PaymentIntent returns to `requires_payment_method`. Stripe reports the outcome immediately after purchase completion, with settlement on the standard payout schedule.

On 2026-11-07 the guide listed Billing and Invoicing, required `send_invoice` and excluded recurring payments. On 2026-12-29 it explicitly limits invoicing to one-off Hosted invoice page payments and excludes subscriptions (November lines 273, 365–384, December lines 272, 379–391). December adds refund webhook signature verification and replaces the November dispute deadline field `evidence_due_by` with `evidence_details.due_by`. It specifies passing uploaded file IDs in `evidence` when updating the dispute (November lines 312, 331, 345, December lines 311–316, 335, 352).

Evidence — [[raw/stripe-payments-sequra-2026-12-29|SeQura payments, December 29]] · 2026-12-29 lines 9–19, 34–39, 97, 246–272, 307–316, 335–360, 372–406, 416–434

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

SeQura is a single-use installment payment method on [[stripe]]. The 2026-11-07 overview describes domestic EUR payments between Spanish businesses and buyers, for amounts from €29 to €3,000. It lists B2B and B2C and describes instant provisional access with possible post-activation review. The buyer chooses a repayment option and authorizes on SeQura's hosted page. Payment confirmation is immediate in the guide and merchant settlement follows the standard payout schedule (November lines 9–40, 247–270 and 401–421).

## Eligibility and Connect

- November lists **Merchant** and **Platform or marketplace (Connect)** as account types. The same capture separately marks **MCC 5262 Marketplaces** prohibited, and May also listed Marketplaces as a prohibited business category. Account type, category eligibility and capability status are separate checks. Stripe's own restricted businesses and website requirements still apply. November describes restricted MCCs as possibly usable with more account-creation information and permits appeal of capability restrictions through Stripe support. Its MCC table labels every displayed row Prohibited. See the dated tables for individual categories (November lines 17–245, May lines 92–290).
- Accepting connected accounts must have `sequra_payments` enabled. A platform can request it during account creation or by updating an existing account. Direct charges use the connected account as merchant of record and its descriptor according to the Connect section. Destination and transfer charges use the platform as merchant of record. The general buyer-statement section says buyers see SeQura and refers Connect readers to separate descriptor rules. Preserve these documented scopes when identifying a statement entry (November lines 393–421).

- [[source-stripe-sequra#September 2026 Endive SeQura API support]] — 2026-09-30.endive reference. Dated SeQura API support and separate eligibility.

## Integration and outcomes

- The November guide recommends Checkout Sessions and full-page Checkout. It lists Payment Links, embedded form, Payment Element and in-app payments. The separate BNPL product matrix marks Mobile Payment Element supported in November. These product labels do not specify every native implementation. Express Checkout Element is excluded in both dated dedicated overviews. Activate SeQura in Dashboard settings for Stripe frontend products and see the acceptance guide for manual listing (May lines 58–86, November lines 355–384 and 423–427).
- SeQura uses cart items for risk assessment. Checkout sends the Session's line items automatically. With Payment Intents, supply `amount_details[line_items]` on create or update for SeQura to receive item details. Without it, SeQura receives the total only (November lines 386–391).
- Desktops and mobile devices redirect the buyer to the hosted page. If the buyer does not authorize within 60 minutes, the attempt expires and the PaymentIntent returns to `requires_payment_method`. The guide places the completion screen before the customer returns. Verify payment outcome separately from return. After completion, expand `latest_charge` to read `latest_charge.payment_method_details.sequra.transaction_id` (November lines 401–421).
- November supports manual and partial capture and excludes multi-capture, over-capture, extended, flexible extended, incremental and decremental authorizations, re-authorizations, recurring, Setup Intents, `setup_future_usage` and off-session payments. The method page lists Billing and Invoicing, and specifies `send_invoice` for invoices. The November BNPL matrix lists Subscriptions as unsupported and Invoicing as `send_invoice` only. May explicitly excluded Checkout subscription and setup modes. The earlier acceptance guide's seven-day window is for capture after authorization and its 7–120 day terms describe repayment (November lines 272–286 and 365–384, May lines 58–66, May acceptance lines 16 and 1094–1140).

### September 2026 Endive SeQura API support

The September 30, 2026 Endive changelog announces SeQura installments in Spain with Checkout Sessions, Payment Links, and PaymentIntents. SeQura is single-use. The buyer authorizes each transaction, and integrations cannot save it for future payments or use it for subscriptions. The direct REST upgrade specifies `Stripe-Version: 2026-09-30.endive`. See the [[source-stripe-sequra-accept-payment|separate acceptance guide]] for workflow details (changelog raw lines 9–13 and 111–120).

The REST table adds `sequra_payments` to Accounts v1 Create, Update, and object capabilities and to the Accounts v2 Merchant capability on Create, Update, and the Account object. It separately adds `sequra_payments` to `updated_capability` for `v2.core.account[configuration.merchant].capability_status_updated`. See [[#Eligibility and Connect|Eligibility and Connect]] for separate account and charge-type guidance. The schema additions leave individual eligibility and activation unresolved (changelog raw lines 17–28).

The table lists `sequra` on Checkout Session options and Create method-type and exclusion enums, Payment Link method types, PaymentIntent Create, Update and Confirm method data and options, returned PaymentIntent options, Payment Method and Payment Method Configuration surfaces, Charge and payment-record details, and ConfirmationToken test and preview fields. It also lists SetupIntent Create, Update and Confirm payment-method data and selected SetupIntent exclusion enums. These SetupIntent entries describe schema. The release describes a single-use authorization flow and supplies no reusable setup, mandate or subscription workflow. The related changes link to separately documented method-type removals. Keep those request compatibility rules separate from this launch inventory (changelog raw lines 21–28 and 201–211).

## Refunds and disputes

- **Refunds.** Both captures document full and partial asynchronous refunds, up to five minutes, with a 180-day submission limit. November specifies the original payment as the reference date and says refunds cannot be canceled. For a full refund, SeQura cancels remaining installments and returns the amounts already paid to the original card. A partial refund recalculates remaining installments, with money returned only once there are no future installments. Check the Refund object's `status` or `refund.updated` and `refund.failed` events. A failed refund returns the amount to the merchant's Stripe balance, and the merchant must refund the buyer another way (May lines 316–323, November lines 288–312).
- **Disputes.** November says a buyer can file one full dispute per payment within 120 calendar days of purchase. Stripe immediately withholds the amount. The seller has 15 calendar days from dispute creation to submit a single round of evidence. SeQura issues a final decision within 25 calendar days of creation. A merchant win restores the held amount to their Stripe balance, and a buyer win makes the balance charge permanent. The Dashboard or `Dispute.evidence_due_by` gives the deadline. May gave a 12-calendar-day evidence window (May lines 292–314, November lines 294–297 and 314–353).

## May evidence and matrix differences

- The 2026-05-06 SeQura overview describes Southern Europe, lists EU customer locations and Spanish Stripe accounts, and uses EUR. It describes three interest-free or up to twelve installments and a €29 minimum without a stated maximum. November instead says domestic Spain and describes buyer choice without listing the earlier installment counts. The separate May Checkout acceptance guide lists Europe under business locations, a different dated label from the overview's Spanish account list (May lines 8–56 and 88–90, May acceptance lines 16–35).
- The May SeQura overview lists no Connect, in conflict with the May BNPL product matrix's Supported cell. November lists Connect in both captures, with the capability prerequisite in the dedicated guide. May's BNPL API row marks `setup_future_usage` Supported, with its non-card footnote limiting supported use to `off_session`. The November API matrix and dedicated guide mark it unsupported. Both dedicated overviews exclude recurring payments. See [[source-stripe-bnpl-overview]] for the dated product and API matrix rows.

## Related Pages

- [[stripe-bnpl]] — buy now, pay later comparison and SeQura details
- [[source-stripe-sequra-accept-payment]] — separate implementation guide and dated selector

## Raw Sources

- [[raw/stripe-payments-sequra-2026-12-29|December 29, 2026 · SeQura payments]]

- [[raw/stripe-changelog-endive-2026-09-30-sequra-payments-2026-11-07|September 30, 2026 Endive SeQura API changelog]]
- [[raw/stripe-payments-sequra-2026-11-07|SeQura overview, captured 2026-11-07]] — full method overview with MCCs, product support and payment lifecycle.
- [[raw/stripe-sequra-2025|SeQura overview, captured 2026-05-06]] — full 329-line capture with webhook italic formatting fixed and the video URL preserved.
