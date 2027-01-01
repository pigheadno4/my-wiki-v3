---
title: "Stripe — Retrieve a v1 snapshot event"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/events/retrieve"
raw_files:
  - "stripe-api-events-retrieve-2026-11-07.md"
tags: [stripe, api-v1, events, snapshot-events, webhooks]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/events/{id}` to retrieve a snapshot Event created within the last 30 days. The required ID is the Event's identifier, which may come from a webhook. A valid identifier within the window returns an Event object. The capture does not give a status code for invalid or older IDs (raw lines 5–15 and 74–81).

## Snapshot and version

The return description says `data.object` contains the affected object and compares its contents with direct API retrieval. It also describes a changes dictionary in `data` when the object's attributes changed (raw lines 81–85). The separate November [[source-stripe-api-events-object|Event object reference]] says the event's `data` is immutable and rendered using the API version at creation (Event object capture lines 75–76). Use the embedded object as a snapshot. A fresh fetch can establish the resource's later state.

The illustrative request sets `Stripe-Version: 2026-10-28.endive`. Its non-live Event carries `api_version: 2019-02-19` and shows a SetupIntent still requiring confirmation (retrieve raw lines 11–28 and 59–72). These versions describe the request header and stored event data respectively.

## Related

- [[source-stripe-api-events]] — overview of v1 snapshot Events.
- [[source-stripe-api-events-list]] — filtered snapshot Event listing.
- [[source-stripe-api-versions#Request and event versions]] — API version context for stored and delivered events.
- [[stripe-cli#Checkout-Relevant Workflows]] — development tooling for snapshot, thin and Connect webhook flows.

## Raw Sources

- [[raw/stripe-api-events-retrieve-2026-11-07|Retrieve an event, captured 2026-11-07]]
