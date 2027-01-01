---
title: "Adyen Capital user capability management"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/manage-user-capabilities"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/manage-user-capabilities/2026-12-27.md"
  - "adyen/docs/capital/manage-user-capabilities/2026-09-15.md"
tags: [adyen, capital, platforms, capabilities, verification]
---

## Overview

The 2026-12-27 guide explains how platforms manage Adyen Capital capabilities for each user's account holder. Adyen usually configures them during integration design for automatic requests at account holder creation. Platforms can request them later and control individual access (lines 21–23).

## Key takeaways

The platform needs an Adyen for Platforms integration supporting Capital, setup with Adyen, compliance preparation and familiarity with capability settings and verification. API access requires a Balance Platform API key with the Balance Platform BCL role. Customer Area users need Manage account holder capabilities (lines 31–36).

Requesting getGrantOffers triggers Adyen's eligibility assessment. Adyen generates offers based on payment processing volume when the user qualifies and the capability is allowed. Each new grant requires the user to accept that grant's Terms of Service before receiveGrants can be allowed. Adyen can pay out after acceptance when both capabilities are allowed (lines 44–45).

Use Customer Area or Configuration API PATCH /accountHolders/{id} to set requested=true or toggle enabled. The test examples show a pending, unapproved request and a disabled capability that remains allowed with valid verification (lines 47–97, 355–377, 409–461, 719–741). Check access and verification in Customer Area or with GET /accountHolders/{id}. Address errors in the response's problems array (lines 379–407).

> [!info] Documentation changes
> On 2026-09-15, line 44 described Adyen checking for signed terms when the platform requested receiveGrants and the platform proceeding to disbursement after signature and allowance of both capabilities. On 2026-12-27, line 45 explicitly ties a fresh requirement to each new grant. The user must accept that grant's terms before receiveGrants can be allowed. Adyen can pay out after acceptance when both capabilities are allowed. Earlier acceptance cannot be assumed to cover another grant. The September requirements specified Capital enabled and a supported user country or region (2026-09-15, lines 29–35). December says the integration must support Capital and retains setup and role requirements but omits the regional row (2026-12-27, lines 31–36). This establishes no expansion of availability. Automatic requests under the usual configuration, offer eligibility checks and account holder controls remain consistent (2026-09-15, lines 19–21, 43, 46–118, 120–224 and 2026-12-27, lines 21–23, 44, 47–97, 355–461, 719–741). December adds test SDK examples alongside curl for requesting and disabling getGrantOffers (2026-09-15, lines 78–94, 184–200 and 2026-12-27, lines 79–353, 443–717).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Capital guide explains how a platform requests, views, enables, and disables an account holder's Capital capabilities. The two named capabilities are `getGrantOffers` and `receiveGrants`. Capability states govern eligibility and access to later offer and grant steps; requesting, allowing, or enabling one is not itself an offer accepted, funds disbursed, or a grant repaid.

### Key takeaways · 2026-09-15

- Each user is represented by an account holder in the balance platform. The guide says Adyen usually configures Capital capabilities during integration design so new account holders are automatically requested, while the platform may request later or enable/disable for individuals. Prerequisites are Adyen for Platforms with Capital enabled, a supported user country/region, Adyen setup, and compliance/verification guidance. API management requires a Balance Platform API key with **Balance Platform BCL role**; Customer Area management requires **Manage account holder capabilities**.
- `getGrantOffers` permits eligibility evaluation for financing offers based on payment-processing volume. Adyen generates offers when the user qualifies and the capability is **allowed**. `receiveGrants` relates to receiving financing; requesting it prompts Adyen to check whether the account holder signed Terms of Service. When terms have been signed and **both capabilities are allowed**, the guide says the platform can proceed to the separate disbursement request. An allowed flag does not itself establish an issued offer, accepted terms, or completed grant transfer.
- A platform can request either capability in Customer Area or with Configuration API `PATCH /accountHolders/{id}` setting that capability's `requested=true`. Customer Area submission sends the request to Adyen for approval. The example API response shows `requested=true`, `allowed=false`, `verificationStatus=pending`: these states must not be collapsed into approval. The test API URL and sample account-holder ID are illustrative.
- To inspect account-holder capabilities, use Customer Area or Configuration API `GET /accountHolders/{id}`. The response distinguishes `allowed` (whether Adyen allows it), `enabled` (whether the user can use it), `verificationStatus` (`invalid`, `pending`, `rejected`, or `valid`), and a `problems` array for errors to address. Those fields describe capability and checks at read time, not Capital offer terms or funding status.
- The platform can enable or disable a capability in Customer Area or by `PATCH /accountHolders/{id}` with `enabled=true/false`. The disable example returns `enabled=false` while `allowed=true` and verification remains `valid`, demonstrating independent switches. A disable action should not be interpreted as revoking an existing grant or settling any financing obligation; those are separate lifecycles.

### Detail locators · 2026-09-15

- Opening and `## Requirements`: account-holder model, enabled Capital integration, roles, region and setup/compliance prerequisites.
- `## Capital capabilities`: getGrantOffers versus receiveGrants and Terms of Service gate.
- `## Request a capability`: Customer Area approval request and Configuration API requested=true with pending example.
- `## View capabilities`: GET/Customer Area and allowed/enabled/verification/problems fields.
- `## Enable or disable a capability`: user-facing and API control plus allowed-but-disabled example.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital product concept.
- [[adyen-platforms]] — parent platform context.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/capital/manage-user-capabilities/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/manage-user-capabilities/2026-09-15|Adyen Capital manage user capabilities (fetched 2026-09-15)]]
