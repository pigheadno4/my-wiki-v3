---
title: "Stripe — App manifest reference"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/reference/app-manifest"
raw_files:
  - "stripe-stripe-apps-reference-app-manifest-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 Stripe Apps reference documented the project-root manifest required for every app, the v1 JSON and v2 YAML schemas, migration, extension configuration and local development overrides. Its examples illustrated configuration without establishing successful execution or live availability.

## Key takeaways and detail locators

- The v1 manifest used `stripe-app.json`. Developers could edit it directly or use the Stripe Apps CLI. The schema covered identity, distribution, sandbox compatibility, API access, redirect URLs, permissions, Dashboard views, post-install actions and constants. Permission requests distinguished the installer-facing `purpose` from the reviewer-facing `name` (L9–17, L70–115).
- The reference directed developers to run `stripe apps migrate` to move from v1 to v2. The v2 `stripe-app.yaml` required `id`, `name`, `version` and `extensions`, with an empty extension array permitted. The globally unique app ID had to start and end with an alphanumeric character (L138–140, L182–195).
- In v2, `declarations.stripe_api_access` contained `permissions` and optionally `connect_permissions`. The v2 access-type table included `default` alongside `restricted_api_key`, `oauth` and `platform`. Both versions used `allowed_redirect_uris` and required a post-install URL only for `external` actions. The v2 action list also included `modal` (L80–87, L129–136, L197–214, L238–243).
- Both UI extension schemas distinguished third-party API URLs in `connect-src` from image URLs in `image-src`. A trailing slash extended permission to child paths. The `purpose` explained external communication to installers (L117–127, L230–236).
- A v2 app could declare multiple extensions for the same or different extension points. Each entry needed an app-unique `id`, an `interface_id` and `methods`. Declaration did not activate an extension or override a point’s single-active-extension limit. The schema distinguished the extension’s semantic version from its Stripe API version (L245–249, L283–295).
- Script methods could specify custom input using JSON Schema and JSONForms files. Remote functions identified an endpoint and listed separate managed resource fields for regular and sandbox use. Both implementations supported structured errors with a method-unique snake_case code, a message template and a `retryable` flag that defaulted to `false` (L297–339).
- Endpoint IDs were unique within an extension. The reference listed `stripe_function` and `custom_http` endpoints with separate `live`, `managed_sandbox` and `test` configurations. Endpoint definitions specified HTTPS URLs and authentication by bearer token or header. `secret_name` identified the credential secret, and header authentication required `header_name` (L341–365).
- Each custom object definition required an ID and a TypeScript specification with a file path. The published definitions used a `major.minor.patch` version separate from the app version. With custom object versioning enabled and that version omitted, the CLI selected a version and wrote it to `stripe-app.yaml` after a successful upload (L367–372).
- The local development example extended `stripe-app.json`, overrode `connect-src` and `API_BASE`, and loaded the override with `stripe apps start --manifest stripe-app.dev.json`. The example view read `environment.constants.API_BASE` through context props (L374–445).

> [!warning] Contradiction
> The v1 CSP rules allowed only HTTPS (L127), but the development override used `http://localhost:8888/v1` in `connect-src` (L409–413). The reference did not explain whether localhost qualified for an exception.

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-reference-app-manifest-2026-11-07|stripe-apps/reference/app-manifest · 2026-11-07]]
