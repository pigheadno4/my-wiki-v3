---
title: "Stripe — Workbench use cases"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/workbench/guides"
raw_files:
  - "stripe-workbench-guides-2026-11-07.md"
tags: [stripe, workbench]
---

## Overview

The November 7, 2026 guide described how developers could use Workbench to investigate API versions, integration errors, request logs and event payloads, and inspect workflow steps and extension runs.

## Key takeaways and detail locators

- Requests could specify an API version through the `Stripe-Version` header. Stripe used the account’s default version when none was specified. Overview showed requests from the last week, with `(Default)` identifying the account default and `(Latest)` marking requests using the latest version. L13–L17
- Stripe grouped recent errors by error type and endpoint. Developers could filter by time period and inspect each group’s occurrence count, endpoint and request source. L23–L27
- Logs offered **Succeeded** and **Failed** status filters. The guide also mentioned HTTP method filtering but supplied no steps for it. Under **More filters**, **Source** distinguished Dashboard actions from direct API calls. L29–L44
- To find requests for a resource, developers could enter the resource ID returned in the API response into the Logs resource ID field and press **Enter**. L46–L51
- In Events, developers could filter event objects and inspect their payloads using an exact event name such as `payment_intent.created` or a wildcard such as `payment_intent.*`. L53–L61
- To investigate a workflow run, developers could select a workflow step in the Dashboard for details or open it in Workbench for inspection. L63–L65
- The separate **Extension runs** tab listed recent runs with statuses and timestamps. Selecting a run showed details including inputs, outputs and errors. The Dashboard object inspector showed extension runs for a specific object. L67–L75

## Related

- [[stripe]]
- [[stripe-workbench]]

## Raw Sources

- [[raw/stripe-workbench-guides-2026-11-07|workbench/guides · 2026-11-07]]
