---
title: "Stripe — Monetize an MCP Server with MPP"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/monetize-mcp"
raw_files:
  - "stripe-agentic-commerce-monetize-mcp-2026-11-07.md"
tags: [stripe, mcp, machine-payments, agentic-commerce, shared-payment-token]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes an experimental one-time purchase pattern for agents that support MCP and can make HTTP requests handling MPP. The MCP tool validates the purchase and returns a link. Payment happens at a separate HTTP endpoint. It issues a 402 challenge, verifies an authorized retry, then returns a result with an MPP receipt. The guide mentions card SPT and stablecoin rails. The Node example configures only the SPT charge method (raw lines 7–30 and 246–256).

## Agent and browser flows

- The example has a separate MCP route and purchase handler. The purchase handler validates the item and purchase details, returns the challenge when payment is required, then completes the sample order after verification. The guide requires a valid Stripe profile, SPT access and real validation and fulfillment logic for the merchant’s use case.
- If the purchase URL is opened by a browser with `Accept: text/html`, the example redirects to a checkout page the merchant controls. The destination in the example is a placeholder. Connect it to the merchant’s existing checkout or donation form.
- The guide says the MCP endpoint example needs the production authentication and controls appropriate to the application. For nonprofit use, an MPP receipt confirms payment. Required donation acknowledgments or tax receipts still come from the nonprofit or platform (raw lines 13–15, 63–74, 126–128 and 258–320).

## Connect and testing

The optional Connect example distinguishes direct charges on the connected account using `stripeAccount` from destination charges on the platform using `transferData.destination`. For the destination example, `onBehalfOf` is optional to apply connected-account charge attributes. For end-to-end sandbox testing, configure the sample server with a seller test Stripe secret key and create the Link Agent Wallet spend request with `--test`. The sample derives `livemode` from its key (raw lines 244–251). The Link test flag is separate (raw lines 403–407). The guide tells readers to verify order completion, payment, browser fallback and any intended connected-account routing (raw lines 322–344 and 346–430).

## Detail locators

- The two flows appear at raw lines 17–61. The sample catalog, MCP tool and server appear at raw lines 96–320.
- Raw lines 432–442 cover optional Stripe Directory submission.

## Related

- [[stripe-machine-payments]] covers MPP in other contexts.
- [[stripe-agentic-commerce]] and [[source-stripe-mcp-monetize]] cover the distinct MCP app Checkout options in the May 2026 capture.

## Raw Sources

- [[raw/stripe-agentic-commerce-monetize-mcp-2026-11-07|Stripe MPP server monetization guide, captured November 7, 2026]]
