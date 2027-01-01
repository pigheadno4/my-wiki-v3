---
title: "Stripe — Capital Embedded Components Integration"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/embedded-component-integration"
raw_files:
  - "stripe-connect-supported-embedded-components-capital-financing-application-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-capital-financing-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07.md"
  - "stripe-connect-supported-embedded-components-capital-financing-manual-payment-2026-11-07.md"
  - "stripe-capital-embedded-component-integration-2026-11-07.md"
tags: [stripe, capital, connect, embedded-components, private-preview]
---

## December 29, 2026 · Capital application component

Eligible connected accounts can select financing amounts and terms, review contracts and submit an application directly in the platform’s website or app. The December 29, 2026 guide documents Account Sessions v1 and private-preview v2, plus an optional default financing offer that produces an error if no matching offer is available.

- Stripe lists display in the US, GB, FR, DE, AU and CA. Enable automatic offers and submit the integration for review before activating Capital. Live use requires Stripe and its financial partners to approve customer-facing Capital content. Capture the embedded UI using a sandbox offer in `delivered` status and submit the preview to Stripe (lines 15–19, 231–237).
- Use a beta server SDK and preview Connect.js libraries. Enable `components.capital_financing_application.enabled` for the connected account in either Account Session request. Private-preview v2 also requires requesting access. Both examples use `2026-12-16.preview`, with `embedded_connect_beta=v2` on v1. Render `capital-financing-application` in the frontend (lines 21–101).
- Check eligibility by listing financing offers with `connected_account`. Without an eligible offer the component returns null. An active eligible offer shows details and **Start application**. A specified `setDefaultFinancingOffer` or React `defaultFinancingOffer` ID without a match produces an error (lines 105–125, 131–141).
- React requires `onApplicationSubmitted`. Show confirmation on successful submission because the application component is empty after submission and during review. Use the separate Capital financing component for status. After **Continue**, a second component can resume the initiated application with `resumeInitiatedApplication=true`. Step events are for analytics only because names can change and steps can repeat or occur out of order (lines 115–125, 141–151, 219–225).

On November 7, 2026, the guide showed only `/v1/account_sessions` with `2026-10-28.preview` and `embedded_connect_beta=v2` and listed no default-offer setter or prop (lines 57–67, 83–101). On December 29, 2026, it retains v1, updates its example to `2026-12-16.preview` with the same beta flag and adds private-preview `/v2/core/account_sessions` with a `2026-12-16.preview` request header. The linked v2 API reference specifies `2026-11-18.preview`. Both requests enable `capital_financing_application` for the connected account, and v2 also requires requesting access (lines 57–89). The new `setDefaultFinancingOffer` and optional React `defaultFinancingOffer` select an offer by ID and display an error if no match is available (lines 105–125). The `step` example changes from `business_type` for an onboarding step to `business_details` for a Capital application step (November lines 160–166, December lines 184–190). Both captures already list `business_details` and restrict step events to analytics (November lines 174–201, December lines 198–225). These edits establish neither mandatory migration nor a change in live availability.

Evidence — [[raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-12-29|Capital application component, December 29]] · December 29, 2026, lines 5–23 for scope and prerequisites, 25–89 for SDKs and Account Sessions, 91–125 for rendering and default offers, 131–158 for display and resume behavior, 184–225 for step analytics and 231–237 for live review.

