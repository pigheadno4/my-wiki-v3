---
title: "Stripe — Account Sessions for Connect embedded components"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/account_sessions"
raw_files:
  - "stripe-connect-supported-embedded-components-financial-account-transactions-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-financial-account-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-financial-account-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-financial-account-transactions-2026-11-07.md"
  - "stripe-changelog-acacia-2025-01-27-issuing-treasury-embedded-components-2026-11-07.md"
  - "stripe-api-account-sessions-2026-11-07.md"
tags: [stripe, connect, connected-accounts, account-sessions, embedded-components, api-v1]
---

## December 29, 2026 · Financial account transactions

A Stripe Connect platform can display all transactions for one Financial Account to users authorized to access every Financial Account on the connected account. The December 29, 2026 guide clarifies that `financial_account_transactions.features` controls the transactions component.

- Create a v1 Account Session for the connected account with `components[financial_account_transactions][enabled]=true`. The example also enables `card_spend_dispute_management` under that component’s `features` (lines 15–22).
- After initializing ConnectJS, render `financial-account-transactions` with the required Financial Account ID through JavaScript `setFinancialAccount` or React `financialAccount`. The ID selects the displayed transactions without narrowing permissions (lines 13, 25–48).
- The demo differs from live use. Stripe gives Custom connected accounts without Stripe Dashboard access as a production example requiring no user authentication. The connected-account access restriction still applies (lines 11–13).

November 7, 2026 called the configurable features those of the financial account component, although it already placed `features` under `financial_account_transactions` (lines 15–22). December 29, 2026 explicitly identifies the financial account transactions component as the one controlled by those settings and adds an underscore between `CONNECTED` and `ACCOUNT` in the example account ID placeholder (lines 15–22). Both examples use `/v1/account_sessions` and the same component and dispute-management fields. The edits clarify which component to configure and establish no new permission, default or API migration.

Evidence — [[raw/stripe-connect-supported-embedded-components-financial-account-transactions-2026-12-29|Financial account transactions, December 29]] · Financial account transactions, lines 7–15. Account Session request, lines 17–23. ConnectJS rendering and required JavaScript and React parameters, lines 25–48.

## December 29, 2026 · Financial Account

A Connect platform can display one Financial Account to users authorized to access every Financial Account on the connected account. The December 29, 2026 guide clarifies how the requirements collector affects Stripe authentication defaults for Accounts v1 and v2.

- Enable `components[financial_account][enabled]` for the connected account when creating a v1 Account Session. The example also enables `send_money`, `transfer_balance` and `external_account_collection`. After initializing ConnectJS, render `financial-account` with the required ID through JavaScript `setFinancialAccount` or React `financialAccount`. The ID selects the display without narrowing access (lines 9–13, 31–68).
- External account collection defaults to true and requires user authentication unless an eligible Stripe authentication opt-out applies. `disable_stripe_user_authentication` normally defaults to the inverse of `external_account_collection`. When the requirements collector is `stripe`, the disable flag defaults to false regardless of collection. Only accounts with `application` as collector can set it to true (lines 17–27).
- Stripe recommends 2FA or equivalent protection. For supported configurations such as Custom, the platform assumes liability if connected accounts cannot repay negative balances. The demo differs from live use. Its production example describes Custom accounts without Stripe Dashboard access as requiring no user authentication (lines 11, 29).

November 7, 2026 said both flags defaulted to false when `controller.requirement_collection` was `stripe` and limited the authentication opt-out to `application` (lines 23–28). December 29, 2026 retains the general true default for external account collection and specifies that only the authentication disable flag has a stated `stripe` exception. It defaults to false regardless of collection. The guide maps both the exception and the `application` eligibility rule to Accounts v2 `defaults.responsibilities.requirements_collector` and Accounts v1 `controller.requirement_collection` (lines 23–27). Platforms should no longer rely on the earlier wording to infer that Stripe-managed requirements turn off external account collection by default. The request still uses `/v1/account_sessions` and only the connected-account placeholder spelling changed in the example (November lines 34–43, December lines 33–42). The edits establish no service rollout or migration to Account Sessions v2.

Evidence — [[raw/stripe-connect-supported-embedded-components-financial-account-2026-12-29|Financial Account, December 29]] · Financial Account, lines 7–13. External account collection and Disable Stripe user authentication, lines 15–29. Create an Account Session and JavaScript and React display parameters, lines 31–68.

