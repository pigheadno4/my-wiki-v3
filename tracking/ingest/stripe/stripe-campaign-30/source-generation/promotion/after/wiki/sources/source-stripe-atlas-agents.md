---
title: "November 2026 Prepare a Stripe Atlas Application with an Agent or CLI"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/atlas/agents"
raw_files:
  - "stripe-atlas-agents-2026-11-07.md"
tags: [stripe, atlas, cli, mcp]
---

## Applicant decisions and Dashboard submission

The November guide documents drafting an Atlas application for a Delaware C corporation or LLC. The applicant chooses company type, ownership, vesting and any legal or tax positions. An assistant can explain the process and record the applicant's choices. Drafting and validation are available through an OAuth-authenticated Stripe MCP client or a Stripe CLI session authenticated with `stripe login`. The Dashboard is where the applicant reviews documents, provides applicable personal tax identifiers, pays, signs and submits. The Dashboard also tracks status and documents after submission (raw lines 5–24, 81).

## MCP draft workflow

The `atlas_company_formation` tool lists, creates, retrieves and advances drafts. Check for an existing draft first, confirm a new draft before creating it, review and confirm proposed changes before saving, then validate and review any missing information. If Create produces an ambiguous error, list and retrieve existing applications before retry because another Create starts a new application. Resume through the application account, granting **Atlas Company Formation** write access if needed (raw lines 26–40, 67–73).

## CLI tools plugin and resume

The tools plugin uses the selected CLI account. Install it with `stripe plugin install tools`, search for Atlas operations with `stripe tools search atlas` and inspect operation help. `stripe tools create_atlas_application` creates a draft and returns an `atlas_account` ID. Save that ID and retrieve, review and validate the draft using the returned next-operation guidance. For an existing draft, use `stripe reauth` if its account has not been authorized in the current session, or `stripe login` if the session expired or was revoked. Select the application's live-mode context with `stripe switch` and resume using `stripe tools retrieve_atlas_formation`. The returned Dashboard link leads to completion, and a prepared draft by itself establishes no company formation (raw lines 42–81).

- [[raw/stripe-cli-tools-2026-11-07]] — Exact website public-preview Tools plugin, scope and version gate.

- [[raw/stripe-cli-tools-operations-2026-11-07]] — Exact website Tools operation command, structured output and mode reference.

- [[raw/stripe-cli-tools-search-2026-11-07]] — Exact website Tools operation search by keyword or description.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-atlas#Incorporation and next steps]]
- [[source-stripe-atlas-signup]]
- [[source-stripe-atlas-company-types]]
- [[source-stripe-atlas-equity-terms]]
- [[stripe-cli#Related]]
- [[source-stripe-building-with-ai]]

## Raw Sources

- [[raw/stripe-atlas-agents-2026-11-07|Prepare an Atlas application with an agent or CLI guide]]
