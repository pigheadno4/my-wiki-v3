---
title: "Stripe — API Keys and Dashboard Key Management"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/keys"
raw_files:
  - "stripe-keys-2026-12-29.md"
  - "stripe-keys-2026-11-07.md"
tags: [stripe, api-keys]
---

## December 29, 2026 · API keys

Use a publishable `pk_` key in browsers and mobile apps and a separate confidential secret key per server service with only the permissions it needs. Account-level secret keys use `rk_` for limited access or `sk_` for full access, while organization keys use `sk_org` regardless of the permissions you select (Organization API keys, December 29, 2026, lines 19 and 26).

- From the organization’s API keys page, choose one account or the entire organization. Changing scope requires a new key. Permissions can be edited except on full-access keys, which cannot be narrowed. Copy a newly created live secret immediately into secure storage. Stripe cannot recover it.
- Before going live, test secure key delivery in a sandbox, review request logs or SDK calls to select permissions, then create the live server key and replace the client key with `pk_live_`. For webhooks, update each endpoint URL and verify events with its new signing secret before acting.

> [!warning] Contradiction
> The December 29 guide maps all `POST` requests to Write when auditing logs. The supplied Stripe API Keys concept records that the permissions reference recommends `invoice_read` for `POST /v1/invoices/create_preview` and `invoice_write` for `POST /v1/invoices`. Check the exact endpoint before granting Write.

On November 7, 2026, Stripe listed restricted and unrestricted secret keys separately and directed readers to reveal and copy live server keys (lines 28–31, 203–209). On December 29, 2026, Stripe groups both under secret keys and directs readers to create a live key with selected permissions (lines 15–18, 80–89, 270–277). Both captures separate sandbox and live objects and allow up to seven days of Dashboard rotation overlap (November 7 lines 43, 163 and December 29 lines 155, 233).

**Access policy warning.** The November 7, 2026 creation steps omit two choices documented on December 29, 2026 (November 7 lines 242–256). Choosing **Default policy for new keys** applies the policy to future keys and replaces any existing default (December 29 line 318). Selecting existing keys during policy creation replaces any IP allowlist on those keys (December 29 line 324).

Evidence — [[raw/stripe-keys-2026-12-29|API keys, December 29]] · December 29, 2026 lines 15–18, 22–38, 55–89, 95–127, 149–157, 189–195, 220–244, 258–283 and 312–327. Organization API keys, December 29, 2026, lines 19 and 26.

Related December 29 guidance — [[source-stripe-keys-organization-api-keys#December 29, 2026 · Organization API keys|Organization API keys]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide explains how Stripe API keys authenticate requests and determine resource access, and how to manage keys in the Dashboard for the selected account or sandbox. Only publishable keys are safe to expose. Stripe recommends restricted keys with least-privilege permissions for most server workloads. The guide covers agent approvals, key visibility, expiration and rotation, restoration of limited access, access policies, and the transition from sandbox to live mode.

## Key takeaways and detail locators

- **API keys** — A request without a valid key produces an invalid request error. The guide specifically identifies an expired key as producing an authentication error. Under **View API request logs for a key**, select **View request logs** from the key’s overflow menu to inspect requests in Workbench.
- **Key types** and **Protect your keys** — Publishable keys can create tokens or PaymentMethods but cannot create charges or read account data. Restricted keys have configurable permissions. Secret keys grant unrestricted API access, and Stripe recommends migrating existing secret-key usage to restricted keys. Organization keys operate across multiple accounts. Certain hosting platforms issue, deliver and rotate managed secret keys. Store sensitive keys in a secrets vault or use environment variables if a vault is unavailable.
- **API keys for autonomous agents** — When creating a restricted key, select **Authorizing agent access to your account** to tag it for an autonomous agent. Authentication and permissions remain unchanged. Approval rules automatically require a designated reviewer to approve covered sensitive actions before they take effect. Stripe supplies default rules when the first agent-tagged key is created, covering actions such as payouts, refunds and account configuration changes.
- **Create a secret API key** and **Reveal an API key** — Creating an unrestricted secret key requires a verification code sent by email or text. Copy and securely save self-created live secret and restricted keys when first displayed. They cannot be revealed again. Only Stripe-created live secret and restricted keys can be revealed later. Sandbox keys remain visible, and publishable keys appear by default. Stripe cannot recover lost keys.
- **Expire an API key** — Expiring a secret or restricted key stops API calls using it. Create a replacement and update all affected code. Publishable keys cannot be expired.
- **Rotate an API key**, **Rotate safely to avoid downtime** and **Rotate an API key in the Dashboard** — Rotation generates an immediately usable replacement. Dashboard rotation allows up to seven days of overlap, but choosing **Now** deletes the old key immediately. For a longer migration, manually create a new key, migrate and then expire the old key. Stripe recommends a gradual rollout and checking the old key’s request logs for zero volume over a few hours or days before expiration.
- **Restore an API key’s access** and **Restore access for an API key** — Stripe might limit a key after more than 180 days without creating transfers or payouts or updating payout destinations. A limited key cannot create payouts, transfers or payout destinations. From the key’s Dashboard overflow menu, select **Restore access**, then **Restore**.
- **Sandbox versus live mode** and **Switch to live mode** — Each mode has separate keys and objects. Sandbox objects are inaccessible in live mode, and sandbox payments are simulated. Replace the client’s `pk_test_` key with `pk_live_`. Remove hardcoded server keys and verify secure key delivery with the sandbox key before configuring the server to use `rk_live_` or `sk_live_`. If using webhooks, update each endpoint URL and obtain its new signing secret from the Dashboard. Webhook signing secrets are separate from API keys. Switching keys is only one step toward production readiness.
- **Limit an API key to certain IP addresses**, **Access policies** and **Access policy types** — Access policies replace IP address restrictions. Stripe recommends policies for all live keys and blocks unauthorized requests while notifying the user. IP policies support IPv4 addresses or CIDR ranges. Advanced policies combine allowed ASNs, allowed countries and blocked source categories using AND logic.
- **Create an access policy** and **Apply or remove an access policy** — Create policies on the Dashboard’s **Access policies** page. On the **API keys** page, use **Manage access policy** to assign a policy or select **None** to remove it from an individual key.
- **Update an access policy** and **Delete an access policy** — Edits immediately affect every assigned key. Deletion immediately removes the policy from every affected key, allowing requests from any source until another policy is applied.

## Related

- [[stripe]]
- [[stripe-api-keys]]
- [[source-stripe-api-authentication#API keys and workload identity]]

## Raw Sources

- [[raw/stripe-keys-2026-12-29|December 29, 2026 · API keys]]

- [[raw/stripe-keys-2026-11-07|keys · 2026-11-07]]
