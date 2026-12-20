---
title: "November 2026 Connect verified information updates"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/update-verified-information"
raw_files:
  - "stripe-connect-update-verified-information-2026-11-07.md"
tags: [stripe, connect, accounts, verification]
---

## November 2026 Connect verified information updates

This [[stripe|Stripe]] guide applies to connected accounts where the platform collects updated information for due or changed requirements. Stripe reviews changes to verified fields and allows 14 days for unresolved verification. Already enabled functionality continues until `requirements.current_deadline`. Additional updates do not extend it. The listed editable fields include business name and type, first and last name, birth date, business tax ID, tax ID registrar and personal ID number. Company verification documents cannot be updated once the company is verified. [Scope, deadline and fields](../../raw/stripe-connect-update-verified-information-2026-11-07.md#L11-L28)

To replace a representative, add a Person if needed and verify the replacement first when possible, as Stripe recommends. Update the old Person to `relationship.representative=false`, then set the new Person to `true`. The 14-day window to designate and verify the replacement starts when the previous representative is unset. Monitor `requirements.currently_due` and `requirements.past_due`; a Person already verified can still have requirements for the role. [Representative change and grace period](../../raw/stripe-connect-update-verified-information-2026-11-07.md#L30-L53)

Changing a verified personal or business Tax ID requires a new Stripe Services Agreement acceptance. The original TIN owner agrees to transfer the account and its balances to the new TIN owner, who assumes the prior owner's Stripe agreements. The personal-ID footnote covers update or resubmission of a verified representative's existing ID number and `ssn_last_4`. The guide says connected-account owners in Brazil cannot change verified personal or business tax IDs. Resolve account requirements and reaccept within 14 days after the Tax ID update, or Stripe pauses charges and payouts. [Tax ID, ownership and grace period](../../raw/stripe-connect-update-verified-information-2026-11-07.md#L55-L65)

For Express, use a single-use Dashboard login link. For accounts without a Stripe-hosted Dashboard, use hosted onboarding or collect reacceptance on the platform when it owns onboarding. The platform-managed flow discloses the transfer and sends the user’s IP address and acceptance timestamp through Accounts v1 Update. `tos_acceptance[date]` must be at or after the account requested the Tax ID update. The capture supplies example disclosure and API documentation without observing completed verification or transfer. [Channels and reacceptance](../../raw/stripe-connect-update-verified-information-2026-11-07.md#L67-L80) · [Accounts v1 acceptance](../../raw/stripe-connect-update-verified-information-2026-11-07.md#L106-L113)

## Related Pages

- [[source-stripe-connect-api-onboarding#Reverification, readiness and remediation]]
- [[source-stripe-api-persons-update#Identity fields and agreement acceptance]]
- [[source-stripe-api-accounts-update#Onboarding and field restrictions]]

## Raw Sources

- [[raw/stripe-connect-update-verified-information-2026-11-07|Connect verified information updates, captured 2026-11-07]]
