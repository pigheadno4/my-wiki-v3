---
title: "Stripe — Capital Embedded Components Integration"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/embedded-component-integration"
raw_files:
  - "stripe-connect-supported-embedded-components-capital-financing-2026-11-07.md"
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

### November 2026 Connect Capital financing component

The November 7, 2026 Capital financing component guide lets connected accounts track financing status, review payment progress and transaction history after accepting an offer, and make payments when their financing type supports it. It lists display to connected accounts in the US, GB, FR, DE, AU and CA. Its preview/demo caveat gives a separate production example of Custom accounts without Stripe Dashboard access requiring no user authentication. The guide requires automatic offers to be enabled and the integration submitted for review before activation. [Financing component raw lines 5–21.](../../raw/stripe-connect-supported-embedded-components-capital-financing-2026-11-07.md#L5-L21)

Use a beta server SDK and preview Connect.js libraries. The v1 Account Session fixture sets `components[capital_financing][enabled]=true` for the connected account with `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. Mount `capital-financing` after initializing Connect.js. [Financing component raw lines 23–81.](../../raw/stripe-connect-supported-embedded-components-capital-financing-2026-11-07.md#L23-L81)

Set a FinancingOffer ID to choose the default view. If omitted or unmatched, the general fallback is active or most recent financing. With the selector enabled by default, Current and Past tabs are shown and Activity spans all financings. Disabling the selector normally hides Current and Past and limits Activity to the selected financing. In that single-financing view, accounts with dual-merchant financing see their dual-merchant financing if the requested offer is omitted or unavailable. Rejected or revoked financing shows only Past regardless of the selector. Layouts with neither Current nor Past show Activity for the selected financing only. The financing-history callback reports `total`. The guide provides configurable support and program URLs, with [[source-stripe-capital-servicing#Routine support by connected-account market|market-specific routine support]] documented separately. [Financing component raw lines 83–115.](../../raw/stripe-connect-supported-embedded-components-capital-financing-2026-11-07.md#L83-L115)

With an offer but no application, acceptance or financing history, the component appears blank. Use the loaded callback to show other messaging or hide the view until financing data is available. An offer in review can display an application tracker. For [[#Live review, offer activation and reporting|live approval]], the component guide describes creating a sandbox offer in `delivered` status, capturing the embedded UI and submitting it for review by Stripe and its financial partners. That example refers to previewing the application component. It shows no observed live activation or financing approval. [Financing component raw lines 121–145.](../../raw/stripe-connect-supported-embedded-components-capital-financing-2026-11-07.md#L121-L145)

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
- [[raw/stripe-connect-supported-embedded-components-capital-financing-2026-11-07|November 7, 2026 Connect embedded Capital financing component guide]]
