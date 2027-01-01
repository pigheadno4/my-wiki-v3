---
title: "Stripe — Makes Terminal app deployment by API generally available"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-terminal-apps-on-devices]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/launches-the-terminal-deploy-api-for-general-availability"
raw_files:
  - "stripe-changelog-endive-2026-12-16-launches-the-terminal-deploy-api-for-general-availability-2026-12-29.md"
---

## December 29, 2026 · Makes Terminal app deployment by API generally available

Stripe’s December 16, 2026 release note for `2026-12-16.endive` announces general availability of API deployment and removal of Android apps on compatible Terminal readers. Apps on Devices access remains required, and preview users no longer need the Deploy API beta flag.

- Device Deploy Groups organize readers with shared configurations. Deploy Plans control progressive rollouts and can uninstall app versions. Device Assets represent Android apps, and Device Asset Versions require app review before deployment. Five webhook events distinguish review approval or rejection from reader deployment deferral, failure or success. Dashboard deployment is unaffected.
- Before upgrading, preview integrations should accept all eight `DeviceAssetVersion.status` values in fixed validation lists. Responses always include `status`, which can be `awaiting_review`, `approved`, `rejected`, `archived`, `ready_for_upload`, `validating`, `failed` or `expired`.
- Deploy Plans always include `current_rollout_stage`. Older non-progressive plans without recorded stage statistics now return current stage data in both `current_rollout_stage` and `activated_rollout_stages`. Replace any logic that identifies these plans by an omitted current stage or an empty activated stage list.
- Check the API version in Workbench. If you use an SDK, upgrade to the corresponding SDK version. If you do not use an SDK, include `Stripe-Version: 2026-12-16.endive` in API requests. Upgrade webhook endpoint versions and test the integration, including Connect if applicable.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-launches-the-terminal-deploy-api-for-general-availability-2026-12-29|Makes Terminal app deployment by API generally available, December 29]] · What’s new, lines 7–29, covers resources, Reader and Location properties and webhook events. Impact, lines 31–40, covers access and preview migration. Changes, lines 42–269, lists REST and SDK additions. Upgrade, lines 271–359, gives version-specific instructions.

## Related

[[stripe]] · [[stripe-terminal-apps-on-devices]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-launches-the-terminal-deploy-api-for-general-availability-2026-12-29|December 29, 2026 · Makes Terminal app deployment by API generally available]]

