---
title: "Stripe Apps"
type: concept
category: technology
tags: [stripe, stripe-apps, dashboard, ui-extensions, app-marketplace, developer-platform]
---

## Definition

Stripe Apps is Stripe's developer platform for embedding custom user experiences in the Stripe Dashboard and connecting those experiences to Stripe API capabilities. Apps declare their identity, requested permissions, Dashboard placement, network policy, distribution model, API-access model, and sandbox compatibility through manifests.

## Application Model

- A standard `stripe-app.json` manifest describes the app name, version, icon, permissions, UI views, post-install behavior, allowed redirects, content security policy, distribution type, API-access type, and sandbox compatibility.
- UI extensions are React components rendered in supported Stripe Dashboard viewports. The retained full-page example uses an app router for overview, member, reward, activity, settings, and detail views.
- Distribution can be `public` or `private`. Public marketplace publication also has review and listing requirements outside the retained repository capsule.
- The retained schema recognizes `restricted_api_key`, `oauth`, and `platform` API-access types. Their presence in a schema does not prove that a particular app is approved, configured, or entitled to use every Stripe API permission.
- Local development manifests can extend a base manifest and override development-oriented configuration.

Stripe's November 7, 2026 [[source-stripe-api-apps-installs|App Installs API overview]] distinguishes permissions, Content Security Policy entries, and endpoints authorized by the installing account from new requests in the latest app version that still need authorization. It documents install, reauthorize, uninstall, and existing-state checks.

The November 7, 2026 [[source-stripe-api-apps-installs-list|List App Installs reference]] scopes what callers can see. An app developer with its own key and its own-app filter can see that app's installs across installing accounts. A developer acting on a connected account sees its app's installs there when filtered by that app. An embedding platform acting on a connected account sees only the installs it created there. The reference also distinguishes live and test keys and the app's managed-sandbox key with an app filter.

The November 7, 2026 [[source-stripe-api-apps-installs-object|App Install object reference]] distinguishes installation status from authorization. An `installed` app can be used while some access remains in the pending fields. For private apps, Stripe says `approval_required` stays false and API creation or reauthorization installs the newest completed upload and grants its permissions.

The November 7, 2026 [[source-stripe-api-apps-installs-retrieve|Retrieve App Install reference]] names three callers for a single install: its installing account, the app's developer with keys for the owning account or the app's managed sandbox, and the embedding platform that created it.

The November 7, 2026 [[source-stripe-api-apps-installs-update|App Install update reference]] says an installing account can use its own key to grant the app's requested access by reauthorizing. App developers acting on connected accounts cannot grant new access. An embedding platform can grant it only after the app developer approves the embedding request.

The November 7, 2026 [[source-stripe-api-apps-secret-store-secret-resource|Stripe Apps Secret Store object reference]] says requests from UI extensions can access only account-scoped secrets or secrets scoped to the extension's own user. Secret payloads are omitted by default.