Related — [[stripe]] · [[stripe-connect-embedded-components]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Markets and onboarding choices

The November 7, 2026 [[stripe|Stripe]] guide describes launching a [[stripe-capital|Capital]] platform program with prebuilt embedded components. It lists display to connected accounts in the US, UK, France, Germany, Australia and Canada. The same guide calls the components private preview (raw lines 9–24 and 75–89).

In the Dashboard's Custom onboarding, choose email ownership, acceptance and servicing surfaces, and marketing scope. The guide limits Stripe-managed co-branded email, the Stripe-hosted accept-and-manage option, and the no-additional-marketing selection to US platforms. For Stripe-managed offers, eligible connected accounts need an email saved with Stripe, and the platform needs consent to share addresses. Custom email and marketing materials require compliance review. The guide also calls for reviewing reporting impacts, agreeing to the contract and e-sign policy, and completing compliance tasks when required (raw lines 38–73).

> [!warning] Contradiction
> The November onboarding guide limits this Stripe-managed email option to US platforms. The November integration matrix lists Stripe-managed email for embedded integrations in the US and Australia, leaving Australian eligibility for this option unresolved. See [[source-stripe-capital-getting-started#Integration comparison]].

## Account Session and frontend setup

Use the guide's beta server SDK version floors and `@stripe/connect-js@preview`, plus `@stripe/react-connect-js@preview` when using React. The dated SDK list is at raw lines 79–107. Stripe recommends the promo tile and financing components. It also lists manual payment, an educational promotion, and an application component for pending applications (raw lines 109–119).

Create an Account Session permitting access to the selected component, initialize `StripeConnectInstance` with the returned client secret, then render the component. Component references supply detailed permissions, callbacks, custom URLs and rendering instructions. The guide links separate load-error handling (raw lines 121–155).

- [[raw/stripe-connect-supported-embedded-components-capital-2026-11-07]] — Connect embedded Capital application directory and route to the dedicated guidance.

- [[source-stripe-connect-supported-embedded-components-capital-financing-promotion#November 2026 Connect Capital financing promotion component]] — Capital financing promotion component scope, surface setup, and promotion behavior.

### November 2026 Connect Capital financing component

The November 7, 2026 Capital financing component guide lets connected accounts track financing status, review payment progress and transaction history after accepting an offer, and make payments when their financing type supports it. It lists display to connected accounts in the US, GB, FR, DE, AU and CA. Its preview/demo caveat gives a separate production example of Custom accounts without Stripe Dashboard access requiring no user authentication. The guide requires automatic offers to be enabled and the integration submitted for review before activation. [Financing component raw lines 5–21.](../../raw/stripe-connect-supported-embedded-components-capital-financing-2026-11-07.md#L5-L21)

Use a beta server SDK and preview Connect.js libraries. The v1 Account Session fixture sets `components[capital_financing][enabled]=true` for the connected account with `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. Mount `capital-financing` after initializing Connect.js. [Financing component raw lines 23–81.](../../raw/stripe-connect-supported-embedded-components-capital-financing-2026-11-07.md#L23-L81)

Set a FinancingOffer ID to choose the default view. If omitted or unmatched, the general fallback is active or most recent financing. With the selector enabled by default, Current and Past tabs are shown and Activity spans all financings. Disabling the selector normally hides Current and Past and limits Activity to the selected financing. In that single-financing view, accounts with dual-merchant financing see their dual-merchant financing if the requested offer is omitted or unavailable. Rejected or revoked financing shows only Past regardless of the selector. Layouts with neither Current nor Past show Activity for the selected financing only. The financing-history callback reports `total`. The guide provides configurable support and program URLs, with [[source-stripe-capital-servicing#Routine support by connected-account market|market-specific routine support]] documented separately. [Financing component raw lines 83–115.](../../raw/stripe-connect-supported-embedded-components-capital-financing-2026-11-07.md#L83-L115)

With an offer but no application, acceptance or financing history, the component appears blank. Use the loaded callback to show other messaging or hide the view until financing data is available. An offer in review can display an application tracker. For [[#Live review, offer activation and reporting|live approval]], the component guide describes creating a sandbox offer in `delivered` status, capturing the embedded UI and submitting it for review by Stripe and its financial partners. That example refers to previewing the application component. It shows no observed live activation or financing approval. [Financing component raw lines 121–145.](../../raw/stripe-connect-supported-embedded-components-capital-financing-2026-11-07.md#L121-L145)

### November 2026 Connect Capital financing application component

The November 7, 2026 Capital application component lets eligible connected accounts select financing amount and terms, review contracts and submit from the platform. It opens the application directly without the promotional or educational content of the separate promotion component. The guide lists display in the US, GB, FR, DE, AU and CA. Its preview/demo note gives a separate production example of Custom accounts without Stripe Dashboard access requiring no user authentication. The guide names automatic offers and integration submission as activation prerequisites without ordering them in this component description. [Application raw lines 5–23.](../../raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07.md#L5-L23)

Create a v1 Account Session for the connected account with `components[capital_financing_application][enabled]=true`. The fixture uses `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;` and the guide specifies beta server SDKs and preview Connect.js packages. Render `capital-financing-application` or its React component. React requires `onApplicationSubmitted`, which signals successful submission of the application. It documents optional initiation and step callbacks, resume mode and configurable policy and program URLs. [Application raw lines 21–101.](../../raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07.md#L21-L101)

List financing offers with the connected Account ID to check for an eligible offer. Without one, the application component returns null. With an active eligible offer, it displays details and **Start application**. During review or after submission it displays an empty screen. Use submission to show confirmation, and use the separate [[#November 2026 Connect Capital financing component|Capital financing component]] for a status tracker. When the user clicks **Continue** at offer selection, the initiation callback can open another application component with `resumeInitiatedApplication=true`. It skips the selector and resumes the started application. Step names can change, repeat or appear out of order. Use the step event for analytics only. Neither callback establishes underwriting or disbursement. See [[source-stripe-api-capital-connect-financing-object#Offer delivery and status|financing offer delivery and status]]. [Application raw lines 107–157](../../raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07.md#L107-L157) and [195–201.](../../raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07.md#L195-L201)

For [[#Live review, offer activation and reporting|live approval]], Stripe and its financial partners review customer-facing Capital material. The procedure uses a sandbox offer in `delivered` status, a captured component preview and submission to Stripe. This capture gives no observed application result, approval, funding or live activation. [Application raw lines 203–221.](../../raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07.md#L203-L221)

### November 2026 Connect Capital financing manual payments component

The November 7, 2026 Capital manual payment component is a standalone part of the [[#November 2026 Connect Capital financing component|Capital financing component]] for choosing an eligible financing, payment amount and payment method. It filters the connected account’s financings and renders an ineligible view if none qualify. The financing component separately shows balances, payment progress and history. This guide lists display in the US, GB, FR, DE, AU and CA. Its preview/demo note gives a separate production example of Custom accounts without Stripe Dashboard access requiring no user authentication. It calls for automatic offers and review submission before activation. [Manual payment raw lines 5–22](../../raw/stripe-connect-supported-embedded-components-capital-financing-manual-payment-2026-11-07.md#L5-L22) and [144–149.](../../raw/stripe-connect-supported-embedded-components-capital-financing-manual-payment-2026-11-07.md#L144-L149)

The guide describes beta server SDKs and preview client libraries. Create a v1 Account Session enabling `components[capital_financing_manual_payment][enabled]=true` for the connected account. The fixture uses `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. Render `capital-financing-manual-payment` in Connect.js. [Manual payment raw lines 20–79.](../../raw/stripe-connect-supported-embedded-components-capital-financing-manual-payment-2026-11-07.md#L20-L79)

- **Inline** is the default. Successful submission invokes `onManualPaymentSubmitted`, and the component stops rendering the completed flow.
- **Overlay** closes after a successful submission and invokes both `onOverlayClosed` and `onManualPaymentSubmitted`, in unspecified order. Closing without submission invokes only `onOverlayClosed`.

The React guide refreshes financing data from the successful-submission callback. That callback reports submission and does not establish posting or settlement. [Manual payment raw lines 81–99](../../raw/stripe-connect-supported-embedded-components-capital-financing-manual-payment-2026-11-07.md#L81-L99) and [144–152.](../../raw/stripe-connect-supported-embedded-components-capital-financing-manual-payment-2026-11-07.md#L144-L152)

For [[#Live review, offer activation and reporting|live approval]], Stripe and its financial partners review the customer-facing UI and payment flow. Start with [[source-stripe-capital-testing#Accept, disburse and review reporting|active test financing]] with an outstanding balance eligible for manual payment. Capture entry, every step and what the account sees after closing or submitting. Include both modes if using both. This capture provides no observed eligibility, repayment or live activation. [Manual payment raw lines 154–177.](../../raw/stripe-connect-supported-embedded-components-capital-financing-manual-payment-2026-11-07.md#L154-L177)

## Live review, offer activation and reporting

For live use, Stripe and its financial partners must approve customer-facing Capital content. Create a sandbox offer with status `delivered`, capture the embedded application in the platform's UI and submit that preview. Approval enables the component for live use (raw lines 157–163).

Enable automatic offers in the Dashboard after the review. Sending a single pilot offer first is optional. The guide says eligible connected accounts with email receive an offer email the following business day and additional emails every 30 days while eligible. This describes the guide's activation workflow. The separate Custom email option routes to platform-managed event handling. Stripe describes randomized selection in its program guidance (raw lines 42–45 and 165–173).

Dashboard Financing Offers tracks delivery and acceptance and supports CSV export with current filters. Custom marketing after launch requires review, and broader materials must avoid promising eligibility (raw lines 175–192).

- [[source-stripe-capital-embedded-component-integration#November 2026 Connect Capital financing component]] — Connect Capital financing display, balance management and servicing access.

- [[source-stripe-capital-embedded-component-integration#November 2026 Connect Capital financing application component]] — Connect Capital financing application component and offer application scope.

- [[source-stripe-capital-embedded-component-integration#November 2026 Connect Capital financing manual payments component]] — Separate embedded Manual Payment testing with active test financing and an eligible outstanding balance.

## Related Pages

- [[stripe-capital#Integration modes]] — Capital integration modes.
- [[source-stripe-api-account-sessions]] — Connect Account Session API.
- [[source-stripe-capital-api-integration]] — platform-managed offer email and custom reporting.
- [[source-stripe-api-capital-connect-financing-object]] — separate offer object.
- [Capital embedded component references](https://docs.stripe.com/capital/embedded-component-integration.md#select-components) — component selection and setup links.

- [[raw/stripe-connect-supported-embedded-components-capital-2026-11-07]] — Connect embedded Capital application directory and route to the dedicated guidance.

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-12-29|December 29, 2026 · Capital application component]]

- [[raw/stripe-capital-embedded-component-integration-2026-11-07|Stripe — Capital Embedded Components Integration, captured November 7, 2026]]
- [[raw/stripe-connect-supported-embedded-components-capital-financing-2026-11-07|November 7, 2026 Connect embedded Capital financing component guide]]
- [[raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07|November 7, 2026 Connect embedded Capital financing application component guide]]
- [[raw/stripe-connect-supported-embedded-components-capital-financing-manual-payment-2026-11-07|November 7, 2026 Connect embedded Capital manual payment component]]
