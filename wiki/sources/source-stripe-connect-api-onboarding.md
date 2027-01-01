---
title: "November 2026 Connect API onboarding"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/api-onboarding"
raw_files:
  - "stripe-connect-service-agreement-types-2026-12-29.md"
  - "stripe-issuing-connect-tos-acceptance-2026-11-07.md"
  - "stripe-connect-updating-service-agreements-2026-11-07.md"
  - "stripe-connect-service-agreement-types-2026-11-07.md"
  - "stripe-connect-api-onboarding-2026-11-07.md"
tags: [stripe, connect, accounts-v1, onboarding, verification]
---

## December 29, 2026 · Service agreement types

To sign a connected account to a `recipient` agreement, create it with Accounts v1 and set `tos_acceptance[service_agreement]` to `recipient`. The December 29, 2026 guide says Accounts v2 requires no agreement type setting and cannot sign accounts to `recipient`.

- The guide applies when the platform is liable for negative balances and its connected accounts lack full Stripe Dashboard access. A `full` agreement establishes a direct relationship with Stripe and allows the account to process card payments and request `card_payments` (lines 9–19).
- Under `recipient`, the recipient has a service relationship only with the platform and cannot process payments or request `card_payments`. Transfers take an additional 24 hours to become available in the connected account’s balance. Check supported countries in the required verification information. The guide points to Global Payouts for cross-border payouts in certain regions. Stripe offers no direct recipient support, but the platform can contact Stripe on the recipient’s behalf (lines 23–29).
- Both Accounts v1 Create examples request `transfers`. The guide also shows changing the type through Account Update before acceptance. After acceptance, a change fails and the platform must create a new account to use another type (lines 39–76).
- To choose a `recipient` agreement for connected accounts with Express Dashboard access, select **Transfers** with the **Restricted Capability Access** icon in Connect Configuration settings. The platform can override those settings for an individual account by specifying its capabilities and agreement type through the Accounts API (lines 78–82).
- Stripe handles acceptance in hosted and embedded onboarding. With API onboarding, the platform must attest that the user saw and accepted the agreement (lines 84–86).

On November 7, 2026, the guide showed Accounts v1 Create and Update examples without explaining the Accounts v2 limitation (lines 31–72). On December 29, 2026, it explicitly directs platforms needing `recipient` to Accounts v1 and says v2 requires no agreement type setting and cannot sign accounts to `recipient` (lines 31–41). The examples still request `transfers` on creation, and changing type after acceptance still requires a new account (November 7, lines 39–72, December 29, lines 43–76). December also explains that cross-border payouts let platforms in certain regions transfer funds to a connected account in another region using that account’s local currency. Both captures point to Global Payouts (line 29 in each). The edits establish neither when the v2 limitation began nor an expansion of eligibility.

Evidence — [[raw/stripe-connect-service-agreement-types-2026-12-29|Service agreement types, December 29]] · December 29, 2026, lines 9–29 for scope and agreement effects, 31–37 for Accounts v2 limitations, 39–76 for Accounts v1 Create and Update, 78–82 for Express Dashboard settings and 84–86 for acceptance.

