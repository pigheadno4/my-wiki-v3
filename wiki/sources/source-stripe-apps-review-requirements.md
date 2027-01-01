---
title: "Stripe — Apps quality requirements for Marketplace review"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/review-requirements"
raw_files:
  - "stripe-stripe-apps-review-requirements-2026-12-29.md"
  - "stripe-stripe-apps-review-requirements-2026-11-07.md"
tags: [stripe, apps]
---

## December 29, 2026 · Stripe Apps quality requirements

For Stripe App Marketplace review, give every full-page app tab and detail view its own descriptive URL that restores the same view on reload or return through a bookmark or shared link. Support browser back and forward navigation and preserve published URLs across upgrades.

- In full-page apps, use `redirectOnNotFound` to send unmatched URLs to a valid view. When renaming or removing a route, redirect the old path to its new destination.
- Give drawer views titles and back links. In full-page apps, highlight the selected tab and use the `breadcrumbs` prop of `DetailPage` to return to the list. Link paired drawer or settings views to the full-page view and guide users through required setup first.

On November 7, 2026, Stripe required clear navigation and uninterrupted upgrades, suggested URL-friendly tab IDs and `DetailPage` where helpful, and covered linking paired drawers (L47–48, L62–63, L76–79). On December 29, 2026, it retained those navigation and upgrade goals while specifying drawer navigation and, for full-page apps, restorable URLs, browser history, unmatched-route handling, links with paired settings views and redirects for renamed or removed routes (L52–54, L67–71, L75–77).

Evidence — [[raw/stripe-stripe-apps-review-requirements-2026-12-29|Stripe Apps quality requirements, December 29]] · Navigation and flow L50–54, Full-page apps L63–71, Republishing your app L73–77

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Apps guide provided a qualitative pre-submission checklist for App Marketplace review. It supplemented the primary Marketplace publishing guide and covered app functionality, upgrades, user experience, security and legal compliance.

## Key takeaways and detail locators

- Stripe called for transparent pricing consistent with off-Marketplace pricing, clearly identified required and optional settings, one way to save changes, useful business functionality and accurate calculations. The guide also specified date and time formats and developer website standards (L13–43).
- The manifest had to declare sandbox installation support. Setting it to `false` excluded sandbox installation (L33–35).
- When republishing, developers had to preserve uninterrupted use without upgrades requiring user intervention. They were to avoid duplicate listings under different names or categories and submit new versions from the previous publishing account, contacting Stripe Support if that was impossible (L45–48).
- Apps were to avoid ads, provide clear paths forward and back, and request confirmation for costly or destructive actions that were difficult to reverse (L50–63).
- Apps were to render page structure before data arrived, show progress and prevent indefinite loading without a timeout or error. Network failures and expired authentication called for errors, while a successful load with no records called for a clearly explained empty state (L65–70).
- Full-page Dashboard apps had additional requirements for meaningful functionality, coherent navigation and distinct, populated tabs. Overview tabs, URL-friendly tab IDs and `DetailPage` were suggested where helpful. Apps pairing a drawer with a full-page view had to link the two and guide users through required setup before reaching the page (L72–79).
- Stripe required the Secret Store API for secret materials needed by UI extensions. Its export-control guidance prohibited custom cryptographic functions in app code and directed developers to standard libraries or properly vetted, well-established open source libraries (L81–84).
- Apps could use only the user data and API endpoints necessary for existing functionality clearly communicated to users. Stripe prohibited resale or publication of data obtained from Stripe users through the app (L89).
- The checklist also addressed asset permissions, data locality, spam, export controls, business misrepresentation and prohibited or restricted businesses. Neither the company nor the developer could be based in a country Stripe could not engage with because of embargoes or other restrictions (L86–91).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-review-requirements-2026-12-29|December 29, 2026 · Stripe Apps quality requirements]]

- [[raw/stripe-stripe-apps-review-requirements-2026-11-07|stripe-apps/review-requirements · 2026-11-07]]
