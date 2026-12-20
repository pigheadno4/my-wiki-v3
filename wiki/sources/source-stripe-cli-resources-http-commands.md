---
title: "November 2026 Stripe CLI resource and HTTP commands"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/cli/resources_http_commands"
raw_files:
  - "stripe-cli-resources-http-commands-2026-11-07.md"
tags: [stripe, cli, fixtures, api-testing, idempotency]
---

## November 2026 Stripe CLI resource and HTTP commands

The November 7, 2026 website reference distinguishes resource-specific operations, direct HTTP requests, and ordered JSON fixtures. It supplies no installed CLI version or observed request result.

## Resource commands

`stripe resources` lists resource commands. An operation such as list, retrieve, create, update, or delete uses the arguments supported by that resource. Resource help and the API Reference's Stripe CLI language option locate the relevant operations and examples. Use named flags or `--data`, which supports bracket syntax for nested parameters. The reference documents an explicit `--live` option (raw lines 7–39).

## HTTP commands

`get` accepts an API object ID or path. Its list options document a limit of 1–100, default 10, and object-ID cursors `--starting-after` and `--ending-before`. `post` takes a create or update path. `delete` takes a deletion path, and the example prompts for confirmation. `--confirm` skips that prompt (lines 113–167, 308–348, 419–482).

These commands document sandbox request defaults, `--live` for a live request, `--stripe-account` for its account and `--stripe-version` for its API version. The commands expose data, expansions, response headers and an idempotency key flag. Use the method- and version-specific API contract at [[source-stripe-api-v2-overview#Idempotent replay]] when judging replay behavior. The reference's generic 24-hour flag help is a description of the CLI option (lines 131–167, 321–348, 432–459). The shell example passes past-due subscription IDs from GET to Stripe DELETE to request their cancellation (lines 300–305). The separate DELETE illustration prompts for confirmation (lines 463–471). These examples show the intended requests and confirmation behavior.

- [[raw/stripe-cli-delete-2026-11-07]] — Exact website HTTP DELETE reference and explicit request modes.

- [[raw/stripe-cli-post-2026-11-07]] — Exact website HTTP POST command, request fields and mode controls.

## Fixtures

A JSON file defines an ordered series of GET, POST, or DELETE requests with `path`, `method`, and `params`. `_meta.template_version` describes the fixture format. A named step stores its response for later `${name:json_path}` queries in paths or request parameters. `${.env:VARIABLE_NAME|default}` reads environment variables with optional fallback. The documented grammar requires `${…}`; the list-index illustration at raw line 499 omits the leading `$`. This capture leaves actual acceptance of that printed syntax unverified (lines 484–532).

If set, `expected_error_type` lets later steps run after an error of the matching type and fails the fixture on a mismatched error type. The CLI exposes `--override`, `--add`, `--remove`, and `--skip`. The sample chains Customer creation, PaymentIntent creation and capture through earlier response IDs. The illustrated fixture output is setup evidence only. See [[source-github-stripe-cli#Triggers and Fixtures]] for the separate retained package evidence (lines 521–599).

- [[raw/stripe-cli-fixtures-2026-11-07]] — Exact duplicate body of the fixture section in the dated HTTP command reference.

## Related Pages

- [[stripe]] and [[stripe-cli#Checkout-Relevant Workflows]] — provider and CLI use cases.
- [[source-stripe-cli-reference#Resources, HTTP commands and fixtures]] — umbrella website reference.
- [[source-github-stripe-cli#Triggers and Fixtures]] and [[source-stripe-api-v2-overview#Idempotent replay]] — versioned fixture and API replay authorities.

## Raw Sources

- [[raw/stripe-cli-resources-http-commands-2026-11-07|Stripe CLI resource and HTTP commands, 2026-11-07]]
