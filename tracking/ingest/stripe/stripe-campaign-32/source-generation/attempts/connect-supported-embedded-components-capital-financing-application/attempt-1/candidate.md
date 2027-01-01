---
title: "Stripe — Capital Embedded Components Integration"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/embedded-component-integration"
raw_files:
  - "stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07.md"
  - "stripe-capital-embedded-component-integration-2026-11-07.md"
tags: [stripe, capital, connect, embedded-components, private-preview]
---

## Markets and onboarding choices

The November 7, 2026 [[stripe|Stripe]] guide describes launching a [[stripe-capital|Capital]] platform program with prebuilt embedded components. It lists display to connected accounts in the US, UK, France, Germany, Australia and Canada. The same guide calls the components private preview (raw lines 9–24 and 75–89).

In the Dashboard's Custom onboarding, choose email ownership, acceptance and servicing surfaces, and marketing scope. The guide limits Stripe-managed co-branded email, the Stripe-hosted accept-and-manage option, and the no-additional-marketing selection to US platforms. For Stripe-managed offers, eligible connected accounts need an email saved with Stripe, and the platform needs consent to share addresses. Custom email and marketing materials require compliance review. The guide also calls for reviewing reporting impacts, agreeing to the contract and e-sign policy, and completing compliance tasks when required (raw lines 38–73).

> [!warning] Contradiction
> The November onboarding guide limits this Stripe-managed email option to US platforms. The November integration matrix lists Stripe-managed email for embedded integrations in the US and Australia, leaving Australian eligibility for this option unresolved. See [[source-stripe-capital-getting-started#Integration comparison]].

## Account Session and frontend setup

Use the guide's beta server SDK version floors and `@stripe/connect-js@preview`, plus `@stripe/react-connect-js@preview` when using React. The dated SDK list is at raw lines 79–107. Stripe recommends the promo tile and financing components. It also lists manual payment, an educational promotion, and an application component for pending applications (raw lines 109–119).

Create an Account Session permitting access to the selected component, initialize `StripeConnectInstance` with the returned client secret, then render the component. Component references supply detailed permissions, callbacks, custom URLs and rendering instructions. The guide links separate load-error handling (raw lines 121–155).

### November 2026 Connect Capital financing application component

The November 7, 2026 Capital application component lets eligible connected accounts select financing amount and terms, review contracts and submit from the platform. It opens the application directly without the promotional or educational content of the separate promotion component. The guide lists display in the US, GB, FR, DE, AU and CA. Its preview/demo note gives a separate production example of Custom accounts without Stripe Dashboard access requiring no user authentication. The guide names automatic offers and integration submission as activation prerequisites without ordering them in this component description. [Application raw lines 5–23.](../../raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07.md#L5-L23)

Create a v1 Account Session for the connected account with `components[capital_financing_application][enabled]=true`. The fixture uses `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;` and the guide specifies beta server SDKs and preview Connect.js packages. Render `capital-financing-application` or its React component. React requires `onApplicationSubmitted`, which signals successful submission of the application. It documents optional initiation and step callbacks, resume mode and configurable policy and program URLs. [Application raw lines 21–101.](../../raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07.md#L21-L101)

List financing offers with the connected Account ID to check for an eligible offer. Without one, the application component returns null. With an active eligible offer, it displays details and **Start application**. During review or after submission it displays an empty screen. Use submission to show confirmation, and use the separate [[#November 2026 Connect Capital financing component|Capital financing component]] for a status tracker. When the user clicks **Continue** at offer selection, the initiation callback can open another application component with `resumeInitiatedApplication=true`. It skips the selector and resumes the started application. Step names can change, repeat or appear out of order. Use the step event for analytics only. Neither callback establishes underwriting or disbursement. See [[source-stripe-api-capital-connect-financing-object#Offer delivery and status|financing offer delivery and status]]. [Application raw lines 107–157](../../raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07.md#L107-L157) and [195–201.](../../raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07.md#L195-L201)

For [[#Live review, offer activation and reporting|live approval]], Stripe and its financial partners review customer-facing Capital material. The procedure uses a sandbox offer in `delivered` status, a captured component preview and submission to Stripe. This capture gives no observed application result, approval, funding or live activation. [Application raw lines 203–221.](../../raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07.md#L203-L221)

## Live review, offer activation and reporting

For live use, Stripe and its financial partners must approve customer-facing Capital content. Create a sandbox offer with status `delivered`, capture the embedded application in the platform's UI and submit that preview. Approval enables the component for live use (raw lines 157–163).

Enable automatic offers in the Dashboard after the review. Sending a single pilot offer first is optional. The guide says eligible connected accounts with email receive an offer email the following business day and additional emails every 30 days while eligible. This describes the guide's activation workflow. The separate Custom email option routes to platform-managed event handling. Stripe describes randomized selection in its program guidance (raw lines 42–45 and 165–173).

Dashboard Financing Offers tracks delivery and acceptance and supports CSV export with current filters. Custom marketing after launch requires review, and broader materials must avoid promising eligibility (raw lines 175–192).

## Related Pages

- [[stripe-capital#Integration modes]] — Capital integration modes.
- [[source-stripe-api-account-sessions]] — Connect Account Session API.
- [[source-stripe-capital-api-integration]] — platform-managed offer email and custom reporting.
- [[source-stripe-api-capital-connect-financing-object]] — separate offer object.
- [Capital embedded component references](https://docs.stripe.com/capital/embedded-component-integration.md#select-components) — component selection and setup links.

## Raw Sources

- [[raw/stripe-capital-embedded-component-integration-2026-11-07|Stripe — Capital Embedded Components Integration, captured November 7, 2026]]
- [[raw/stripe-connect-supported-embedded-components-capital-financing-application-2026-11-07|November 7, 2026 Connect embedded Capital financing application component guide]]
