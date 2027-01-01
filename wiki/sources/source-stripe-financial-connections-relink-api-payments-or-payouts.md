---
title: "Stripe Financial Connections Relink for Payments or Payouts"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/relink/api/payments-or-payouts"
raw_files:
  - "stripe-financial-connections-relink-api-payments-or-payouts-2026-12-29.md"
  - "stripe-financial-connections-relink-api-payments-or-payouts-2026-11-07.md"
tags: [stripe, financial-connections, relink, payments, payouts]
---

## December 29, 2026 · Relink Financial Connections accounts used for payments or payouts.

Expired or revoked tokenized account numbers prevent payment or payout initiation through payment methods created from the affected Financial Connections account. Relinking that same account restores initiation, while linking a new account requires new payment methods.

- For an exact match, set `relink_options.authorization` and `relink_options.account`. Match `account_holder` or use `null` in the documented holderless flows. Request `payment_method` and only the additional data needed with consent. Check `relink_result.account` because bank authentication alone can succeed without a match.
- To allow another eligible account at the same institution, omit `relink_options.account`, retain the authorization and set `filters.require_payment_method_support=all` and `limits.accounts=1`. Compare the selected ID with existing IDs. One selection can reactivate multiple accounts under the authorization, which matters for `financial_connections.account.reactivated` handling.

On 2026-11-07, lines 22 and 107 already distinguished automatic updates for an existing account from unchanged payment methods for a new account. On 2026-12-29, lines 16–18 explicitly explain the effect of tokenized account number expiration or revocation and restoration through same-account relinking, retaining the distinction at lines 26 and 111. The `isNew` example now negates the membership test (November line 142, December line 146). Only the optional authorization retrieval example changes its version header from `2026-10-28.preview` to `2026-12-16.preview` (November line 252, December line 256).

Evidence — [[raw/stripe-financial-connections-relink-api-payments-or-payouts-2026-12-29|Relink Financial Connections accounts used for payments or payouts., December 29]] · 2026-12-29 lines 11–18, 26–36, 73–103, 109–115, 129–155, 159–177, 216–239 and 246–256.

Related — [[stripe]] · [[stripe-financial-connections]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Financial Connections relink for payments or payouts

The guide configures relink to select one eligible account when verifying bank details for payments or payouts. Pass the returned Session `client_secret` to Stripe.js `collectFinancialConnectionsAccounts` for the intended end user over TLS. Keep the secret out of storage, logs and URLs.

### Relink the exact account

Set `relink_options.authorization` and `relink_options.account` to the existing Authorization and Account IDs. Use the existing `account_holder`, or set it to null in the documented two-step confirmation or deferred Intent flows where the Account has no holder. Request `payment_method` and any additional data needed with user consent. A Session links an account only on an exact match. Resources already created from that Account update with its relinked details, including new tokenized account numbers (TANs).

The client sample treats `relink_result.account` as successful matching. `no_account` means the customer authenticated but did not link the expected account, `no_authorization` means bank authentication was unsuccessful, and `other` indicates an unexpected failure. When authentication succeeds but Stripe cannot match the selected account, the guide suggests setting up a new payment method or external bank account, or retrying with a Session that allows one eligible account at that institution.

### Allow an eligible account at the same institution

Pass `relink_options.authorization` without `relink_options.account` and set `filters.require_payment_method_support=all` and `limits.accounts=1`. An existing linked Account gets updated status, permissions and account numbers, and resources already linked to it use the refreshed details. A new Account leaves existing PaymentMethods unchanged.

The sample labels the existing-ID membership result `isNew`. As printed, it evaluates to true for an ID that already exists. Use the prose’s existing-versus-new distinction when deciding whether to set up a new resource.

### Set up resources for a newly linked account

Enable US bank accounts before creating the SetupIntent. Set its `customer` to the linked Account holder’s Customer, or omit it when the Account has no holder. For payments, the example produces a SetupIntent in `requires_confirmation`. Show the ACH mandate and confirm on the client. For payouts, the guide’s outbound SetupIntent request sets `flow_directions[]=outbound` and `confirm=true`. The next step creates a bank-account token from its PaymentMethod. Include the same Customer in the token request if one was supplied on the SetupIntent.

Relinking one selected Account can also reactivate other Accounts under the same Authorization. This affects `financial_connections.account.reactivated` handling and logic that assumes one selection implies one reactivation. Only the optional Authorization Retrieve example pins `2026-10-28.preview`. The named test institutions exercise stated scenarios in test mode.

## Related Pages

- [[stripe]]
- [[source-stripe-api-financial-connections-sessions-create#November 2026 Financial Connections API relink outcomes]]
- [[source-stripe-api-financial-connections-accounts-object#November 2025 Clover tokenized account number lifecycle]]
- [[source-stripe-financial-connections-relink#November 2026 Financial Connections relink route selection]]

## Raw Sources

- [[raw/stripe-financial-connections-relink-api-payments-or-payouts-2026-12-29|December 29, 2026 · Relink Financial Connections accounts used for payments or payouts.]]

- [[raw/stripe-financial-connections-relink-api-payments-or-payouts-2026-11-07|November 2026 capture]]
