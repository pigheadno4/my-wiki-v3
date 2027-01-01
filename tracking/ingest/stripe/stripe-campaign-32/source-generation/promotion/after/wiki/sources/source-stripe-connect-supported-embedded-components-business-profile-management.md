---
title: "Connect Embedded Business Profile Management"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/business-profile-management"
raw_files:
  - "stripe-connect-supported-embedded-components-business-profile-management-2026-11-07.md"
tags: [stripe, connect, business-profile, embedded-components, private-preview]
---

## November 2026 Connect embedded business profile management

The November 7, 2026 [[stripe|Stripe]] guide lets a connected account create or edit a Stripe Profile from the platform’s website. If no profile exists, the component offers a creation form with available business data as editable suggestions. For an existing profile, it displays the details for editing. The platform must be approved for the private preview and have platform controls for the connected account. Stripe rejects Account Session creation with the component enabled if the account lacks those controls, even when the platform has preview approval. The capture gives no exact error code or approval result. [Raw lines 5–13](../../raw/stripe-connect-supported-embedded-components-business-profile-management-2026-11-07.md#L5-L13) and [65–79.](../../raw/stripe-connect-supported-embedded-components-business-profile-management-2026-11-07.md#L65-L79)

### Account Session and save callback

The guide uses a beta Stripe server SDK and preview `@stripe/connect-js`, plus preview `@stripe/react-connect-js` for React. The v1 Account Session fixture enables `components[business_profile_management][enabled]=true` for the connected account with `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. [Raw lines 13–25.](../../raw/stripe-connect-supported-embedded-components-business-profile-management-2026-11-07.md#L13-L25)

After initialization, render the component with Connect.js. The optional `setOnBusinessProfileSaved` JavaScript callback or React `onBusinessProfileSaved` prop receives the saved profile’s network ID in `id` and `action` of `created` or `updated`. The guide gives no callback for save failures and no observed save or permission outcome. [Raw lines 27–63.](../../raw/stripe-connect-supported-embedded-components-business-profile-management-2026-11-07.md#L27-L63)

## Related Pages

- [[source-stripe-api-account-sessions#Session lifecycle|Account Session lifecycle]]
- [[source-stripe-agentic-commerce-for-agents#April 2026 Stripe Network Business Profiles API preview|Separate Stripe Network Business Profiles API preview]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-business-profile-management-2026-11-07|November 7, 2026 Connect embedded Business Profile Management private-preview capture]]
