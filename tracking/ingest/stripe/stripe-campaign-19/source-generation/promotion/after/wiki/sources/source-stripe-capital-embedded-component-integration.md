---
title: "Stripe — Capital Embedded Components Integration"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/embedded-component-integration"
raw_files:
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
