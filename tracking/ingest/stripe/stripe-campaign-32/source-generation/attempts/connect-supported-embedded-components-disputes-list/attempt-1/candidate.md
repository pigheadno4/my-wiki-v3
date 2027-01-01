---
title: "Stripe — The Connect Account Session object"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/api/account_sessions/object"
raw_files:
  - "stripe-connect-supported-embedded-components-disputes-list-2026-11-07.md"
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

### September 2024 Acacia tax embedded components

The `2024-09-30.acacia` changelog adds `tax_settings` and `tax_registrations` under `components` in the v1 Account Session Create request and Account Session object response. Stripe describes these as embedded components for Connect platforms to offer Stripe Tax settings and registrations to connected accounts in their own interface. The note links separate component guides and supplies no feature-permission schema or proof of availability for an individual account (Changelog raw lines 5–21 and 64–71).

Python, Node.js, Go and .NET show changes for the request and response bindings. Java lists the response binding. Ruby and PHP list no binding change, separately from the package upgrade instructions (Changelog raw lines 23–60 and 75–148). See [[source-stripe-api-account-sessions|Account Sessions API family]] for lifecycle navigation and [[stripe-tax|Stripe Tax]] for the broader product context.

### October 2024 Acacia component authentication controls

The `2024-10-28.acacia` changelog describes an earlier requirement for Stripe user authentication with `external_account_collection=true`. For connected accounts where the platform is responsible for collecting requirements, such as Custom accounts, the change allows the platform to set `disable_stripe_user_authentication=true` for the covered component (changelog raw lines 5–13, 63–70).

The REST table adds the field to the Create request and returned Account Session at `components.<component>.features`, where the five components are `account_management`, `account_onboarding`, `balances`, `notification_banner` and `payouts`. See the [[source-stripe-api-account-sessions|Account Sessions family]] for session lifecycle. The October changelog describes the availability of the option on these paths. Response-field requiredness belongs to the separate November change (changelog raw lines 17–21).

