---
title: "November 2026 Stripe Projects developer preview"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/cli/projects"
raw_files:
  - "stripe-projects-paid-tier-countries-2026-11-07.md"
  - "stripe-projects-2026-11-07.md"
  - "stripe-cli-projects-2026-11-07.md"
tags: [stripe, cli, stripe-projects, developer-preview, provisioning]
date_updated: 2026-12-21
---

## November 2026 · projects

The November 7, 2026 Projects CLI guide described how developers and coding agents could provision third-party services for an app, manage credentials across local environments and control spending by provider. The capture did not establish current provider availability or resolve the plugin’s preview status.

> [!warning] Contradiction
> The same-day `/cli/projects` guide advised keeping `.projects/state.local.json` out of commits. This guide instructed teams to commit it in a private repository because teammates needed the resource associations to link their accounts. It described the active environment as local to each checkout. Neither capture established which instructions applied to a particular plugin version (lines 84–98).

- A project grouped resources for one app or codebase. Provider authorization persisted until explicitly removed and could be reused across projects on the same Stripe account. A different Stripe account required a new association. `link` could associate or create an account without provisioning a resource, while `add` provisioned one (lines 45–63, 213–231).
- The agent setup called for Stripe CLI 1.40.0 or later, installation of the Projects plugin, a catalog check and initialization if needed. Agents were to pause for browser sign-in until the user confirmed, use the locally installed skill after initialization, display only variable names and avoid editing `.projects/` or `.env` by hand (lines 17–31, 100–117, 693–737).
- `projects build` copied starter files, installed dependencies and provisioned required services. The guided flow selected a stack by app category, framework and traffic tier. `--template` selected a template directly, using its default variant when no variant was specified (lines 119–143).
- The guide described storage in Stripe Secret Store and an encrypted local vault. Plaintext environment output files were created with `600` permissions. The vault and credential outputs were excluded from version control, and each teammate fetched their own credentials. Removing a service deprovisioned the resource but left previously written credentials in `.env` and the vault. The guide described manual cleanup or `env --pull` to overwrite them with the current set (lines 65–70, 88–98).
- `variables set` bound a separately managed value to an output key in the active environment and synced it immediately. `env remove --variable` removed the binding while retaining the stored value. `variables delete` deleted the value and its local bindings. The CLI preserved unmanaged local keys (lines 297–345).
- This guide described automatic `env --pull` after local provisioning, rotation, upgrades and membership changes. It called for a manual pull after switching environments when credentials were needed locally, after a teammate provisioned or rotated a resource, or after remote variable changes. Manual pulls also covered new checkouts and missing or damaged output. Production hosts required separate configuration even when the local environment was named `production` (lines 289–295, 347–370, 402–409).
- Environment membership determined which credentials appeared in an output file. Adding or removing members left provider resources intact. The last environment and the virtual `default` environment could not be deleted (lines 429–453).
- For a paid upgrade, Stripe tokenized payment credentials into a Shared Payment Token. The provider charged using the token without receiving the underlying payment credentials. The guide linked to a separate country list without specifying eligible countries (lines 253–265).
- After payment-method setup, `billing update` could set a default cap applied independently to each provider. A provider-specific cap took precedence. In the guide’s example, a global limit of 100 USD allowed three providers to charge up to 300 USD combined. The guide recommended individual caps adding up to the desired total budget (lines 469–477, 514–540).

See [[stripe-projects]].

## November 2026 Stripe Projects developer preview

The November 7, 2026 capture describes Stripe Projects as a developer-preview plugin for provisioning and managing third-party services, including databases, hosting, and AI providers. Commands and flags are subject to change (raw lines 5–21).

## Project initialization

`projects init` creates shared, commit-safe `.projects/state.json`, local machine associations in `.projects/state.local.json`, an encrypted credential cache in `.projects/vault/vault.json`, plaintext `.env`, and an `AGENTS.md` context file. Keep local state, the vault cache, and environment output files outside commits. Init adds credential paths to `.gitignore`. Use `projects list` to find the project ID and `projects pull` in an empty directory to retrieve an existing project and populate its local credentials. `llm-context` generates `AGENTS.md` with provider docs, quickstarts, and environment-variable names (lines 23–103, 533–545).

- [[raw/stripe-cli-projects-init-2026-11-07]] — Exact website Projects initialization and local credential file boundaries.

- [[raw/stripe-cli-projects-link-2026-11-07]] — Exact website Projects linking of an existing provider account.

- [[raw/stripe-cli-projects-list-2026-11-07]] — Exact website Stripe Projects listing and project ID lookup.

- [[raw/stripe-cli-projects-llm-context-2026-11-07]] — Exact website Projects context-file generation and environment variable names.

- [[raw/stripe-cli-projects-open-2026-11-07]] — Exact website Projects provider Dashboard shortcut.

- [[raw/stripe-cli-projects-pull-2026-11-07]] — Exact website Projects pull and local checkout requirements.

- [[raw/stripe-cli-projects-status-2026-11-07]] — Exact website Projects status, providers and plan-tier output.

