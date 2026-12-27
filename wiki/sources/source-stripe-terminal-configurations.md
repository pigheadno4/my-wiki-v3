---
title: "Stripe Terminal: Configurations Overview"
type: source
date_ingested: 2026-05-01
date_updated: 2026-11-24
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/fleet/configurations-overview"
raw_files:
  - "stripe-terminal-configurations-2025.md"
tags: [stripe, stripe-terminal, configurations, fleet, locations, splash-screen, tipping]
---

## Summary

The Terminal Configuration object controls reader settings such as splash screens, tipping and offline mode. The May 1, 2026 capture contains a combined Dashboard and API guide. The November 7 capture provides links to the two variants.

## Configuration Hierarchy (May 2026)

Stripe provisions an account default for the fleet. A Location configuration overrides individual settings for readers there, and every setting without a Location override inherits the account default. The default cannot be applied directly to a Location. May describes zone configuration as a private preview. Dashboard or API changes could take up to ten minutes to reach target readers in the May guide.

## Dashboard Operations (May 2026)

Use **Manage locations** to edit the account’s default configuration or create, edit and delete a local configuration. The May **Delete an existing configuration** workflow says deleting a local configuration through the Dashboard returns that Location’s readers to their account defaults within ten minutes (May raw lines 81–94).

## API Operations (May 2026)

- **Account default lookup.** The prose links to Retrieve, but the worked example calls `configurations.list({ is_account_default: true })`. The separate November List reference documents the optional `is_account_default` filter. The Retrieve reference describes retrieval of a single Configuration object. See May raw lines 100–112 and the November List reference lines 41–42.
- **Create and assign.** The example creates a Configuration and sets the object ID in the Location’s `configuration_overrides` using `locations.update`. See May raw lines 114–143.
- **Update and delete.** The May API variant gives separate `configurations.update` and `configurations.del` operations. The separate November API Delete reference documents deletion of one Configuration, with reader fallback timing left unspecified. See May raw lines 145–174 and the November Delete reference lines 5–7 and 24–41.

- [[raw/stripe-api-terminal-configuration-object-2026-11-07]] — Terminal Configuration object schema. The May guide describes the separate hierarchy and management workflow.

- [[raw/stripe-api-terminal-configuration-create-2026-11-07]] — Create Terminal Configuration documented request fields.

- [[raw/stripe-api-terminal-configuration-update-2026-11-07]] — Update Terminal Configuration and review the separately documented device splash-screen scope.

- [[raw/stripe-api-terminal-configuration-list-2026-11-07]] — List Terminal Configurations through the dated API.

- [[raw/stripe-api-terminal-configuration-retrieve-2026-11-07]] — Retrieve a Terminal Configuration by Configuration ID.

- [[raw/stripe-api-terminal-configuration-delete-2026-11-07]] — Delete a configuration through its dated API.

- [[source-stripe-terminal-splash-screen#Key Details]] — Device support and the configuration-specific splash-screen guide.

- [[source-stripe-api-terminal-readers-object#February 2026 Clover Terminal S710 reader type]] — 2026-02-25.clover reference. Dated S710 reader type and separate fleet operations.

- [[raw/stripe-changelog-clover-2026-02-25-terminal-cellular-configuration-2026-11-07]] — 2026-02-25.clover reference. Dated Terminal cellular configuration read and write scope.

- [[source-stripe-api-terminal-readers-object#May 2026 Dahlia Terminal Verifone third-party reader types]] — 2026-05-27.dahlia reference. Dated Verifone reader, configuration and device app scopes.

## Related Pages

- [[stripe]] — company page
- [[stripe-terminal-hardware-orders#Configurations|Terminal Hardware Orders and Configurations]] — fleet configuration context
- [[source-stripe-terminal-locations-and-zones]] — Terminal Location management

## Raw Sources

- [[stripe-terminal-configurations-2025]] — May 1, 2026 full webpage (Dashboard workflows and Node.js examples)

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-terminal-fleet-display-settings-2026-11-07|terminal/fleet/display-settings · 2026-11-07]] — Stripe Terminal smart reader fleet brightness and display timeouts in the Dashboard and API
  - Dashboard `?dashboard-or-api=dashboard` (uncollected)
  - API `?dashboard-or-api=api` (uncollected)

- [[raw/stripe-terminal-fleet-configurations-overview-2026-11-07|November 7, 2026 Dashboard and API variant index]] — navigation to separately linked variants
- [[raw/stripe-api-terminal-configuration-list-2026-11-07|November 7, 2026 List Configurations]] — account-default filter, lines 41–42
- [[raw/stripe-api-terminal-configuration-retrieve-2026-11-07|November 7, 2026 Retrieve Configuration]] — single-object lookup, lines 5–7
- [[raw/stripe-api-terminal-configuration-delete-2026-11-07|November 7, 2026 Delete Configuration]] — deletion, lines 5–7 and 24–41

- [[raw/stripe-api-terminal-configuration-create-2026-11-07]] — Exact Terminal Configuration Create capture and parameters.

- [[raw/stripe-api-terminal-configuration-2026-11-07]] — Terminal Configurations operation map.

