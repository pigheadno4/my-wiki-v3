---
title: "November 2026 Stripe Projects developer preview"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/cli/projects"
raw_files:
  - "stripe-cli-projects-2026-11-07.md"
tags: [stripe, cli, stripe-projects, developer-preview, provisioning]
---

## November 2026 Stripe Projects developer preview

The November 7, 2026 capture describes Stripe Projects as a developer-preview plugin for provisioning and managing third-party services, including databases, hosting, and AI providers. Commands and flags are subject to change (raw lines 5–21).

## Project initialization

`projects init` creates shared, commit-safe `.projects/state.json`, local machine associations in `.projects/state.local.json`, an encrypted credential cache in `.projects/vault/vault.json`, plaintext `.env`, and an `AGENTS.md` context file. Keep local state, the vault cache, and environment output files outside commits. Init adds credential paths to `.gitignore`. Use `projects list` to find the project ID and `projects pull` in an empty directory to retrieve an existing project and populate its local credentials. `llm-context` generates `AGENTS.md` with provider docs, quickstarts, and environment-variable names (lines 23–103, 533–545).

## Service discovery

`projects catalog` shows available services and plan tiers across providers or for one provider. `projects search` looks up matching providers and services by keyword. `projects status` covers linked providers, provisioned resources, plan tiers, and service health. `projects open` navigates to the provider Dashboard. Examples are illustrative and leave current availability unverified (lines 101–172, 293–315).

## Provisioning

`projects add` provisions a resource at the provider, saves encrypted credentials to the vault and syncs environment variables to `.env`. `--config` supplies provider-specific configuration such as a tier in non-interactive mode. `projects link` associates an existing provider account without provisioning a resource. `projects upgrade` prompts for plan choice and billing confirmation. See [[#Billing and spending]] for the paid-plan prerequisite (lines 174–237, 266–291).

> [!warning] Provider deletion
> `projects remove` deprovisions and deletes the actual provider resource and removes it from project state. The captured command is irreversible and the guide calls for a backup before removal (lines 239–265).

## Environments

`projects env` lists environment variable names with values redacted by default. Named environment commands select the active environment for the checkout, manage output filenames, and add or remove existing project resources from that environment's membership. Provider deletion belongs to `projects remove`. `projects rotate` generates credentials at the provider and updates the vault. Use `env --pull` to sync the active environment's credentials to its configured output after rotation or an environment change, and for new, cloned, or missing local output. Key-revocation timing is unspecified (lines 318–398).

## Billing and spending

`billing add` sets or updates the payment method on the Stripe account and is required before paid tiers can be provisioned. `billing show` inspects the method on file. `billing update` sets a monthly USD cap, with a provider-specific cap taking precedence over the global cap. `projects spend` shows current and previous monthly spend by provider (lines 420–491).

## Stack sharing and import

`projects share` encodes only providers and services in its URL, excluding credentials. `init --from` recreates the stack in a new project, while `projects import` merges services into an existing project. These are documented provisioning paths without evidence of a particular provider outcome (lines 43–44, 494–535).

## Related Pages

- [[stripe]] and [[stripe-cli#Related]] — provider and CLI plugin navigation.
- [[source-stripe-cli-reference#Stripe Projects]] — the umbrella CLI capture's Projects section.

## Raw Sources

- [[raw/stripe-cli-projects-2026-11-07|Stripe Projects CLI developer preview, 2026-11-07]]
