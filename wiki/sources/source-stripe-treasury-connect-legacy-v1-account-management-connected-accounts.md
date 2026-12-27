---
title: "Stripe — Working with connected accounts in Treasury for platforms legacy v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/account-management/connected-accounts"
raw_files:
  - "stripe-treasury-connect-legacy-v1-account-management-connected-accounts-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described connected account eligibility, required capabilities and owner onboarding for legacy Treasury for platforms v1. Stripe warned against building a new v1 integration because it lacked many features introduced in Treasury for platforms v2 (L5–L15).

## Key takeaways and detail locators

- The platform needed a Connect integration. Eligible connected accounts, including qualifying Custom accounts, had no Stripe-hosted dashboard. The platform was responsible for collecting requirements, covering losses, vetting accounts for fraud, maintaining a minimum API version, communicating terms updates, handling information requests and providing support (L13–L17).
- Stripe recommended creating sandbox accounts before live accounts. Test accounts could neither move real money nor be used in live mode. The guide showed how to supply test values to satisfy onboarding requirements for testing (L21, L137–L157).
- Platforms could check existing account types in the Dashboard or with `GET /v1/accounts` (L23–L61).
- Legacy Treasury for platforms required both `transfers` and `treasury`. All connected accounts required `transfers`. Platforms could request both capabilities at creation with `POST /v1/accounts` or later by updating the account. Requesting `treasury` added required fields (L19, L69–L74, L117–L129).
- Issuing cards also required `card_issuing`. ACH transfers to or from an external account also required `us_bank_account_ach_payments` (L76–L78).

> [!warning] Contradiction
> The guide described the creation request as including all options, but it omitted `us_bank_account_ach_payments`. The sample response showed that capability as inactive and omitted `transfers`, which the request included (L69–L110). The onboarding introduction listed only hosted and custom onboarding, while a separate section also described embedded onboarding (L135, L189–L193).

- The seller or service provider had to supply the identity information in `requirements.currently_due` to enable charges, payouts and all requested financial account features. Stripe recommended hosted onboarding. Embedded onboarding used the Accounts API to generate a validated form inside the platform’s application (L131–L135, L189–L193).
- Hosted onboarding required the platform’s brand name, color and icon. The platform created an `AccountLink` with `POST /v1/account_links` and had to redirect the authenticated user to its URL from within the platform’s application. Stripe warned against emailing, texting or otherwise sending the URL directly to the user (L159–L167).
- For custom onboarding, the platform had to update the relevant `Account` and `Person` objects, confirm that the owner had read and accepted the Treasury for platforms Agreement, and monitor compliance changes (L161, L195–L199).
- Both entity groups required business details and acceptance of Stripe and Treasury for platforms terms. Individuals and sole proprietorships could supply an SSN, ITIN or EIN as the entity tax ID. Companies required an EIN and the owner’s or representative’s ownership percentage. Both groups required personal details and a full SSN, or an ID document scan for non-US persons or when the SSN could not be verified (L212–L254).
- For onboarding to be complete, the platform had to receive an `account.updated` webhook confirming that `treasury` and each additionally requested capability (`card_issuing`, `us_bank_account_ach_payments`, or both) were active. The guide reported onboarding in under five minutes specifically for platforms partnered with Evolve Bank & Trust (L256–L275).
- Subsequent information requirements arising from regulatory changes appeared in `Account.requirements.eventually_due` (L277–L279).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-account-management-connected-accounts-2026-11-07|treasury/connect/legacy/v1/account-management/connected-accounts · 2026-11-07]]