Related — [[stripe]] · [[stripe-connect-accounts]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect API onboarding

The November 7, 2026 guide describes a platform-built Accounts v1 onboarding flow. The platform owns account interactions, required information collection and updates at least every six months, and must track changing requirements. Stripe recommends embedded onboarding for a customized experience. Country, service agreement, requested capabilities, business type and company structure affect required information. The guide calls country, service agreement and Dashboard type immutable and directs platforms to create a replacement account to change one of those fields (raw lines 5–54).

- [[source-stripe-connect-embedded-onboarding#November 2026 embedded Connect onboarding]] — Dated Connect embedded onboarding requirements and Account Sessions.

- [[source-stripe-connect-identity-verification#November 2026 Connect identity verification]] — Dated Connect identity collection and verification routes.

- [[source-stripe-connect-migrate-from-api-onboarding#November 2026 migration from Connect API onboarding]] — Dated migration routes from fully owned API onboarding.

- [[source-stripe-connect-design-an-integration#November 2026 Connect onboarding surfaces and eligibility]] — Connect hosted, embedded, networked and API onboarding surfaces and eligibility.

### Create and collect requirements

The server-side Create example makes the application responsible for losses and requirements collection, has Stripe collect fees from the platform, and sets the connected Dashboard to `none`. Its alternate example uses `type=custom`. Country defaults to the platform country and the service agreement to `full` when omitted in the described flow. Connected accounts must accept Stripe's terms before activation. The dated guide says French platforms must use Account Tokens and recommends them elsewhere (lines 56–98).

Use the Account `requirements` hash. For incremental collection inspect `currently_due`; for up-front collection inspect both `currently_due` and `eventually_due`. The guide separately documents Dashboard-selected public details (lines 100–170).

- [[source-stripe-connect-custom-accounts#November 2026 legacy Custom connected accounts]] — Dated Custom account responsibilities and verification.

- [[source-stripe-connect-onboarding-quickstart#November 2026 Connect onboarding quickstart choices]] — Interactive Connect onboarding configuration, v1 and v2 fixture boundaries, and hosted and embedded lifecycle.

- [[source-stripe-connect-required-verification-information#November 2026 required Connect verification information]] — Connect verification fields, document restrictions and separate eligibility scopes.

#### November 2026 Connect v1 service agreement types

The November 7, 2026 service-agreement guide applies to platforms liable for negative connected-account balances whose connected accounts lack the full Stripe Dashboard. A `full` agreement creates a direct Stripe service relationship, supports card payments and allows the account to request `card_payments`. Under `recipient`, the recipient has a service relationship only with the platform and cannot process payments or request `card_payments`. The guide says transfers take an additional 24 hours to become available in the recipient’s connected-account balance. It gives no bank-arrival timing. The agreement is available in select countries. The guide routes cross-border payouts to Global Payouts and directs the platform to contact Stripe on behalf of recipient accounts rather than expecting direct recipient support. [Service-agreement raw lines 5–29.](../../raw/stripe-connect-service-agreement-types-2026-11-07.md#L5-L29)

Select `recipient` on Accounts v1 Create via `tos_acceptance[service_agreement]`. The controller and legacy `type=custom` examples both request `transfers`. The guide also shows setting the agreement type through Account Update before acceptance. Once the account has accepted, changing the type fails and using a different type requires a new Account. For Express Dashboard accounts, the guide identifies the Transfers option with Restricted Capability Access in the Dashboard configuration and allows account-level overrides through the Accounts API. [Service-agreement raw lines 31–78.](../../raw/stripe-connect-service-agreement-types-2026-11-07.md#L31-L78)

Stripe handles acceptance in hosted and embedded onboarding. For API onboarding, the platform must attest that the user saw and accepted the agreement. This is the v1 `recipient` agreement. See [[source-stripe-connect-accounts-v2-migrate-integration#Remaining v1 routes|remaining v1 routes]] for its place in migration. The v2 Recipient configuration is a separate capability and account configuration surface. The task supplies no observed agreement acceptance or country eligibility result. [Service-agreement raw lines 33–42](../../raw/stripe-connect-service-agreement-types-2026-11-07.md#L33-L42) and [74–82.](../../raw/stripe-connect-service-agreement-types-2026-11-07.md#L74-L82)

#### November 2026 connected account service agreement updates

For connected accounts without a Stripe-hosted Dashboard, including Custom accounts, the platform must obtain express acceptance of the correct full or Recipient agreement before the account accepts or receives payments. Link the applicable agreement and identify its acceptance explicitly, including when the platform incorporates it into its own terms. A legal guardian accepts and provides required additional information for a minor. After a post-onboarding ownership transfer or verified Tax ID update, obtain acceptance from the updated owner. [[source-stripe-connect-update-verified-information#November 2026 Connect verified information updates|Verified information updates]] has the separate Tax ID workflow. [Agreement, transfer and minor requirements](../../raw/stripe-connect-updating-service-agreements-2026-11-07.md#L25-L49)

Where the platform collects updated information for due or changed requirements, collect updated agreement acceptance and record its date and IP through `tos_acceptance` in [[source-stripe-api-accounts-update#Onboarding and field restrictions|Accounts v1 Update]]. The Dashboard option **Request information** sends a remediation link. The adjacent agreement-types guide documents changing the agreement type before acceptance and creating a new Account to change the type after acceptance. This update guide addresses collecting acceptance and reacceptance. Accounts v2 configuration has its own route above. [Dashboard and API routes](../../raw/stripe-connect-updating-service-agreements-2026-11-07.md#L19-L23) · [Acceptance record](../../raw/stripe-connect-updating-service-agreements-2026-11-07.md#L89-L100) · [Separate agreement type scope](../../raw/stripe-connect-service-agreement-types-2026-11-07.md#L64-L82)

Disclose Stripe's acquirers and their contact information except for accounts solely under the Recipient agreement. Stripe onboarding includes the disclosure when it obtains acceptance. Link Stripe’s Privacy Policy. The guide requires Canadian connected accounts to consent to Stripe obtaining credit-agency information for identity checks and describes what to include if the platform provides its own privacy-policy link in Stripe onboarding. The quoted wording and v1 call are examples. [Acquirer and data disclosures](../../raw/stripe-connect-updating-service-agreements-2026-11-07.md#L102-L120)

#### November 2026 connected-account Issuing terms acceptance

The November 7, 2026 [[stripe|Stripe]] Issuing guide says the platform presents existing business information to the account representative for confirmation before submitting it to Stripe Issuing. Have the representative correct inaccurate details. The listed inputs include the business Tax Identification Number where applicable and the names, dates of birth, addresses and SSNs of representatives and beneficial owners (Issuing acceptance guide raw lines 7–12).

For the guide's US Celtic Bank, Cross River Bank and Fifth Third Bank paths, disclose the applicable issuing bank as a member of the FDIC and give the representative the relevant Issuing terms and disclosure links. The representative must accept the terms to complete the application. Under the guide's UK and Euro area heading, present the Stripe Issuing Accountholder terms with an opportunity to accept. The guide describes registering the account as certifying that the business information is accurate and agreeing to the linked Stripe Services Agreement (Issuing acceptance guide raw lines 14–30).

See [[source-stripe-issuing-commercial-compliance#Onboarding and agreements|US commercial Issuing program disclosures]] for separate program-specific requirements and [[stripe-issuing#Overview|Issuing]]. The Issuing acceptance capture does not specify an API endpoint or recording fields.

### Person liveness

`proof_of_liveness` can require electronic ID or document/selfie verification. Hosted onboarding using an Account Link and embedded onboarding using an Account Session with `account_onboarding` handle all variants described. The Stripe Identity example is scoped to document and selfie: create a `VerificationSession` linking `related_person[account]` and `related_person[person]`, and use its `client_secret` for the modal or its URL for redirect. The guide describes an account update upon completion (lines 172–257).

- [[source-stripe-connect-handling-api-verification#November 2026 Connect API verification handling]] — Dated Accounts API verification requirements and remediation.

### Reverification, readiness and remediation

After Stripe confirms terms acceptance, Account changes trigger reverification. Check requested capability status through the Account, Capability Retrieve or `account.updated`. The guide describes `pending` during review, `active` after successful verification, and possible later loss of active status. For overall readiness check both `charges_enabled` and `payouts_enabled`; the guide allows some platforms to start transacting before payouts are enabled, according to their risk policies. Its sample display labels are illustrative (lines 259–337).

At `current_deadline`, unresolved `currently_due` fields move to `past_due` and the associated functionality is disabled. Submit ordinary field corrections through the Accounts API. Stripe risk reviews require a separate path through embedded components, hosted onboarding, remediation links or a platform Dashboard response. This dated guide leaves verification timing and live account outcomes open (lines 339–367).

- [[source-stripe-connect-dashboard#November 2026 Connect Dashboard status badges and branding]] — Dated Dashboard badges, review status and branding controls.

- [[source-stripe-connect-dashboard-onboarding-insights#November 2026 Connect Dashboard Onboarding Insights]] — Dated Dashboard onboarding insights measures and eligibility.

- [[source-stripe-connect-dashboard-remediation-links#November 2026 Connect Dashboard remediation links]] — Dated Connect Dashboard remediation-link lifecycle and messaging.

- [[raw/stripe-connect-dashboard-review-compliance-information-2026-11-07]] — Exact Connect compliance Dashboard, high-balance restrictions and per-requirement breakdown capture.

- [[source-stripe-connect-dashboard-viewing-all-accounts#November 2026 Connect Dashboard connected account list]] — Dated Connect Dashboard connected account list, search and status views.

- [[source-stripe-connect-handle-verification-updates#November 2026 Connect verification updates]] — Dated handling of verification updates and readiness changes.

- [[source-stripe-connect-handling-api-verification#November 2026 Connect API verification handling]] — Dated Accounts API verification requirements and remediation.

- [[source-stripe-connect-update-verified-information#November 2026 Connect verified information updates]] — Dated updates to verified connected account identities and associated requirements.

## Related Pages

- [[stripe]] and [[source-stripe-api-accounts#Related Pages]] — provider and Accounts v1 operations.
- [[source-stripe-api-accounts-object#Requirements and field visibility]] — field visibility and requirements reference.
- [[source-stripe-connect-account-tokens]] and [[source-stripe-api-identity-verification-sessions-create#Check configuration and user association]] — token and liveness operation routes.
- [[source-stripe-api-v2-core-accounts#Accounts and product configurations]] — separate Accounts v2 model.

- [[source-stripe-connect-hosted-onboarding#November 2026 Stripe-hosted Connect onboarding]] — Dated Connect hosted onboarding and Account Link redirect boundaries.

## Raw Sources

- [[raw/stripe-connect-service-agreement-types-2026-12-29|December 29, 2026 · Service agreement types]]

- [[raw/stripe-issuing-connect-tos-acceptance-2026-11-07|November 7, 2026 Issuing terms acceptance guide]]
- [[raw/stripe-connect-api-onboarding-2026-11-07|Connect API onboarding, 2026-11-07]]
- [[raw/stripe-connect-service-agreement-types-2026-11-07|November 7, 2026 Connect service agreement types capture]]
- [[raw/stripe-connect-updating-service-agreements-2026-11-07|Connected account service agreement updates, captured 2026-11-07]]