Related — [[stripe]] · [[stripe-connect-embedded-components]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The November 7, 2026 Stripe API overview describes an AccountSession as the way a Connect platform grants access to a connected account in Connect embedded components. It lists `POST /v1/account_sessions` as the create endpoint (raw lines 9–13).

- [[source-stripe-api-account-sessions-object#September 2024 Acacia tax embedded components]] — 2024-09-30.acacia reference. Acacia Account Session Tax Settings and Tax Registrations.

- [[source-stripe-api-account-sessions-object#July 2025 preview embedded Instant Payouts promotion]] — 2025-07-30.preview reference. Dated Instant Payouts promotion component and Account Session permissions.

- [[source-stripe-api-account-sessions-object#July 2025 Basil embedded Instant Payouts promotion]] — 2025-07-30.basil reference. Basil Instant Payouts promotion component and Account Session surface.

- [[source-stripe-api-account-sessions-object#August 2025 Basil embedded Payout Details]] — 2025-08-27.basil reference. Dated Payout Details component and Account Session request and response surfaces.

- [[source-stripe-api-account-sessions-object#August 2025 Basil embedded Payout Details public preview]] — 2025-08-27.basil reference. Public-preview Payout Details component under the Basil API header.

- [[source-stripe-api-account-sessions-object#April 2026 Dahlia embedded reconciliation reports]] — 2026-04-22.dahlia reference. Dated embedded balance and payout reconciliation component API surface.

- [[source-stripe-api-account-sessions-object#July 2026 Dahlia embedded smart disputes management]] — 2026-07-29.dahlia reference. Dated Account Session component controls for smart disputes management.

- [[source-stripe-connect-supported-embedded-components-terminal-hardware-shop#November 2026 Connect embedded Terminal hardware shop]] — Embedded Terminal hardware shopping, supported access and ordering scope.

## January 2025 Acacia Issuing and Treasury embedded components

The `2025-01-27.acacia` changelog announces general availability for four Connect embedded components for connected accounts. The REST table adds `issuing_card`, `issuing_cards_list`, `financial_account` and `financial_account_transactions` to [Account Session Create `components`](https://docs.stripe.com/api/account_sessions/create?api-version=2025-01-27.acacia#create_account_session-components). Stripe directs platforms to enable them with the Account Session API. The change table lists Create inputs and gives no response-field addition or feature-permission schema (changelog raw lines 5–28, 71–78).

The two financial-account guide labels share a URL. The request identifiers remain distinct. Python's change table lists `financial_account` and `issuing_card`, where the REST table lists all four. See [[stripe-issuing|Issuing]] and [[stripe-treasury-financial-accounts|Treasury Financial Accounts]] for the separate product routes (changelog raw lines 11–14, 26–67).

- [[source-stripe-connect-supported-embedded-components-issuing-cards-list#November 2026 Connect embedded Issuing cards list]] — Embedded Issuing list responsibilities and Account Session scope.

### November 2026 Connect embedded financial account

The November 7, 2026 Financial Account guide renders one Financial Account but grants component access at the connected-account level. Show the component only to users allowed to access all Financial Accounts on that connected account. The Financial Account ID selects what to display and does not narrow permissions. [Component raw lines 5–13](../../raw/stripe-connect-supported-embedded-components-financial-account-2026-11-07.md#L5-L13) and [46–69.](../../raw/stripe-connect-supported-embedded-components-financial-account-2026-11-07.md#L46-L69)

Create a v1 Account Session enabling `components[financial_account][enabled]=true` for the connected account. The example turns on `send_money`, `transfer_balance` and `external_account_collection` and shows no explicit request version header. Render `financial-account` with a required display ID via JavaScript `setFinancialAccount` or React `financialAccount`. This permission surface is distinct from [[#November 2026 Connect embedded financial account transactions|Financial Account Transactions]] and [[source-stripe-api-account-sessions-object#November 2026 Connect embedded financial account rewards|Financial Account Rewards]]. [Component raw lines 32–69.](../../raw/stripe-connect-supported-embedded-components-financial-account-2026-11-07.md#L32-L69)

External account collection requires user authentication unless an eligible opt-out applies. The guide generally defaults unset `external_account_collection` to true and `disable_stripe_user_authentication` to its inverse. When `controller.requirement_collection=stripe`, both flags default to false. Setting `disable_stripe_user_authentication=true` is limited to application-based requirements collection. For supported configurations such as Custom, the guide recommends two-factor authentication or equivalent and describes platform liability for unrepaid negative balances. The preview/demo note separately gives a production example of Custom accounts without Stripe Dashboard access requiring no user authentication. No Account Session or transaction result was observed. See [[stripe-treasury-financial-accounts#Related routes|Treasury Financial Account routes]]. [Component raw line 11](../../raw/stripe-connect-supported-embedded-components-financial-account-2026-11-07.md#L11) and [raw lines 15–43.](../../raw/stripe-connect-supported-embedded-components-financial-account-2026-11-07.md#L15-L43)

### November 2026 Connect embedded financial account transactions

The November 7, 2026 component lists transactions for one displayed Financial Account. Its permission boundary is the whole connected account. Show it only to users allowed to access all Financial Accounts on that connected account. The required Financial Account display ID does not reduce this permission boundary. The preview/demo note separately gives a production example of Custom connected accounts without Stripe Dashboard access requiring no user authentication. The connected-account access restriction still applies. [Component raw lines 5–15](../../raw/stripe-connect-supported-embedded-components-financial-account-transactions-2026-11-07.md#L5-L15) and [25–48.](../../raw/stripe-connect-supported-embedded-components-financial-account-transactions-2026-11-07.md#L25-L48)

Create a v1 Account Session for the connected account with `components[financial_account_transactions][enabled]=true`. The fixture sets `components[financial_account_transactions][features][card_spend_dispute_management]=true` and gives no explicit API version header. After Connect.js initialization, render `financial-account-transactions` and supply the Financial Account ID through `setFinancialAccount` in JavaScript or `financialAccount` in React. This permission is distinct from [[#November 2026 Connect embedded financial account|Financial Account]] and [[source-stripe-api-account-sessions-object#November 2026 Connect embedded financial account rewards|Financial Account Rewards]]. The guide gives no comprehensive authentication matrix, observed production rendering or dispute action result. See [[stripe-treasury-transactions#Related routes|Treasury transaction routes]]. [Component raw lines 15–48.](../../raw/stripe-connect-supported-embedded-components-financial-account-transactions-2026-11-07.md#L15-L48)

## Session lifecycle

Stripe recommends creating a new AccountSession each time an embedded component needs to be displayed to the user. AccountSessions expire relatively quickly and are single-use. The overview instructs platforms to avoid saving them in a database and gives no numeric expiry (raw line 15).

- [[source-stripe-api-account-sessions-object#October 2024 Acacia component authentication controls]] — 2024-10-28.acacia reference. Versioned disable_stripe_user_authentication features and component scope.

- [[source-stripe-api-account-sessions-object#November 2024 Acacia Account Session authentication response]] — 2024-11-20.acacia reference. Required authentication response field on five listed embedded components.

- [[source-stripe-api-account-sessions-object#May 2025 Basil Connect embedded disputes components]] — 2025-05-28.basil reference. Account Session Create and response scope for embedded disputes.

- [[source-stripe-api-account-sessions-object#March 2026 Dahlia embedded account onboarding external-account collection]] — 2026-03-25.dahlia reference. Dated embedded onboarding authentication condition and external-account collection.

- [[source-stripe-api-account-sessions-object#August 2026 preview Payment Method Settings authentication control]] — 2026-08-26.preview reference. Dated embedded component authentication control and separate session workflow.

- [[source-stripe-connect-supported-embedded-components-business-profile-management#November 2026 Connect embedded business profile management]] — Embedded business profile management and Account Session permissions.

- [[source-stripe-connect-instant-payouts#November 2026 Connect embedded Instant Payouts promotion]] — Connect Instant Payouts promotion component and separate presentation eligibility.

- [[source-stripe-connect-supported-embedded-components-payment-details#November 2026 Connect embedded payment details]] — Connect Payment Details overlay, Account Session scope and payment actions.

- [[source-stripe-connect-supported-embedded-components-reporting-chart#November 2026 Connect embedded reporting chart]] — Connect Reporting Chart configuration, permissions and scoped metric access.

## Related Pages

- [[stripe]]
- [[source-stripe-glossary#Key Payment API Terms|Client-secret terminology]]
- [Create an Account Session](https://docs.stripe.com/api/account_sessions/create.md) — request and response reference
- [Connect embedded components](https://docs.stripe.com/connect/get-started-connect-embedded-components.md) — setup guide

- [[source-stripe-connect-build-full-embedded-integration#November 2026 fully embedded Connect integration]] — Dated fully embedded Connect onboarding and payment implementation guide.

- [[source-stripe-connect-embedded-payments-quickstart#November 2026 Connect embedded Payments quickstart]] — Dated Connect embedded Payments setup with server-created Account Sessions.

- [[source-stripe-connect-embedded-appearance-options#November 2026 Connect embedded component appearance]] — Dated Connect web embedded component styling, variables and component scope.

## Related raw API references

- [[raw/stripe-api-account-sessions-create-2026-11-07|Create an Account Session]]
- [[raw/stripe-api-account-sessions-object-2026-11-07|The Account Session object]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-financial-account-transactions-2026-12-29|December 29, 2026 · Financial account transactions]]

- [[raw/stripe-connect-supported-embedded-components-financial-account-2026-12-29|December 29, 2026 · Financial Account]]

- [[raw/stripe-changelog-acacia-2025-01-27-issuing-treasury-embedded-components-2026-11-07|Issuing and Treasury Connect embedded components, 2025-01-27.acacia]]
- [[raw/stripe-api-account-sessions-2026-11-07|Account Sessions API overview, captured 2026-11-07]]
- [[raw/stripe-connect-supported-embedded-components-financial-account-2026-11-07|November 7, 2026 Connect embedded Financial Account component]]
- [[raw/stripe-connect-supported-embedded-components-financial-account-transactions-2026-11-07|November 7, 2026 Connect embedded Financial Account Transactions guide]]
