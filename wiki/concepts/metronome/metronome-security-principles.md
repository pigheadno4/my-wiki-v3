---
title: "Metronome Security Principles"
type: concept
category: framework
tags: [metronome, security, zero-trust, least-privilege]
---

## Definition

Metronome describes its security practices through three platform principles: least privilege, zero-trust architecture, and avoiding access based on long-lived credentials or static configuration.

## Access model

Access is denied until explicitly granted and can be controlled at field level. Metronome says this applies to both human and system actors so they receive only the data and capabilities required for their task.

## Authenticated service communication

Metronome exposes a bearer-authenticated `GET /v1/services` registry for security allowlisting and firewall configuration. A successful response requires a `services` array; each item requires string `name`, enum `usage` (`makes_connections_from` or `accepts_connections_at`), and string-array `ips`. The page says new IPs typically appear 30 days or more before first use, but it defines neither the IP-string notation nor polling, freshness, removal, failure-recovery, protocol, port, environment, or directional-perspective semantics. Registry membership is not documented as message authentication or as a replacement for webhook signature verification.

Communication between systems, or between an actor and a system, is authenticated. The documentation describes forwarding the same security token through downstream service calls so that each service can independently verify the request and grant the relevant access.

Metronome's operational allowlisting guide tells customers to poll `getServices`, apply returned IPs through their own security tooling, automate updates, test the configuration, and retain a change log. It warns that stale rules can deny access as IPs rotate, which establishes a fail-closed availability risk but not an updater algorithm: the guide supplies no polling interval, freshness marker, removal or overlap period, atomic-update or rollback procedure, or behavior for retrieval, parsing, or rule-deployment failures. It also does not map the registry's named services or `makes_connections_from` and `accepts_connections_at` labels to a particular firewall direction. The guide says new IPs appear at least 30 days before first use, whereas the endpoint reference says they typically appear 30 or more days before use; preserve this difference in guarantee strength and do not turn it into a universal notice or removal SLA. IP allowlisting remains an additional layer to use with controls such as SSO and scoped RBAC, not documented proof of request authenticity.

## Credential lifetime

Metronome says almost no part of its system depends on long-lived API keys or static security tokens. Its engineers mint credentials daily, those credentials last 12 hours, and long-lived AWS credentials are not stored on developer machines.

## Billing-provider credential submission boundary

The bearer-authenticated account-level setup endpoint accepts an open provider-specific configuration object. Its examples submit AWS role and external identifiers, Azure client and tenant IDs plus `raw_azure_client_secret`, and GCP provider ID plus `raw_gcp_workload_identity_federation_config`. The page does not specify caller role or token scope, credential creation and ownership, validation, storage encryption, redaction, rotation, independent update, deletion, forwarding to providers, or audit attribution. A separate listing source says sensitive configuration may be omitted from responses, but setup success returns only `delivery_method_id` and does not establish a credential-retrieval surface. [[source-metronome-api-reference-settings-set-up-account-level-billing-provider]]


### AWS Marketplace role delegation

The AWS guide has the seller create a cross-account role that allows `BatchMeterUsage`, `GetEntitlements`, `ListEntities`, and `DescribeEntity` on `Resource: "*"`; the trust setup uses Metronome's AWS account ID and generated external ID, and the role name must begin with `metronome-marketplace`. The role ARN is then saved in Metronome. The page does not define narrower resource scoping, validation, credential or external-ID rotation, independent update, rollback, deletion, or audit evidence. [[source-metronome-integrations-marketplace-integrations-aws]]

### GCP Marketplace workload-identity delegation

The GCP guide uses Workload Identity Federation so Metronome can access the merchant's marketplace project without stored long-lived tokens or keys. The merchant deploys the federation pool, AWS workload provider, and GCP service account, enables the named GCP APIs, grants procurement and Service Controller access, and submits the Provider ID plus federation configuration to Metronome. The guide does not define least-privilege role bindings, configuration custody, validation depth, rotation, revocation, access-loss recovery, audit evidence, or incident response. [[source-metronome-integrations-marketplace-integrations-gcp]]

## Customer API tokens

Metronome's public API uses bearer tokens created and archived through the dashboard. Tokens inherit the creating user's permissions by default and can be restricted by access level, environment, or endpoint through a Metronome representative. The full token is visible only at creation, the SDKs default to `METRONOME_BEARER_TOKEN`, and archiving a token cannot be undone.