- [[source-stripe-api-account-sessions-object#November 2024 Acacia Account Session authentication response]] — Subsequent Acacia response-field requiredness for the five documented components.

- [[raw/stripe-connect-customize-connect-embedded-components-2026-11-07]] — Exact November Connect embedded component customization archive.

### November 2024 Acacia Account Session authentication response

The `2024-11-20.acacia` changelog makes `disable_stripe_user_authentication` a required field in the Account Session response for components that support it. The REST table lists `components.<component>.features` for `account_management`, `account_onboarding`, `balances`, `notification_banner` and `payouts`. Stripe says the field defaults to `false` for all accounts and can be `true` for accounts where the platform collects updated information when requirements are due or change, such as Custom accounts (changelog raw lines 5–25, 61–68).

Response presence is the November change. For the separately dated request option see [[source-stripe-api-account-sessions-object#October 2024 Acacia component authentication controls|the October authentication controls]], and for session lifecycle see the [[source-stripe-api-account-sessions|Account Sessions API family]]. Python changes the response binding from `Optional[bool]` to `bool` and Node.js lists the five fields as required (changelog raw lines 27–57).

- [[raw/stripe-connect-customize-connect-embedded-components-2026-11-07]] — Exact November Connect embedded component customization archive.

### March 2026 Dahlia embedded account onboarding external-account collection

The March 25, 2026 Dahlia changelog lets Connect embedded account onboarding skip external account information when Stripe collects requirements and Stripe user authentication stays enabled. Set `components.account_onboarding.features.external_account_collection=false` and `components.account_onboarding.features.disable_stripe_user_authentication=false`. Previously the opt-out was available only when the platform collected requirements. External account collection still defaults to `true`.

The linked field references use `2026-02-25.preview`. The direct REST upgrade uses `Stripe-Version: 2026-03-25.dahlia`. The note covers the account-onboarding component and leaves other component rules, verification requirements, and validation errors unspecified. See [[source-stripe-api-account-sessions#Session lifecycle|Account Session lifecycle]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### August 2026 preview Payment Method Settings authentication control

The August 26, 2026 preview documents `components.payment_method_settings.features.disable_stripe_user_authentication` as a nullable Boolean on Account Session Create and the returned Account Session. It defaults to `false`. Setting it to `true` disables Stripe user authentication in the Payment Method Settings component for eligible connected accounts where the platform collects requirements. The non-SDK REST upgrade instructions set `Stripe-Version: 2026-08-26.preview`.

The capture does not specify the full eligibility criteria, how an explicit `null` is handled, or what happens if an ineligible account requests `true`. See [[source-stripe-api-account-sessions#Session lifecycle|Account Session lifecycle]] and Stripe's [Payment Method Settings authentication documentation](https://docs.stripe.com/connect/supported-embedded-components/payment-method-settings.md#disable-stripe-user-authentication).

- [[raw/stripe-connect-embed-payment-method-settings-2026-11-07]] — Exact Connect embedded Payment Method Settings capture.

### May 2025 Basil Connect embedded disputes components

The `2025-05-28.basil` changelog announced general availability for **Disputes for a payment** and **Disputes list**. The payment-specific component embeds dispute details and management independently of Payments or Payment details. The list lets connected accounts manage disputes directly. (May raw lines 5–20.)

The REST table adds `components.disputes_list` to both the Account Session Create request and the returned object. It lists `components.payment_disputes` only on the Account Session object. The changelog establishes these documented paths, without describing the full request-side permission schema or enabling either component in any specific session. Its direct REST header was `Stripe-Version: 2025-05-28.basil`. See the [[source-stripe-api-account-sessions|Account Sessions API family]] for creation and lifecycle references. (May raw lines 24–29 and 77–86.)

### November 2026 Connect embedded disputes list

The November 7, 2026 Disputes list component shows an account-wide list with one row per dispute, related Charge details, filtering and export. Create a v1 Account Session for the connected account enabling `disputes_list` and mount `disputes-list` in ConnectJS. The fixture turns on `refund_management`, `dispute_management` and `capture_payments` and leaves `destination_on_behalf_of_charge_management=false`. The preview/demo caveat separately gives a production example of Custom accounts without Stripe Dashboard access requiring no user authentication. For disputes on one payment and separately dated Smart Disputes rules, see [[#November 2026 embedded disputes for an individual payment|Disputes for a payment]] and [[#July 2026 Dahlia embedded smart disputes management|the Dahlia feature release]]. [Disputes list raw lines 5–34.](../../raw/stripe-connect-supported-embedded-components-disputes-list-2026-11-07.md#L5-L34)

> [!warning] Indirect-charge scope
> The list guide favors direct charges and says `destination_on_behalf_of_charge_management` enables visibility of destination disputes with `on_behalf_of` set to the connected account. The additional `refund_management` and `dispute_management` permissions enable issuing refunds and submitting, updating or countering evidence or accepting disputes, respectively. The same-date [[source-stripe-connect-charges#November 2026 supported Connect configuration migration|migration guide]] says connected accounts cannot manage refunds or disputes on indirect charges regardless of connected-account settings. The two captures leave the overlapping UI behavior unresolved. The list guide separately says Stripe debits destination-dispute principal and fees from the platform whether or not `on_behalf_of` is set. [Disputes list raw lines 36–55](../../raw/stripe-connect-supported-embedded-components-disputes-list-2026-11-07.md#L36-L55) and [migration raw lines 9–16.](../../raw/stripe-connect-configuration-migration-guide-2026-11-07.md#L9-L16)

A destination refund through the list automatically reverses its transfer. Component refunds for any charge type leave the application fee unrefunded. For disputes, listen for `charge.dispute.created` and follow the separate [[source-stripe-connect-disputes#Transfer reversal timing and destination workflows|transfer reversal workflow]]. The guide allows immediate reversal when accepting a dispute and tells platforms that challenge one to reverse only on a loss. An early reversal followed by a win can leave repayment blocked by insufficient platform balance or cross-border restrictions. If the connected balance is negative, the guide describes attempting an external debit when `debit_negative_balances=true`. The capture shows no completed action or recovery. [Disputes list raw lines 47–71.](../../raw/stripe-connect-supported-embedded-components-disputes-list-2026-11-07.md#L47-L71)

### July 2026 Dahlia embedded smart disputes management

The July 29, 2026 Dahlia changelog adds the Boolean `components.<component>.features.smart_disputes_management` to [[source-stripe-api-account-sessions#Summary|Account Session Create]] and the returned Account Session object for `disputes_list`, `payment_details`, `payment_disputes` and `payments`. The REST and SDK change rows cover the four Create and four object feature paths. Direct REST upgrade uses `Stripe-Version: 2026-07-29.dahlia` (changelog raw lines 9–14, 24–70 and 74–81).

When unspecified, the value defaults to the component’s `dispute_management` setting. Set it to `false` to disable Smart Disputes for that component. If `dispute_management=false`, setting `smart_disputes_management=true` returns HTTP 400. Stripe says existing integrations do not need to change unless they want explicit control. The note gives no exact error body or code, entitlement rules or effect on account-level auto-response preferences. See [[source-stripe-smart-disputes-setup#Key API Fields|Smart Disputes API fields]] for separate dispute handling (changelog raw lines 16–20).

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

### April 2026 Dahlia embedded reconciliation reports

The April 22, 2026 Dahlia changelog adds `components.balance_report` and `components.payout_reconciliation_report` on Account Session Create and the returned Account Session object. Connect platforms can embed the reports in their dashboards for connected accounts.

`balance_report` shows balance summaries, activity changes, and payout information. `payout_reconciliation_report` shows balance summaries and payout reconciliation details. Both let connected accounts filter by date range, currency, and time zone, and export summarized or itemized CSVs independently.

The direct REST upgrade uses `Stripe-Version: 2026-04-22.dahlia`. The changelog leaves enablement defaults, feature permissions, account eligibility, report schema, and data freshness unspecified. See [[source-stripe-api-account-sessions#Summary|Account Sessions overview]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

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
- [[raw/stripe-connect-supported-embedded-components-disputes-list-2026-11-07|November 7, 2026 Connect embedded Disputes list component]]
