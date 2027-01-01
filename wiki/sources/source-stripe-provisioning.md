---
title: "Stripe — Integrate the Provisioning API into your platform"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/provisioning"
raw_files:
  - "stripe-provisioning-2026-12-29.md"
  - "stripe-provisioning-2026-11-07.md"
tags: [stripe, projects]
---

## December 29, 2026 · Integrate the Provisioning API into your platform

Stripe’s December 29, 2026 private-preview guide directs platform backends to provision third-party resources for authorized connected accounts in live mode only. Set `livemode=true` explicitly when creating or linking resources under `2026-12-16.preview`. Even a development environment can incur real charges.

- Confirm separate Accounts and Provisioning enablement and the cohort-approved onboarding path. Stripe recommends embedded onboarding for compatible accounts. Skipping Stripe login does not waive identity, email verification or terms requirements. Keep external-account collection enabled for accounts receiving payouts.
- Retrieve the account after onboarding. Require active `projects` and resolve blocking requirements, then check Provisioning eligibility separately. Complete free provisioning before configuring paid services. Paid validation requires cohort confirmation, a low limit and fresh approval.

On November 7, 2026, `2026-09-30.preview` described test provisioning with `livemode=false`, required an explicit mode on payment-profile reads and presented embedded onboarding as an alternative (L11, L87, L258–260, L379–382, L532). On December 29, 2026, `2026-12-16.preview` specifies live-only provisioning, lets payment-profile reads inherit the authenticated request’s mode, recommends compatible embedded onboarding and explains which Projects requirements block readiness (L11, L85, L227–236, L333–344, L419–422, L572). Both captures require separate API enablement and free provisioning before paid setup (November L83–89, December L81–87).

Evidence — [[raw/stripe-provisioning-2026-12-29|Integrate the Provisioning API into your platform, December 29]] · L67–89, L209–236, L258–263, L318–360, L414–431, L469–475, L546–578, L714

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described an allowlisted private preview in which a platform backend connected third-party providers, provisioned resources, retrieved credentials and managed paid services for authorized connected accounts. It covered the `2026-09-30.preview` contract, which could change by cohort, and excluded direct account integrations.

## Key takeaways and detail locators

- Stripe required separate enablement for the Accounts and Provisioning APIs. Platforms had to confirm enrollment, supported environments, catalog access and payment options, then complete free provisioning before configuring a paid service. A readable catalog alone established no write access. (L9–15, L69–91)
- The backend authenticated with an approved restricted key or, where required, the platform secret key. It verified user authorization and resolved `Stripe-Context` from a trusted tenant-to-account mapping. Browsers, generated applications and coding agents could not call Provisioning directly. The guide specified one connected account per durable tenant. (L21–45, L183–215)
- Provisioning projects grouped resources and bounded credentials. CLI environments stored local configuration and output. Provider connections spanned the connected account. Project association preserved an account-scoped resource’s scope, and sharing a plan across projects depended on the returned scope and dependency contract. (L47–67, L150)
- Hosted onboarding used short-lived Account Links with authenticated refresh and return handlers. Embedded onboarding required confirmed account compatibility. The server created an Account Session with a restricted key authorized to write sessions, passing the account in the request body without `Stripe-Context` or `Stripe-Account`. Each Connect.js request required renewed authorization and a fresh session. Only the authorized user received the `client_secret` over HTTPS, without caching, logging or long-term storage. The endpoint required CSRF protection. (L217–295)
- After either flow, the backend had to retrieve the account and confirm an active `projects` capability and resolved onboarding requirements. Eligibility, outstanding requirements, service availability and product authorization remained separate checks. (L297–324)
- Writes required fresh approval from an authorized user. The platform had to refresh the catalog immediately beforehand and obtain renewed approval for material changes. Provider text and schema descriptions were untrusted. The guide directed platforms to use list `data` and `pricing.paid_pricing` instead of deprecated fields, validate schemas and complete prerequisite resources before dependent ones. (L97–109, L152–179, L326–372)
- Payment profile reads required an explicit `livemode` query parameter. The endpoint ignored `Stripe-Livemode`, and an existing test profile could appear missing without `livemode=false`. The payment method request examples placed `livemode` in the JSON body. Hosted collection omitted owner and source fields. Platform-owned payment sources required explicit cohort enablement and a Customer and PaymentMethod belonging to the same source account. The connected account’s payment profile authorized provider services. Provisioning did not make the platform merchant of record or implement marketplace transfers. (L374–427, L437–450)
- Usage limits took string amounts in the smallest currency unit for a week, month or year. Each provider received the account default independently unless overridden for that provider. Limits governed authorization without guaranteeing deletion, availability or notifications. Payment setup granted no approval for further paid actions. Paid testing required cohort confirmation and could incur charges. (L429–435, L674, L688)
- Resource creation and linking required exactly one active provider connection, completed prerequisites, valid configuration, current approval and a payment profile for paid services. A completed connection request could outlast an unlinked connection. Linking existing infrastructure also required advertised `resources:link` support. Create and link bodies needed explicit `livemode=false` for testing because omission defaulted to live mode. Neither `environment=dev` nor catalog selection established a sandbox. (L431, L466–551)
- Resources became usable only at `complete`. The guide recommended bounded polling with backoff and jitter for `pending`, validated user input for `needs_information` and review after timeout. The preview documented no Provisioning webhooks, fixed polling contract or final rate limits. (L553–565, L680–686)
- The authorized backend could reveal one completed resource’s credentials at a time using the same verified account context and a bodyless POST. Restricted keys needed `provisioning_resource_reveal_access_configuration`. The entire response was secret. Only required values belonged in the deployment secret store. The response could not go to browsers, and configuration names and values had to stay out of logs, analytics, support tickets and model prompts. Retrieval did not rotate credentials. (L567–596, L682)
- Completed rotation required invalidating prior credentials and retrieving the replacement. An errored rotation stopped the workflow. Pending rotation required `requires_review` without resubmission because a later resource read could not establish completion. Removal requested infrastructure deletion, while resource unlinking ended management. Connection unlinking removed Stripe’s stored connection without removing resources or guaranteeing provider token revocation. Previously issued credentials required separate verification after removal or unlinking. (L594, L616–634)
- The preview provided no caller-controlled write idempotency or correlation. The backend had to persist intent before sending a write and retain safe diagnostics. Unknown outcomes and timeouts required `requires_review`, retrieval of known objects in the same account context, reconciliation with an authorized user and approval before another write. Automatic replay was unsafe. (L97–109, L636–662, L684)

## Related

- [[stripe]]
- [[stripe-projects]]

## Raw Sources

- [[raw/stripe-provisioning-2026-12-29|December 29, 2026 · Integrate the Provisioning API into your platform]]

- [[raw/stripe-provisioning-2026-11-07|provisioning · 2026-11-07]]