API callers provide the bearer token through the `Authorization` header. Metronome says the descriptive token name is associated with API calls and can help track changes and requests in audit logs; permission adjustments for access-level, environment, or endpoint scopes are routed through the support portal. [[source-metronome-api-reference-authentication]]

The API quickstart corroborates the creation boundary: give the token a descriptive name and copy it to a secure location before completing the flow. Its setup examples accept a bearer token directly or use `METRONOME_BEARER_TOKEN`, but the quickstart adds no expiry, recovery, rotation, scope, or revocation policy.

> [!info] Credential-scope boundary
> The 12-hour lifetime above describes credentials minted by Metronome engineers. The API-authentication page does not state a lifetime or expiry policy for customer-created bearer tokens, so the two credential classes should not be treated as having the same lifecycle.

### Generated embedded-dashboard URL boundary

`POST /v1/dashboards/getEmbeddableUrl` is bearer-authenticated, but its result is a distinct customer-specific iframe URL that the page says contains authentication tokens and configuration parameters and is time-limited. The response does not expose a token separately or return an expiry timestamp, and the page does not say that the generated URL contains the caller bearer token or inherits its permission scope. It also defines no exact TTL, single-use or sharing rule, referrer or logging exposure control, allowed-origin or CSP behavior, cookie requirement, refresh, rotation, revocation, regeneration, invalidation after customer or contract changes, or post-expiry failure contract. Treat the generated URL as a separate credential-bearing artifact whose lifecycle is not established by the customer API-token guide. [[source-metronome-api-reference-customers-get-an-embeddable-customer-dashboard]]

## Role-based access control

Metronome separately documents SAML 2.0 SSO for team-member login, supporting both service-provider-initiated and identity-provider-initiated authentication. Identity-provider-side removal prevents subsequent login, but Metronome retains user metadata in Team Settings, including the role recorded at the user's last login. After attribute mapping and joint verification, an account switched to SSO no longer accepts its existing username-and-password logins. Although the page says Metronome handles user provisioning, it does not define SCIM, account-creation timing, profile-update behavior, record deletion, reactivation, active-session revocation, or fallback login.

Metronome documents three out-of-the-box display roles with source-scoped intended actors and permission boundaries. Administrator is described as ideal for project leads who need full functional access to oversee configuration, integrations with other systems, and administrative controls, and Administrators have full CRUD access to all Metronome components. Writer is described as ideal for working-team members responsible for configuring and maintaining Metronome, including integrations with other systems, and Writers have CRUD access except API-key creation and administrative settings such as data-export setup. Reader is described as ideal for non-acting working-team members who are not involved with configuration but need Metronome data or support its rollout, and Readers can view all components but cannot create, update, or delete. With SSO, the customer's identity provider maps users through a customer-named claim (`role` is recommended) whose documented values are `admin`, `writer`, `reader`, or a custom role created with the Metronome team; preserve those lowercase claim values as distinct from the Administrator, Writer, and Reader display names. A missing role is denied by default, although the customer can submit another default through the support portal; without SSO, users who have Metronome access receive full permissions. Custom roles are supported, but this page does not define their permission units or design lifecycle.

New API tokens can be assigned Administrator, Writer, or Reader at creation under **Developer > API tokens**; the token inherits the selected role's permissions, and the assigned role cannot later be changed. A custom role must first be created through the support portal. The authentication reference separately says tokens inherit the creating user's permissions by default and can be restricted by access level, environment, or endpoint through support. The sources do not define precedence or whether support-mediated scope changes affect an assigned immutable role, and the RBAC guide does not define enforcement or propagation timing. [[source-metronome-guides-platform-configuration-role-based-access-rbac]]

## Audit visibility and attribution

Metronome says its audit log tracks actions across the system, including app and API activity, and records the time, responsible user or API token, affected resource, action, and success outcome. Example entries also carry an audit-entry ID, actor details, resource type and ID, request ID, and status, and the guide links to `/auditLogs` for access. This supports monitoring and change attribution but does not establish retention, completeness, delivery order or latency, export, access permissions, immutability, tamper evidence, authorization of the recorded action, or the full endpoint schema. The two example timestamps use an impossible April 32 date and an extra colon-delimited time component, so they are not valid timestamp-format evidence.

