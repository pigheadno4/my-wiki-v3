---
title: "November 2026 Analyzing Stripe Data with AI"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/analyze-with-ai"
raw_files:
  - "stripe-data-analyze-with-ai-2026-11-07.md"
tags: [stripe, agents, mcp, financial-reporting]
---

## November 2026 analyzing Stripe data with AI

The November 7, 2026 [[stripe|Stripe]] data-analysis guide assumes you can view the intended account's data and use an agent that supports either the Stripe plugin or MCP. Install the plugin in a supported client, then sign in and approve account access. Use the manual Stripe MCP setup in a client without the plugin. If the agent offers no sign-in window, ask a developer or administrator to connect it with an agent API key. Keep secret keys out of chat and unprotected files. [Prerequisites, plugin, MCP and fallback](../../raw/stripe-data-analyze-with-ai-2026-11-07.md#L9-L26)

### Grant account-scoped read access

Grant **Read** on **Data > Metrics**, **Data > Queries** and **Data > Reports** for the account you intend to analyze. You can grant only permissions you already hold in Dashboard. These grants let the agent analyze that account's data without changing it. The guide says the Queries API is free through January 31, 2027, with usage-based pricing beginning February 1, 2027. [Read grants and dated Queries API pricing](../../raw/stripe-data-analyze-with-ai-2026-11-07.md#L28-L40)

### Ask an analysis question

The examples cover payout reconciliation, dispute and refund trends, and revenue effects of promotions. The guide says the agent chooses a Stripe tool automatically and might ask for approval before tool execution. If sign-in fails, confirm the Stripe account and permissions, and check access to `mcp.stripe.com` on a managed device or network. For programmatic access to Stripe-defined metrics such as MRR or ARR, the guide routes separately to the synchronous Analytics API. [Examples and optional approval](../../raw/stripe-data-analyze-with-ai-2026-11-07.md#L42-L50) · [Connection troubleshooting and Analytics API](../../raw/stripe-data-analyze-with-ai-2026-11-07.md#L52-L60)

## Related Pages

- [[source-stripe-agents-plugin#Related Pages|Stripe agent plugin and MCP setup]]
- [[source-stripe-data-analytics#November 2026 Analytics API|Analytics API for Stripe-defined metrics]]
- [[source-stripe-data-api-query-runs#November 2026 ad-hoc Data API Query Runs|Data API ad-hoc SQL Query Runs]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-analyze-with-ai-2026-11-07|November 7, 2026 analyzing Stripe data with AI]]
