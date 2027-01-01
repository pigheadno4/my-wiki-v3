---
title: "Stripe — Connected account financial accounts"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/account-management/connected-accounts"
raw_files:
  - "stripe-treasury-connect-account-management-connected-accounts-2026-12-29.md"
  - "stripe-treasury-connect-account-management-connected-accounts-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## December 29, 2026 · Connected account financial accounts

A Stripe Connect platform requests `money_manager` capabilities on a new or eligible existing Accounts v2 account and collects the required information. The connected account can use a capability once Stripe verifies its requirements and the capability becomes active.

- Start in a sandbox with Treasury for platforms access. The platform must handle requirements collection and the account must have no Stripe-hosted dashboard. Eligibility requires a supported region, a representative in the account’s country and a valid public URL or a product description of at least 10 characters. Stripe recommends more than 30 characters (L21–L46).
- For direct connected account onboarding updates, use the platform API key and `/v2/core/accounts/{id}` without `Stripe-Context`. Hosted onboarding is an alternative. For recipient payout methods, use `Stripe-Context` with the connected account ID followed by a slash and the recipient account ID (L383–L402).

The November 7, 2026 examples used `2026-10-28.preview` and the table required both storage directions per currency. December 29, 2026 uses `2026-12-16.preview` and describes inbound and outbound separately. Both examples still request both for USD, so the omission does not establish that one direction alone suffices (both L51, L268–L280, November L296–L304, December L296–L304). December also clarifies restriction reasons, incomplete websites and direct account update context (both L369–L389), and adds UK and Australian sandbox Confirmation of Payee tests before payout method listing (November L549–L553, December L549–L591).

Evidence — [[raw/stripe-treasury-connect-account-management-connected-accounts-2026-12-29|Connected account financial accounts, December 29]] · L253–L306 for capability requests and direction, L308–L391 for verification and onboarding, L393–L402 for recipient context, L551–L587 for sandbox Confirmation of Payee, L600–L621 for capability status changes.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Treasury for platforms guide described how Connect platforms could request and activate `money_manager` capabilities for connected accounts using Accounts v2, collect onboarding information and configure recipient payout methods. Its examples used `2026-10-28.preview` and began in a sandbox with Treasury for platforms access (L5–L19, L35–L51, L286–L288, L393–L402).

## Key takeaways and detail locators

- Stripe reviewed the account’s URL or product description for compliance. Eligibility required a supported region, a representative based in the account’s country and either a valid public URL or a product description of at least 10 characters. Stripe recommended more than 30 characters. Accounts with multiple owners holding more than 25% each could need additional owner information (L21–L33).
- The platform could create a v2 account or request additional capabilities for an eligible existing account. An existing v1 Account ID could be used in a v2 endpoint. The connected account could not use a Stripe-hosted dashboard, and the platform had to take responsibility for requirements collection (L17–L19, L35–L46, L253–L284).
- Setting `requested` to `true` triggered requirements collection. Activation followed Stripe’s verification. Individual capabilities could require identity and compliance documentation or risk data. If Stripe could not verify information by a deadline or volume threshold, it could suspend functionality or stop payouts from the Stripe balance (L286–L288, L308–L316).
- Individuals, sole proprietorships and companies using `money_manager` had to provide customer-facing and legal business names, legal entity type, business address and phone number, a product or service description, and an industry or merchant category code. They also had to accept both the Treasury for platforms and Stripe terms of service and provide the owner’s legal name, date of birth and residential address. In the US, they also had to provide the owner’s SSN or TIN (L318–L336).
- The platform could retrieve requirements, collect information through its own form and update the account. Alternatively, an account link with `use_case.type` set to `account_onboarding` allowed the connected account to submit information through Stripe-hosted onboarding (L383–L391).
- Holding a currency required both inbound and outbound `business_storage` capabilities for that currency. `received_credits.bank_accounts` enabled financial addresses for inbound credits. Outbound payments went to another entity’s bank or financial account. Outbound transfers went to the same entity’s bank or financial account, and inbound transfers pulled funds from that entity’s external bank account. The guide separately listed external debits and recipient balance and transfer capabilities (L290–L306).
- The Dashboard distinguished active, pending, inactive and restricted capabilities. Only active accounts had access. The platform could resolve outstanding requirements or appeal a prohibited or restricted business designation by providing business details or confirming that the offering had ceased. An upheld designation left capabilities restricted (L338–L351).
- The API retrieval example requested `configuration.money_manager` and `requirements` through GET query parameters. The status instructions associated `restricted` with `rejected.unsupported_business`, while the sandbox creation response also showed `restricted` with `requirements_past_due` and `provide_info` (L142–L154, L248–L249, L353–L369). The guide advised resolving URL errors before requesting capabilities or supplying a product description if the errors persisted (L371–L381).
- For recurring outbound payments to recipient-configured accounts, hosted onboarding collected a payout method. The platform could add others using the connected account ID followed by the recipient account ID, separated by a slash in `Stripe-Context`. The guide described Outbound Setup Intents for bank accounts in more than 50 countries and country-specific endpoints for additional actions (L393–L406).
- The GB example initiated Confirmation of Payee, checked its status and acknowledged it if needed. The US example created a USD bank account for ACH and optionally added a Fedwire routing number for wires (L408–L451, L453–L490). In the GB sandbox Outbound Setup Intent example, payments required action while transfers were eligible. The payout method listing exposed usage status, payout speeds and delivery options (L492–L549, L551–L560).
- The guide identified `v2.core.account[configuration.money_manager].capability_status_updated` as the webhook for requested capability status changes. Its example identified the changed capability and related connected account (L562–L583).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-account-management-connected-accounts-2026-12-29|December 29, 2026 · Connected account financial accounts]]

- [[raw/stripe-treasury-connect-account-management-connected-accounts-2026-11-07|treasury/connect/account-management/connected-accounts · 2026-11-07]]
