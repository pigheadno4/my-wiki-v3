---
title: "Stripe — The Connect Account Session object"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/account_sessions/object"
raw_files:
  - "stripe-connect-supported-embedded-components-tax-settings-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-tax-registrations-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-payout-reconciliation-report-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-payout-details-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-issuing-card-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-financial-account-rewards-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-export-tax-transactions-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-disputes-list-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-disputes-for-a-payment-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-balances-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-balance-report-2026-12-29.md"
  - "stripe-api-account-sessions-object-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-balance-report-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-balances-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-disputes-for-a-payment-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-disputes-list-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-export-tax-transactions-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-financial-account-rewards-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-issuing-card-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-payout-details-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-payout-reconciliation-report-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-tax-registrations-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-tax-settings-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-08-26-payment-method-settings-disable-stripe-user-authentication-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-account-session-embedded-components-smart-disputes-management-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-relaxed-external-account-collection-account-session-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-balance-and-payout-reconciliation-report-embedded-components-2026-11-07.md"
  - "stripe-changelog-basil-2025-07-30-instant-payouts-promotion-embedded-component-2026-11-07.md"
  - "stripe-changelog-basil-2025-07-30-instant-payouts-promotion-embedded-component-ga-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-embedded-payout-details-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-embedded-payout-details-public-preview-2026-11-07.md"
  - "stripe-changelog-basil-2025-05-28-disputes-embedded-components-2026-11-07.md"
  - "stripe-changelog-acacia-2024-10-28-disable-stripe-user-authentication-account-sessions-2026-11-07.md"
  - "stripe-changelog-acacia-2024-11-20-account-sessions-stripe-authentication-response-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-tax-registrations-settings-embedded-components-2026-11-07.md"
  - "stripe-api-account-sessions-object-2026-11-07.md"
tags: [stripe, connect, account-sessions, embedded-components, client-secret, api-v1]
---

## December 29, 2026 · Tax settings

Stripe Connect’s Tax settings component lets connected accounts liable to collect tax change their head office address and preset product tax code within a software platform. Platforms must also render Tax registrations to collect the registration information needed for tax calculation in each applicable location.

- Follow the Tax on Connect software platforms guide. Tax calculation requires the head office address, product type, customer address and connected account’s tax-authority registrations. Tax settings collects the first two inputs through the Tax Settings API.
- Enable `components.tax_settings.enabled=true` when creating the connected account’s Account Session through v1 or private-preview v2. Request v2 access separately. The v2 Create link specifies `2026-11-18.preview`, while the example sends `2026-12-16.preview`. After initializing ConnectJS, render `ConnectTaxSettings` in React.
- Optional JavaScript `setDisplayHeadOfficeCountries` or React `displayHeadOfficeCountries` limits the head office picker using two-letter country codes. By default all countries are permitted. The product tax code selector is visible by default and can be hidden. The optional update callback receives the updated Tax Settings object’s ID.
- The demo differs from production. Stripe gives Custom accounts without Stripe Dashboard access as a production example requiring no user authentication.

On November 7, 2026, the guide showed only `POST /v1/account_sessions` (lines 29–38). On December 29, 2026, it labels that request v1, revises the connected account ID placeholder and retains the same `tax_settings` enablement flag (lines 29–40). It adds a private-preview `POST /v2/core/account_sessions` JSON example and directs platforms to request access. The v2 Create link specifies `2026-11-18.preview`, while the example sends `2026-12-16.preview` (lines 42–60). Tax liability, calculation inputs, the Tax registrations requirement, demo caveat, rendering and optional controls remain unchanged (November 7, lines 7–27 and 40–82, December 29, lines 7–27 and 62–104). The edit documents another setup option without establishing mandatory migration or general v2 availability.

Evidence — [[raw/stripe-connect-supported-embedded-components-tax-settings-2026-12-29|Tax settings, December 29]] · Tax settings, lines 7–22. Requirements, lines 24–27. Account Sessions v1, lines 31–40. Account Sessions v2 [Private preview], lines 42–60. Frontend rendering and React example, lines 62–86. HTML + JS and React parameters, lines 88–102. Tax registrations dependency, line 104.

## December 29, 2026 · Tax registrations

Stripe Connect’s Tax registrations component lets connected accounts that are liable to collect tax list, add and end Stripe Tax registrations in a software platform. Accounts must first register with the relevant tax authority, then add the registration to calculate tax on payments in that location. Ending the Stripe registration stops calculation there.

- Follow the Tax on Connect software platforms guide, collect registration information for applicable jurisdictions and render both Tax settings and Tax registrations. Enable `components.tax_registrations.enabled=true` when creating the connected account’s Account Session through v1 or private-preview v2. Request v2 access separately. The v2 Create link specifies `2026-11-18.preview`, while the example sends `2026-12-16.preview`.
- After initializing ConnectJS, render `ConnectTaxRegistrations` in React. Optional JavaScript `setDisplayCountries` or React `displayCountries` limits new registrations by two-letter country code. The default applies no country filter. Individual states and other locations within a country cannot be filtered. Optional add and expire callbacks receive the affected registration ID.
- Connected accounts can create or end registrations only immediately. They cannot schedule dates, select US state sales tax elections when creating a registration or copy sandbox registrations to live mode through the component. Even in supported countries, some Dashboard or API registration types are unavailable in the component. Some tax types, including admissions tax, require platform enablement.
- The demo differs from production. Stripe gives Custom accounts without Stripe Dashboard access as a production example requiring no user authentication.

On November 7, 2026, the guide showed only `POST /v1/account_sessions` (lines 22–31). On December 29, 2026, it labels that request v1, revises the connected account ID placeholder and retains the enablement flag (lines 22–33). It adds a private-preview `POST /v2/core/account_sessions` JSON example and directs platforms to request access. The Create link specifies `2026-11-18.preview`, while the example sends `2026-12-16.preview` (lines 35–53). November identified scheduling and US state sales tax elections as Dashboard and API features unavailable in the component (lines 75–80). December retains both restrictions, explains the elections and explicitly documents limits on sandbox copying, filtering within countries and registration types, including platform enablement for some tax types (lines 97–105). The tax responsibility, prior authority registration, two-component requirement, rendering and callback guidance remain unchanged (November 7, lines 7–20 and 33–73, December 29, lines 7–20 and 55–95). These edits establish neither mandatory migration nor when the additional documented limits took effect.

Evidence — [[raw/stripe-connect-supported-embedded-components-tax-registrations-2026-12-29|Tax registrations, December 29]] · Tax registrations, lines 7–15. Requirements, lines 17–20. Account Sessions v1, lines 24–33. Account Sessions v2 [Private preview], lines 35–53. Frontend rendering and React example, lines 55–79. HTML + JS and React parameters, lines 81–95. Limitations, lines 97–105.

## December 29, 2026 · Payout reconciliation report

Stripe Connect’s Payout reconciliation report lets connected accounts match each automatic payout to the transactions it settles and export the results. The component renders nothing for accounts on manual payouts.

- Platforms enable `components.payout_reconciliation_report.enabled=true` when creating the connected account’s Account Session through v1 or private-preview v2. Request v2 access separately. The v2 Create link specifies `2026-11-18.preview`, while the example sends `2026-12-16.preview`. After initializing ConnectJS, render `payout-reconciliation-report`. For accounts with Express Dashboard access, platforms can enable **View reports** in Express feature settings without embedding the component.
- Balance summary shows opening and closing balances and activity. Payout reconciliation groups transactions for automatic bank payouts by reporting category. Ending balance reconciliation shows transactions still unsettled at the end date. Accounts can filter by date range and currency and export each subreport as summarized or itemized CSV. The separate April 2026 changelog entry also mentions a time-zone filter, which this component guide does not list.
- Switching to manual payouts hides payout data. Switching to automatic payouts shows only automatic payout data. Use the optional JavaScript `setOnReportAvailabilityLoaded` or React `onReportAvailabilityLoaded` callback to check `isReportAvailable` and display a fallback. Balance report covers all payout types.
- Accounts without full Stripe Dashboard access can view data only from April 1, 2026 onward unless the platform has been specifically backfilled. If the platform does not exclusively control the account, the report includes transactions from all connected platforms and the account must authenticate before viewing. The demo differs from production. Stripe’s production example of Custom accounts without Dashboard access needing no authentication does not waive the multi-platform rule.

On November 7, 2026, the guide showed only `POST /v1/account_sessions` (lines 33–40). On December 29, 2026, it labels that request v1, revises the connected account ID placeholder and retains the same component enablement flag (lines 33–42). December adds a private-preview `POST /v2/core/account_sessions` JSON example and directs platforms to request access. The Create link specifies `2026-11-18.preview`, while the example sends `2026-12-16.preview` (lines 44–62). This adds a documented setup option without establishing mandatory migration or general v2 availability. Report scope, schedule restrictions, history limits, rendering, availability callbacks and authentication guidance remain unchanged (November 7, lines 7–31 and 42–87, December 29, lines 7–31 and 64–109).

