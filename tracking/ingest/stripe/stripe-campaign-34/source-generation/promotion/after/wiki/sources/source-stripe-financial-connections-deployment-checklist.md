---
title: "Stripe Financial Connections — Web deployment checklist"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/deployment-checklist"
raw_files:
  - "stripe-financial-connections-deployment-checklist-2026-11-07.md"
tags: [stripe, financial-connections, oauth, web, sandbox]
---

## November 2026 Financial Connections deployment checklist

The November 7 [[stripe]] guide applies to the web page that launches Financial Connections authentication.

- **Cross-Origin-Opener-Policy:** The guide lists `same-origin-allow-popups`, `restrict-properties` and `unsafe-none`. It says an absent header defaults to `unsafe-none`, and restrictive `same-origin` might interfere with OAuth bank login (raw lines 9–12).
- **Referrer policy:** The launch page should send a cross-origin `Referer`. The guide permits omitting the header or using `origin`, `origin-when-cross-origin`, `strict-origin` or `strict-origin-when-cross-origin`. It lists those same values for a referrer meta tag and says `no-referrer` might interfere with OAuth bank login (raw lines 14–17).
- **Sandboxed iframe:** Include `allow-popups-to-escape-sandbox` for a launch page inside a sandboxed iframe. The guide says `allow-popups` alone breaks some OAuth flows (raw lines 19–20).
- **Before live use:** Link accounts in a sandbox with each of **Test (OAuth)**, **Test (Non-OAuth)**, **Bank (OAuth)** and **Bank (Non-OAuth)** (raw lines 22–23).

## Related Pages

- [[source-stripe-api-financial-connections-sessions-create#Permissions and client return|Session Create and browser handoff]]
- [[source-stripe-financial-connections-fundamentals#November 2026 Financial Connections integration fundamentals|Integration fundamentals]]
- [[source-stripe-financial-connections-testing#November 2026 Financial Connections testing|Financial Connections testing]]

## Raw Sources

- [[raw/stripe-financial-connections-deployment-checklist-2026-11-07|November 2026 capture]]
