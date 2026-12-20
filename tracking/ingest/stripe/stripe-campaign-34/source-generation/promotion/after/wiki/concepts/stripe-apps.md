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

- Company: [[stripe]]
- Source: [[source-github-stripe-apps]]
- History: [[changelog-github-stripe-apps]]
