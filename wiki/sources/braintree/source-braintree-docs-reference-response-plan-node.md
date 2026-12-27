---
title: "Braintree Plan response (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/response/plan/node"
raw_files:
  - "braintree/docs/reference/response/plan/node-2026-12-26.md"
tags: [braintree, recurring-billing, node]
---

## Overview

The December 26, 2026 Node.js reference describes the server-side Plan response returned directly or within a successful result object for Plan All, Create, Find and Update (lines 7–12). Lines 20–26 distinguish the day the gateway charges the subscription from the plan’s billing interval in months.

Lines 60–70 describe the trial duration, its unit (`day` or `month`) and whether a subscription should begin with a trial. Specifying either the trial duration unit or the trial period via the API overrides the subscription’s plan details. The reference does not identify which request applies these overrides.

## Related

- Company [[braintree]]
- Topic [[braintree-recurring-billing]]

## Raw Sources

- [[raw/braintree/docs/reference/response/plan/node-2026-12-26|December 26, 2026 website snapshot]]
