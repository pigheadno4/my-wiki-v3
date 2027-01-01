---
title: "ACH Direct Debit"
type: concept
category: technology
tags: [stripe, ach, bank-debit, us-bank-account, mandates, disputes, financial-connections]
---

## Definition

ACH Direct Debit lets eligible businesses in the documented US and European locations pull funds from customers' US bank accounts, with Canada labeled private preview in the 2026-11-07 capture. API enum: `us_bank_account`. USD presentment, delayed notification, reusable, and not guaranteed — disputes and payment failures remain possible. Account and industry eligibility require separate confirmation.

**Presentment currency**: USD. **Settlement**: the 2026-11-07 capture lists local-currency settlement for eligible merchant Stripe accounts. **Customer location**: US; business locations include the listed European countries and US, with Canada in private preview.

## Settlement

| Type | Timing | Cutoff |
| --- | --- | --- |
| Standard (T+4) | 4 business days | 21:00 ET |
| Faster (T+2) | 2 business days | 14:00 ET (eligible US users only) |

## Mandates

Required before any debit. Two types:

- **Online**: embedded in checkout UI (Stripe-hosted flows handle automatically)
- **Offline**: written/verbal authorization for custom flows

Custom Payment Intents forms must display mandate terms before confirmation. Nacha requires an electronic or hard copy of the mandate. With a billing email, Stripe defaults to sending mandate confirmation and, if microdeposit verification is needed, its verification notification. Custom notification flows also require microdeposit reminders.

## Verification

- **Financial Connections** (instant): customer logs into bank
- **Microdeposits** (delayed): 10-day window to verify; reverts to new payment method if not completed

**Android Financial Connections, `24.2.0`:** The SDK release notes describe a separate, session-enabled verification option for manually entered US accounts: enter the two instant microdeposit amounts without leaving the flow. This is account verification, not instant ACH settlement or a change to the delayed verification window above. See [[source-github-stripe-android]].

- [[source-stripe-api-financial-connections-accounts]] — November 2026 API family for linked Financial Connections Accounts, available operations and refresh events.

- [[source-stripe-api-financial-connections-accounts-object]] — Financial Connections Account link statuses and data-access permissions.

- [[source-stripe-api-payment-intents-verify-microdeposits]] — November 2026 PaymentIntent verification API. The ACH guide supplies the ACH-specific workflow.

