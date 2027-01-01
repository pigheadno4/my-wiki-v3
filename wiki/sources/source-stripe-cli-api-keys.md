---
title: "Stripe — Authenticate with API keys"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/api_keys"
raw_files:
  - "stripe-cli-api-keys-2026-12-29.md"
  - "stripe-cli-api-keys-2026-11-07.md"
---

## December 29, 2026 · Authenticate with API keys

To obtain a regular sandbox secret key for Stripe CLI requests, select the intended sandbox in the Dashboard and copy its `sk_test_` secret key from the API keys page (December 29, 2026, line 16). Claimable sandboxes created without credentials provide temporary credentials usable before login or claiming (December 29 sandbox guide, lines 18–20).

Stripe recommends `login` for automatic session refresh and secure operating-system credential storage when available. Interactive login prompts for an API key, configuration saves it for subsequent commands and `--api-key` overrides local configuration for one command. Environment variables override all other credentials and configuration settings. `STRIPE_API_KEY` supplies the key and `STRIPE_DEVICE_NAME` sets the device name shown in Dashboard logs (lines 7–14, 18–21).

For logged-out users supplying no credentials, `stripe sandbox create` saves temporary credentials to the CLI profile. They expire after seven days unless the sandbox is claimed. The temporary key permits 1,000 requests per key per fixed three-day window and 50 requests per second per key. After claiming, replace it with a regular sandbox API key to use regular sandbox rate limits (December 29 sandbox guide, lines 18–28).

On November 7, 2026, the guide showed `stripe config --set test_mode_api_key sk_test_123` as a persistent configuration example without explaining sandbox selection (lines 9–26). On December 29, 2026, it omits that example and explains how to select the intended sandbox in the Dashboard and retrieve its regular `sk_test_` secret key (lines 12–16). The separate December 29 sandbox guide documents temporary credentials usable before login or claiming and replacement with a regular key after claiming for regular rate limits (lines 18–28). Both API-key captures recommend login, retain four direct key options and give environment variables precedence (November lines 7–26, December lines 7–21). December specifies that the device name appears in Dashboard logs (November line 26, December line 21). The edit establishes no removal of persistent configuration or change in credential precedence.

Evidence — [[raw/stripe-cli-api-keys-2026-12-29|Authenticate with API keys, December 29]] · Authenticate with API keys, lines 7–14 for authentication options and precedence, line 16 for regular Dashboard sandbox secret-key retrieval, and lines 18–21 for environment variables.

Related December 29 guidance — [[source-stripe-cli-sandbox#December 29, 2026 · sandbox|sandbox]]

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-api-keys-2026-12-29|December 29, 2026 · Authenticate with API keys]]

- [[raw/stripe-cli-api-keys-2026-11-07|Previous November 7 capture for comparison]]