Evidence — [[raw/stripe-connect-supported-embedded-components-payout-reconciliation-report-2026-12-29|Payout reconciliation report, December 29]] · Payout reconciliation report, lines 7–19. Component availability, lines 21–31. Account Sessions v1, lines 33–42. Account Sessions v2 [Private preview], lines 44–62. Frontend rendering, JavaScript, HTML + JS and React, lines 64–102. Accounts connected to multiple platforms, lines 104–109.

## December 29, 2026 · Payout details

Stripe Connect platforms can open an individual payout’s details directly from their own interface using the same overlay as the embedded Payouts list. Only for automatic payouts can connected accounts also see the contributing payments, fees and other balance transactions.

- Enable `components.payout_details.enabled=true` when creating the connected account’s Account Session through v1 or private-preview v2. Request v2 access separately. The v2 Create link specifies `2026-11-18.preview`, while the example sends `2026-12-16.preview`.
- After initializing ConnectJS, render `payout-details` with a valid payout ID belonging to the connected account. Use JavaScript `setPayout` or React `payout`. A missing or invalid ID renders nothing. For dismissal, listen for `close` with JavaScript `setOnClose`. React requires `onClose`.
- The demo differs from production. Stripe gives Custom accounts without Stripe Dashboard access as a production example requiring no user authentication.

On November 7, 2026, the guide described the individual payout overlay and ended with its React parameters (lines 7–13 and 52–57). On December 29, 2026, it adds a list of contributing payments, fees and other balance transactions exclusively for automatic payouts (lines 81–83). That restriction applies to the transaction list, not the overlay as a whole. November showed only a v1 Account Session request. December labels it v1, revises the connected account ID placeholder and keeps the same enablement flag (November 7, lines 15–22, December 29, lines 15–24). December adds a private-preview `POST /v2/core/account_sessions` JSON example and directs platforms to request access. The Create link specifies `2026-11-18.preview`, while the example uses `2026-12-16.preview` (lines 26–44). The demo caveat, payout ID requirement, empty rendering for missing or invalid IDs and dismissal instructions remain unchanged (November 7, lines 13 and 24–57, December 29, lines 13 and 46–79). These edits establish neither a rollout date for transaction visibility nor a mandatory migration to v2.

Evidence — [[raw/stripe-connect-supported-embedded-components-payout-details-2026-12-29|Payout details, December 29]] · Payout details, lines 7–13. Account Sessions v1, lines 15–24. Account Sessions v2 [Private preview], lines 26–44. Frontend rendering and JavaScript, lines 46–59. Supported parameters, HTML + JS and React, lines 61–79. View payout transactions, lines 81–83.

## December 29, 2026 · Issuing card

Stripe Connect’s Issuing card component displays one issued card, but its permissions cover the entire connected account. Platforms should show it only to users who can access every card in that account.

- Enable `components.issuing_card.enabled=true` when creating the connected account’s Account Session, then initialize ConnectJS and render `issuing-card`. Request access to private-preview v2 separately. Its Create link specifies `2026-11-18.preview`, while both v2 examples send `2026-12-16.preview`.
- `defaultCard` selects the initial card and `cardSwitching` defaults to true. Hiding the selector does not restrict authorization. The demo differs from production, where Stripe gives Custom accounts without Dashboard access as an example requiring no user authentication.
- Turn on `showSpendControls` to display spending controls. For editing, also enable the component’s `spend_control_management` feature in v1 or set the top-level `manage_issuing_spending_controls` scope to `enabled` in v2.
- To let admins view virtual-card PANs and CVV or CVCs, set up a server-side ephemeral key exchange and an asynchronous callback. On card selection or load, Stripe generates a nonce from the card ID. Map the callback’s `issuingCard` to `card_id` in the JSON request alongside `nonce`. The server example creates the key with `issuing_card` and `nonce` in the connected account’s context. Return `issuingCard`, `nonce` and `ephemeralKeySecret` through the callback. A valid key makes **Show numbers** appear. Stripe-hosted iframes keep sensitive card data off the platform’s servers.

On November 7, 2026, the guide showed only v1 component features for card, cardholder, dispute and spending-control management (lines 15–26 and 70–78). On December 29, 2026, it retains v1 and adds private-preview `POST /v2/core/account_sessions` examples with top-level scopes, including `manage_issuing_spending_controls` for editing. The v2 Create link specifies `2026-11-18.preview`, while the examples use `2026-12-16.preview` (lines 15–54 and 98–131). November’s React table typed `fetchEphemeralKey` as `() => void` despite the asynchronous contract in the prose. December’s table now matches the documented inputs and promised result (November 7, lines 56 and 132–157, December 29, lines 84 and 184–209). November’s server example parsed URL-encoded data and used `2026-10-28.endive`. December explicitly requires JSON with `card_id` and `nonce`, uses `express.json()` and illustrates `2026-12-16.endive` (November 7, lines 95–129, December 29, lines 148–182). The account-wide access restriction and valid-key condition remain unchanged (November 7, lines 9–13 and 82–91, December 29, lines 9–13 and 135–144). These edits establish neither mandatory API migration nor a change in SDK runtime behavior.

Evidence — [[raw/stripe-connect-supported-embedded-components-issuing-card-2026-12-29|Issuing card, December 29]] · Issuing card, lines 7–13. Account Sessions v1 and v2, lines 15–54. JavaScript, HTML + JS and React, lines 56–84. Set spending controls, lines 86–131. Sensitive data display, lines 133–144. Ephemeral key exchange and Node.js, lines 146–182. Asynchronous callback and JavaScript, lines 184–209.

## December 29, 2026 · Financial account rewards

Stripe Connect’s private-preview Financial account rewards component shows connected accounts lifetime rewards, current-month accrual, the next payout date, the annual reward rate and monthly payout history for a selected financial account.

- Cash rewards are limited to preview users. Enter an email address to request access. The guide refers eligibility and configuration to Platform cash rewards. Use `@stripe/connect-js` or `@stripe/react-connect-js` version `3.4.8-preview.0` or later.
- Enable `components.financial_account_rewards.enabled=true` when creating the connected account’s Account Session through v1 or private-preview v2. Request v2 access separately. The v2 Create link specifies `2026-11-18.preview`, while the example sends `2026-12-16.preview`.
- Render `financial-account-rewards` in JavaScript or `ConnectFinancialAccountRewards` in React. Supply the required financial account ID through `setFinancialAccount` or `financialAccount`, respectively. The Account Session uses the connected account ID.

On November 7, 2026, the guide showed only a v1 Account Session request. On December 29, 2026, it labels that path v1, revises the connected account ID placeholder and retains the `2026-08-26.preview` example header and enablement flag (November 7, lines 13–23, December 29, lines 13–25). December adds a private-preview `POST /v2/core/account_sessions` JSON example enabling the same component and directs platforms to request v2 access. The Create link specifies `2026-11-18.preview`, while the example sends `2026-12-16.preview` (December 29, lines 27–45). The display scope, SDK minimums and required financial account ID remain unchanged (November 7, lines 7–11 and 25–67, December 29, lines 7–11 and 47–89). Removing “currently” from the cash rewards access notice leaves the preview restriction and email request intact (November 7, lines 69–81, December 29, lines 91–103). These edits establish neither mandatory migration nor general availability.

Evidence — [[raw/stripe-connect-supported-embedded-components-financial-account-rewards-2026-12-29|Financial account rewards, December 29]] · Financial account rewards, lines 7–11. Account Sessions v1, lines 15–25. Account Sessions v2 [Private preview], lines 27–45. Render the component and Supported parameters, lines 47–89. Request early access to cash rewards, lines 91–103.

## December 29, 2026 · Export tax transactions

Stripe Connect’s private-preview Export tax transactions component lets connected accounts generate and download summarized tax reports for filing without direct Stripe Dashboard access. Platform users select a date range and time zone and access tax data formatted for local jurisdictions.

- Enter an email address in the early-access form to request component preview access. Submitting the form does not establish approval. Use `react-connect-js` version `>=v3.3.29-preview-1` or `connect-js` version `>=v3.3.30-preview-1`.
- When creating the connected account’s Account Session, set `components.export_tax_transactions.enabled=true` in v1 or private-preview v2. Request v2 access separately. The v2 Create link specifies `2026-11-18.preview`, while the request example uses `2026-12-16.preview`.
- After creating the session and initializing Connect.js, render `ConnectExportTaxTransactions` inside `ConnectComponentsProvider` in React. The guide documents report export and provides no filing result.

On November 7, 2026, the guide showed only a v1 Account Session request. Its setup sentence called the component a product tax code selector despite using `export_tax_transactions` and rendering `ConnectExportTaxTransactions` (lines 13–44). On December 29, 2026, the guide corrects the component name, labels the existing path v1 and changes its example header from `2026-10-28.preview` to `2026-12-16.preview`, retaining `embedded_connect_beta=v2` and the same enablement flag (November 7, lines 15–22, December 29, lines 15–25). It adds a private-preview `POST /v2/core/account_sessions` JSON example with the same component enabled and a separate access request. The v2 Create link uses `2026-11-18.preview` and the example sends `2026-12-16.preview` (December 29, lines 27–45). The component’s private-preview status, SDK minimums, report scope, React rendering and early-access form remain unchanged (November 7, lines 7–11 and 25–58, December 29, lines 7–11 and 47–80). The edits establish neither a mandatory migration nor general availability.

