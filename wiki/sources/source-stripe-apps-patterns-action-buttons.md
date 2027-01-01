---
title: "Stripe — Action buttons for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/patterns/action-buttons"
raw_files:
  - "stripe-stripe-apps-patterns-action-buttons-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps design guide suggested consistent action button placement in drawer and full-page views, with placement determined by which content an action affects and whether users need to scroll.

## Key takeaways and detail locators

- The guide recommended placing buttons in the appropriate header to keep them visible when content extends off-screen. For content areas that needed no scroll bar, it suggested placing buttons below the content. (L15–17, L21)
- **Drawer views** supported up to three buttons through `ContextView.actions`, displayed directly below the drawer header. (L18)
- **Full-page apps** used `FullPageView.pageAction` for an app-wide primary action in the Dashboard page header on every tab. For actions on a selected item, the guide recommended `DetailPage.actions` with the primary action first. (L19)
- **Section and tab actions** belonged in modules. The guide recommended `PageModule.extraActions` for a single section and modules for tab-specific actions because `OverviewPage` had no header of its own. (L20)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-patterns-action-buttons-2026-11-07|stripe-apps/patterns/action-buttons · 2026-11-07]]
