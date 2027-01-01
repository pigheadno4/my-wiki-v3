---
title: "Stripe — The Location object"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-terminal]
canonical_url: "https://docs.stripe.com/api/terminal/locations/object"
raw_files:
  - "stripe-api-terminal-locations-object-2026-12-29.md"
  - "stripe-api-terminal-locations-object-2026-11-07.md"
---

## December 29, 2026 · The Location object

A Stripe Terminal Location with `livemode=false` can be in a sandbox, so the flag alone cannot identify test mode. The December 29, 2026 object reference also documents two nullable device deploy group attributes.

`device_deploy_group_details` maps each `device_type` key to a device deploy group ID. `device_deploy_groups` is an array of strings. The separate nullable `configuration_overrides` ID identifies the configuration used to customize all readers at the Location. The nullable `address_kana` and `address_kanji` fields apply only to Japan.

On November 7, 2026, Stripe described `livemode` as `true` in live mode and `false` in test mode (lines 56–57). On December 29, 2026, it retained the live-mode rule and explicitly described `false` for every non-live object, including sandbox objects (lines 62–63). The December reference also lists two nullable device deploy group attributes between `configuration_overrides` and `display_name` (lines 44–54), where the November reference went directly from configuration to display name (lines 44–48). These edits clarify how to interpret the object without establishing a rollout date or new create or update parameters.

Evidence — [[raw/stripe-api-terminal-locations-object-2026-12-29|The Location object, December 29]] · December 29, 2026, Attributes, lines 29–69, especially lines 38–51 and 62–63.

## Related

[[stripe]] · [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-api-terminal-locations-object-2026-12-29|December 29, 2026 · The Location object]]

- [[raw/stripe-api-terminal-locations-object-2026-11-07|Previous November 7 capture for comparison]]

