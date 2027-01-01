---
title: "November 2026 legacy Custom connected accounts"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/custom-accounts"
raw_files:
  - "stripe-connect-custom-accounts-2026-12-29.md"
  - "stripe-connect-custom-accounts-2026-11-07.md"
tags: [stripe, connect, custom-accounts, onboarding, legacy]
---

## December 29, 2026 · Using Custom connected accounts

Platforms already using legacy connected account types must check supported-country eligibility and regional restrictions before creating a Custom account through Accounts v1 with `type=custom` and the appropriate requested capabilities. Set `country` to where the individual or business primarily operates if that differs from the platform’s country, which is the default.

- Platforms in the UAE, India and Thailand cannot self-serve and must contact Stripe to begin onboarding. UAE platforms can use only UAE Custom accounts with destination charges without `on_behalf_of` or separate charges and transfers. Platforms outside Mexico need further review to make Mexican Custom accounts settlement merchants.
- The platform owns account-holder interactions, verification collection and fraud screening and bears Custom account losses. The guide requires API version `2014-12-17` or later and a reference to Stripe’s services agreement in platform terms. French platforms must use account tokens. Platforms building their own onboarding must review and update requirements at least every six months.

Save the returned account ID for `Stripe-Account` requests. With only country and capabilities, the account can receive only a small amount of funds. Provide further identity information for payouts and good standing. Monitor `account.updated` through the platform’s Connect webhook and respond as needed.

On 2026-11-07, lines 49 and 89 described country alone as sufficient for creation and limited receipt of funds. On 2026-12-29, line 49 explicitly accounts for `type` and requested capabilities and documents the platform-country default, while line 89 describes limited receipt with country and capabilities. Both captures retained the regional restrictions (lines 37–41) and showed `type=custom`, country and requested capabilities in the same creation instructions and example (lines 57–65). Line 68 changed the wording from cross-border transfers to cross-border payouts and the onward reference from Connect cross-border payouts to Global Payouts, retaining the same payments-balance regions and error conditions. The webhook definition changed without changing the `account.updated` instructions (both dates, line 99).

Evidence — [[raw/stripe-connect-custom-accounts-2026-12-29|Using Custom connected accounts, December 29]] · 2026-12-29 lines 11–28, 30–45, 47–65, 68–70, 72–89 and 91–99

Related — [[stripe]] · [[stripe-connect-accounts]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 legacy Custom connected accounts

The November 7, 2026 [[stripe|Stripe]] guide describes the deprecated Custom type for platforms already using legacy connected account types. The platform owns account-holder interactions, verification collection, and its account-holder dashboard and communications. It can manage bank accounts and payout schedules through the API. If it builds its own onboarding, the guide requires reviewing and updating requirements at least every six months. Stripe describes Account Tokens as mandatory for French platforms and recommended elsewhere in this guide (raw lines 5–28).

### Eligibility and regional rules

The guide lists API version `2014-12-17` as a minimum, requires a platform terms reference to the Stripe services agreement, and says unanswered verification information requests may disable payouts. The platform is responsible for losses incurred by Custom accounts. For the guide's additional-cost definition, a Custom account is active in a month when it has at least one successful payout that month (raw lines 30–45).

The dated self-serve exceptions include UAE, India and Thailand. UAE platforms are limited to UAE Custom accounts and destination charges or separate charges and transfers, with destination `on_behalf_of` unsupported in this branch. Non-Mexico platforms seeking Mexican Custom accounts as settlement merchants require further review. For legacy transfers on the payments balance, the guide names the US, Canada, UK, EEA and Switzerland. It says other described scenarios require the same region and unsupported borders or balances return an error. Use transfers only with permitted charge, top-up or fee flows. Stripe recommends the separate charges and transfers model only when the platform bears liability for connected-account negative balances (raw lines 37–43 and 68–70).

### Account creation and verification

Country identifies where the business or individual primarily operates and drives verification requirements. The illustrated Accounts v1 Create request supplies `type=custom`, country and requested capabilities. Save the returned account ID for connected requests using `Stripe-Account`. The guide says that creation using only country gives limited ability to receive funds. Payout readiness and good standing depend on furnishing additional verification data (raw lines 47–89).

Hosted onboarding and platform-managed collection are distinct paths. For an individual account, providing an `individual` property creates a Person automatically under the described flow. Company accounts and individual accounts without such a property require creating each Person explicitly. After creation, the guide directs the platform to listen for `account.updated` via a Connect webhook. The capture gives no observed verification, payout or webhook result (raw lines 87–99).

## Related Pages

- [[source-stripe-connect-api-onboarding#Create and collect requirements]] — Account collection and verification scope.
- [[source-stripe-api-accounts-create#Controller, capabilities, and field update restrictions]] — Accounts v1 operation reference.
- [[source-stripe-connect-accounts-v2-migrate-integration#November 2026 Connect integration migration to Accounts v2]] — Separate Accounts v2 migration path.

## Raw Sources

- [[raw/stripe-connect-custom-accounts-2026-12-29|December 29, 2026 · Using Custom connected accounts]]

- [[raw/stripe-connect-custom-accounts-2026-11-07|Legacy Custom connected accounts, captured 2026-11-07]]