- [[source-stripe-ach-direct-debit#September 2024 Acacia Financial Connections payment-method filters|September 2024 Acacia Financial Connections payment-method filters]] — Dated opt-in checking and savings filters on the payment-method collection surfaces.

- [[source-stripe-api-errors#September 2025 Clover Financial Connections payment method errors|September 2025 Clover Financial Connections payment method errors]] — The September 30, 2025 Clover release distinguishes retrying when Financial Connections account numbers are pending from asking the customer to link another account when unavailable.

- [[source-stripe-api-changelog#October 2025 preview Core Vault US Bank Account microdeposits|October 2025 preview Core Vault US Bank Account microdeposits]] — Separate October 2025 preview Core Vault US Bank Account verification operations and object field. See the v1 Intent references for their own verification workflows.

- [[source-stripe-financial-connections-ach-direct-debit-payments#November 2026 Financial Connections for ACH Direct Debit]] — November 2026 ACH verification choices, supplemental data permissions and the payment method account-ID route.
- [[source-stripe-ach-direct-debit#November 2026 ACH alternative verification methods]] — third-party verification circumstances and responsibility for mandates, Nacha compliance and account data.
- [[source-stripe-financial-connections-use-cases#November 2026 Financial Connections use cases]] — payment and payout collection, microdeposit data limits and the standalone data-product flow.

- [[source-stripe-invoicing-ach-direct-debit#Customer entry and pre-collected bank details]] — November 2026 invoice-specific hosted bank entry and verified precollection paths.

- [[source-stripe-invoicing-ach-direct-debit#November 2026 invoicing with ACH Direct Debit]] — Hosted invoice collection with ACH Direct Debit, timing and verification scope.

## Financial Connections Pre-Collected Consent (Stripe.js 9.17.0)

`@stripe/stripe-js@9.17.0` adds optional `preCollectedConsent` to `collectBankAccountForPayment`, `collectBankAccountForSetup`, `collectFinancialConnectionsAccounts`, and `collectBankAccountToken`. Its required fields are `consent` (the server-returned Financial Connections consent object ID) and `collectedAt` (Unix seconds when the customer affirmatively accepted the complete consent text).

This requires beta access and server-side eligibility/validation. Supplying it does not guarantee omission of Stripe's consent pane. It is not a general `confirmPayment` option, proof of an ACH debit mandate, or a replacement for payment/setup confirmation. The package adds declarations, not the hosted Stripe.js implementation. Source: [[source-github-stripe-js]].

## Disputes

> [!warning] Contradiction
> The November 7 guide applies the second-dispute threshold below to Payment Intents. For legacy Charges, a dispute for `debit_not_authorized` or `bank_account_unusable` blocks the bank account immediately. See [[source-stripe-payments-ach-direct-debit-blocked-bank-accounts]].


- **Personal accounts**: up to 60 calendar days
- **Business accounts**: up to 2 business days
- **Final and uncontestable** through ACH network — resolve directly with customer
- A disputed payment invalidates the mandate associated with that PaymentMethod. Resolve the dispute with the customer and collect new mandate authorization before attempting another charge with it.
- For Payment Intents, if a subsequent payment from the same bank account is disputed, Stripe blocks that account from further reuse. This is a same-bank-account threshold, not an unrelated second dispute; the dated 2026-05-02 [[source-stripe-ach-accept-payment]] guide also describes it as more than one disputed payment from that account.

**Proof of Authorization inquiry**: when Stripe requests proof before the bank decides a late return, `charge.dispute.created` can carry `warning_needs_response`; submit authorization evidence only on request and only once via Dashboard or Files API. This inquiry is not an appeal of a final ACH dispute.

## Blocked Accounts

Stripe can block bank accounts on certain ACH returns. Listen for `payment_method.automatically_updated` and inspect `us_bank_account.status_details.blocked`. When Stripe removes a block, the payment method can be reused only if an active mandate exists or a new one is collected.

- [[source-stripe-api-financial-connections-accounts-object#November 2025 Clover tokenized account number lifecycle|November 2025 Clover tokenized account number lifecycle]] — The dated Clover note maps TAN deactivation to a PaymentMethod blocked reason and separates it from external Bank Account payout status and the Financial Connections expiry events.

- [[source-stripe-api-financial-connections-accounts-object#November 2026 Financial Connections tokenized account numbers]] — TAN activation, unusable credentials and recovery across ACH and payout resources.

## Refunds

- Max 180 days from original payment
- 2026-11-07 capture: asynchronous full refunds, up to 3 business days to complete; partial refunds marked unsupported. The 2026-05-02 capture instead listed partial refunds supported and at least 3 business days to process.
- Appears as credit on bank statement (not labeled "refund")

> [!warning] Contradiction
> The two dated ACH captures disagree on partial-refund support and the direction of the three-business-day timing. Neither establishes an effective change date or behavior for a specific historical payment; verify the account and payment before promising either.

## Statement Descriptor

Truncated to first 16 alphanumeric chars; no `<>'"`. Dynamic override via `statement_descriptor` on PaymentIntent.

## Connect

The May and November 2026 Connect guides require `us_bank_account_ach_payments` on the platform and applicable connected accounts. They describe cloning platform-collected methods with duplicated authorization and no new mandate confirmation email. Tell customers the authorization extends to the applicable connected accounts. A mandate authorized on behalf of one connected account cannot be reused for another. Charge type determines the merchant of record and the business displayed in mandate and email flows. See [[source-stripe-payment-method-connect-support]] for the separate May descriptor and settlement tables.

## ACH Subscriptions

Create with `payment_behavior=default_incomplete` + `payment_settings.payment_method_types=['us_bank_account']`. Expand `latest_invoice.confirmation_secret` — use `confirmation_secret.client_secret` on client.

**Microdeposit window**: customers have **10 days** to verify (vs 23h normal `incomplete_expired`), but not past the billing cycle date.

**Default PM must be set manually**: after `invoice.payment_succeeded` with `billing_reason=subscription_create`, update `subscription.default_payment_method` via webhook — not set automatically.

**Trial period**: returns `pending_setup_intent`. Use Setup variants (`collectBankAccountForSetup`, `confirmUsBankAccountSetup`). SetupIntent `succeeded` → automatically sets subscription `default_payment_method`.

## Billing Retries

Max 2 retries; within 40 days of original payment. For recurring subscriptions or one-off invoices.

## Nacha Compliance (effective 2026-03-20)

Nacha requires `PURCHASE` in the Company Entry Description for e-commerce ACH debits (WEB or TEL SEC code, consumer, physical/digital goods). Excludes services, donations, and bill payments.

**Configure via Dashboard** — Settings > Payment methods > ACH Direct Debit > ACH classification → auto / all goods / none.

**Configure via API** (per-transaction): `payment_method_options.us_bank_account.transaction_purpose` on PaymentIntent:

- `goods` — adds `PURCHASE` label
- `services` / `other` — no label
- Omitted — falls back to Dashboard setting, then auto-classify

> [!warning] Contradiction
> The November 7 [[source-stripe-ach-nacha-compliance]] guide qualifies the earlier description of a global Dashboard setting. The platform setting covers direct charges on the platform account, plus destination charges and separate charges and transfers without `on_behalf_of`. For direct charges on connected accounts or charges with `on_behalf_of`, use Settings > Connect > Payment methods > ACH Direct Debit > Configure Nacha classification.

- [[source-stripe-ach-direct-debit#February 2026 Clover ACH transaction purpose|February 2026 Clover ACH transaction purpose]] — February 2026 Clover changelog gives the optional PaymentIntent input, its `unspecified` default, and operation/readback scope.

## SEC Codes

Standard Entry Class (SEC) codes define how a customer authorized the transaction. **When no mandate collection method is specified**, the captured Stripe guide says WEB is the default for consumer bank accounts and CCD for business bank accounts.

| Code | Name | Use case |
| --- | --- | --- |
| WEB | Internet/Mobile Initiated | Consumer, internet or mobile; refunds use PPD |
| CCD | Corporate Credit or Debit | All `account_holder_type=company` PaymentMethods |
| PPD | Prearranged Payment and Deposit | Standing or single-entry consumer authorization in writing, signed **or otherwise authenticated**; provide a copy to the customer; the captured PPD mandate flow uses `collection_method: 'paper'` |
| TEL | Telephone-Initiated | Oral authorization over phone; November 7, 2026 capture labels private preview; single entries only, no standing or recurring TEL entries |

PPD requires offline customer acceptance and `payment_method_options.us_bank_account.mandate_options.collection_method: 'paper'` in the captured examples. For TEL, the November guide permits either a qualifying direct existing merchant-customer relationship **or**, without one, a customer-initiated telephone call; an affiliate-only relationship does not qualify. It also requires commercially reasonable identity and routing-number verification and explicit oral authorization containing online-mandate information and a customer inquiry number. Capture that authorization through an audio recording (subject to applicable recording law) or written notice **before the first debit**; the guide's sample wording is not prescribed verbatim. See [[source-stripe-ach-sec-codes]].

> [!warning] Contradiction: the previous concept said TEL was private beta and universally required an existing relationship. The November 7, 2026 capture labels it private preview and includes the customer-initiated-call alternative. Neither capture proves access for a particular account.

## vs Instant Bank Payments

| | ACH Direct Debit | Instant Bank Payments |
| --- | --- | --- |
| Confirmation | Up to 4 business days | Instant |
| Failure protection | Financial Connections data | Bank-initiated returns guaranteed by Stripe |
| Cost | Lower | Higher |
| Best for | Large/recurring B2B | Instant confirmation needed |

ACH takes precedence over Link Instant Bank Payments for the same eligible transaction. See [[source-stripe-instant-bank-payments]] for dated object-specific request rules and the unresolved Mobile Payment Element disagreement between the dedicated guides and [[source-stripe-bank-debits|combined bank-debits matrix]].

## Sources

- [[source-stripe-payments-ach-direct-debit-blocked-bank-accounts]] — November 7, 2026 ACH block diagnostics, removal events and reason-specific recovery evidence. The second-dispute threshold applies to Payment Intents. Legacy Charges blocks immediately for `debit_not_authorized` or `bank_account_unusable` disputes.
- [[source-stripe-ach-migrate-from-processor#November 2026 · payments/ach-direct-debit/migrating-from-another-processor]] — November 7, 2026 guide to migrating verified ACH Direct Debit accounts from another processor through a Stripe-assisted import or a manual SetupIntent flow with a temporary, Stripe-enabled verification bypass.


- [[source-stripe-ach-direct-debit]] — primary source: settlement, mandates, disputes, verification, refunds, Connect, testing
- [[source-stripe-ach-accept-payment]] — integration guide: Checkout/Elements/PaymentIntents, verification options, Financial Connections, payment reference, target debit date
- [[source-stripe-ach-set-up-payment]] — save for future: dated 2026-05-02 Checkout setup mode, Elements and iOS/Android/React Native SetupIntent variants, Financial Connections and microdeposit verification; 2026-11-07 base URL is a five-route navigation index, with variant instructions not fetched
- [[source-stripe-ach-migration]] — dated legacy-to-Payment Intents/Checkout migration: T+6 versus T+4 (conditional T+2), active mandates, conditional balance-type updates, rare two-microdeposit fallback, and branch-specific webhook matrix; payout descriptors might differ
- [[source-stripe-legacy-apis]] — April and November Older APIs overview and the separate November ACH with Charges restriction on new legacy onboarding. See the current ACH routes above.
- [[source-stripe-ach-migrate-bank-accounts]] — 2026-05-02 full legacy BankAccount migration guide: verified-account prerequisites differ for Checkout and Payment Intents, with active mandate for the latter and mandate acknowledgment before Invoicing/Subscriptions defaults; 2026-11-07 base URL is a two-variant index
- [[source-stripe-subscriptions-ach-debit]] — ACH subscription setup: 10-day microdeposit window, default PM webhook required, trial flow via SetupIntent, Checkout delayed notification events, test account table
- [[source-stripe-ach-migrate-from-processor]] — migrate from another processor: Stripe-managed vs self-service, verification_method skip, raw bank details SetupIntent
- [[source-stripe-ach-sec-codes]] — SEC codes: WEB/CCD/PPD/TEL definitions, defaults, PPD paper mandate examples, and November 7 private-preview TEL conditions
- [[source-stripe-ach-nacha-compliance]] — Nacha compliance (2026-03-20): PURCHASE label requirement, transaction_purpose API field, Dashboard classification setting

- [[source-stripe-ach-deprecated]] — November 2026 historical Charges guide for banking verification, legacy charge events, and disputes and refunds.

- [[source-stripe-ach-deprecated#Customer Bank Accounts API overview]] — 2026-11-07 Customer bank-account endpoint map and event families, with Connected Account transfer destinations separately scoped.
- [[source-stripe-legacy-apis#List a Customer's legacy bank accounts]] — 2026-11-07 List API and pagination for legacy Customer bank accounts, with the conflicting default-source visibility documented.
- [[source-stripe-api-customer-bank-accounts-object#Customer bank account verification]] — 2026-11-07 API object reference for saved Customer bank account identity and verification states.
- [[source-stripe-legacy-apis#Update a Customer's legacy bank account]] — 2026-11-07 REST reference for editable holder fields and metadata on a Customer-owned bank source.

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-bank-account-token-to-payment-method#December 29, 2026 · Makes us_bank_account.token parameter generally available|Makes us_bank_account.token parameter generally available]] — Stripe `2026-12-16.endive` changelog on general availability of `us_bank_account.token` for creating US bank account payment methods from bank account tokens obtained through manual entry in a Financial Connections Session.
- [[source-stripe-js-payment-intents-confirm-us-bank-account-payment#December 29, 2026 · Confirm an ACH Direct Debit payment|Confirm an ACH Direct Debit payment]] — December 2026 Stripe.js reference for confirming ACH Direct Debit PaymentIntents with `stripe.confirmUsBankAccountPayment`, including the corrected account type spelling and unchanged default.

- [[source-stripe-changelog-endive-2026-10-28-us-bank-account-external-token-parameter-support#December 29, 2026 · Adds Plaid processor tokens for ACH Direct Debit payment methods|Adds Plaid processor tokens for ACH Direct Debit payment methods]] — Stripe `2026-10-28.preview` changelog for creating verified ACH Direct Debit payment methods with Plaid processor tokens, including Intent updates and upgrade steps.

- [[source-stripe-payments-ach-direct-debit-plaid-processor-token-integration#December 29, 2026 · Use Plaid processor tokens with ACH Direct Debit|Use Plaid processor tokens with ACH Direct Debit]] — December 2026 Stripe guide to Plaid-verified US ACH payments and setup for Accounts v2 customers or Customers v1 on `2026-10-28.preview`, including mandate duties and adding a payout bank account for an Accounts v1 connected account when the platform has permission to create external accounts for it.

- [[source-stripe-ach-migration#December 29, 2026 · Migrating to new ACH Direct Debit APIs|Migrating to new ACH Direct Debit APIs]] — Stripe ACH Direct Debit migration guide covering legacy payment identification, mandate requirements and asynchronous Checkout payment outcomes

- [[source-stripe-ach-direct-debit#December 29, 2026 · ACH Direct Debit payments|ACH Direct Debit payments]] — Stripe ACH Direct Debit guide for US bank accounts, including manual verification fallback, partial refunds and in-app payment support.
- [[source-stripe-financial-connections-use-cases#December 29, 2026 · Financial Connections use cases|Financial Connections use cases]] — Financial Connections use-case guide for ACH, Canadian PAD in public preview, Connect payouts and financial data access.
- [[source-stripe-financial-connections-ach-direct-debit-payments#December 29, 2026 · Collect a bank account to use ACH Direct Debit payments with account data|Collect a bank account to use ACH Direct Debit payments with account data]] — December 2026 Stripe guide to ACH verification fallback, failed instant verification and Financial Connections data access.
