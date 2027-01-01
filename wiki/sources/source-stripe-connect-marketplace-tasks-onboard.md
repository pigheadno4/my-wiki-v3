---
title: "November 2026 Connect Marketplace onboarding"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/marketplace/tasks/onboard"
raw_files:
  - "stripe-connect-marketplace-tasks-onboard-2026-12-29.md"
  - "stripe-connect-marketplace-tasks-onboard-2026-11-07.md"
tags: [stripe, connect, marketplace, onboarding]
---

## December 29, 2026 · Onboard your connected account

After creating and prefilling a connected account, the marketplace platform must offer Stripe-hosted onboarding in a web browser or embedded onboarding in its app. The account holder confirms prefilled information before accepting the Connect service agreement, and leaving the flow alone does not establish completion.

- For hosted onboarding, give the single-use Account Link only to the authenticated holder inside the app. Both redirect URLs can use HTTP in sandboxes but require HTTPS in live mode. Recreate invalid links with the same parameters. After a return, check outstanding requirements or track `v2.core.account[requirements].updated`. If Recipient `stripe_balance.stripe_transfers.status` is not `active` and `status_details.code` is `requirements_past_due`, prompt the holder to resume with a new link.
- For embedded onboarding, use the marketplace `recipient` account, enable `account_onboarding` in an Account Session and render the component with ConnectJS. The guide shows v1 and a private-preview v2 option requiring access. For either onboarding path, retrieve the Account with `include=future_requirements` to review upcoming requirements. A requirement still `currently_due` at its deadline becomes `past_due` and disables the corresponding functionality.

On 2026-11-07 the guide required HTTPS for both hosted redirect URLs even in sandboxes and said HTTP failed at link creation (line 139). On 2026-12-29 it permits sandbox HTTP and retains live HTTPS (line 142). Upcoming requirements moved from guidance to inspect `requested_reasons.code` for `future_requirements` (2026-11-07 lines 107, 320) to requesting the Account’s `future_requirements` property with `include=future_requirements` (2026-12-29 lines 110, 345). The hosted example now includes the previously omitted `collection_options.fields` value `eventually_due` and changes from `2026-10-28.preview` to `2026-12-16.preview` without changing the collection choices (2026-11-07 lines 68–86, 2026-12-29 lines 68–87). The embedded guide retains v1 and adds a private-preview v2 Account Session example using `2026-12-16.preview` (2026-11-07 lines 260–271, 2026-12-29 lines 261–294).

Evidence — [[raw/stripe-connect-marketplace-tasks-onboard-2026-12-29|Onboard your connected account, December 29]] · 2026-12-29 lines 9–24, 64–100, 108–124, 140–169, 196–203, 261–308, 343–355 and 369–373.

Related — [[stripe]] · [[stripe-connect-onboarding]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-marketplace-tasks-onboard-2026-12-29|December 29, 2026 · Onboard your connected account]]

- [[raw/stripe-connect-marketplace-tasks-onboard-2026-11-07|Onboard your connected account]]
