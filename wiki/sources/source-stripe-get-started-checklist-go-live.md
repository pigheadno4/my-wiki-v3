---
title: "Stripe — Go-live checklist"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-account-setup]
canonical_url: "https://docs.stripe.com/get-started/checklist/go-live"
raw_files:
  - "stripe-get-started-checklist-go-live-2026-12-29.md"
  - "stripe-get-started-checklist-go-live-2026-11-07.md"
---

## December 29, 2026 · Go-live checklist

Before taking a Stripe integration live, developers and those who hired a developer should check API versions, recreate required sandbox objects in live mode, test production webhooks if used and secure API keys. Most checks do not apply when using Stripe through a connected website or plug-in.

- The checklist directs API upgrades through Dashboard **Settings** > **Developers** > **Preferences**. It advises setting the server-side API version for Node.js, PHP, Python and Ruby, and upgrading the library for Go, Java, TypeScript and .NET because the library version pins the API version. Webhook events default to the account API version unless a version is selected at endpoint creation.
- Test incomplete, invalid and duplicate data and handle unexpected API errors. Distinguish card declines from backend errors in user-facing messages. Keep backup logs and regularly check that they exclude sensitive data such as card details and personal information.
- Sandbox objects cannot be used in live mode. Recreate necessary objects with matching IDs rather than relying on matching names. If using webhooks, register live endpoints, compare their behavior with test endpoints and verify that they tolerate delayed, duplicate and out-of-order notifications.
- Rotate keys before launch and keep API keys out of code. Stripe also recommends regular rotation.

> [!warning] Contradiction
> The December 29 go-live checklist directs API upgrades through Dashboard **Settings** > **Developers** > **Preferences**. The separate December 29 Versioning summary still directs upgrades through Workbench. These references do not establish which routes are available in a particular Dashboard.

On November 7, 2026, the checklist directed developers to upgrade to the latest API version in Dashboard Workbench (line 26). On December 29, 2026, it directed them to **Settings** > **Developers** > **Preferences** (line 26). Only the Dashboard navigation changed. Both captures retain the same audience, server-side library guidance and webhook version exception (lines 17–28), as well as the same launch checks (lines 30–67). The edit does not establish that Workbench was removed or that any account or SDK version changed.

Evidence — [[raw/stripe-get-started-checklist-go-live-2026-12-29|Go-live checklist, December 29]] · Go-live checklist, lines 11–17 for checklist state, environments and audience, 19–28 for API and webhook versions, 30–45 for testing, errors and logging, 47–57 for live objects and webhooks, and 59–67 for announcements and key security.

## Related

[[stripe]] · [[stripe-account-setup]]

## Raw Sources

- [[raw/stripe-get-started-checklist-go-live-2026-12-29|December 29, 2026 · Go-live checklist]]

- [[raw/stripe-get-started-checklist-go-live-2026-11-07|Previous November 7 capture for comparison]]

