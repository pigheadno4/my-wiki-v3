---
title: "November 2026 Terminal Reader Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/readers/object"
raw_files:
  - "stripe-api-terminal-readers-object-2026-11-07.md"
tags: [stripe, stripe-terminal, readers, api]
---

## Reader action and Location

The November 7, 2026 [[stripe|Stripe]] reference defines `terminal.reader`. The nullable `action` is the Reader’s most recent action. See the capture’s [linked action schema](https://docs.stripe.com/api/terminal/readers/object.md?query=action) for action-specific fields. The nullable `location` is the Reader’s Location ID and can be expanded (raw lines 27–39 and 117–118).

## Networking and last report

The nullable `last_seen_at` records when the Reader last reported to Stripe’s backend, in Unix milliseconds. The nullable `status` is the networking state, `online` or `offline`, and is null for mobile readers. Stripe advises against using it in flows that may block taking payments (raw lines 111–118 and 126–130).

The example shows a simulated non-live WisePOS E with `action=null` and `status=online`. See raw lines 41–103 for the device-type enum (example at raw lines 9–25).

## Related Pages

- [[stripe-terminal#Fleet Management]] — fleet deployment and administration.
- [[source-stripe-terminal-monitor-readers]] — separate Dashboard monitoring and connection visibility.
- [[stripe-terminal-gift-cards#Action results]] — gift-card Reader-action examples.

## Raw Sources

- [[raw/stripe-api-terminal-readers-object-2026-11-07|Terminal Reader object, captured 2026-11-07]]