Evidence — [[raw/stripe-connect-supported-embedded-components-export-tax-transactions-2026-12-29|Export tax transactions, December 29]] · Export tax transactions, lines 7–11. Account Sessions v1, lines 15–25. Account Sessions v2 [Private preview], lines 27–45. Frontend rendering and React, lines 47–66. Request early access, lines 68–80.

## December 29, 2026 · Disputes list

Stripe Connect’s Disputes list lets connected accounts filter and export their disputes and open each row for dispute and charge details. Platforms can allow evidence submission and dispute acceptance through Account Sessions v1 component features or private-preview v2 session-wide scopes.

- Enable `components.disputes_list.enabled` for the connected account, then initialize ConnectJS and render `disputes-list`. Enable `dispute_management` in v1 or set `manage_payment_disputes` to `enabled` in v2. Request access to private-preview v2. The demo differs from production, where Stripe gives Custom accounts without Dashboard access as an example requiring no user authentication.
- The guide favors direct charges. For destination disputes, set `on_behalf_of` to the connected account and enable `destination_on_behalf_of_charge_management` in v1 or set `manage_destination_on_behalf_of_charges` to `enabled` in v2. Otherwise those disputes are omitted. Both examples leave this permission off. For refunds and dispute actions, also enable `refund_management` and `dispute_management` in v1 or set `manage_refund_payments` and `manage_payment_disputes` to `enabled` in v2. Connected accounts can then issue refunds, submit or update evidence, counter disputes and accept them.

> [!warning] Contradiction
> The November 7, 2026 migration guide cited in the earlier Disputes list chapter says connected accounts cannot manage refunds or disputes on indirect charges regardless of their settings. The December 29 list guide retains the conditional destination-charge exception. The overlapping guidance remains unresolved.

- A destination refund through the component automatically reverses the transfer. Component refunds leave application fees unrefunded for every charge type. Stripe debits the platform for destination dispute amounts and fees regardless of `on_behalf_of`.
- Listen for `charge.dispute.created`. The platform can reverse the transfer immediately if accepting the dispute. If challenging, wait and reverse only on a loss. After an early reversal and a win, insufficient platform funds or cross-border restrictions can prevent repayment. If the connected balance is negative and `debit_negative_balances=true`, Stripe attempts to debit the connected account’s external account.

On November 7, 2026, the guide showed only v1 component features and called them payment details features despite using `disputes_list` (lines 9–24). On December 29, 2026, it corrects the component name, retains the v1 settings and adds private-preview v2 session-wide scopes for disputes, refunds, capture and destination-charge management (lines 9–60 and 72–93). The v2 Create link specifies `2026-11-18.preview`, while the request example sends `2026-12-16.preview` (lines 38 and 45). The change documents another configuration path without establishing mandatory migration or general v2 availability. ConnectJS rendering, the conditional destination-charge exception, refund effects, platform liability and reversal timing remain unchanged (November 7, lines 26–71, December 29, lines 62–119).

Evidence — [[raw/stripe-connect-supported-embedded-components-disputes-list-2026-12-29|Disputes list, December 29]] · Disputes list, lines 7–17. Account Sessions v1 and v2 setup, lines 19–60. Frontend rendering and JavaScript, lines 62–70. Disputes and refunds for destination charges, lines 72–93. Refunds, lines 95–99. Disputes, lines 101–119.

## December 29, 2026 · Disputes for a payment

Stripe Connect platforms can embed disputes for one payment so connected accounts can view each dispute’s reason, status, amount and creation date. Account Sessions v1 features or private-preview v2 scopes control whether connected accounts can submit evidence, accept disputes and use Smart Disputes.

- Enable `components.payment_disputes.enabled` for the connected account. Use component-level `features` in v1 or request private-preview v2 access and configure session-wide `scopes`. The v2 Create link specifies `2026-11-18.preview`, while the request example sends `2026-12-16.preview`.
- Enable `dispute_management` in v1 or set `manage_payment_disputes` to `enabled` in v2 for manual responses. The connected account must handle each dispute separately. Start or resume a response, answer the questions, upload supporting documents by category, review the evidence, then select **Send response** and confirm. Once sent, the response cannot be changed or supplemented.
- Smart Disputes defaults to the manual permission and requires it. Set `smart_disputes_management=false` in v1 or `manage_smart_disputes` to `disabled` in v2 to keep only manual handling. Smart Disputes can respond to eligible unhandled disputes nearing timeout. Configure it separately for Express Dashboard users.
- After initializing ConnectJS, render `payment-disputes` with a connected-account payment, Charge or PaymentIntent ID. No ID or no disputes means nothing renders. For destination charges and separate charges and transfers, use the platform PaymentIntent’s `latest_charge`, expand `transfer` and obtain the connected account’s Charge ID from `transfer.destination_payment`. This lookup alone does not enable display. The demo differs from production, where Stripe gives Custom accounts without Dashboard access as an example requiring no user authentication.
- The component normally renders nothing for either indirect charge type. For destination charges with `on_behalf_of` set to the connected account, enable `destination_on_behalf_of_charge_management` in v1 or set `manage_destination_on_behalf_of_charges` to `enabled` in v2 for visibility. For refunds and dispute actions, the guide adds `refund_management` and `dispute_management` in v1 or `manage_refund_payments` and `manage_payment_disputes` set to `enabled` in v2. Both examples leave destination management off.
- A destination refund through the component automatically reverses the transfer. Component refunds leave application fees unrefunded for every charge type. Stripe debits the platform for destination dispute amounts and fees regardless of `on_behalf_of`. Listen for `charge.dispute.created`. The platform can reverse the transfer immediately on acceptance. If challenging, wait and reverse only on a loss. After an early reversal and a win, insufficient platform funds or cross-border restrictions can prevent repayment. If the connected balance is negative and `debit_negative_balances=true`, Stripe attempts to debit the connected account’s external account.

On November 7, 2026, the guide showed only v1 component features and called them payment details features despite using `payment_disputes` (lines 9–11 and 21–34). On December 29, 2026, it corrects the component name, retains the v1 settings and adds private-preview v2 session-wide scopes for manual responses, Smart Disputes, refunds and destination-charge management (lines 9–19, 29–78 and 131–144). The v2 Create link uses `2026-11-18.preview` and the example uses `2026-12-16.preview`. December adds the evidence workflow and explicitly makes sending final (lines 97–111). November typed the JavaScript callback with `total` and the React callback without arguments (lines 62 and 69). December documents `total` for both (lines 122 and 129). These edits do not establish a required migration, SDK runtime change or general v2 availability. The indirect-charge exception, component refund effects and dispute reversal guidance remain (November 7, lines 21, 47–51 and 71–104, December 29, lines 29–35, 91–95 and 131–170).

Evidence — [[raw/stripe-connect-supported-embedded-components-disputes-for-a-payment-2026-12-29|Disputes for a payment, December 29]] · Account Sessions v1 and v2, lines 9–78. JavaScript and connected-account Charge lookup, lines 80–95. Respond to disputes, lines 97–111. Supported parameters, lines 113–129. Disputes and refunds for destination charges, lines 131–170.

## December 29, 2026 · Balances

Stripe Connect’s Balances component shows connected accounts their balance summary and upcoming payouts and can let them initiate Instant or manual payouts, edit payout schedules and change external bank accounts. When Stripe bears negative-balance liability, connected accounts can proactively add funds through Account Sessions v1. Private-preview v2 does not support adding funds through Balances.

- Enable `components.balances.enabled` for the connected account and render `balances` after initializing ConnectJS. Configure individual `components.balances.features` in v1 or request access to private-preview v2 and use session-wide `scopes`. The v2 Create link specifies `2026-11-18.preview`, while the request example uses `2026-12-16.preview`.
- For Instant Payouts, enable `instant_payouts` in v1 or set `create_instant_payouts` to `enabled` or `use_dashboard_rules` in v2. Platforms collecting fees for the account must configure Instant Payout monetization in the Dashboard. If the platform bears negative-balance liability, both parties must be in supported countries and meet eligibility criteria. If Stripe bears liability, Stripe controls account eligibility.
- Standard manual payouts require a `manual` schedule in both versions. The schedule-editing notes name the Payouts component, while the Balances examples show `edit_payout_schedule=true` in v1 and `create_payout_schedule` set to `enabled` in v2. Under **See details**, selecting the next payout’s expected arrival date opens Payout details.
- Currency management in Balances or Express Dashboard is a separate private preview. Review fees and cost passthrough before requesting access with the signed-in platform account and work email. Stripe reviews eligibility and emails the platform after enablement. To let accounts manage settlement currencies, enable multi-currency settlement in Connect payout settings. **Manage currencies** changes which supported currencies the account holds without converting funds. **Convert** converts eligible funds between currencies enabled for conversion. Settlement and conversion have separate eligibility rules.
- Stripe charges the multi-currency settlement fee when funds settle in a non-primary currency. Changing currency settings alone incurs no such fee. Platforms paying Stripe fees can request cost passthrough to charge connected accounts for conversions or non-primary-currency settlements.
- The demo differs from production. Stripe gives Custom accounts without Stripe Dashboard access as a production example requiring no user authentication.

