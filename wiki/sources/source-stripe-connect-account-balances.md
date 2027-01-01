---
title: "November 2026 Connect account balances"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/account-balances"
raw_files:
  - "stripe-connect-account-balances-2026-11-07.md"
tags: [stripe, connect, balance, reserves, transfers]
---

## November 2026 Connect account balances

The November 7, 2026 guide gives the platform and each connected account separate `pending` and `available` balances. Allocation depends on charge type, and the platform can also have `connect_reserved` for connected-account deficits. Retrieve a connected account's Balance in its own context, as illustrated by `Stripe-Account`. A failed inter-account transfer is not automatically retried when funds become available. Explicitly retry if appropriate (raw lines 9–34).

- [[source-stripe-connect-connected-account-reserves#November 2026 connected-account reserves]] — Dated Connect connected-account reserve hold and plan guide.

### Loss responsibility and external debit

Stripe assigns refunds and chargebacks to the account on which the charge was made and offsets negative transactions against future payments where possible. In Accounts v1, read `controller.losses.payments`. In Accounts v2, read `defaults.responsibilities.losses_collector` using `include=defaults`. The guide maps `stripe` to Stripe liability and `application` to platform liability. Payouts to the connected bank or debit card are blocked while negative and resume when the account balance becomes positive (lines 36–52).

If Stripe has not tried an external debit, setting `debit_negative_balances=true` allows it to do so and triggers debits as needed even for manual payouts. The guide lists bank support in Australia, Canada, Europe’s SEPA countries including the UK, New Zealand, and the US. It excludes debit cards for correcting a negative balance and directs readers to an account-type and country FAQ (lines 54–70).

- [[source-stripe-connect-risk-management#November 2026 Connect risk management options]] — Connect risk and loss-management options, eligibility and responsibility.

### Platform reserves and collection

For a deficit the platform must cover, Stripe reserves funds from the platform's available balance. A bank withdrawal depends on the connected account's country. When that withdrawal posts, the connected available balance reaches zero and the platform reserve remains held for an additional three business days. Holds and partial releases use `reserve_transaction`. Stripe can use `connect_collection_transfer` to zero a long-standing deficit. The capture uses both **180 days** and **more than 180 days**, leaving the exact boundary instant unspecified. Retrieve Balance in the platform's own context to inspect its reserves (lines 72–86).

The guide separately describes holding funds in the platform before transfer or in the connected balance before payout. Its compliance holding-period table gives Thailand 10 days, US two years and all other countries 90 days. These are the guide's dated country holding periods, separate from the reserve release and collection timing above (lines 88–105).

- [[source-stripe-connect-cost-passthrough#November 2026 Connect cost passthrough]] — Dated fee collection, passthrough and account balance handling.

- [[source-stripe-payouts#November 2026 Connect manual payouts]] — Dated Connect manual payout schedule, balance and destination handling.

## Related Pages

- [[stripe]] and [[stripe-connect-transfers#Transfers]] — provider and transfer workflows.
- [[source-stripe-api-balance-balance-object#Other balance fields]] — Balance API field reference.

- [[raw/stripe-connect-multiprocessor-payouts-marketplaces-2026-11-07]] — Exact Connect multiprocessor marketplace Money Management v2 chooser.

## Raw Sources

- [[raw/stripe-connect-account-balances-2026-11-07|Connect account balances, 2026-11-07]]
