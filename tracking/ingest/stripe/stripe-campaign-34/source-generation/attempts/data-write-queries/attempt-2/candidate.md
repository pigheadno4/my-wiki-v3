---
title: "Stripe — Write Sigma queries"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/write-queries"
raw_files:
  - "stripe-data-write-queries-2026-11-07.md"
tags: [stripe, sigma, sql, reporting]
---

## November 2026 writing Stripe Sigma queries

The November 7 [[stripe]] guide describes writing ANSI SQL in the Dashboard Sigma editor with permission to view reports. Use the schema browser, templates and saved queries. Copy a saved query to edit it independently. An invalid query returns an error with line and position. The refund example joins ledger `source_id` to `refunds.id` to recover the charge ID (raw lines 7–96).

### Assistant modes and history

- **Generate** replaces any loaded SQL, shows a summary, runs the suggestion and switches to **Edit**. **Edit** modifies the loaded SQL. Existing editor content switches the mode to Edit automatically (raw lines 98–120).
- The assistant responds only to questions in English and answers only questions about the Stripe schema. Explicitly mention connected accounts when prompting for their data (raw lines 131–144).
- Chat history persists for the life of the query and can reload prior SQL. The guide says Stripe may log and use chat entries for training and improvement. Sigma settings provide an opt-out for that use (raw lines 135–156).

### Results, export and sharing

The Dashboard displays up to 1,000 results. Charts are available for queries with fewer than 10,000 results. Chart settings persist, and only the author can edit them. Amounts use the lowest available currency unit. The CSV includes the full query results beyond the Dashboard display cap (raw lines 158–177).

Save after running the query. Shared queries are read-only to other team members on the same account, who can make a copy. The guide also links scheduled results and a separately labeled public-preview programmatic query API (raw lines 158–160 and 179–191).

## Related Pages

- [[source-stripe-data-how-sigma-works#Related Pages|Sigma Dashboard overview]]
- [[source-stripe-data-schedule-queries#November 2026 scheduling Stripe Sigma queries|Schedule Sigma results]]
- [[stripe-sigma-scheduled-query-runs#Related routes|Scheduled Query Run routes]]
- [[source-stripe-data-api-query-runs#November 2026 ad-hoc Data API Query Runs|Ad-hoc Data API Query Runs]]

## Raw Sources

- [[raw/stripe-data-write-queries-2026-11-07|November 2026 capture]]