On November 7, 2026, the guide showed only a v1 Account Session with component-level features and described proactive funding when Stripe bears negative-balance liability (lines 9 and 29–50). On December 29, 2026, it retains v1 and adds private-preview v2 with session-wide scopes, explicitly directing platforms that need funding through Balances to v1 (lines 9 and 17–70). Instant Payout monetization and liability conditions and the manual schedule requirement remain, with separate v2 permission instructions (November 7, lines 52–58, December 29, lines 72–90). December adds the next-payout details shortcut (lines 92–94). November’s private-preview currency notice and email form (lines 15–27) become a fuller private-preview guide covering Express Dashboard, platform review, settlement setup, distinct conversion eligibility and fee timing (December 29, lines 96–128). The edits establish neither a required migration nor automatic preview access.

Evidence — [[raw/stripe-connect-supported-embedded-components-balances-2026-12-29|Balances, December 29]] · Balances, lines 7–15. Account Sessions v1 and v2 setup, lines 17–60. Frontend rendering and JavaScript, lines 62–70. Version-specific Instant and manual payout instructions, lines 72–90. Payout details, lines 92–94. Manage currencies and convert balances (Private preview), lines 96–128.

## December 29, 2026 · Balance report

Stripe Connect platforms can embed Balance report through Account Sessions v1 or private-preview v2. Connected accounts using automatic or manual payouts can reconcile their Stripe balance and export categorized transaction history.

- Enable `balance_report` when creating the connected account’s Account Session under either version. For v2, request preview access separately and set `components.balance_report.enabled=true` in the JSON request. After initializing ConnectJS, render `balance-report`. For accounts with Express Dashboard access, the platform can enable **View reports** in Express feature settings without embedding the component.
- Balance summary shows opening and closing balances, activity and payouts. Balance change from activity groups gross amounts, fees and net amounts by reporting category. Payouts shows the count and amount sent to the account’s bank. Accounts can filter by date range, currency and time zone and export each subreport as summarized or itemized CSV.
- Accounts without full Stripe Dashboard access can view data only from April 1, 2026 onward unless the platform has been specifically backfilled.
- If the platform does not exclusively control the connected account, the report includes transactions from all its connected platforms and the account must authenticate before viewing. The demo differs from production. The production example of Custom accounts without Dashboard access needing no authentication does not waive the multi-platform rule.

On November 7, 2026, the guide showed only `POST /v1/account_sessions` with `components[balance_report][enabled]=true` (lines 30–37). On December 29, 2026, it labels that example v1, revises the connected-account ID placeholder and adds a private-preview `POST /v2/core/account_sessions` JSON example with the same enablement setting (lines 30–59). The v2 Create link specifies `2026-11-18.preview`, while the example sends `2026-12-16.preview` (lines 45 and 50). The guide directs platforms to request v2 access and establishes neither a required migration nor general availability. Report scope, history limits, rendering and authentication guidance remain unchanged (November 7, lines 7–28 and 39–54, December 29, lines 7–28 and 61–76).

Evidence — [[raw/stripe-connect-supported-embedded-components-balance-report-2026-12-29|Balance report, December 29]] · Balance report, lines 7–28. Account Sessions v1, lines 30–39. Account Sessions v2 [Private preview], lines 41–59. Frontend rendering and JavaScript, lines 61–69. Accounts connected to multiple platforms, lines 71–76.

## December 29, 2026 · The Account Session object

The Stripe Connect `account_session` object identifies the connected account, the embedded components and features enabled for that session, and when the session expires. The platform’s frontend uses `client_secret` to establish secure access to that account.

- Avoid storing or logging `client_secret`. Expose it only to the connected account and enable TLS on every page that includes it.
- Read each component’s `enabled` flag alongside its `features`. The example shows `payment_details` disabled even though several features are true. Components without features have an empty `features` object.

On November 7, 2026, the example showed `"disabled"` for `components.balances.features.instant_payouts` and `components.payouts.features.instant_payouts` (lines 31–40 and 105–114). On December 29, 2026, both examples show Boolean `false` with both components still enabled (lines 31–40 and 105–114). Both captures define `livemode` as true in live mode. November 7 describes false in test mode, while December 29 explicitly covers all non-live objects, including sandbox objects (lines 152–153 in each capture).

Evidence — [[raw/stripe-api-account-sessions-object-2026-12-29|The Account Session object, December 29]] · The Account Session object, lines 9–16, 31–40, 87–95 and 105–114. Attributes, lines 131–153.

