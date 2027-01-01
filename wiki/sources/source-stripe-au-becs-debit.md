---
title: "Stripe: Australia BECS Direct Debit Payments"
type: source
date_ingested: 2026-05-02
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/au-becs-debit"
raw_files:
  - "stripe-payments-au-becs-debit-2026-12-29.md"
  - "stripe-payments-au-becs-debit-2026-11-07.md"
  - "stripe-au-becs-debit-2025.md"
tags: [stripe, au-becs, becs, australia, aud, bank-debit, mandates, disputes]
---

## December 29, 2026 · Australia BECS Direct Debit payments

Australian businesses can collect domestic AUD payments from Australian bank accounts after approval, additional identity verification and customer mandate acceptance. Show submitted debits as processing until Stripe reports the outcome asynchronously.

- Stripe may review eligibility after activation. Its restricted-business rules and standard website requirements apply. The scheme range is 0.50–99,000,000 AUD. Default account limits are 10,000 AUD per transaction and 10,000 AUD per week across AU BECS debits. Both applicable account limits must be met.
- To reduce duplicate credits, wait for full settlement before refunding through Stripe. Submit full or partial refunds within 90 days of payment and allow typically five business days. You cannot cancel a refund. Stripe cancels a pending refund if the charge fails. If a refund fails and the customer was debited, Stripe returns the amount to your balance and you must refund another way.
- A customer can dispute even a refunded debit through their bank for up to seven years. Stripe publishes no fixed delay from bank contact to dispute creation. `Dispute.reason` gives a category. Disputes are final, with no merchant evidence stage or response deadline. Stripe deducts the disputed amount and a nonrefundable fee.

> [!warning] Contradiction
> The December matrix marks off-session payments unsupported and labels them private preview, while listing `SetupIntent`, `PaymentIntent` with `setup_future_usage` and subscriptions as supported. Those entries do not establish general off-session access.

On November 7, 2026, Stripe described refunds created during processing as waiting for `Charge` success and advised waiting for payment success (lines 81–85, 99–107). On December 29, 2026, Stripe explicitly rules out user cancellation, retains automatic cancellation on charge failure and advises waiting for full settlement to reduce duplicate credits (lines 84–108). The December guide also adds post-activation review guidance, qualifies the unsupported off-session entry as private preview and explains how to display processing and report the final result by webhook (November lines 22–28, 178–183, 249–255 and December lines 22–31, 176–186, 258–272). These edits clarify decisions without establishing a rollout.

Evidence — [[raw/stripe-payments-au-becs-debit-2026-12-29|Australia BECS Direct Debit payments, December 29]] · December 29, 2026 lines 9–55 for activation and limits, 82–134 for refunds and disputes, 136–164 for DDR and Connect ownership, 176–192 for product scope, 205–217 for settlement and 266–272 for confirmation.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Australia BECS Direct Debit is a reusable, delayed-notification, domestic AUD debit for an Australian business and a customer with an Australian bank account. This overview preserves the May 2, 2026 capture and incorporates the November 7, 2026 full capture. A customer's Direct Debit Request (DDR) and Service Agreement authorize future debits; payment submission, final payment success, a successful refund, and available Stripe funds are separate outcomes.

## Key Details

**Access and scope.** The November overview lists AU merchant and Connect platform accounts, AU customers, AUD presentment, domestic coverage, and approval-required access. After requesting access in Payment methods settings, the account must complete additional identity verification. The scheme amount range is 0.50 to 99,000,000 AUD, but this is not the merchant's processing limit. The default account limits are 10,000 AUD per transaction and 10,000 AUD per week across AU BECS debits; actual limits depend on approval and increases. A transaction must satisfy both scheme and applicable account limits.

**Mandate and account identity.** Collect account holder name, BSB, account number, and acceptance of the DDR and its Service Agreement before debit. Checkout and Payment Element collect them by default. A custom `auBankAccount` form must display Stripe's prescribed DDR agreement and standard authorization text and collect acceptance. Retrieve a PaymentIntent with `latest_charge` expanded, read `latest_charge.payment_method_details.au_becs_debit.mandate`, then retrieve the Mandate. With Connect, use the account context owning that payment and mandate; a mandate collected `on_behalf_of` one connected account cannot be reused for another. A customer may revoke via the business or bank. Detaching the associated PaymentMethod cancels the business-side mandate; future debits then require a new DDR. `mandate.updated` reports cancellation or permanent failure and the Mandate becomes `inactive`.

