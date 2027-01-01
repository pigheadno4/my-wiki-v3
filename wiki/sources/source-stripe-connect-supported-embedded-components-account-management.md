---
title: "Connect Embedded Account Management"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/account-management"
raw_files:
  - "stripe-connect-supported-embedded-components-account-management-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-account-management-2026-11-07.md"
tags: [stripe, connect, account-management, account-sessions, embedded-components]
---

## December 29, 2026 · Account management

Connected accounts can view and edit personal, business, public and payout bank account details in Stripe’s embedded Account management component. It prompts for outstanding requirements, although Stripe recommends Account onboarding or the Notification Banner for collecting missing information.

- Enable `account_management` in the Account Session and render `account-management` with Connect.js. Account Sessions v2 requires private preview access. Its example enables `manage_payout_methods` and uses `2026-12-16.preview`, while the linked create reference specifies `2026-11-18.preview`.
- External account collection defaults to enabled and requires Stripe user authentication unless the platform sets `disable_stripe_user_authentication` to true for an eligible account. Only an `application` requirements collector permits that setting. The flag normally defaults to the inverse of `external_account_collection` but defaults to false regardless of collection for a `stripe` collector. The demo note separately describes production Custom accounts without Stripe Dashboard access as requiring no user authentication. Stripe recommends 2FA or equivalent protection and warns that platforms assume liability for unrepaid connected account negative balances on configurations supporting the opt-out.

On November 7, 2026, the guide said both flags defaulted to false when `controller.requirement_collection` was `stripe` and showed only Account Sessions v1 (lines 57–81). On December 29, 2026, it retains the general enabled default for external account collection and specifies only the authentication opt-out default as false for a Stripe collector, covering Accounts v1 and v2. It adds a private preview Account Sessions v2 example alongside v1 (lines 57–105). The HTML + JS type now shows optional `futureRequirements` and `requirements`, resolving the earlier `future_requirements` spelling mismatch with the JavaScript example. React’s initial-render restriction remains unchanged (November lines 94–111 and December lines 118–135).

Evidence — [[raw/stripe-connect-supported-embedded-components-account-management-2026-12-29|Account management, December 29]] · Lines 13–53 cover the demo caveat, requirements and displayed fields, 55–69 cover authentication and liability, 71–105 cover Account Session versions, and 108–169 cover rendering, collection options and analytics.

Related — [[stripe]] · [[stripe-connect-embedded-components]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect embedded account management

The November 7, 2026 [[stripe|Stripe]] capture describes a component for connected accounts to view and proactively edit personal, business, public and payout bank-account details. It prompts for outstanding requirements, while the guide recommends Account onboarding or Notification Banner for collecting missing information. Create a v1 Account Session enabling `account_management` and render `account-management` through Connect.js. The sample also enables `external_account_collection`. [Raw lines 5–21](../../raw/stripe-connect-supported-embedded-components-account-management-2026-11-07.md#L5-L21) and [72–97.](../../raw/stripe-connect-supported-embedded-components-account-management-2026-11-07.md#L72-L97)

### Requirements collection and display

The component collects `currently_due` by default and can include `eventually_due` and future requirements. Embedded-only `only` intersects the requested fields with outstanding requirements. `exclude` hides matching fields, leaving the requirement itself in force. Match v2 `requirements.entries[].description` strings or v1 requirement-array strings. Wildcards and relationship prefixes can match all persons in a relationship. An Express account must have country and capabilities set before excluding `business_type`. Display also depends on business type and service agreement. The guide’s immediate exit and skipped final summary language under `only` specifically names Account onboarding. [Raw lines 15–53.](../../raw/stripe-connect-supported-embedded-components-account-management-2026-11-07.md#L15-L53)

### External accounts and Stripe authentication

The guide gives default `external_account_collection=true` and describes user authentication when external account collection is enabled. Its general default for `disable_stripe_user_authentication` is the inverse of external account collection. When `controller.requirement_collection=stripe`, both flags default to false. Setting `disable_stripe_user_authentication=true` is limited to `controller.requirement_collection=application`. The preview/demo caveat separately gives a production example where Custom accounts without Stripe Dashboard access need no user authentication. That example does not replace the feature’s stated defaults and restrictions. [Raw line 13](../../raw/stripe-connect-supported-embedded-components-account-management-2026-11-07.md#L13) and [raw lines 55–81.](../../raw/stripe-connect-supported-embedded-components-account-management-2026-11-07.md#L55-L81)

### Client options and analytics

React `collectionOptions` is optional and cannot change after initial render. The JavaScript example and React table use `futureRequirements`; the HTML + JS type table shows `future_requirements` even though its displayed default uses camel case. Preserve that difference as written. The `SectionOpenEvent` callback is for analytics, fires when a section opens and does not repeat for navigation within that open section. Section names can change without notice. `summary_w8w9` is private preview for platform-requested W-8 or W-9 collection, while `summary_tax_identification_form` applies when Stripe must collect it. The capture provides no observed component or authentication outcome. [Raw lines 84–145.](../../raw/stripe-connect-supported-embedded-components-account-management-2026-11-07.md#L84-L145)

## Related Pages

- [[source-stripe-api-account-sessions-object#Client secret and component permissions|Account Session component permissions]]
- [[source-stripe-connect-build-full-embedded-integration#Account Sessions, components and onboarding|Full embedded Connect integration]]
- [[source-stripe-connect-embedded-onboarding#Requirements and agreements|Separate embedded onboarding requirements]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-account-management-2026-12-29|December 29, 2026 · Account management]]

- [[raw/stripe-connect-supported-embedded-components-account-management-2026-11-07|November 7, 2026 embedded Account management component guide]]
