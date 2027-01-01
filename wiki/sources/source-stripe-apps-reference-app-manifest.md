---
title: "Stripe — App manifest reference"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/reference/app-manifest"
raw_files:
  - "stripe-stripe-apps-reference-app-manifest-2026-12-29.md"
  - "stripe-stripe-apps-reference-app-manifest-2026-11-07.md"
tags: [stripe, apps]
---

## December 29, 2026 · App manifest reference

After the first upload, editing a Stripe app’s manifest `id` leaves its registered `public_id` unchanged. Change the registered ID in the Dashboard or with `stripe apps update-public-id`, then submit the current ID on every subsequent upload.

- Every app needs a project-root manifest. Use `stripe-app.json` for v1 or `stripe-app.yaml` for v2. Run `stripe apps migrate` to migrate from v1 to v2.
- Both versions require a globally unique app ID. In v2 it must start and end with an alphanumeric character. The required `extensions` array may be empty, and declaring an extension does not activate it.

> [!warning] Contradiction
> The v1 CSP rules allow only HTTPS (L129), but the local development example uses `http://localhost:8888/v1` in `connect-src` (L411–415). The reference does not explain whether localhost qualifies for an exception.

On November 7, 2026, both schemas described initial ID validation without explaining later changes (L9–11, L76, L188). On December 29, 2026, Stripe documented how to change the registered ID after the first upload and required subsequent uploads to submit the current ID (L13, L78, L190). The migration command and required v2 fields stayed the same (November 7 L140, L184, L194 and December 29 L142, L186, L196).

Evidence — [[raw/stripe-stripe-apps-reference-app-manifest-2026-12-29|App manifest reference, December 29]] · L9–19, L78, L129, L140–142, L184–196, L249–251, L407–426

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-stripe-apps-reference-app-manifest-2026-12-29|December 29, 2026 · App manifest reference]]

- [[raw/stripe-stripe-apps-reference-app-manifest-2026-11-07|stripe-apps/reference/app-manifest · 2026-11-07]]