**Processing and settlement.** The November introduction says final success or failure notification takes up to **2 business days** after initiating a debit; the May introduction said up to **3 business days**. Both captures show standard settlement as T+2 at 00:00 UTC for payment success and funds available, with an 18:30 Australia/Melbourne cutoff. T is submission, which can differ from creation after a cutoff or on a non-business day. May's T+0 customer debit is explicitly a sample timeline, not a guarantee. `Charge.payment_method_details.au_becs_debit.expected_debit_date`, also readable through an expanded `PaymentIntent.latest_charge`, is an estimate that can vary. The November customer flow labels the result “submitted” or “processing,” not succeeded; no bank redirect or app switch is described.

**Refunds.** Full and partial refunds must be submitted within 90 days of the original payment. November says they typically take **5 business days** to process; May said **3–5 business days**. A refund created while a Charge is processing begins only if the Charge becomes `succeeded`; Stripe cancels it if the Charge becomes `failed`. This conditional Charge transition is present in both captures. Track Refund `status` in the Dashboard or API and verify `refund.updated`/`refund.failed` webhook signatures. A failed refund returns the amount to the Stripe balance and the customer needs another refund method. Refunds appear as a separate bank credit referencing the original payment descriptor, not a reversal or an explicit “refund” label. Inform customers of the credit; a bank dispute can still create a second credit.

**Disputes.** Customers can dispute through their bank for up to seven years without giving a reason. The full dispute is final and non-appealable, with no inquiry phase or Dashboard/API evidence counter. Stripe deducts the amount and fee, and the fee is not refunded; an agreed return requires a new customer payment. Stripe sends both `charge.dispute.created` and `charge.dispute.closed` events, but neither capture says they are simultaneous. A refund does not prevent a later bank dispute.

**Notifications.** The scheme recommends notice when a mandate starts and before each debit. Fourteen calendar days' lead time is recommended, not mandatory. Stripe sends emails by default, including a pre-debit email the day before the debit. To send merchant notices, turn off Stripe emails, link the mandate, and use verified `payment_intent.processing` events. Include bank-account last four, amount, contact information, and planned debit date. Fixed recurring debits can be grouped in one notice.

**Billing retries.** The May capture titled this feature “Private preview” and described optional insufficient-funds retries for subscription and one-off invoices. The November capture describes enabling Direct Debit retries, at most four automatic retries within 30 days of the original attempt, and no debit-failure fee for Stripe-initiated retries. The newer text does not establish that any particular account has access or has enabled retries. It covers insufficient-funds failure, not every failure reason; separate subscription guidance has an unresolved historical retry contradiction.

**Products and API scope.** The November matrix lists full-page and embedded Checkout, Payment Links, Payment Element, in-app payments, Billing, Invoicing, Customer Portal, Radar, and Connect as supported; Express Checkout Element, Payment Method Messaging Element, Managed Payments, and Terminal are unsupported. Checkout Sessions, PaymentIntents, PaymentIntents with `setup_future_usage`, and SetupIntents are listed supported, but the same matrix marks “Off-session payments” unsupported. The scope of that label is unresolved here; it does not erase the separately documented setup and subscription flows. Manual, partial, multi-, and over-capture are unsupported.

**Statement descriptors and Connect.** The customer bank statement shows a business name and transaction-specific lodgement reference. `PaymentIntent.statement_descriptor` changes the descriptor used in the reference, not the business name. The reference uses the first nine alphanumeric characters followed by a unique suffix, and banks may format it differently. For direct charges the connected account supplies the business name/default descriptor; for destination or separate charges the platform does, unless `on_behalf_of` makes the connected account the source. Stripe does not expose the lodgement reference in the API; reconcile using PaymentIntent and Charge IDs in the owning account context.

**May test example.** The May capture showed test BSB `000000` and account `000123456` with a sample flow link. The November overview does not repeat those credentials; keep them attributed to that dated example, not as proof of current test coverage.

## Related

- [[stripe]] — Stripe company route.
- [[stripe-au-becs-debit]] — AU BECS concept, integration routes, and reciprocal qualifications.

## Raw Sources

- [[raw/stripe-payments-au-becs-debit-2026-12-29|December 29, 2026 · Australia BECS Direct Debit payments]]

- [[raw/stripe-payments-au-becs-debit-2026-11-07|2026-11-07 full AU BECS overview]] — newer factual capture, 279 lines.
- [[raw/stripe-au-becs-debit-2025|2026-05-02 AU BECS overview]] — retained historical factual capture, 234 lines; includes dated sample flow, test credentials, and private-preview label.
