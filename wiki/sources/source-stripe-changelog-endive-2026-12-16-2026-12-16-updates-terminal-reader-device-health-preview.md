---
title: "Stripe — Adds device health information to Terminal readers"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-terminal]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/2026-12-16-updates-terminal-reader-device-health-preview"
raw_files:
  - "stripe-changelog-endive-2026-12-16-2026-12-16-updates-terminal-reader-device-health-preview-2026-12-29.md"
---

## December 29, 2026 · Adds device health information to Terminal readers

The Terminal Reader API preview `2026-12-16.preview` adds device health reporting to identify readers with an unrecoverable tamper condition and filter readers by health status. It changes response values and the List Readers filter for integrations upgrading from private preview.

- Device health assessments are available only for smart readers by default. Both `device_health` and `device_health_details` are always present and non-null. Without an assessment, they return `unavailable` and an empty array respectively.
- When upgrading from private preview, replace `healthy` with `no_issues_detected` and `unhealthy` with `needs_attention` in response checks. List Readers rejects `device_health=unhealthy`. Use `device_health=needs_attention` instead. Integrations staying on their existing API version need no such changes.
- Check the current API version in Workbench, upgrade the corresponding SDK or specify `Stripe-Version: 2026-12-16.preview` on requests without an SDK, and upgrade webhook endpoint API versions. Test the integration against the preview, including Connect if applicable. The language-specific instructions then direct users to perform the upgrade in Workbench and describe a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-2026-12-16-updates-terminal-reader-device-health-preview-2026-12-29|Adds device health information to Terminal readers, December 29]] · What’s new, lines 7–11. Why is this a breaking change? and Impact, lines 13–21. Changes, lines 23–71. Upgrade, REST API lines 75–82 and language-specific SDK versions and upgrade steps lines 86–159.

## Related

[[stripe]] · [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-2026-12-16-updates-terminal-reader-device-health-preview-2026-12-29|December 29, 2026 · Adds device health information to Terminal readers]]

