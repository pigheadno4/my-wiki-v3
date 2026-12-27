---
title: "Stripe — Fund a financial account"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/moving-money/fund-a-financial-account"
raw_files:
  - "stripe-treasury-connect-moving-money-fund-a-financial-account-2026-11-07.md"
tags: [stripe, money-management-v2]
---

## Overview

The November 7, 2026 Treasury for platforms guide described how platforms and connected accounts could fund financial accounts through payments balances, external banks, remote check capture and other financial accounts. It combined v1 Payouts and Balance Settings examples with v2 Money Management workflows and distinguished funding initiation from availability for outbound use (L11–L23, L38–L58, L379–L400, L422–L431, L514–L539).

## Key takeaways and detail locators

- The guide listed instant availability for payments balance funding, transfers from existing financial accounts and automatic transfers when triggered. Bank-initiated funding through a FinancialAddress took one business day, with an initial seven days for the first 5,000 GBP. Linked-bank inbound transfers took 3–5 business days and remote check capture took 2–6 business days (L11–L19).
- Platforms could move their own payments balance to their own financial accounts or a connected account’s balance to that account’s financial accounts. The `2026-06-24.preview` examples used `/v1/payouts` with the financial account as `payout_method` and `Stripe-Account` for the connected account. Test cards could fund the payments balance instantly for testing (L23–L58).
- For bank-initiated funding, the guide advised using only external accounts the sender owned. It required a FinancialAddress with a type matching the financial account’s country. The `2026-06-24.preview` v2 example used `Stripe-Context`. The guide described provisioning as `pending` and instructed readers to retrieve and share credentials when `active`. US, UK and EU examples showed routing numbers, sort codes and IBANs respectively. The US retrieval example requested the account number through an `include` query parameter (L63–L82, L84–L105, L107–L129, L131–L169).
- Inbound transfers were a US and GB private preview. The platform or connected account could initiate a debit from the connected account’s linked external bank account into its financial account. US access covered commercial financial accounts only. Connected accounts needed `money_manager` and active `business_storage.inbound.usd` in the US or `business_storage.inbound.gbp` for UK Bacs (L182–L196, L219–L225, L305–L311).
- The US embedded flow verified ownership and debit authorization, secured a mandate and vaulted bank details as a reusable `usba_*` credential. The server created an AccountSession for `account_management` or `account_onboarding` with `external_account_collection`. Its example paired `2026-06-24.preview` with `embedded_connect_beta=v2`. The alternative API flow required microdeposit confirmation and a `verified` bank account (L190–L217).
- UK Bacs required a valid GB account supporting Bacs debits. The platform had to present the Direct Debit Instructions, collect acceptance and record a past `accepted_at`, IP address and user agent. The captured wording left the directing party and financial account identification incomplete. It included sole-authorizer confirmation and two days’ advance notice of each debit (L223–L235).
- The Bacs mandate example used `2026-10-28.preview` and online acceptance evidence. An optional valid reference prefix could contain at most 10 characters. Stripe checked the GB credential’s ownership within the authenticated compartment and evidence completeness, and reused a pending or active mandate for the same user and credential. A name mismatch required a matching bank account (L237–L267, L292–L294).
- DDI acceptance could take up to three business days. The platform was to show authorization in progress and block new inbound transfers using that credential until activation. The `v2.money_management.inbound_transfer_mandate.activated` event marked the transition from `pending` to `active`. A Bacs request without an active mandate returned an error (L296–L303, L345–L347).
- The USD embedded component offered **Move money**. The `2026-06-24.preview` USD and GBP API examples checked that `usage_status.transfers` was `eligible` and supplied the respective `usba_*` or `gbba_*` credential in `from.payment_method`, with the destination financial account and currency in `to` (L309–L342, L349–L377).
- Inbound transfer webhooks distinguished `bank_debit_queued` from submission for settlement in `bank_debit_processing`. `bank_debit_succeeded` confirmed the bank debit, while `available` signaled usable funds. A debit could fail or the bank could return it days after initial success (L379–L390).
- US Check Scan was a private preview requiring separate access through a Stripe representative. Connected accounts needed `money_manager`, `merchant` and active `us_paper_check_payments`. Platforms could use endorsed check images to create a US Paper Check for a PaymentIntent, with funds going to the connected account’s `payments` financial account (L392–L400).
- For existing financial accounts, the guide directed same-owner movements through OutboundTransfer. It directed payments between different connected accounts or in either direction between a platform and a connected account through OutboundPayment (L422–L427).
- The guide described a ReceivedCredit for each funding transaction, with source details where possible. USD ACH credits could include private-preview `bank_transfer.network_details.ach` data with sales approval. The sandbox-only credit simulation added virtual funds using a network supported for the country and currency. The `2026-06-24.preview` example used `/v2/test_helpers/financial_addresses/{id}/credit` and checked the financial account balance afterward (L18, L429–L454, L485–L512).
- Automatic rules split a connected account’s payments balance during scheduled payouts. The guide specified at least one active financial account, currency support and one destination per currency. Rules could be configured on a manual schedule, but activation required automatic payouts. The `2026-06-24.preview` example used `/v1/balance_settings` with `Stripe-Account` (L514–L539).
- `transfer_up_to_amount` required a bank account for the currency, sent any excess there and transferred the entire balance to the financial account if below the cap. `transfer_all` needed no external bank account. Updates required the complete configuration for the currency. The guide also showed removal and retrieval (L542–L567, L569–L604).

## Related

- [[stripe]]
- [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-treasury-connect-moving-money-fund-a-financial-account-2026-11-07|treasury/connect/moving-money/fund-a-financial-account · 2026-11-07]]
