---
title: "Stripe — Build an integration with Treasury for platforms"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/build-an-integration"
raw_files:
  - "stripe-treasury-connect-build-an-integration-2026-12-29.md"
  - "stripe-treasury-connect-build-an-integration-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## December 29, 2026 · Build an integration with Treasury for platforms

Stripe’s v2 preview guide shows Connect platforms how to onboard a connected account, simulate funding its financial account and pay a third party’s bank account in a Treasury for platforms sandbox. The platform must be responsible for requirements collection and the connected account must have no Stripe-hosted dashboard.

- Use the platform API key for account updates. Put the account being updated in `/v2/core/accounts/{id}`. Omit `Stripe-Context` for a direct connected account. For a recipient, use its owning connected account ID as context for creation, updates and Account Links, with the recipient ID in the link’s `account` parameter (L229–237, L476–484, L546–550).
- Use the connected account ID followed by `/` and the recipient ID as `Stripe-Context` for `OutboundSetupIntent` creation and payout method listing. Use only the connected account ID for the outbound payment. The guide also describes onboarding attaching a bank payout method for recurring payouts without explaining when separate setup is needed (L552–560, L591–618).

> [!warning] Contradiction
> The instructions direct funds from the connected account’s financial account to the recipient’s bank account. The example `description` instead names a platform financial account and a connected account financial account. The response shows USD `value` fields of 1000 debited and 780 credited without explaining the difference (L604–625, L642–649, L665–671).

On November 7, 2026, Stripe said to update the connected account and follow the same onboarding process for recipients (L229–237, L547–549). On December 29, 2026, it specified the platform API key, the update path and distinct request contexts for direct connected accounts, recipients and recipient Account Links (L229–237, L546–550). Initial connected account creation and payout method listing examples moved from `2026-10-28.preview` to `2026-12-16.preview` (November L27, L599, December L27, L600). Payout method setup and outbound payment creation retained `2026-06-24.preview` and their respective contexts (November L553–559, L603–609, December L554–560, L604–610).

Evidence — [[raw/stripe-treasury-connect-build-an-integration-2026-12-29|Build an integration with Treasury for platforms, December 29]] · Create a connected account L13–27, Onboard the connected account L229–237, financial address and funding L307–317, L395–434, Onboard the recipient L546–550, payout setup and payment L552–560, L591–625, L642–677.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide walked Connect platforms through a Treasury for platforms sandbox integration using v2 preview APIs. It covered onboarding a connected account, creating and funding its financial account, and paying a third-party recipient through a bank payout method (L5–L22, L229–L249, L398–L426, L477–L485, L590–L624).

## Key takeaways and detail locators

- The guide required a sandbox with Treasury for platforms access, a connected account without a Stripe-hosted dashboard, and platform responsibility for collecting requirements. It also allowed a v1 Account to be specified in a v2 endpoint. The platform could collect information through its own form and update the account or send an account onboarding link for a Stripe-hosted interface (L13–L22, L229–L237).
- `money_manager` covered financial accounts and addresses, `merchant` covered card payments, and `recipient` covered receiving v1 transfers from the platform. The initial example applied only `merchant` and `money_manager`. Its requested money management capabilities were restricted because requirements were past due (L15–L18, L110–L130, L132–L214).
- The examples used `2026-10-28.preview` for initial connected account creation and payout method listing. They used `2026-06-24.preview` for financial account and address creation, simulated funding, balance retrieval, recipient creation, payout method setup and outbound payment creation (L24–L30, L243–L254, L310–L318, L402–L413, L428–L432, L481–L486, L555–L569, L596–L609).
- The guide used the connected account ID as `Stripe-Context` to create a USD storage financial account. It directed platforms to match the financial address type to the account country for incoming funds or third-party outbound payments. The examples showed US routing details in USD, a UK sort code in GBP and an EU IBAN in EUR (L239–L258, L308–L342, L346–L394).
- The guide instructed platforms to wait for an address to become `active` before retrieving and sharing bank details. The UK and EU examples nevertheless displayed credentials while `pending` (L346–L396).
- The sandbox test helper simulated an incoming ACH credit. Live funding was described separately as using an external bank account. The simulation returned `accepted` and created a `ReceivedCredit`. The guide directed platforms to retrieve the financial account to verify receipt, illustrating an available balance increase from 78 USD to 328 USD (L398–L446).
- For a third-party payout, the guide created a separate recipient-configured v2 Account, requested local bank account capability and used the connected account onboarding process. Both `OutboundSetupIntent` creation and payout method listing used a `Stripe-Context` path consisting of the connected account ID followed by the recipient ID, separated by `/` (L477–L514, L547–L569, L590–L600).
- The guide described explicit payout method creation through an `OutboundSetupIntent` and also said onboarding attached a bank payout method for recurring payouts. It did not explain when each applied (L551–L594).
- The outbound payment request used only the connected account ID in `Stripe-Context` and specified its financial account as the source and the recipient and payout method as the destination. The sandbox response showed `posted` with a pending trace ID. The webhook section linked to financial account events without giving event-specific handling instructions (L603–L623, L655–L676, L682–L684).

> [!warning] Contradiction
> The payment instructions described a payout from the connected account’s financial account to a recipient’s bank account, while the example description named a platform financial account as the source and a connected account financial account as the destination. The response also showed USD values of 1000 debited and 780 credited without explaining the difference (L603–L624, L641–L648, L664–L670).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-build-an-integration-2026-12-29|December 29, 2026 · Build an integration with Treasury for platforms]]

- [[raw/stripe-treasury-connect-build-an-integration-2026-11-07|treasury/connect/build-an-integration · 2026-11-07]]
