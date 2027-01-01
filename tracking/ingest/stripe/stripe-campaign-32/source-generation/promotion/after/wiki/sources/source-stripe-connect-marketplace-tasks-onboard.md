---
title: "November 2026 Connect Marketplace onboarding"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/marketplace/tasks/onboard"
raw_files:
  - "stripe-connect-marketplace-tasks-onboard-2026-11-07.md"
tags: [stripe, connect, marketplace, onboarding]
---

## November 2026 Connect Marketplace onboarding

The [[stripe|Stripe]] Marketplace task offers two paths after creating and prefilling a connected Account. Hosted onboarding redirects to Stripe in a web browser and excludes embedded web views. Embedded onboarding stays in the platform's interface and supports mobile SDKs. Both require the account holder to confirm prefilled information before accepting the Connect agreement.

### Hosted Account Links and collection

The guide describes up-front collection for current and eventual requirements and incremental collection for currently due requirements. Platforms responsible for collection can include future requirements. The hosted prose says its example passes `eventually_due` under `use_case.account_onboarding.collection_options.fields`; the literal v2 request on `2026-10-28.preview` omits `collection_options`. See the [prose and request, lines 64–85](../../raw/stripe-connect-marketplace-tasks-onboard-2026-11-07.md#L64-L85).

Provide the single-use URL only to the authenticated account holder inside the platform. The Marketplace task requires HTTPS return and refresh URLs in sandboxes and live mode and says HTTP fails at creation. The separately scoped [[source-stripe-api-account-links-create#November 2026 legacy Custom hosted onboarding|legacy Custom v1 guide]] permits HTTP for testing and requires HTTPS in live mode. See the [Marketplace redirect instructions](../../raw/stripe-connect-marketplace-tasks-onboard-2026-11-07.md#L135-L162) and [legacy Custom guidance](../../raw/stripe-connect-custom-hosted-onboarding-2026-11-07.md#L68).

A refresh handler recreates the link with the same parameters. It can run for expired, previously visited or previewed URLs, platform loss of account access, or account rejection. A return can follow completion or **Save for later**, carries no state, and shows flow exit only. Retrieve the v2 Account or track requirements from its event. If Recipient `stripe_balance.stripe_transfers.status` is not `active` and `status_details.code` is `requirements_past_due`, prompt the account holder to resume via a new Account Link. Handle other codes separately.

- [[source-stripe-api-v2-core-account-links-create#November 2026 SaaS hosted onboarding preview]] — Connect SaaS hosted onboarding preview and redirect transport guidance.

### Requirements and migration events

The guide uses `v2.core.account[requirements].updated` for new marketplace accounts during migration. It says existing accounts fire both event generations and can use the v2 event `v1.account.updated` in place of the v1 `account.updated`. A requirement still `currently_due` at its `minimum_deadline` moves to `past_due` and disables the corresponding functionality. If Stripe collects requirements, the platform stops receiving identity information updates after creating an Account Link or Account Session. See [requirements and events, lines 101–121](../../raw/stripe-connect-marketplace-tasks-onboard-2026-11-07.md#L101-L121).

### Embedded onboarding

Use the marketplace Recipient Account to create an Account Session with `account_onboarding` enabled, then render the component with ConnectJS. The Account Session fixture calls `/v1/account_sessions` and does not include the hosted request's preview header. `exclude` prevents access to specified requirements, while `only` restricts collection to them. The guide also permits platforms responsible for collection to handle agreement acceptance or customize policy links within its stated conditions. See [embedded setup and collection, lines 191–202](../../raw/stripe-connect-marketplace-tasks-onboard-2026-11-07.md#L191-L202) and [Account Session and component, lines 242–308](../../raw/stripe-connect-marketplace-tasks-onboard-2026-11-07.md#L242-L308).

The guide's embedded demo differs from live operation and gives a no-user-authentication production example for Custom accounts without Dashboard access. In the authentication section, Stripe authentication defaults on. Eligible configurations can set `disable_stripe_user_authentication`; the guide recommends two-factor or equivalent protection and describes platform responsibility for unrecoverable negative balances in configurations that support the option. An embedded exit callback and a hosted return do not establish capability activation. See [demo, lines 187–189](../../raw/stripe-connect-marketplace-tasks-onboard-2026-11-07.md#L187-L189) and [authentication, lines 344–348](../../raw/stripe-connect-marketplace-tasks-onboard-2026-11-07.md#L344-L348).

## Related Pages

- [[source-stripe-api-v2-core-account-links-create#Create a single-use hosted flow]]
- [[source-stripe-connect-build-full-embedded-integration#Account Sessions, components and onboarding]]
- [[source-stripe-api-account-sessions-object#Client secret and component permissions]]
- [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 marketplace connected account creation and prefill]]

## Raw Sources

- [[raw/stripe-connect-marketplace-tasks-onboard-2026-11-07|Onboard your connected account]]
