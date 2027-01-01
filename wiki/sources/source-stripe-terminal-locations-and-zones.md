---
title: "Stripe Terminal: Manage Locations and Zones"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/fleet/locations-and-zones"
raw_files:
  - "stripe-changelog-clover-2025-09-30-add-japan-fields-to-terminal-locations-2026-11-07.md"
  - "stripe-api-terminal-connection-tokens-object-2026-11-07.md"
  - "stripe-api-terminal-locations-create-2026-11-07.md"
  - "stripe-terminal-locations-and-zones-2025.md"
tags: [stripe, stripe-terminal, locations, zones, fleet, connect, connection-token]
---

## Summary

The May 1, 2026 guide describes creating and administering Terminal Locations and optional zones through its combined Dashboard and API variants. The November 7 capture is an index with Dashboard and API links. Operational details below come from the May capture.

## Locations and Zones (May 2026)

Register each reader to a Location before accepting payments. Multiple readers can share a Location. In the Dashboard, provide a name and a valid address so the reader uses the region’s configuration. A Location’s country is fixed after creation. For a different country, create a new Location and re-register the affected readers.

Dashboard zones are optional and can nest. A Location can belong to one zone at most. The May API variant supports creating and updating Locations and directs zone creation and modification to the Dashboard.

**Dashboard deletion prerequisites.** Remove associated readers before deleting their Location. To delete a zone, first clear the Locations under it. The guide allows moving Locations with readers to another zone. When deleting a Location as part of that cleanup, remove its readers first. See May raw lines 80–95.

- [[raw/stripe-api-terminal-locations-update-2026-11-07]] — Update a Terminal Location using the exact November field list.

- [[raw/stripe-api-terminal-locations-list-2026-11-07]] — List Terminal Locations. See the separate v1 List pagination guide for cursor semantics.

- [[raw/stripe-api-terminal-locations-retrieve-2026-11-07]] — Retrieve a Terminal Location by ID and inspect the versioned example.

- [[raw/stripe-api-terminal-locations-delete-2026-11-07]] — Delete a Terminal Location via REST. The Dashboard guide has separate prerequisites.

- [[raw/stripe-api-terminal-locations-2026-11-07]] — Terminal Locations API operation map.

## Required Address Fields (May 1, 2026)

The country groups and Beta labels below are from May raw lines 25–30. The November variant index supplies no updated country or Beta status.

| Required fields | Countries named by the guide |
| --- | --- |
| `line1`, `city`, `state`, `postal_code`, `country` | Australia, Canada, Italy, Japan (Beta), Spain, United States |
| `line1`, `city`, `postal_code`, `country` | Austria, Belgium, Czech Republic, Denmark, Estonia (Beta), Finland, France, Germany, Hungary (Beta), Latvia (Beta), Liechtenstein (Beta), Lithuania (Beta), Luxembourg, Malaysia, Netherlands, New Zealand, Norway, Poland (Beta), Portugal, Romania (Beta), Slovakia (Beta), Sweden, Switzerland, United Kingdom |
| `line1`, `postal_code`, `country` | Bulgaria (Beta), Croatia (Beta), Cyprus (Beta), Ireland, Malta (Beta), Singapore, Slovenia (Beta) |
| `line1`, `country` | Gibraltar (Beta) |

- [[raw/stripe-api-terminal-locations-object-2026-11-07]] — November Terminal Location object schema and address fields beside the dated guide.

