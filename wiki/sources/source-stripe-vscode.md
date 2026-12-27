---
title: "Stripe — Visual Studio Code extension"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-vscode"
raw_files:
  - "stripe-stripe-vscode-2026-11-07.md"
tags: [stripe, vscode]
---

## Overview

The November 7, 2026 guide described how developers could use the Stripe extension for Visual Studio Code to forward webhook events locally, test integrations, stream sandbox API request logs and detect unsafe API key exposure in source code.

## Key takeaways and detail locators

- Installation required the Stripe CLI. The extension was available through the Visual Studio Marketplace (L23–27).
- Developers could forward account events to a localhost URL and specify a separate destination for Connect events. Triggering new events was restricted to a sandbox. The guide also described streaming account events and resending recent events (L31–46).
- A `launch.json` configuration could save account and Connect destinations in `forwardTo` and `forwardConnectTo`, respectively. The optional `events` list filtered incoming events. For HTTPS URLs, `skipVerify` could disable SSL certificate verification. A compound configuration could launch the local application and start forwarding together (L48–107).
- The extension streamed API request logs for account members but delivered logs only for requests made in a sandbox (L109–113).
- The built-in linter flagged unsafe use of sandbox keys as warnings and live mode keys as errors (L119–123).
- The guide covered code snippets, API reference links and Dashboard shortcuts (L115–118, L126–134). Settings controlled the CLI executable path and project configuration. `stripe.telemetry.enabled` defaulted to `true` and remained subject to VS Code’s overall `telemetry.enableTelemetry` setting (L136–144).

## Related

- [[stripe]]
- [[stripe-vscode]]

## Raw Sources

- [[raw/stripe-stripe-vscode-2026-11-07|stripe-vscode · 2026-11-07]]
