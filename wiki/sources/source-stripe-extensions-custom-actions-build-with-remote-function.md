---
title: "Stripe Workflows — Build a custom action with a remote function"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/extensions/custom-actions/build-with-remote-function"
raw_files:
  - "stripe-extensions-custom-actions-build-with-remote-function-2026-12-29.md"
  - "stripe-extensions-custom-actions-build-with-remote-function-2026-11-07.md"
tags: [stripe, workflows, extensions, stripe-apps, remote-functions]
---

## December 29, 2026 · Build a custom action with a remote function

Build a Stripe Workflows custom action that runs on your own HTTP servers. Package it in a Stripe App, verify Stripe’s signature on both endpoints, keep `get_form_state` read-only and make `execute` idempotent using the request `id`.

- Generate the extension before granting `workflow_custom_action_run_write` because generation resets manifest permissions. Installers must accept the grant. Private uploads cannot mix `managed_sandbox` with `live` or `test` endpoint definitions.
- Each `execute` call times out after 20 seconds. Returning 200 before background work finishes prevents reporting later failures to Workflows. Without an extension error code, `429`, `504` and request timeouts get up to three sandbox retries. Live retries have no fixed count and may continue for up to 120 days, stop earlier or end with the workflow. Stripe says the time limit may change.

On November 7, 2026, the guide required extensions private-preview access, specified pnpm 10 with 11 unsupported and said the globally unique app ID was fixed after first upload. On December 29, 2026, it directs readers to request access if the feature is in private preview, lists pnpm 10 or later and permits changing the ID after upload (both captures, lines 35–41 and 72). December also explains when unused workspaces can be removed and where to restore features (lines 99–103). For live `429`, `504` and timeout retries without an extension error code, November gave only the workflow lifetime as the time boundary. December adds a changeable ceiling of 120 days with possible earlier termination. The absence of a fixed retry count and the three-retry sandbox limit remain unchanged (November lines 547–564, December lines 553–570).

Evidence — [[raw/stripe-extensions-custom-actions-build-with-remote-function-2026-12-29|Build a custom action with a remote function, December 29]] · December 29, 2026, lines 35–41, 72, 99–114, 135–141, 222–234, 455–499, 545–585 and 624–655.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Workflows custom actions with remote functions

The November 7 [[stripe]] private-preview guide packages a custom action in [[stripe-apps|Stripe Apps]] and runs it through signed HTTP endpoints hosted on the implementer's infrastructure. It lists Stripe CLI 1.52.0+, Apps plugin 1.19.0+, Generate plugin 0.11.5+, Node 22+ and pnpm 10, with pnpm 11 unsupported. It recommends starting in a sandbox. The app ID is fixed after the first upload (raw lines 9–41 and 61–79).

### Manifest, permissions and endpoint environments

For migrated apps, the guide makes `stripe-app.yaml` the manifest source of truth. Generate the extension before granting `workflow_custom_action_run_write`, because generation resets permissions. Installers must accept that grant. Manifest methods map to endpoint IDs. A private sandbox upload uses `managed_sandbox` endpoints. A private live upload uses `live`, `test` or both without `managed_sandbox`. Public apps can declare all three. To support sandbox installation for a public app, set `sandbox_install_compatible: true` and declare `managed_sandbox` on every endpoint (raw lines 99–228).

### Form state, execution and retries

- Stripe signs both POST methods. After Stripe creates event destinations following upload, retrieve the signers' secrets from the Dashboard. Verify `stripe-signature` before processing. `get_form_state` runs in the workflow builder and should stay read-only because the editor can call it again. Every returned field config requires `options` and `schema`. Use field errors or warnings for local issues and a declared manifest error code for form-wide problems (raw lines 328–377, 449–472 and 566–579).
- `execute` receives configured values at workflow runtime and can return schema-declared `custom_output` for downstream steps. Stripe reuses the request ID on retries, even when the original side effect finished without Stripe receiving the reply. Store the outcome durably, protect against concurrent requests for the same ID and return the original output. The sample's in-memory map is illustrative (raw lines 301–326 and 474–536).
- Each `execute` call times out after 20 seconds. The suggested `get_form_state` response time is 500 ms. Returning 200 before background work prevents reporting later errors to Workflows. For responses without extension error codes, 400, 401, 403 and 404 are permanent. The retryable categories get up to three retries in sandboxes. In live mode, 429, 504 and timeouts may retry until the workflow ends. Other retryable 4xx/5xx or connection failures get up to 80 retries. A declared `retryable: true` error uses that latter category's limits and its code overrides HTTP status. Other codes, including undeclared codes, do not retry. Stripe applies exponential backoff and fails the run if the action still fails (raw lines 539–579).

### Installation and validation

After app approval, install it, configure the action and publish the workflow. Separately from endpoint declarations, the guide says a live-mode upload can be installed in any sandbox, and a sandbox upload can be installed there and in live mode. Another sandbox requires its own upload and install. The installation guidance does not establish a live endpoint for a sandbox-only manifest. Workbench **Webhooks** shows payloads and request/response history for testing (raw lines 216–228 and 581–662).

## Related Pages

- [[stripe-apps#Application Model|Stripe Apps application model]]
- [[source-stripe-extensions-custom-actions-how-custom-actions-work#November 2026 Stripe Workflows custom action contract|Shared contract for Workflows custom actions]]
- [[source-stripe-extensions-custom-actions-build-with-script#November 2026 Workflows custom actions with managed scripts|Managed script implementation]]
- [[source-stripe-api-changelog#April 2026 preview Workflows API invocation|Separate Workflow Invocation API preview]]

## Raw Sources

- [[raw/stripe-extensions-custom-actions-build-with-remote-function-2026-12-29|December 29, 2026 · Build a custom action with a remote function]]

- [[raw/stripe-extensions-custom-actions-build-with-remote-function-2026-11-07|November 2026 capture]]
