---
title: "Stripe — Communicating state for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/communicating-state"
raw_files:
  - "stripe-stripe-apps-patterns-communicating-state-2026-11-07.md"
tags: [stripe, apps-ui]
---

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

- [[raw/stripe-stripe-apps-patterns-communicating-state-2026-11-07|stripe-apps/patterns/communicating-state · 2026-11-07]]