The [[source-stripe-api-apps-secret-store-secret-resource#Secret Store scope and app isolation|November Secret Store family]] says other apps cannot view an app’s secrets. Within the app’s Dashboard account, Dashboard users and the app backend share account-scoped secrets. The app backend and the specific Dashboard user can access a user-scoped secret.

The November 7, 2026 Stripe guide says new Connect extensions can no longer be built and Stripe Apps replaces them. See [[source-stripe-building-extensions]] for the historical Standard OAuth and deauthorization pattern and the separate Stripe Apps migration route.

Stripe’s November 2026 [[source-stripe-building-plugins|legacy plugin guide]] deprecates asking users for secret API keys and routes migration to Stripe Apps or Connect. The guide identifies restricted API keys and OAuth 2.0 as Stripe Apps authentication options.

- [[source-stripe-connect-supported-embedded-components-app-install#November 2026 Connect embedded app install]] — Embedded app-install surface, permissions and app lifecycle scope.

- [[source-stripe-connect-supported-embedded-components-app-viewport#November 2026 Connect embedded app viewport]] — Embedded app viewport, stated permission and installed app surface.

- [[source-stripe-custom-objects#November 2026 Stripe custom objects overview]] — Custom object preview scope, schemas, records and related operations.

- [[source-stripe-custom-objects-apps-and-workflows#November 2026 Stripe custom objects in apps and workflows]] — Custom object app distribution and workflow read and write scopes.

- [[source-stripe-custom-objects-dashboard#November 2026 Stripe custom objects in Dashboard]] — Custom object Dashboard management, record state and access.

- [[source-stripe-custom-objects-define#November 2026 defining Stripe custom objects]] — Custom object definition, field schemas and draft or published lifecycle.

- [[source-stripe-custom-objects-get-started#November 2026 Stripe custom objects getting started]] — Custom objects setup, installed app scope and first schema workflow.

- [[source-stripe-custom-objects-how-it-works#November 2026 Stripe custom object architecture and compatibility]] — Custom object definitions, record versions and consumer compatibility.

- [[source-stripe-custom-objects-limitations#November 2026 Stripe custom object limits and limitations]] — Custom object preview limits and supported application scope.

- [[source-stripe-custom-objects-records#November 2026 Stripe custom object records]] — Custom object records, operations and the record Create idempotency exception.

- [[source-stripe-custom-objects-search#November 2026 Stripe custom object Search v2]] — Custom object full-text and field search, cursors and index conditions.

- [[source-stripe-custom-objects-use-cases#November 2026 Stripe custom object use and distribution]] — Dated custom object deployment, distribution and use cases.

- [[source-stripe-custom-objects-versioning#November 2026 Stripe custom object schema versioning]] — Custom object schema versioning, readers and write constraints.

- [[source-stripe-extensions-custom-actions-build-with-remote-function#November 2026 Workflows custom actions with remote functions]] — November 2026 private-preview Workflows action setup, signed server endpoints and retry semantics.
- [[source-stripe-extensions-custom-actions-build-with-script#November 2026 Workflows custom actions with managed scripts]] — November 2026 managed TypeScript runtime, configuration, endpoint declarations and retry behavior.
- [[source-stripe-extensions-custom-actions-how-custom-actions-work#November 2026 Stripe Workflows custom action contract]] — November 2026 app permission, step input, form state, output filtering and runtime contract.
- [[source-stripe-extensions-how-extensions-work#November 2026 Stripe extension lifecycle and implementation]] — November 2026 extension points, App packaging, managed versus remote execution and lifecycle.
- [[source-stripe-extensions-invoke-endpoints#November 2026 endpoint invocation from Stripe scripts]] — November 2026 outbound endpoint manifests, managed HTTP retries, authorization and testing.
- [[source-stripe-extensions-manage-extension-lifecycle#November 2026 managing the Stripe extension lifecycle]] — November 2026 deprecation and archival schedules, fallback compatibility and reactivation.
- [[source-stripe-extensions-scripts-define-config-and-schemas#November 2026 extension configuration and action schemas]] — November 2026 activation config, Workflow step input and schema-filtered output.

- [[raw/stripe-extensibility-2026-11-07]] — Stripe extensibility overview and navigation.

- [[raw/stripe-extensions-extension-points-2026-11-07]] — Dated Stripe extension point registry.

- [[source-stripe-extensions-handle-errors#November 2026 handling Stripe extension errors]] — Extension error classification and retry behavior by implementation.

## Evidence Boundaries

- At `default-branch@696d0d9`, the Pizzazz Loyalty example stores the Members tab's tier filter in `?tier=...`, not in the URL path as in the August baseline. It reads the parameter with `useSearchParam("tier")` and removes it when the filter is cleared. See [[source-github-stripe-apps]].

- Permission names such as `checkout_session_write` and `payment_intent_write` describe manifest vocabulary; they do not establish a payment flow, merchant eligibility, or product availability.
- The retained Pizzazz Loyalty example uses local mock records, simulated network delays, and in-memory React Query mutations. It demonstrates Dashboard UI-extension patterns, not live Stripe API or Checkout behavior.
- The example manifest and retained standard JSON schema do not validate against each other literally: the example omits the schema-required `permissions`, uses `stripe.dashboard.fullpage` outside the retained viewport enum, and specifies a modal post-install action outside the retained standard schema alternatives. Treat the example as exact-commit repository evidence rather than a universal manifest template.
- The retained `.schema.yaml` file contains a distinct extension-manifest schema with `extensions`, interface IDs, permissions, and methods. It is not merely a YAML serialization of the standard app manifest.
- The repository-level changelog redirects to the independently versioned `@stripe/ui-extension-sdk` npm changelog. The repository commit is therefore tracked independently from SDK package releases.

## Related

- [[source-stripe-apps-embedded-apps-marketing-integrations]] — November 2026 embedded Mailchimp integration guide covering email automation, audience segmentation, Connect synchronization, billing and preview access requests.
- [[source-stripe-apps-enable-local-network-access]] — November 2026 Stripe Apps troubleshooting guide covering local asset downloads for Dashboard previews, browser permissions and macOS network access.
- [[source-stripe-apps-enable-sandbox-support]] — November 2026 public app guide to enabling general sandbox installs, configuring keys and webhooks, and testing before Marketplace review.
- [[source-stripe-apps-events]] — November 2026 Stripe Apps webhook guide covering environment-specific endpoint setup, event permissions, versioned install notifications and local CLI testing.
- [[source-stripe-apps-handling-modes]] — November 2026 Stripe Apps guide to installation environments, webhook routing by distribution, Marketplace sandbox trials and OAuth installation links.
- [[source-stripe-apps-how-stripe-apps-work]] — November 2026 Stripe Apps architecture guide covering installation-specific access, webhook delivery and permission enforcement.

> [!warning] Contradiction
> The guide required both app and user permissions for UI extension calls but did not clarify whether actions beyond the user’s permissions were limited to the backend. See [[source-stripe-apps-how-stripe-apps-work]].

- [[source-stripe-apps-install-links]] — November 2026 public app install links guide covering external testing, redirects, callback verification and connected-account requests.

> [!warning] Contradiction
> The guide used inconsistent redirect manifest field names and placed connected-account storage instructions immediately after a cancellation example that returned no account ID. See [[source-stripe-apps-install-links]].

- [[source-stripe-apps-migrate-connect-extension]] — November 2026 Connect extension migration guide covering account selection, permission replacement, Marketplace review and continued OAuth onboarding.
- [[source-stripe-apps-plugins-decide-migration]] — November 2026 plugin migration decision guide comparing Connect, Stripe Apps authentication methods and the limited manual restricted-key fallback.
- [[source-stripe-apps-plugins-oauth]] — November 2026 plugin migration guide covering public OAuth 2.0 apps, environment-specific installation, previous-key deletion and payment security.

> [!warning] Contradiction
> The OAuth plugin migration guide specified older Stripe CLI and Node.js minimums and a different app creation command from the app creation tutorial. The discrepancy remained unresolved. See [[source-stripe-apps-plugins-oauth]].

- [[source-stripe-apps-plugins-rak]] — November 2026 plugin migration guide covering restricted API key app setup, distribution-specific testing, existing-user migration and retirement of previous secret keys.
- [[source-stripe-apps-post-install-actions]] — November 2026 Stripe Apps guide to manifest-driven post-install actions, default destinations and full-page routing limits.
- [[source-stripe-apps-promote-app]] — November 2026 Marketplace app promotion guide covering post-review partner applications, Apps track benefits and badge usage requirements.
- [[source-stripe-apps-publish-app]] — November 2026 developer guide to public Marketplace submission, OAuth installation links, review credentials and publication after approval.

> [!warning] Contradiction
> The publication guide gave different key-feature image limits and inconsistent instructions about whether reviewer credentials could require multi-factor authentication. See [[source-stripe-apps-publish-app]].

- [[source-stripe-apps-reference-app-manifest]] — November 2026 Stripe Apps manifest reference covering v1 JSON, v2 YAML, migration, extension declarations, custom object versions and local overrides.

> [!warning] Contradiction
> The v1 CSP rules allowed only HTTPS, but the development example used HTTP localhost in `connect-src` without explaining an exception (L127, L409–413). See [[source-stripe-apps-reference-app-manifest]].

- [[source-stripe-apps-reference-cli]] — November 2026 Stripe Apps CLI reference covering plugin setup, full-page app creation, local Dashboard development, configuration and upload for review.
- [[source-stripe-apps-reference-permissions]] — November 2026 Stripe Apps permissions reference covering manifest and CLI management, object access, expansions and event subscriptions.

> [!warning] Contradiction
> The permissions table described read access for Account Links and Secrets despite listing only write permissions, and described write access for five resources with only read permissions listed. See [[source-stripe-apps-reference-permissions]].

- [[source-stripe-apps-review-requirements]] — November 2026 Marketplace review checklist covering upgrade continuity, full-page app UX, secret handling and data-use restrictions.
- [[source-stripe-apps-store-secrets]] — November 2026 Stripe Apps Secret Store guide covering prohibited data, permissions, scope limits, expiration and UI extension examples.

> [!warning] Contradiction
> The guide’s uploaded-app access statement at L23 conflicts with its own access restriction at L9 and the Secret Store family reference’s statement that other apps cannot view an app’s secrets. See [[source-stripe-apps-store-secrets]].

- [[source-stripe-apps-test-app]] — November 2026 guide to external testing for public Stripe Apps, covering account eligibility, installation links, version updates and ending a test.
- [[source-stripe-apps-upload-install-app]] — November 2026 developer guide to app uploads, account-specific sandbox testing, live installation and removal before Marketplace publication.
- [[source-stripe-apps-versions-and-releases]] — November 2026 Stripe Apps developer guide to sandbox version selection, live releases, Marketplace review and reauthorization.

- [[source-stripe-apps]] — November 2026 Stripe Apps overview covering developer use cases, private distribution, Marketplace publication and requests for private preview access.
- [[source-stripe-apps-analytics]] — November 2026 public app analytics guide covering marketplace reports, metric calculations, data freshness and installation tracking.
- [[source-stripe-apps-api-authentication]] — Stripe Apps authentication guide comparing platform keys, OAuth 2.0 and restricted API keys, with manifest settings and suggested use cases.
- [[source-stripe-apps-api-authentication-managed-api-keys]] — November 2026 Stripe Apps developer preview guide to managed API key approval, creation, token delivery and lifecycle events.
- [[source-stripe-apps-api-authentication-oauth]] — November 2026 Stripe Apps OAuth 2.0 guide covering installation, environment-specific code exchange and token rotation.

> [!warning] Contradiction
> The OAuth guide uses inconsistent redirect manifest field names and reverses the refresh exchange direction in its command introduction. See [[source-stripe-apps-api-authentication-oauth]].

- [[source-stripe-apps-api-authentication-rak]] — November 2026 Stripe Apps guide to restricted API key authentication, installation, distribution-specific sandbox testing and key recovery.
- [[source-stripe-apps-build-backend]] — November 2026 self-hosted backend guide covering signed UI requests, account-scoped API calls and webhook delivery by app distribution and install mode.
- [[source-stripe-apps-create-app]] — November 2026 getting-started tutorial for creating and locally previewing a Customer details UI extension, with toolchain requirements and Marketplace publication restrictions.
- [[source-stripe-apps-distribution-options]] — November 2026 Stripe Apps distribution guide covering Marketplace publication, team-only sharing, account limits and naming restrictions.

> [!warning] Contradiction
> The public manifest example used `Example App` despite the naming restriction on “app”. The guide did not clarify capitalization or explain the discrepancy. See [[source-stripe-apps-distribution-options]].

- [[source-stripe-apps-embedded-apps]] — November 2026 private-preview integration guide for Connect app installation, viewport OAuth and transaction synchronization by charge type.

> [!warning] Contradiction
> The guide leaves the `fees_values` USD conversion and the discrepancy between `product_name` and `platform_product_name` unresolved. See [[source-stripe-apps-embedded-apps]].

- [[source-stripe-apps-embedded-apps-accounting-integrations]] — November 2026 embedded accounting integrations guide covering QuickBooks Sync by Acodei and Xero synchronization, Connect flows, billing and preview access.

- Company: [[stripe]]
- Source: [[source-github-stripe-apps]]
- History: [[changelog-github-stripe-apps]]
