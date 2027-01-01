---
title: "Stripe — Updates the Received Credits v2 API shape"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [stripe, stripe-money-management-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/received-credits-v2-api-shape-updates"
raw_files:
  - "stripe-changelog-endive-2026-10-28-received-credits-v2-api-shape-updates-2026-12-29.md"
---

## December 29, 2026 · Updates the Received Credits v2 API shape

The `2026-10-28.preview` release of Received Credits v2 removes `us_bank_account`, `gb_bank_account`, and `sepa_bank_account` from `bank_transfer`. Integrations that read these properties must switch to `bank_transfer.originating_bank_account` before upgrading.

- The release note links the removed properties to `2026-09-30.preview`. The replacement uses `aba`, `iban`, and `sort_code` credential subtypes.
- If your integration handles specific `bank_transfer.network` values, support `sepa_instant` for SEPA Instant Credit Transfer, retain `sepa` for standard SEPA credit transfers and provide a safe fallback for unknown values.
- Check the current API version in Workbench. Use the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.preview`. Upgrade webhook endpoint API versions and test the integration against the new version, including Connect if used.
- The language-specific instructions call for the latest SDK and a Workbench upgrade after testing. They specify a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-received-credits-v2-api-shape-updates-2026-12-29|Updates the Received Credits v2 API shape, December 29]] · What’s new and Why is this a breaking change? (L7–17), Impact (L19–23), REST API and SDK removal tables (L25–73), Upgrade (L75–163).

## Related

[[stripe]] · [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-received-credits-v2-api-shape-updates-2026-12-29|December 29, 2026 · Updates the Received Credits v2 API shape]]

