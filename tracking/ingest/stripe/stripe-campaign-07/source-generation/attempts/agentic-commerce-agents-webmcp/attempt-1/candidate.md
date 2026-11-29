---
title: "Stripe — WebMCP for Browser Payments"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/agents/webmcp"
raw_files:
  - "stripe-agentic-commerce-agents-webmcp-2026-11-07.md"
tags: [stripe, webmcp, browser-agents, checkout, agentic-commerce]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes browser agents using structured WebMCP tools registered on Stripe payment pages. It lists full-page [[stripe-checkout|Checkout]], embedded form, Elements through Checkout Sessions, and the hosted invoice page. The available tools depend on the UI, the session state, and the active form. They may read checkout or invoice context, select a payment method, fill fields, or start submission where Stripe controls the submit action (raw lines 9–29).

## Runtime discovery and confirmation

Use the live tool definitions and rediscover the tool set after actions that can change the form or available methods. Tool names, schema and availability can change during the flow. If the needed tool is unavailable, the guide directs agents to use standard browser automation (raw lines 31–43).

Stripe sets `consequentialHint` on payment submission tools. Get user confirmation before calling a tool with that hint. A hint declares the action’s consequence. The user still has to confirm it. WebMCP is experimental and based on a proposed browser standard. Browser support, available tools and schemas can change (raw lines 45–51).

## Related

- [[stripe-agentic-commerce]] covers related Stripe agent integration approaches.

## Raw Sources

- [[raw/stripe-agentic-commerce-agents-webmcp-2026-11-07|Stripe browser WebMCP guide, captured November 7, 2026]]
