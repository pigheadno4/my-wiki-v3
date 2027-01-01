---
title: "Connect Embedded Business Profile Management"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/business-profile-management"
raw_files:
  - "stripe-connect-supported-embedded-components-business-profile-management-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-business-profile-management-2026-11-07.md"
tags: [stripe, connect, business-profile, embedded-components, private-preview]
---

## December 29, 2026 · Business profile management

Connected accounts can create or edit their Stripe profiles on the platform’s website. The component offers editable suggestions from available business information for a new profile or displays an existing profile for editing.

- Obtain component private-preview approval before enabling `business_profile_management`. Stripe rejects Account Session creation without platform controls for the connected account, even with preview access. Account Sessions v2 has its own private-preview access request.
- The demo differs from live use. The guide says connected accounts without Stripe Dashboard access require no user authentication in production. After a save, the optional callback receives the profile’s network ID and whether it was `created` or `updated`.

November 7, 2026 showed only v1 with `2026-10-28.preview` (lines 15–25). December 29, 2026 shows v1 with `2026-12-16.preview`, retains `embedded_connect_beta=v2` and adds a private-preview v2 example using `2026-12-16.preview` (lines 17–49). December also adds the demo and production authentication distinction (line 15). Component approval and platform controls remain required on both dates (November lines 11, 67 and December lines 11, 91).

Evidence — [[raw/stripe-connect-supported-embedded-components-business-profile-management-2026-12-29|Business profile management, December 29]] · Lines 9–15 cover profile behavior, controls, SDKs and demo limitations. Lines 17–49 cover Account Sessions v1 and v2, lines 51–87 cover rendering and save callbacks, and lines 89–103 cover component access.

Related — [[stripe]] · [[stripe-connect-embedded-components]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect embedded business profile management

The November 7, 2026 [[stripe|Stripe]] guide lets a connected account create or edit a Stripe Profile from the platform’s website. If no profile exists, the component offers a creation form with available business data as editable suggestions. For an existing profile, it displays the details for editing. The platform must be approved for the private preview and have platform controls for the connected account. Stripe rejects Account Session creation with the component enabled if the account lacks those controls, even when the platform has preview approval. The capture gives no exact error code or approval result. [Raw lines 5–13](../../raw/stripe-connect-supported-embedded-components-business-profile-management-2026-11-07.md#L5-L13) and [65–79.](../../raw/stripe-connect-supported-embedded-components-business-profile-management-2026-11-07.md#L65-L79)

### Account Session and save callback

The guide uses a beta Stripe server SDK and preview `@stripe/connect-js`, plus preview `@stripe/react-connect-js` for React. The v1 Account Session fixture enables `components[business_profile_management][enabled]=true` for the connected account with `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. [Raw lines 13–25.](../../raw/stripe-connect-supported-embedded-components-business-profile-management-2026-11-07.md#L13-L25)

After initialization, render the component with Connect.js. The optional `setOnBusinessProfileSaved` JavaScript callback or React `onBusinessProfileSaved` prop receives the saved profile’s network ID in `id` and `action` of `created` or `updated`. The guide gives no callback for save failures and no observed save or permission outcome. [Raw lines 27–63.](../../raw/stripe-connect-supported-embedded-components-business-profile-management-2026-11-07.md#L27-L63)

## Related Pages

- [[source-stripe-api-account-sessions#Session lifecycle|Account Session lifecycle]]
- [[source-stripe-agentic-commerce-for-agents#April 2026 Stripe Network Business Profiles API preview|Separate Stripe Network Business Profiles API preview]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-business-profile-management-2026-12-29|December 29, 2026 · Business profile management]]

- [[raw/stripe-connect-supported-embedded-components-business-profile-management-2026-11-07|November 7, 2026 Connect embedded Business Profile Management private-preview capture]]