Bearer-authenticated `GET /v1/auditLogs` retrieves account operations attributed to API, web-interface, or automated activity and supports inclusive `starting_on`, exclusive `ending_before`, paired resource-type and resource-ID filters, timestamp ordering, 1-100 result limits, and cursor polling. The narrative lists `next_page` among fields contained by AuditLog objects, but the OpenAPI-defined integration shape places required nullable `next_page` beside required `data` in the top-level HTTP 200 envelope. Each AuditLog requires only entry identity, timestamp, and request identity; actor, resource, action, outcome status, and description are optional. The endpoint presents cursor reuse as protection against missed logs, yet it defines no retention, historical-coverage, visibility-latency, backfill, cursor-lifetime, snapshot, duplicate/skip, immutability, deletion, export, or tamper-evidence guarantee. [[source-metronome-api-reference-security-get-audit-logs]]

## Production-environment checklist boundary

Metronome's go-live checklist recommends creating and securely storing a production API token, enabling IP allowlisting when required, and pointing API calls to `https://api.metronome.com`. It does not define token scope, expiry, rotation, storage controls, allowlist maintenance, or evidence sufficient to establish secure, auditable, or reconciled billing. [[source-metronome-guides-implement-metronome-production-checklist]]

## Sources

- [[source-metronome-guides-customers-billing-optimize-customer-experience-customer-dashboards-and-reporting]] - merchant-backend custody of customer-created API bearer tokens, prohibition on frontend API-token exposure, API-token permission boundary, and the separate customer-specific token-bearing iframe URL artifact

- [[source-metronome-api-reference-customers-get-an-embeddable-customer-dashboard]] - bearer-authenticated URL generation, credential-bearing iframe URL placement, and unspecified lifetime, permission inheritance, exposure, refresh, and revocation behavior
- [[source-metronome-guides-platform-configuration-audit-logs]] — cross-channel action attribution, outcome visibility, request correlation, and audit-evidence boundaries

- [[source-metronome-guides-platform-configuration-single-sign-on-sso]] - SAML 2.0 team login, identity-provider-controlled access removal, retained user metadata, and password-login cutover

- [[source-metronome-guides-platform-configuration-allowlist]] — polling and automation guidance, stale-allowlist access risk, notice-wording tension, and layered-security boundaries

- [[source-metronome-api-reference-security-get-services]] — bearer-authenticated service registry, directional usage labels, IP strings, and allowlisting boundaries

- [[source-metronome-guides-platform-configuration-security-principles]] — least privilege, zero trust, and short-lived credential principles
- [[source-metronome-api-reference-authentication]] — customer bearer-token creation, use, scoping, and archival
- [[source-metronome-api-reference-api-quickstart]] — first-connection token handling and SDK environment-variable setup
- [[source-metronome-guides-platform-configuration-role-based-access-rbac]] — built-in roles, SSO claims, default denial, and token role selection

- [[source-metronome-api-reference-settings-set-up-account-level-billing-provider]] — bearer-authenticated submission of provider identity and secret-bearing configuration with unspecified custody and rotation semantics


- [[source-metronome-integrations-marketplace-integrations-aws]] — cross-account AWS role permissions, account and external-ID trust, role-name constraint, and credential-lifecycle unknowns
- [[source-metronome-api-reference-security-get-audit-logs]] - account-wide audit retrieval, time and resource filters, continuous cursor polling, narrative-versus-OpenAPI next_page placement, attribution requiredness, status visibility, and completeness boundaries

## Related

- [[metronome]]
- [[metronome-webhooks]]

## December 2026 documentation

- [[source-metronome-guides-platform-configuration-role-based-access-rbac#December 29, 2026 · Role-based access control (RBAC)|Role-based access control (RBAC)]] — Metronome RBAC guide for built-in role permissions, Writer access to integration credentials, SSO defaults and API token role assignment
- [[source-metronome-guides-platform-configuration-single-sign-on-sso#December 29, 2026 · Single sign-on (SSO)|Single sign-on (SSO)]] — Metronome SAML 2.0 team login guide covering initiation choices, domain enforcement and external user access

- [[source-metronome-api-reference-authentication#December 29, 2026 · API Authentication|API Authentication]] — Metronome API Authentication guide for bearer tokens, Stripe secret keys, first-request account creation and production access
