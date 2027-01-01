<!-- Source URL: https://docs.metronome.com/guides/platform-configuration/role-based-access-rbac.md -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: llms.txt,sitemap.xml -->

---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.metronome.com/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.metronome.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Role-based access control (RBAC)

Role-based access control (RBAC) policies define how users interact with Metronome, what they are allowed to see, and what changes they are allowed to make. This increases your control over the data a user can access and the actions they can take. Implementing RBAC minimizes the scope of security vulnerabilities and reduces human error.

> [!TIP]
>
> **CUSTOM ROLES**
>
> We also support custom roles, allowing you to tailor permissions to your needs.
>
> [Talk to an expert](https://metronome.com/talk-to-an-expert)

## Defined roles​

Metronome offers three out-of-the-box roles. Each role includes all access granted to the roles below it.

* **Administrator**\
  Ideal for project leads who need full functional access to oversee Metronome configuration and integration with other systems, along with administrative controls. Administrators have full CRUD (create, read, update, and delete) access to all components of the Metronome system.

* **Writer**\
  Ideal for members of the working team who are responsible for configuring and maintaining Metronome, including integrations with other systems. Writers have CRUD access to everything in Metronome except Metronome administrative settings, such as managing users, Metronome API tokens, outgoing webhooks, and data export.

  Writers can manage third-party integrations such as billing-provider and tax-provider settings. This access includes:

  * Creating, updating, and deleting billing-provider settings, and updating billing-provider configurations.
  * Setting billing-provider and tax-provider credentials, such as Stripe restricted keys and Anrok or Avalara credentials.
  * Setting the webhook secret Metronome uses to verify incoming Stripe webhooks.
  * Rotating Delta Stream signing secrets.

* **Reader**\
  Ideal for a non-acting member of the working team that is not involved with configuration, but needs access to Metronome data or is supporting the roll out of Metronome at your organization. Readers can view all components of the Metronome system, including settings and audit logs, but have no create, update, or delete access to any parts of the system.

## Set up RBAC​

RBAC policies are defined by your Identity Provider; you must set up [SSO](https://docs.metronome.com/guides/platform-configuration/single-sign-on-sso.md). If no SSO is configured, all users with access to Metronome have full access permissions.

To set up RBAC:

1. Set up [SSO](https://docs.metronome.com/guides/platform-configuration/single-sign-on-sso.md).

2. With your Identity Provider, create a new claim to specify user roles.\
   a. The claim can be called anything; we recommend `role`.\
   b. The values for this claim are: `admin`, `writer`, `reader`, or any custom roles you work with the Metronome team to create.

3. Submit the new claim name via the [Metronome support portal](https://app.metronome.com/support).

4. Let us know via the [Metronome support portal](https://app.metronome.com/support) which role users should default to if not specified. By default, any user with no specified role is denied access to Metronome.

## Assign a role to an API token

When creating a new API token in the Metronome UI, you can assign an RBAC role directly. The token will inherit the permissions of the selected role, scoping its access accordingly. Roles cannot be changed after a token is created.

To assign a role to an API token:

1. In the Metronome UI, navigate to **Developer > API tokens**.
2. Click **+ Add**.
3. Select a role to assign to the token (**Administrator**, **Writer**, or **Reader**).
4. Complete token creation.

> [!NOTE]
>
> To assign a custom role to an API token, contact us via the [Metronome support portal](https://app.metronome.com/support) to have the role created first.