- [[source-stripe-terminal-locations-and-zones#September 2025 Clover Terminal Location fields in Japan]] — 2025-09-30.clover reference. Dated Terminal Location address and display-name fields for Japan.

## Connect and Connection Tokens (May 2026)

- **Direct charges.** Create the Location with `Stripe-Account`. Only the connected account authenticated in the request can access these Locations.
- **Destination charges.** The platform owns the Locations. A platform can store an optional connected-account reference in Location `metadata` when it needs the association.
- **ConnectionToken.** The optional server-side `location` parameter scopes the token to smart readers assigned to that Location. Omitting it applies no Location filter. The parameter has no effect on Bluetooth reader discovery. The reader registration requirement remains separate. The [[source-stripe-terminal-locations-and-zones#November 2026 Terminal Connection Token Object|November 2026 object reference]] limits Location scoping to internet-connected readers.

- [[raw/stripe-api-terminal-connection-tokens-create-2026-11-07]] — November ConnectionToken Create API and documented transport scope.

- [[raw/stripe-api-terminal-connection-tokens-2026-11-07]] — ConnectionTokens API family and related operation map.

## November 2026 Terminal Connection Token Object

The [November 7 object reference](https://docs.stripe.com/api/terminal/connection_tokens/object) defines `terminal.connection_token`. Its nullable `location` identifies the Location scope. The object explicitly limits Location scoping to internet-connected readers. The application passes the token’s `secret` to the Stripe Terminal SDK (Connection Token object raw lines 16–25).

## November 2026 Create Terminal Location API

The [November 7 Create reference](https://docs.stripe.com/api/terminal/locations/create) documents `POST /v1/terminal/locations` and returns a Location on success. The parameter table marks top-level `address` and `display_name` optional. The introduction separately directs readers to the location guide for country-specific required address fields. The `2026-10-28.endive` example supplies both fields for a non-live US Location and does not show which omissions work (Location Create raw lines 5–41, 43–46, 59–60, and 74–76).

An optional `configuration_overrides` ID of up to 500 characters selects the configuration used to customize all readers at that Location. See [[source-stripe-terminal-configurations#API Operations (May 2026)|the Terminal Configuration guide]] for the separate assignment workflow. The standard display name is capped at 1,000 characters, as are the Japan-only Kana and Kanji variants. Kana and Kanji address variants are also Japan-only (Location Create raw lines 48–66).

### September 2025 Clover Terminal Location fields in Japan

The September 30, 2025 Clover release describes Japanese Terminal Locations. Associate readers with the Location so they can download the configuration for processing charges in Japan. A Japan Location cannot use the standard `address`. Supply one or both of `address_kana` and `address_kanji` and at least one of `display_name`, `display_name_kana`, or `display_name_kanji`. The two address variants contain the standard address fields plus optional `town`. The Location’s `phone` is optional.

The REST table adds the five fields to the Location object, Create, and Update. It separately marks top-level Create `address` and `display_name` optional in the schema. The Japan-specific field combinations still apply. Go and .NET show field additions without the required-to-optional tables listed for the other SDKs. The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`.

Read these release-specific API rules alongside the separate [[#Required Address Fields (May 1, 2026)|dated country field list]] above. The release note gives no Japanese request fixture, rejection code, configuration download timing, or current eligibility.

## Related Pages

- [[stripe]] — company page
- [[stripe-terminal#Locations|Stripe Terminal Locations]] — physical sites and reader grouping
- [[source-stripe-terminal-register-readers]] — reader registration to a Location

## Raw Sources

- [[raw/stripe-changelog-clover-2025-09-30-add-japan-fields-to-terminal-locations-2026-11-07|September 30, 2025 Clover Terminal Location fields in Japan changelog]]
- [[raw/stripe-api-terminal-connection-tokens-object-2026-11-07|Terminal Connection Token object, captured 2026-11-07]]
- [[raw/stripe-api-terminal-locations-create-2026-11-07|Create Terminal Location API, captured 2026-11-07]]
- [[stripe-terminal-locations-and-zones-2025]] — May 1, 2026 full webpage, including Dashboard workflows and Node.js API examples

## Related raw API references

- [[raw/stripe-terminal-fleet-locations-and-zones-2026-11-07|November 7, 2026 Dashboard and API variant index]] — navigation to separately linked variants

- [[raw/stripe-api-terminal-readers-delete-2026-11-07]] — Dated Reader Delete operation in the separate Reader registration family.

