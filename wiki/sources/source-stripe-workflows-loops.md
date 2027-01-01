---
title: "Stripe — Loop over collections"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/workflows/loops"
raw_files:
  - "stripe-workflows-loops-2026-11-07.md"
tags: [stripe, workflows]
---

## Overview

The November 7, 2026 capture described how Stripe Workflows applied actions to individual objects returned by supported list actions, including automatic loop creation, pagination, failure handling and action counting.

## Key takeaways and detail locators

- The workflow builder automatically created a for-each loop when a subsequent action dynamically referenced a field from the list results. Actions inside the loop could use the current item’s fields. Optional conditions could restrict which items received actions, and loops could be nested. L13–L20
- The loop processed items one at a time in list API order. It fetched pages as execution progressed and excluded items created after the list action began. L13, L24
- An action failure stopped the loop immediately, leaving subsequent items unprocessed. **Run details** showed each iteration as succeeded, failed or skipped, identified the failed iteration and error, and marked earlier successes as completed. The guide gave no rollback guarantee. L30, L44
- Each action in the loop body counted once per iteration. Three actions across 200 items counted as 600 actions, with actions outside the loop counted separately toward the workflow total. The guide recommended filtering the list before looping to reduce execution time and cost. L26, L40
- In the manual subscription-tagging example, the workflow diagram included `status = active` in **List subscriptions**. The setup steps instead specified the customer in the list action and checked `active` in a separate condition before updating metadata. The example used the current subscription’s ID to create the loop and the trigger inputs for the metadata key and value. L53–L56, L63–L73

## Related

- [[stripe]]
- [[stripe-workflows]]

## Raw Sources

- [[raw/stripe-workflows-loops-2026-11-07|workflows/loops · 2026-11-07]]
