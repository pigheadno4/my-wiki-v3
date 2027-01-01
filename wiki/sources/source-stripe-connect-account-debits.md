---
title: "November 2026 Connect Account Debits"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/account-debits"
raw_files:
  - "stripe-connect-account-debits-2026-12-29.md"
  - "stripe-connect-account-debits-2026-11-07.md"
tags: [stripe, connect, account-debits, balances, transfers]
---

## December 29, 2026 · Debit connected accounts

A Stripe Connect platform responsible for negative balances can debit a connected account’s Stripe balance into its own balance to collect processing fees, recover refund funds or correct a balance. If Stripe bears that responsibility, the guide directs the platform to create a customer for each connected account and use Stripe Billing subscriptions.

- Obtain legally binding consent and use the connected account’s default currency. Account Debits cost extra and have a maximum `amount` of 100,000 USD or equivalent. A debit can make the balance negative only with reserves enabled and a bank account in the debit currency. Depending on the connected account’s country, Stripe might then debit its external account, which can fail if unverified.
- In the Dashboard, open the connected account’s **Account balances**, select **Pull funds**, choose the amount and click **Pull**. Alternatively, call `POST /v1/charges` with the connected account ID as `source`. The debit creates a connected-account `Transfer` and a platform `Payment`. The API returns that `Payment`, not a `Charge`.

On November 7, 2026, the requirements said both accounts had to be in the same region, although the international table also listed six directed corridors, including four European rows (lines 27, 35–56). On December 29, 2026, the requirements explicitly allow listed cross-border corridors. Domestic use requires the same country in the US, CA, JP, AU, HK and NZ. European domestic coverage lists SEPA countries, explicitly including EU countries, the UK, Switzerland and Norway. Only US → HK and AU → NZ remain in the international table (lines 27, 35–52).

Evidence — [[raw/stripe-connect-account-debits-2026-12-29|Debit connected accounts, December 29]] · December 29, 2026, lines 15–19 for responsibility and records, 23–31 for requirements, 37–54 for geographic eligibility and 56–81 for Dashboard and API instructions.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect Account Debits

The November 7, 2026 guide describes a platform debiting a connected account's Stripe balance into its own balance to collect processing-related fees, recover a past refund, or correct a balance. The platform must be responsible for connected-account negative balances. For accounts where Stripe bears those losses, the guide points to billing the connected accounts through Stripe Billing subscriptions (raw lines 9–23).

### Requirements and availability

The guide requires legally binding consent and the connected account's default currency. Account Debits incur an additional cost. The maximum is USD 100,000 or equivalent. A debit can create a negative balance only with reserves enabled and a bank account in the debit currency. When a connected account has a negative balance, Stripe might separately auto-debit the external account on file, depending on the connected account's country. The external debit can fail if the external account has not been verified (lines 24–31). See [[source-stripe-connect-account-balances]] for the related balance guide.

The requirements list a same-region rule. The availability section separately documents domestic regions and a directed international corridor table. Domestic rows cover US and CA in the Americas, JP, AU, HK and NZ in Asia Pacific, and SEPA countries in Europe (EU and UK per the capture). The cross-border table gives platform → connected account: US → HK, UK → EU/CH/NO, EU → UK/CH/NO, AU → NZ, CH → EU/NO, and NO → EU/CH. Use the directions as listed. The capture supplies no account-specific eligibility result (lines 27, 33–58).

### Dashboard and API debit

The Dashboard uses **Account balances → Pull funds**. The API route shown calls `POST /v1/charges` with the connected account ID as `source`, producing a connected-account `Transfer` and a platform `Payment`. The response is the platform `Payment`. Despite the endpoint name, the guide explicitly distinguishes it from a `Charge` response. For the separate voucher fee collection workflow, see [[source-stripe-fr-meal-vouchers-connect#Platform fee collection and issuer settlement]] (lines 19, 60–85).

## Related Pages

- [[stripe]] and [[stripe-connect-transfers#Related routes]] — provider and Connect money movement.
- [[source-stripe-connect-account-balances]] — account context, negative balances and reserve handling.
- [[source-stripe-fr-meal-vouchers-connect#Platform fee collection and issuer settlement]] — separately scoped voucher fee route.

## Raw Sources

- [[raw/stripe-connect-account-debits-2026-12-29|December 29, 2026 · Debit connected accounts]]

- [[raw/stripe-connect-account-debits-2026-11-07|Debit connected accounts, 2026-11-07]]