Related — [[stripe]] · [[stripe-connect-embedded-components]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The November 7, 2026 Stripe object reference describes the `account_session` object for Connect embedded components. Its `account` field identifies the connected account the session was created for. The response's `expires_at` is the session expiration timestamp. `livemode` is true in live mode and false in test mode (raw lines 131–153).

## Client secret and component permissions

The `client_secret` lets the platform's frontend establish secure access to the associated account. Stripe instructs platforms to avoid storing or logging it, expose it only to the connected account, and enable TLS on any page that includes it (raw lines 139–144).

The `components` object identifies which embedded components and features are enabled for that AccountSession. Components with no features have an empty `features` object. The test-mode sample shows separate `enabled` and `features` values per component. In one example, `payment_details.enabled` is false while several feature entries are true. Interpret feature settings with the component's own enablement flag. Use the response example to understand the structure and consult the create reference for request fields (raw lines 9–129 and 146–147).

- [[source-stripe-connect-embedded-onboarding#November 2026 embedded Connect onboarding]] — Dated Connect embedded onboarding requirements and Account Sessions.

- [[source-stripe-connect-marketplace-tasks-onboard#November 2026 Connect Marketplace onboarding]] — Dated Marketplace onboarding, account readiness and embedded or hosted paths.

- [[source-stripe-connect-networked-onboarding#November 2026 Connect networked onboarding]] — Dated Connect reuse of verified business information in onboarding.

- [[source-stripe-connect-supported-embedded-components-account-management#November 2026 Connect embedded account management]] — Embedded account management, Account Session permission and component configuration.

- [[source-stripe-connect-network-cost-passthrough-platforms#November 2026 Connect embedded network cost passthrough report]] — Embedded network cost passthrough display, eligibility and account session permissions.

### September 2024 Acacia tax embedded components

The `2024-09-30.acacia` changelog adds `tax_settings` and `tax_registrations` under `components` in the v1 Account Session Create request and Account Session object response. Stripe describes these as embedded components for Connect platforms to offer Stripe Tax settings and registrations to connected accounts in their own interface. The note links separate component guides and supplies no feature-permission schema or proof of availability for an individual account (Changelog raw lines 5–21 and 64–71).

Python, Node.js, Go and .NET show changes for the request and response bindings. Java lists the response binding. Ruby and PHP list no binding change, separately from the package upgrade instructions (Changelog raw lines 23–60 and 75–148). See [[source-stripe-api-account-sessions|Account Sessions API family]] for lifecycle navigation and [[stripe-tax|Stripe Tax]] for the broader product context.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded tax registrations]] — Embedded tax registration listing, creation scope and Account Session permissions.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded tax settings]] — Embedded tax settings and registration dependencies and Account Session permissions.

- [[source-stripe-connect-supported-embedded-components-tax-threshold-monitoring#November 2026 Connect embedded tax threshold monitoring]] — Embedded tax threshold monitoring, permission and separate Tax coverage.

### November 2026 Connect embedded tax transaction export

The November 7, 2026 Export tax transactions component is a private preview that lets a connected account generate and download summarized tax reports without direct Stripe Dashboard access. Users select a date range and time zone. The export uses locally formatted tax data. The guide documents access and report generation, with no completed CSV example or filing result. It requires React Connect `>=v3.3.29-preview-1` or Connect.js `>=v3.3.30-preview-1`. [Export raw lines 5–11.](../../raw/stripe-connect-supported-embedded-components-export-tax-transactions-2026-11-07.md#L5-L11)

The v1 Account Session fixture enables `components[export_tax_transactions][enabled]=true` for the connected account with `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. Initialize Connect.js and render `ConnectExportTaxTransactions` in the React provider. The setup sentence calls it a product tax code selector, while the request key, React binding and rendered label identify the export component. The separately documented [[source-stripe-connect-supported-embedded-components-product-tax-code-selector#November 2026 Connect embedded product tax code selector|Product tax code selector]] has its own route. [Export raw lines 13–44.](../../raw/stripe-connect-supported-embedded-components-export-tax-transactions-2026-11-07.md#L13-L44)

The early-access form requests preview access and supplies no approval, eligibility decision, exported result or error outcome. See [[stripe-tax#Sources|Stripe Tax reporting and filing sources]] for the separate workflows. [Export raw lines 46–65.](../../raw/stripe-connect-supported-embedded-components-export-tax-transactions-2026-11-07.md#L46-L65)

### November 2026 Connect embedded tax registrations

This component is for software platforms whose connected accounts are liable to collect tax. A connected account first registers with the relevant tax authority, then records the registration in Stripe Tax to calculate tax for that location. Ending the Stripe registration stops calculation there. The guide requires both the Tax registrations and [[#November 2026 Connect embedded tax settings|Tax settings]] components. The demo differs from production and gives Custom accounts without Stripe Dashboard access as a production example that needs no user authentication. [Tax responsibility, workflow and demo scope](../../raw/stripe-connect-supported-embedded-components-tax-registrations-2026-11-07.md#L5-L20)

Enable `components.tax_registrations` in the connected account’s Account Session, then initialize ConnectJS and render the component. Use optional `setDisplayCountries` in JavaScript or `displayCountries` in React to narrow the new-registration picker with two-letter country codes. The default leaves the picker unrestricted by this setting. Country-specific eligibility and options have separate documentation. Optional add and expire callbacks each receive `{id: string}` for the registration added or ended. [Session and setup](../../raw/stripe-connect-supported-embedded-components-tax-registrations-2026-11-07.md#L22-L57) · [Picker and callbacks](../../raw/stripe-connect-supported-embedded-components-tax-registrations-2026-11-07.md#L59-L73)

The component creates or ends registrations immediately. The guide directs scheduling start or end dates and specifying US state sales tax elections to the Dashboard or API. See [[source-stripe-api-tax-registrations-update#Overview|Tax Registrations Update]] for the API route. The capture supplies no observed registration, change with a tax authority or calculation outcome. [Component limitations](../../raw/stripe-connect-supported-embedded-components-tax-registrations-2026-11-07.md#L75-L86)

### November 2026 Connect embedded tax settings

For software platforms whose connected accounts are liable to collect tax, this component lets the accounts set their head-office address and preset product tax code using the [[source-stripe-api-tax-settings-object#Related Pages|Tax Settings API]]. The broader calculation needs those product and office inputs, the customer's address and the connected account’s tax-authority registrations. Render [[#November 2026 Connect embedded tax registrations|Tax registrations]] as a separate component to collect registration data for the relevant jurisdictions. The demo differs from production and gives Custom accounts without Stripe Dashboard access as a production example that needs no user authentication. [Collection roles, inputs and demo](../../raw/stripe-connect-supported-embedded-components-tax-settings-2026-11-07.md#L5-L27)

Enable `components.tax_settings` in the connected account’s Account Session and render the component after ConnectJS initialization. JavaScript `setDisplayHeadOfficeCountries` and React `displayHeadOfficeCountries` optionally narrow the picker via two-letter country codes. The default applies no country restriction through this parameter. The preset product tax code selector is visible by default and can be hidden. The optional JavaScript `setOnTaxSettingsUpdated` or React `onTaxSettingsUpdated` callback receives `{id: string}` for the Tax Settings object updated. The capture supplies no live result or completed tax calculation. [Session setup](../../raw/stripe-connect-supported-embedded-components-tax-settings-2026-11-07.md#L29-L64) · [Picker, selector and callback](../../raw/stripe-connect-supported-embedded-components-tax-settings-2026-11-07.md#L66-L82)

### October 2024 Acacia component authentication controls

The `2024-10-28.acacia` changelog describes an earlier requirement for Stripe user authentication with `external_account_collection=true`. For connected accounts where the platform is responsible for collecting requirements, such as Custom accounts, the change allows the platform to set `disable_stripe_user_authentication=true` for the covered component (changelog raw lines 5–13, 63–70).

The REST table adds the field to the Create request and returned Account Session at `components.<component>.features`, where the five components are `account_management`, `account_onboarding`, `balances`, `notification_banner` and `payouts`. See the [[source-stripe-api-account-sessions|Account Sessions family]] for session lifecycle. The October changelog describes the availability of the option on these paths. Response-field requiredness belongs to the separate November change (changelog raw lines 17–21).

- [[source-stripe-api-account-sessions-object#November 2024 Acacia Account Session authentication response]] — Subsequent Acacia response-field requiredness for the five documented components.

- [[raw/stripe-connect-customize-connect-embedded-components-2026-11-07]] — Exact November Connect embedded component customization archive.

### November 2024 Acacia Account Session authentication response

The `2024-11-20.acacia` changelog makes `disable_stripe_user_authentication` a required field in the Account Session response for components that support it. The REST table lists `components.<component>.features` for `account_management`, `account_onboarding`, `balances`, `notification_banner` and `payouts`. Stripe says the field defaults to `false` for all accounts and can be `true` for accounts where the platform collects updated information when requirements are due or change, such as Custom accounts (changelog raw lines 5–25, 61–68).

Response presence is the November change. For the separately dated request option see [[source-stripe-api-account-sessions-object#October 2024 Acacia component authentication controls|the October authentication controls]], and for session lifecycle see the [[source-stripe-api-account-sessions|Account Sessions API family]]. Python changes the response binding from `Optional[bool]` to `bool` and Node.js lists the five fields as required (changelog raw lines 27–57).

- [[raw/stripe-connect-customize-connect-embedded-components-2026-11-07]] — Exact November Connect embedded component customization archive.

- [[source-stripe-connect-build-full-embedded-integration#November 2026 Connect embedded notification banner]] — November Notification banner authentication guidance and its requirements-collector scope.

### March 2026 Dahlia embedded account onboarding external-account collection

The March 25, 2026 Dahlia changelog lets Connect embedded account onboarding skip external account information when Stripe collects requirements and Stripe user authentication stays enabled. Set `components.account_onboarding.features.external_account_collection=false` and `components.account_onboarding.features.disable_stripe_user_authentication=false`. Previously the opt-out was available only when the platform collected requirements. External account collection still defaults to `true`.

The linked field references use `2026-02-25.preview`. The direct REST upgrade uses `Stripe-Version: 2026-03-25.dahlia`. The note covers the account-onboarding component and leaves other component rules, verification requirements, and validation errors unspecified. See [[source-stripe-api-account-sessions#Session lifecycle|Account Session lifecycle]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### August 2026 preview Payment Method Settings authentication control

The August 26, 2026 preview documents `components.payment_method_settings.features.disable_stripe_user_authentication` as a nullable Boolean on Account Session Create and the returned Account Session. It defaults to `false`. Setting it to `true` disables Stripe user authentication in the Payment Method Settings component for eligible connected accounts where the platform collects requirements. The non-SDK REST upgrade instructions set `Stripe-Version: 2026-08-26.preview`.

The capture does not specify the full eligibility criteria, how an explicit `null` is handled, or what happens if an ineligible account requests `true`. See [[source-stripe-api-account-sessions#Session lifecycle|Account Session lifecycle]] and Stripe's [Payment Method Settings authentication documentation](https://docs.stripe.com/connect/supported-embedded-components/payment-method-settings.md#disable-stripe-user-authentication).

- [[raw/stripe-connect-embed-payment-method-settings-2026-11-07]] — Exact Connect embedded Payment Method Settings capture.

- [[source-stripe-connect-supported-embedded-components-payment-method-settings#November 2026 Connect embedded payment method settings]] — Embedded payment method settings, Account Session and authentication control.

### May 2025 Basil Connect embedded disputes components

The `2025-05-28.basil` changelog announced general availability for **Disputes for a payment** and **Disputes list**. The payment-specific component embeds dispute details and management independently of Payments or Payment details. The list lets connected accounts manage disputes directly. (May raw lines 5–20.)

The REST table adds `components.disputes_list` to both the Account Session Create request and the returned object. It lists `components.payment_disputes` only on the Account Session object. The changelog establishes these documented paths, without describing the full request-side permission schema or enabling either component in any specific session. Its direct REST header was `Stripe-Version: 2025-05-28.basil`. See the [[source-stripe-api-account-sessions|Account Sessions API family]] for creation and lifecycle references. (May raw lines 24–29 and 77–86.)

- [[source-stripe-api-account-sessions-object#November 2026 embedded disputes for an individual payment]] — Separate November capture of the per-payment component’s scope and permissions.

### November 2026 embedded disputes for an individual payment

The November 7, 2026 Disputes for a payment component shows reason, status, amount and creation date for a specific payment. It renders nothing when no disputes exist, and each dispute on a payment must be handled separately. Enable `dispute_management` for manual evidence submission and acceptance. `smart_disputes_management` defaults to that setting and can be enabled only with manual dispute management enabled. It can respond to eligible unhandled disputes near timeout. Set it false to leave manual actions available without Smart Disputes. Express Dashboard has a separate Smart Disputes setting. The preview/demo note separately gives a production example of Custom accounts without Stripe Dashboard access requiring no user authentication. [Component raw lines 5–21.](../../raw/stripe-connect-supported-embedded-components-disputes-for-a-payment-2026-11-07.md#L5-L21)

Create a v1 Account Session enabling `payment_disputes`. The fixture enables refund, dispute and Smart Disputes management and sets `destination_on_behalf_of_charge_management=false`. Mount `payment-disputes` with a connected-account payment, Charge or PaymentIntent ID. Without an ID it renders nothing. The JavaScript `setOnDisputesLoaded` type includes `total`, while the React `onDisputesLoaded` row types the callback without a parameter. [Component raw lines 23–44](../../raw/stripe-connect-supported-embedded-components-disputes-for-a-payment-2026-11-07.md#L23-L44) and [53–69.](../../raw/stripe-connect-supported-embedded-components-disputes-for-a-payment-2026-11-07.md#L53-L69)

For destination charges and separate charges and transfers, the guide describes finding the connected-account Charge through the platform PaymentIntent’s `latest_charge` and expanded `transfer.destination_payment`. That lookup does not make the component render for every indirect charge. The component normally renders nothing for destination and separate charges and transfers. Its exception is destination charges with `on_behalf_of` enabled for the connected account and `destination_on_behalf_of_charge_management` enabled on the component. Applicable refund and dispute permissions allow refunds, dispute acceptance, countering and submitting or updating evidence in that case. [Component raw line 21](../../raw/stripe-connect-supported-embedded-components-disputes-for-a-payment-2026-11-07.md#L21), [47–51](../../raw/stripe-connect-supported-embedded-components-disputes-for-a-payment-2026-11-07.md#L47-L51) and [71–78.](../../raw/stripe-connect-supported-embedded-components-disputes-for-a-payment-2026-11-07.md#L71-L78)

A component refund for a destination charge automatically reverses its transfer. Component refunds for any charge type leave the application fee unrefunded. For destination disputes, Stripe debits disputed principal and fees from the platform, with or without `on_behalf_of`. Listen for `charge.dispute.created`. The guide allows immediate transfer reversal when accepting the dispute. When challenging, wait and reverse only on a loss. Reversing early and then winning can leave repayment blocked by insufficient platform balance or cross-border restrictions. If the connected balance is negative, Stripe attempts an external-account debit when `debit_negative_balances=true`. See [[source-stripe-connect-disputes#Transfer reversal timing and destination workflows|separate transfer-reversal workflows]]. The capture gives no observed dispute resolution or money movement. [Component raw lines 80–104.](../../raw/stripe-connect-supported-embedded-components-disputes-for-a-payment-2026-11-07.md#L80-L104)

### November 2026 Connect embedded disputes list

The November 7, 2026 Disputes list component shows an account-wide list with one row per dispute, related Charge details, filtering and export. Create a v1 Account Session for the connected account enabling `disputes_list` and mount `disputes-list` in ConnectJS. The fixture turns on `refund_management`, `dispute_management` and `capture_payments` and leaves `destination_on_behalf_of_charge_management=false`. The preview/demo caveat separately gives a production example of Custom accounts without Stripe Dashboard access requiring no user authentication. For disputes on one payment and separately dated Smart Disputes rules, see [[#November 2026 embedded disputes for an individual payment|Disputes for a payment]] and [[#July 2026 Dahlia embedded smart disputes management|the Dahlia feature release]]. [Disputes list raw lines 5–34.](../../raw/stripe-connect-supported-embedded-components-disputes-list-2026-11-07.md#L5-L34)

> [!warning] Indirect-charge scope
> The list guide favors direct charges and says `destination_on_behalf_of_charge_management` enables visibility of destination disputes with `on_behalf_of` set to the connected account. In that branch, `refund_management` enables issuing refunds. `dispute_management` enables submitting or updating evidence, countering disputes, and accepting disputes. The same-date [[source-stripe-connect-charges#November 2026 supported Connect configuration migration|migration guide]] says connected accounts cannot manage refunds or disputes on indirect charges regardless of connected-account settings. The two captures leave the overlapping UI behavior unresolved. The list guide separately says Stripe debits destination-dispute principal and fees from the platform whether or not `on_behalf_of` is set. [Disputes list raw lines 36–55](../../raw/stripe-connect-supported-embedded-components-disputes-list-2026-11-07.md#L36-L55) and [migration raw lines 9–16.](../../raw/stripe-connect-configuration-migration-guide-2026-11-07.md#L9-L16)

A destination refund through the list automatically reverses its transfer. Component refunds for any charge type leave the application fee unrefunded. For disputes, listen for `charge.dispute.created` and follow the separate [[source-stripe-connect-disputes#Transfer reversal timing and destination workflows|transfer reversal workflow]]. The guide allows immediate reversal when accepting a dispute and tells platforms that challenge one to reverse only on a loss. An early reversal followed by a win can leave repayment blocked by insufficient platform balance or cross-border restrictions. If the connected balance is negative, the guide describes attempting an external debit when `debit_negative_balances=true`. The capture shows no completed action or recovery. [Disputes list raw lines 47–71.](../../raw/stripe-connect-supported-embedded-components-disputes-list-2026-11-07.md#L47-L71)

### July 2026 Dahlia embedded smart disputes management

The July 29, 2026 Dahlia changelog adds the Boolean `components.<component>.features.smart_disputes_management` to [[source-stripe-api-account-sessions#Summary|Account Session Create]] and the returned Account Session object for `disputes_list`, `payment_details`, `payment_disputes` and `payments`. The REST and SDK change rows cover the four Create and four object feature paths. Direct REST upgrade uses `Stripe-Version: 2026-07-29.dahlia` (changelog raw lines 9–14, 24–70 and 74–81).

When unspecified, the value defaults to the component’s `dispute_management` setting. Set it to `false` to disable Smart Disputes for that component. If `dispute_management=false`, setting `smart_disputes_management=true` returns HTTP 400. Stripe says existing integrations do not need to change unless they want explicit control. The note gives no exact error body or code, entitlement rules or effect on account-level auto-response preferences. See [[source-stripe-smart-disputes-setup#Key API Fields|Smart Disputes API fields]] for separate dispute handling (changelog raw lines 16–20).

- [[source-stripe-api-account-sessions-object#November 2026 embedded disputes for an individual payment]] — Related November per-payment disputes component and its separately documented evidence permissions.

### July 2025 preview embedded Instant Payouts promotion

The July 30, 2025 preview changelog adds the Connect Instant Payouts promotion component. It displays the amount available to pay out instantly and offers the connected account an action to initiate an Instant Payout. Stripe describes increasing conversion as its purpose. The note reports no conversion measurements, account eligibility, feature permissions or payout result. (Changelog raw lines 9–21.)

The REST table adds `components.instant_payouts_promotion` to [[source-stripe-api-account-sessions#Summary|Account Session Create]] and the Account Session object. Its direct upgrade header is `Stripe-Version: 2025-07-30.preview`. Six language tables list Create and object binding symbols. Ruby, Python and .NET point both symbols to the Create reference. PHP lists no binding change, separately from its upgrade guidance. (Changelog raw lines 17–72 and 98–105.)

### July 2025 Basil embedded Instant Payouts promotion

The July 30, 2025 Basil changelog documents a Connect embedded component that displays the amount available for an Instant Payout and gives the connected account a way to initiate one. The REST row adds `components.instant_payouts_promotion` to [[source-stripe-api-account-sessions#Summary|Account Session Create]] and the Account Session object. The direct header is `Stripe-Version: 2025-07-30.basil`. The note does not specify program eligibility or component features, measure conversion, or show an executed payout. (Changelog raw lines 9–21 and 65–72.)

Ruby, Python, Java, Node.js, Go and .NET list Create and object bindings. The PHP change table lists no binding change, separately from the PHP upgrade block. (Changelog raw lines 23–61 and 98–105.)

### August 2025 Basil embedded Payout Details

The August 27, 2025 Basil changelog adds the Connect Payout Details component so connected accounts can view individual payouts independently of the payouts list. The REST table adds `components.payout_details` to [[source-stripe-api-account-sessions#Summary|Account Session Create]] and to the Account Session object. The direct header is `Stripe-Version: 2025-08-27.basil`. This note gives no rollout, account eligibility, enablement parameters or payout result. Its related changes link to a separate public-preview note. (Changelog raw lines 9–21, 65–72 and 153–156.)

Six SDK tables list Create and object bindings. The PHP change table lists no binding change, separately from its package upgrade guidance. (Changelog raw lines 23–61 and 98–105.)

### August 2025 Basil embedded Payout Details public preview

The August 27, 2025 public-preview announcement describes the Payout Details embedded component for connected accounts to view individual payouts independently of the payouts list. Its REST table adds `components.payout_details` on [[source-stripe-api-account-sessions#Summary|Account Session Create]] and the Account Session object. Public preview describes the component’s availability label in this announcement. The direct REST upgrade header is `Stripe-Version: 2025-08-27.basil`. The release gives no rollout sequence, account eligibility or component initialization or payout result. (Changelog raw lines 9–21 and 65–72.)

The SDK tables list Create and object binding changes in six languages and no PHP binding change, separately from package upgrade instructions. The neighboring Account Session API addition is a related-release link. (Changelog raw lines 23–61, 98–105 and 153–156.)

### November 2026 Connect embedded payout details

Payout Details opens the same overlay as selecting a row in the embedded Payouts list, so a custom list can open that overlay directly. Enable `components.payout_details` in the connected account’s Account Session. After initializing ConnectJS, mount `payout-details`. The November guide's demo differs from production. Its production example for connected Custom accounts without Stripe Dashboard access needs no user authentication. The demo note is separate from the August 2025 public-preview announcement above. [Overlay, demo and setup](../../raw/stripe-connect-supported-embedded-components-payout-details-2026-11-07.md#L5-L36)

Supply a valid payout ID belonging to the connected account via JavaScript `setPayout` or React `payout`. Missing or invalid IDs render nothing. Get a payout ID from List Payouts. In JavaScript call `setOnClose` to listen for dismissal and handle it, such as by removing the element. React marks `onClose` as required. The capture supplies no error code, detail field contract or payout lifecycle action. See [[source-stripe-connect-manage-connected-account-payouts#Payout state and external-account failure|connected-account payout state]] for the separate operational route. [Required inputs and dismissal](../../raw/stripe-connect-supported-embedded-components-payout-details-2026-11-07.md#L39-L57)

### April 2026 Dahlia embedded reconciliation reports

The April 22, 2026 Dahlia changelog adds `components.balance_report` and `components.payout_reconciliation_report` on Account Session Create and the returned Account Session object. Connect platforms can embed the reports in their dashboards for connected accounts.

`balance_report` shows balance summaries, activity changes, and payout information. `payout_reconciliation_report` shows balance summaries and payout reconciliation details. Both let connected accounts filter by date range, currency, and time zone, and export summarized or itemized CSVs independently.

The direct REST upgrade uses `Stripe-Version: 2026-04-22.dahlia`. The changelog leaves enablement defaults, feature permissions, account eligibility, report schema, and data freshness unspecified. See [[source-stripe-api-account-sessions#Summary|Account Sessions overview]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### November 2026 Connect embedded balance report

The November 7, 2026 Balance report guide covers connected accounts using automatic or manual payouts. It exposes three subreports, each with date range, currency and time-zone filters and summarized or itemized CSV exports:

- **Balance summary** shows opening balance, total activity, total payouts and closing balance.
- **Balance change from activity** groups transactions by reporting category and shows gross, fee and net amounts.
- **Payouts** shows the count and amount sent to the connected account’s bank account during the period.

Accounts with Express Dashboard access can use **View reports** in [[source-stripe-connect-express-dashboard#Reports, requirements and account settings|Express feature settings]] without separately embedding the component. The guide refers automatic-payout batch reconciliation to the separate [[#November 2026 Connect embedded payout reconciliation report|Payout reconciliation report]]. For connected accounts without the full Stripe Dashboard, Balance report history starts April 1, 2026 unless the platform has been specifically backfilled. [Balance report raw lines 5–26.](../../raw/stripe-connect-supported-embedded-components-balance-report-2026-11-07.md#L5-L26)

Enable `components[balance_report][enabled]=true` in a v1 Account Session for the connected account and render `balance-report` via ConnectJS. For a connected account the platform does not control exclusively, the report includes transactions from every platform to which the account is connected, and the account must authenticate before viewing. The demo caveat separately gives a production example of Custom accounts without Stripe Dashboard access requiring no user authentication. It does not override the stated multiparty viewing rule. The capture gives no observed access, CSV export or reconciliation result. See [[stripe-financial-reporting#Report Types|financial reporting types]] for the wider report context. [Balance report raw lines 28–54.](../../raw/stripe-connect-supported-embedded-components-balance-report-2026-11-07.md#L28-L54)

### November 2026 Connect embedded payout reconciliation report

The report matches automatic payouts to the transaction batches they settle. Its three subreports are Balance summary for the period's opening and closing balances and activity, Payout reconciliation for automatic bank payouts grouped by reporting category, and Ending balance reconciliation for unsettled transactions. Filter by date range and currency, or export summarized or itemized CSV for each subreport. Express Dashboard accounts can use **View reports** in Express feature settings without embedding it. The November component guide lists date and currency filters. The separately dated April 2026 entry above also mentions a time-zone filter in its own scope. [Reports, filters and Express access](../../raw/stripe-connect-supported-embedded-components-payout-reconciliation-report-2026-11-07.md#L5-L19)

Manual payout schedules render nothing. Switching from automatic to manual stops rendering payout data. Switching to automatic shows only automatic payout data. The separate Balance report covers all payout types. Accounts without the full Stripe Dashboard can see data from April 1, 2026 onward unless their platform has specifically received a backfill. [Availability, schedule changes and backfill](../../raw/stripe-connect-supported-embedded-components-payout-reconciliation-report-2026-11-07.md#L21-L29)

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded balance report]] — Separate embedded Balance report covers all payout types.

Enable `components.payout_reconciliation_report` in the connected account’s Account Session and mount `payout-reconciliation-report` after initializing ConnectJS. The optional JavaScript `setOnReportAvailabilityLoaded` or React `onReportAvailabilityLoaded` callback reports `isReportAvailable`, so the platform can show its own empty state when unavailable. For accounts the platform does not control exclusively, the report includes transactions from every platform connected to the account, and the account must authenticate before viewing. The preview demo differs from production and separately cites Custom accounts without Stripe Dashboard access as an example of production without required authentication. The capture provides no observed report or backfill. See [[source-stripe-payouts-reconciliation#Related Pages|payout reconciliation]] for the separate reporting route. [Demo and session](../../raw/stripe-connect-supported-embedded-components-payout-reconciliation-report-2026-11-07.md#L31-L51) · [Availability callbacks](../../raw/stripe-connect-supported-embedded-components-payout-reconciliation-report-2026-11-07.md#L53-L80) · [Multi-platform scope](../../raw/stripe-connect-supported-embedded-components-payout-reconciliation-report-2026-11-07.md#L82-L87)

### November 2026 Connect embedded balances

The November 7, 2026 Balances guide describes a subset of the Payouts component for balance summaries and upcoming payouts. It can let a connected account make Instant or manual payouts, edit its schedule and change external bank accounts. When Stripe is liable for negative balances, the guide also describes proactively adding funds. It labels receiving, settling and converting currencies through this component private preview and provides a request-access form. The preview/demo caveat separately gives a production example of Custom accounts without Stripe Dashboard access requiring no user authentication. [Balances raw lines 5–27.](../../raw/stripe-connect-supported-embedded-components-balances-2026-11-07.md#L5-L27)

Create a v1 Account Session for the connected account with `components[balances][enabled]=true`, then render `balances` with ConnectJS. The fixture turns on `instant_payouts`, `standard_payouts`, `edit_payout_schedule` and `external_account_collection` under `components[balances][features]`. These are example values. See [[source-stripe-connect-build-full-embedded-integration#Account Sessions, components and onboarding|Connect embedded component setup]]. [Balances raw lines 29–50.](../../raw/stripe-connect-supported-embedded-components-balances-2026-11-07.md#L29-L50)

If the platform collects fees for a connected account, it must configure Instant Payout monetization in the Dashboard. When the platform bears negative-balance liability, both accounts must be in supported countries and meet eligibility criteria. When Stripe is liable, it controls the account’s eligibility. Standard manual payouts require the account payout schedule to be `manual`. The guide’s final schedule-edit note names the Payouts component, while its Balances request sample includes the separate Balances edit flag above. The capture shows no observed preview access, payout or schedule change. See [[source-stripe-connect-instant-payouts#Initiate and manage risk|the separate Instant Payouts guide]]. [Balances raw lines 35–39](../../raw/stripe-connect-supported-embedded-components-balances-2026-11-07.md#L35-L39) and [52–58.](../../raw/stripe-connect-supported-embedded-components-balances-2026-11-07.md#L52-L58)

### November 2026 Connect embedded financial account rewards

The November 7, 2026 Financial account rewards component shows lifetime rewards, current-month accrual, the next payout date, annual reward rate and monthly payout history for one displayed Financial Account. It is private preview and requires `@stripe/connect-js` or `@stripe/react-connect-js` at `3.4.8-preview.0` or later. The guide points to the separate legacy v1 cash rewards material for eligibility and setup. It gives no specific rate, earned reward or payout outcome. [Rewards raw lines 5–11.](../../raw/stripe-connect-supported-embedded-components-financial-account-rewards-2026-11-07.md#L5-L11)

The v1 Account Session fixture uses the connected account ID, `Stripe-Version: 2026-08-26.preview` and `components[financial_account_rewards][enabled]=true`. The client renders `financial-account-rewards` or `ConnectFinancialAccountRewards` and supplies the required Financial Account ID through JavaScript `setFinancialAccount` or React `financialAccount`. The session ID subject and the displayed resource have separate roles. This guide documents the rewards component alongside the separately scoped [[source-stripe-api-account-sessions#November 2026 Connect embedded financial account|Financial Account]] and [[source-stripe-api-account-sessions#November 2026 Connect embedded financial account transactions|Financial Account Transactions]] components. [Rewards raw lines 13–67.](../../raw/stripe-connect-supported-embedded-components-financial-account-rewards-2026-11-07.md#L13-L67)

The access form requests limited preview entry and gives no approval, account eligibility or component failure result. See [[stripe-treasury-financial-accounts#Related routes|Treasury Financial Account routes]]. [Rewards raw lines 69–81.](../../raw/stripe-connect-supported-embedded-components-financial-account-rewards-2026-11-07.md#L69-L81)

### November 2026 Connect embedded issuing card

The component renders a single [[stripe-issuing#Cardholders and cards|issued card]] but authorizes at the connected account level. Show it only to users with access to every card in that account. The initial `defaultCard` and the default-on `cardSwitching` selector are presentation controls. The guide distinguishes the demo from production and gives Custom accounts without Stripe Dashboard access as a production example that needs no user authentication. [Permission and demo scope](../../raw/stripe-connect-supported-embedded-components-issuing-card-2026-11-07.md#L5-L15) · [Card selection controls](../../raw/stripe-connect-supported-embedded-components-issuing-card-2026-11-07.md#L28-L56)

Enable `issuing_card` in the Account Session. The example enables `card_management`, `cardholder_management`, `card_spend_dispute_management` and `spend_control_management`. After ConnectJS initialization, render `issuing-card`. Turn on `showSpendControls` to view spending controls, and enable the session's `spend_control_management` feature for editing. [Session and rendering example](../../raw/stripe-connect-supported-embedded-components-issuing-card-2026-11-07.md#L15-L37) · [View and edit controls](../../raw/stripe-connect-supported-embedded-components-issuing-card-2026-11-07.md#L58-L78)

For virtual cards, the guide shows PAN and CVV or CVC in Stripe-hosted iframes, outside the platform's servers. On load or selection Stripe generates a nonce from the card ID and invokes the async callback. The callback accepts `{issuingCard, nonce}` and returns `{issuingCard, nonce, ephemeralKeySecret}`. The sample server expects the card ID under `card_id` and creates an [[source-stripe-api-ephemeral-keys-create#Resource scope|ephemeral key]] with `issuing_card` and `nonce`, connected-account context, and API version `2026-10-28.endive`. Map the callback's card ID to the server's input name. A valid key enables the Show numbers button. The capture shows sample code, with no observed key exchange or card display. [Iframe and nonce flow](../../raw/stripe-connect-supported-embedded-components-issuing-card-2026-11-07.md#L80-L95) · [Server example](../../raw/stripe-connect-supported-embedded-components-issuing-card-2026-11-07.md#L113-L129) · [Callback contract](../../raw/stripe-connect-supported-embedded-components-issuing-card-2026-11-07.md#L132-L157)

- [[source-stripe-issuing-elements]] — November 2026 Stripe guide — Using Issuing Elements.

## Related Pages

- [[stripe]]
- [[source-stripe-api-account-sessions]] — lifecycle and single-use guidance
- [[source-stripe-glossary#Key Payment API Terms|Client-secret terminology]]
- [Connect embedded components](https://docs.stripe.com/connect/get-started-connect-embedded-components.md) — setup and client-secret handling

## Related raw API references

- [[raw/stripe-api-account-sessions-create-2026-11-07|Create an Account Session request schema]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-tax-settings-2026-12-29|December 29, 2026 · Tax settings]]

- [[raw/stripe-connect-supported-embedded-components-tax-registrations-2026-12-29|December 29, 2026 · Tax registrations]]

- [[raw/stripe-connect-supported-embedded-components-payout-reconciliation-report-2026-12-29|December 29, 2026 · Payout reconciliation report]]

- [[raw/stripe-connect-supported-embedded-components-payout-details-2026-12-29|December 29, 2026 · Payout details]]

- [[raw/stripe-connect-supported-embedded-components-issuing-card-2026-12-29|December 29, 2026 · Issuing card]]

- [[raw/stripe-connect-supported-embedded-components-financial-account-rewards-2026-12-29|December 29, 2026 · Financial account rewards]]

- [[raw/stripe-connect-supported-embedded-components-export-tax-transactions-2026-12-29|December 29, 2026 · Export tax transactions]]

- [[raw/stripe-connect-supported-embedded-components-disputes-list-2026-12-29|December 29, 2026 · Disputes list]]

- [[raw/stripe-connect-supported-embedded-components-disputes-for-a-payment-2026-12-29|December 29, 2026 · Disputes for a payment]]

- [[raw/stripe-connect-supported-embedded-components-balances-2026-12-29|December 29, 2026 · Balances]]

- [[raw/stripe-connect-supported-embedded-components-balance-report-2026-12-29|December 29, 2026 · Balance report]]

- [[raw/stripe-api-account-sessions-object-2026-12-29|December 29, 2026 · The Account Session object]]

- [[raw/stripe-changelog-dahlia-2026-08-26-payment-method-settings-disable-stripe-user-authentication-2026-11-07|August 2026 preview Payment Method Settings authentication control]]
- [[raw/stripe-changelog-dahlia-2026-07-29-account-session-embedded-components-smart-disputes-management-2026-11-07|July 2026 Dahlia embedded smart disputes management changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-relaxed-external-account-collection-account-session-2026-11-07|March 2026 Dahlia embedded account onboarding external-account collection changelog]]
- [[raw/stripe-changelog-dahlia-2026-04-22-balance-and-payout-reconciliation-report-embedded-components-2026-11-07|April 2026 Dahlia embedded reconciliation reports changelog]]
- [[raw/stripe-changelog-basil-2025-07-30-instant-payouts-promotion-embedded-component-2026-11-07|July 30, 2025 preview embedded Instant Payouts promotion changelog]]
- [[raw/stripe-changelog-basil-2025-07-30-instant-payouts-promotion-embedded-component-ga-2026-11-07|July 30, 2025 Basil embedded Instant Payouts promotion changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-embedded-payout-details-2026-11-07|August 27, 2025 Basil embedded Payout Details changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-embedded-payout-details-public-preview-2026-11-07|August 27, 2025 Basil embedded Payout Details public-preview changelog]]
- [[raw/stripe-changelog-basil-2025-05-28-disputes-embedded-components-2026-11-07|May 28, 2025 Basil embedded disputes components changelog]]
- [[raw/stripe-changelog-acacia-2024-10-28-disable-stripe-user-authentication-account-sessions-2026-11-07|Account Session component authentication controls, 2024-10-28.acacia]]
- [[raw/stripe-changelog-acacia-2024-11-20-account-sessions-stripe-authentication-response-2026-11-07|Account Session component authentication response, 2024-11-20.acacia]]
- [[raw/stripe-changelog-acacia-2024-09-30-tax-registrations-settings-embedded-components-2026-11-07|Account Session Tax Settings and Tax Registrations components, API 2024-09-30.acacia]]
- [[raw/stripe-api-account-sessions-object-2026-11-07|Account Session object reference, captured 2026-11-07]]
- [[raw/stripe-connect-supported-embedded-components-balance-report-2026-11-07|November 7, 2026 Connect embedded Balance report capture]]
- [[raw/stripe-connect-supported-embedded-components-balances-2026-11-07|November 7, 2026 Connect embedded Balances component guide]]
- [[raw/stripe-connect-supported-embedded-components-disputes-for-a-payment-2026-11-07|November 7, 2026 Connect embedded Disputes for a payment component guide]]
- [[raw/stripe-connect-supported-embedded-components-disputes-list-2026-11-07|November 7, 2026 Connect embedded Disputes list component]]
- [[raw/stripe-connect-supported-embedded-components-export-tax-transactions-2026-11-07|November 7, 2026 Connect embedded Export tax transactions private preview]]
- [[raw/stripe-connect-supported-embedded-components-financial-account-rewards-2026-11-07|November 7, 2026 Connect embedded Financial Account Rewards guide]]
- [[raw/stripe-connect-supported-embedded-components-issuing-card-2026-11-07|Connect embedded Issuing card]]
- [[raw/stripe-connect-supported-embedded-components-payout-details-2026-11-07|Connect embedded Payout Details]]
- [[raw/stripe-connect-supported-embedded-components-payout-reconciliation-report-2026-11-07|Connect embedded Payout reconciliation report]]
- [[raw/stripe-connect-supported-embedded-components-tax-registrations-2026-11-07|Connect embedded Tax registrations]]
- [[raw/stripe-connect-supported-embedded-components-tax-settings-2026-11-07|Connect embedded Tax settings]]
