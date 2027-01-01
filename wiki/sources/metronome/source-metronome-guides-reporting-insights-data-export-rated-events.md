---
title: "Metronome — Rated events for finalized invoices"
type: source
date_ingested: 2026-12-29
original_format: webpage
tags: [metronome, metronome-reporting-and-analytics]
canonical_url: "https://docs.metronome.com/guides/reporting-insights/data-export/rated-events"
raw_files:
  - "metronome/guides/reporting-insights/data-export/rated-events-2026-12-29.md"
---

## December 29, 2026 · Rated events for finalized invoices

Metronome’s `rated_events` export shows how customer contracts, product pricing, commits and credits turn usage into one or more priced rows. A daily snapshot delivers those rows once, after invoice finalization. The companion `unrated_events` export helps analysts investigate pricing failures even during open billing periods.

- Both tables require enablement through Metronome sales. The December 29, 2026 guide describes draft rated events as planned.
- Use `rated_event_id` to identify a priced row and `transaction_id` to trace the originating event. Join `invoice` on `invoice_id` to check billed amounts and status because later voids leave rated rows intact.
- For unresolved usage, select the latest `unrated_events` snapshot and exclude successfully reprocessed transactions using your own records. Confirm billing against finalized invoices before marking usage recovered.

Evidence — [[raw/metronome/guides/reporting-insights/data-export/rated-events-2026-12-29|Rated events for finalized invoices, December 29]] · Finalized rated events and Caveats, lines 76–129. For coverage gaps, snapshot filtering and reflows, see lines 131–182, 199–216 and 329–342.

## Related

[[metronome]] · [[metronome-reporting-and-analytics]]

## Raw Sources

- [[raw/metronome/guides/reporting-insights/data-export/rated-events-2026-12-29|December 29, 2026 · Rated events for finalized invoices]]

