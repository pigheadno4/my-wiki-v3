---
title: "Stripe — The Connect Account Session object"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/api/account_sessions/object"
raw_files:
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
