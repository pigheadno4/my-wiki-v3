---
title: "November 2026 Analyzing Stripe Data with AI"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/data/analyze-with-ai"
raw_files:
  - "stripe-data-analyze-with-ai-2026-12-29.md"
  - "stripe-data-analyze-with-ai-2026-11-07.md"
tags: [stripe, agents, mcp, financial-reporting]
---

## December 29, 2026 · Analyze your data with AI

Give an AI agent read access to a Stripe account through the Stripe plugin or MCP to analyze business performance, reconcile payouts and retrieve financial reports. The December 29 guide extends the documented free period for the `Queries API` and adds a time-limited Black Friday and Cyber Monday dashboard guide.

- Use an agent that supports Stripe plugins or MCP. Install the plugin and approve access, or configure MCP manually for a client without the plugin. If your agent doesn’t offer a sign-in window, ask a developer or administrator to connect it with an agent API key. Keep secret keys out of chats and unprotected files.
- Grant `Read` on `Data > Metrics`, `Data > Queries` and `Data > Reports` for the intended account. You can grant only permissions you already hold in Dashboard. The agent selects a tool automatically and might request approval before running it.
- The `stripe-bfcm-dashboard` skill uses the `Metrics API` and `Queries API`. The guide describes a hosted page in Claude web or desktop and a local page in coding agents. It schedules removal for December 17, 2026, before the capture date. Availability is unconfirmed. Do not build integrations or automations that depend on it.

November 7, 2026 documented free `Queries API` use through January 31, 2027 and usage-based pricing from February 1, 2027 (line 40). December 29, 2026 moves those dates to February 23 and February 24, 2027 respectively (line 40). The programmatic metrics link changes from `Analytics API` to `Metrics API` while retaining synchronous access to Stripe-defined metrics (November 7 line 60, December 29 line 76). December adds the seasonal dashboard instructions with a December 17, 2026 removal warning (November 7 lines 50–60, December 29 lines 52–66). Account access, read grants and optional tool approval remain unchanged (both captures lines 15–36 and 50).

Evidence — [[raw/stripe-data-analyze-with-ai-2026-12-29|Analyze your data with AI, December 29]] · December 29, 2026 lines 15–40 for setup, grants and pricing, lines 46–50 for analysis and approval, lines 52–66 for the seasonal dashboard and removal warning, and lines 68–76 for troubleshooting and programmatic metrics.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-data-analyze-with-ai-2026-12-29|December 29, 2026 · Analyze your data with AI]]

- [[raw/stripe-data-analyze-with-ai-2026-11-07|November 7, 2026 analyzing Stripe data with AI]]
