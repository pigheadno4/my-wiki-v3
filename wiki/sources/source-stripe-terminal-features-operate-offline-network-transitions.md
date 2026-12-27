---
title: "Stripe — Network transitions on cellular readers"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/operate-offline/network-transitions"
raw_files:
  - "stripe-terminal-features-operate-offline-network-transitions-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 Terminal guide described how cellular-enabled readers, such as the Stripe Reader S710, switched between Ethernet, WiFi and cellular. It distinguished SDK and server-driven payment interruptions and explained SDK reconnection and offline storage when connectivity was lost.

## Key takeaways and detail locators

- **Network priority.** Readers preferred Ethernet, then WiFi, then cellular. They fell back to cellular when both primary networks were unavailable and switched back automatically when primary connectivity returned (L9–19).
- **SDK integrations.** The POS communicated with the reader over the LAN. The POS connection survived both network transitions without requiring reconnection. Online payments could fail during cellular fallback and resumed online processing once cellular activated (L21–41).
- **SDK reconnection.** After a disconnect, the POS could reconnect without internet access for up to 24 hours after its last successful connection. After 24 hours without a successful connection, the POS needed internet access to generate a new connection token. A reader on cellular continued processing payments online even if the POS lost internet access (L25–27, L50–56).
- **Complete connectivity loss with an SDK.** If Ethernet and WiFi were lost and cellular was unavailable or disabled, a reader with offline mode enabled stored payments locally and forwarded them when connectivity returned. With offline mode disabled, payments failed until connectivity returned (L43–48).
- **Server-driven integrations.** Online payments could fail during the switch from WiFi or Ethernet to cellular. The guide estimated a typical fallback window of 15 seconds to 2 minutes, depending on cellular signal strength. Online processing continued once cellular activated (L58–60).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-features-operate-offline-network-transitions-2026-11-07|terminal/features/operate-offline/network-transitions · 2026-11-07]]