## Service discovery

`projects catalog` shows available services and plan tiers across providers or for one provider. `projects search` looks up matching providers and services by keyword. `projects status` covers linked providers, provisioned resources, plan tiers, and service health. `projects open` navigates to the provider Dashboard. Examples are illustrative and leave current availability unverified (lines 101–172, 293–315).

- [[raw/stripe-cli-projects-catalog-2026-11-07]] — Exact website Projects catalog provider lookup and structured output.

- [[raw/stripe-cli-projects-search-2026-11-07]] — Exact website reference for a service-catalog keyword lookup.

## Provisioning

`projects add` provisions a resource at the provider, saves encrypted credentials to the vault and syncs environment variables to `.env`. `--config` supplies provider-specific configuration such as a tier in non-interactive mode. `projects link` associates an existing provider account without provisioning a resource. `projects upgrade` prompts for plan choice and billing confirmation. See [[#Billing and spending]] for the paid-plan prerequisite (lines 174–237, 266–291).

> [!warning] Provider deletion
> `projects remove` deprovisions and deletes the actual provider resource and removes it from project state. The captured command is irreversible and the guide calls for a backup before removal (lines 239–265).

- [[raw/stripe-cli-projects-add-2026-11-07]] — Exact website Projects provisioning command and interactive boundaries.

- [[raw/stripe-cli-projects-remove-2026-11-07]] — Exact website Projects removal command and deprovisioning boundary.

## Environments

`projects env` lists environment variable names with values redacted by default. Named environment commands select the active environment for the checkout, manage output filenames, and add or remove existing project resources from that environment's membership. Provider deletion belongs to `projects remove`. `projects rotate` generates credentials at the provider and updates the vault. Use `env --pull` to sync the active environment's credentials to its configured output after rotation or an environment change, and for new, cloned, or missing local output. Key-revocation timing is unspecified (lines 318–398).

- [[raw/stripe-cli-projects-env-2026-11-07]] — Exact website Projects environment command and credential sync guidance.

- [[raw/stripe-cli-projects-rotate-2026-11-07]] — Exact website Projects credential rotation and local refresh.

## Billing and spending

`billing add` sets or updates the payment method on the Stripe account and is required before paid tiers can be provisioned. `billing show` inspects the method on file. `billing update` sets a monthly USD cap, with a provider-specific cap taking precedence over the global cap. `projects spend` shows current and previous monthly spend by provider (lines 420–491).

- [[raw/stripe-cli-projects-billing-2026-11-07]] — Exact website Stripe Projects billing, provider limits and paid plans.

- [[raw/stripe-cli-projects-spend-2026-11-07]] — Exact website Stripe Projects spending history and provider breakdown.

- [[raw/stripe-cli-projects-upgrade-2026-11-07]] — Exact website Projects plan upgrade and billing confirmation reference.

### November 2026 · projects/paid-tier-countries

The November 7, 2026 guide listed supported countries for the paid tier of Stripe Projects by region. The list alone does not establish individual account eligibility or current availability (lines 7–11).

- Stripe advised checking the page regularly because the list could change (line 11).
- **Africa** — EH, GQ, MW, NA, RW, TN (lines 13–20).
- **Asia Pacific** — AF, AU, BN, HK, KR, LK, MN, MO, MV, NF, NZ, PG, SG, TM (lines 22–37).
- **European Union** — AT, BE, BG, BL, CY, CZ, DE, DK, EE, ES, FI, FR, GF, GR, HR, HU, IE, IT, LT, LU, LV, MT, NL, PL, PT, RO, SE, SI, SK, YT (lines 39–70).
- **Europe** — AD, AL, CH, GB, GG, GI, GL, SM (lines 72–81).
- **Latin America and the Caribbean** — AR, BR, CO, DO, GT, GY, JM, MX, NI, PY, SV, TT, VE (lines 83–97).
- **Middle East** — AE, JO, KW, PS, QA (lines 99–105).
- **North America** — BM, CA, KY, PM, US (lines 107–113).

## Stack sharing and import

`projects share` encodes only providers and services in its URL, excluding credentials. `init --from` recreates the stack in a new project, while `projects import` merges services into an existing project. These are documented provisioning paths without evidence of a particular provider outcome (lines 43–44, 494–535).

- [[raw/stripe-cli-projects-import-2026-11-07]] — Exact website Projects stack import into an existing project.

- [[raw/stripe-cli-projects-share-2026-11-07]] — Exact website Projects stack sharing with credential-free URLs.

## Related Pages

- [[stripe]] and [[stripe-cli#Related]] — provider and CLI plugin navigation.
- [[source-stripe-cli-reference#Stripe Projects]] — the umbrella CLI capture's Projects section.

## Raw Sources

- [[raw/stripe-projects-paid-tier-countries-2026-11-07|projects/paid-tier-countries · 2026-11-07]]

- [[raw/stripe-projects-2026-11-07|projects · 2026-11-07]]

- [[raw/stripe-cli-projects-2026-11-07|Stripe Projects CLI developer preview, 2026-11-07]]
