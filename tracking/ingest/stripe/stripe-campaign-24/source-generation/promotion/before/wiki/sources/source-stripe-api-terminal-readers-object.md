---
title: "November 2026 Terminal Reader Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/readers/object"
raw_files:
  - "stripe-changelog-acacia-2024-09-30-terminal-reader-s700-2026-11-07.md"
  - "stripe-api-terminal-readers-object-2026-11-07.md"
tags: [stripe, stripe-terminal, readers, api]
---

## Reader action and Location

The November 7, 2026 [[stripe|Stripe]] reference defines `terminal.reader`. The nullable `action` is the Reader’s most recent action. See the capture’s [linked action schema](https://docs.stripe.com/api/terminal/readers/object.md?query=action) for action-specific fields. The nullable `location` is the Reader’s Location ID and can be expanded (raw lines 27–39 and 117–118).

### September 2024 Acacia Terminal S700 reader type

The `2024-09-30.acacia` changelog adds `stripe_s700` as the `device_type` enum value on Terminal Reader objects and as a `device_type` filter in the List Readers request (Changelog raw lines 5–17 and 59–66).

Python and Node.js list both bindings. PHP and Go list the Reader object binding, and Java lists the List request binding. Ruby and .NET list no binding change. Package upgrade guidance appears separately (Changelog raw lines 19–55 and 70–143). See the [[source-stripe-terminal-setup-reader-s700-s710|S700/S710 reader setup guide]] for separate hardware and setup context. The enum addition establishes no regional availability or supported feature set.

## Networking and last report

The nullable `last_seen_at` records when the Reader last reported to Stripe’s backend, in Unix milliseconds. The nullable `status` is the networking state, `online` or `offline`, and is null for mobile readers. Stripe advises against using it in flows that may block taking payments (raw lines 111–118 and 126–130).

The example shows a simulated non-live WisePOS E with `action=null` and `status=online`. See raw lines 41–103 for the device-type enum (example at raw lines 9–25).

## Related Pages

- [[stripe-terminal#Fleet Management]] — fleet deployment and administration.
- [[source-stripe-terminal-monitor-readers]] — separate Dashboard monitoring and connection visibility.
- [[stripe-terminal-gift-cards#Action results]] — gift-card Reader-action examples.

## Raw Sources

- [[raw/stripe-changelog-acacia-2024-09-30-terminal-reader-s700-2026-11-07|Terminal Reader S700 device_type and list filter, API 2024-09-30.acacia]]
- [[raw/stripe-api-terminal-readers-object-2026-11-07|Terminal Reader object, captured 2026-11-07]]
