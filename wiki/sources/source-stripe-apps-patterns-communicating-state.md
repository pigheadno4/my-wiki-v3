---
title: "Stripe — Communicating state for Stripe Apps"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/communicating-state"
raw_files:
  - "stripe-stripe-apps-patterns-communicating-state-2026-12-29.md"
  - "stripe-stripe-apps-patterns-communicating-state-2026-11-07.md"
tags: [stripe, apps-ui]
---

## December 29, 2026 · Communicating state for Stripe Apps

Use a `Toast` for temporary feedback after a user action and a `Banner` when unexpected system-level requirements, changes or issues require user action. Stripe’s December 29, 2026 guide specifies banner placement for both drawer views and full-page apps.

- Create a Stripe app before applying the pattern.
- A `Toast` appears at the bottom of the screen and dismisses automatically after a short time or when the app closes. Stripe recommends fewer than four words on one line and sets a maximum of 30 characters. A shortcut to the related event is optional.
- A `Banner` can appear at any time and requires an action to dismiss. Use its title and body to explain the required action. In drawer views, pass it to the `banner` prop of `ContextView` for placement under the header. In full-page apps, place it above the related content.

On November 7, 2026, Stripe placed toasts at the bottom of the app drawer and banners under its header (L17–18, L43). On December 29, 2026, Stripe described toasts at the bottom of the screen, specified the `ContextView` `banner` prop for drawers and added full-page banner placement above related content (L18, L31). The component selection, dismissal, message length and action guidance stayed the same (November 7, L17–18, L28–42 and December 29, L17–18, L28–30).

Evidence — [[raw/stripe-stripe-apps-patterns-communicating-state-2026-12-29|Communicating state for Stripe Apps, December 29]] · Before you begin, L11–13. Suggested use, L15–18. Examples, L28–31, especially the Position row at L31.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Apps design guide compared Toast and Banner components for giving users feedback and prompting action in the app drawer.

## Key takeaways and detail locators

- **Toast** provided temporary feedback after a user action. It appeared at the bottom of the app drawer and dismissed automatically after a short time or when the app closed. An optional action could give users a shortcut to the related event. (L17, L28–30, L38–43)
- The guide recommended fewer than four words on one line for a toast and stated a maximum of 30 characters. (L33–35)
- **Banner** could appear at any time under the app drawer header to prompt action on unexpected system-level requirements, changes or issues. It persisted until someone took action to dismiss it. Its title and body could convey more detail, and the message was expected to tell users what action they needed to take. (L18, L30–32, L35–43)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-communicating-state-2026-12-29|December 29, 2026 · Communicating state for Stripe Apps]]

- [[raw/stripe-stripe-apps-patterns-communicating-state-2026-11-07|stripe-apps/patterns/communicating-state · 2026-11-07]]
