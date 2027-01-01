---
title: "Stripe — Manage sandbox API keys and access"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/sandboxes/dashboard/manage-access"
raw_files:
  - "stripe-sandboxes-dashboard-manage-access-2026-11-07.md"
tags: [stripe, sandboxes]
---

## Overview

The November 7, 2026 Dashboard guide documented sandbox API key management, direct and inherited user access, revocation, and SAML-based SSO provisioning for account and organization sandboxes.

## Key takeaways and detail locators

- Stripe documented sandbox-specific API keys for authenticating requests. A missing key produced an invalid request error, while an incorrect or outdated key produced an authentication error. The Developer Dashboard within the sandbox supported revealing, revoking, and creating keys (L13–15).
- Direct sandbox roles could differ from roles in other sandboxes or the live account or organization. Organization sandbox access required a role in the live organization. All workspace sandboxes within an organization sandbox inherited its access level and could not change it independently (L19–31, L61–68).
- **Private**, the default for new sandboxes, inherited only live-account Admin, Super Admin, and Sandbox Administrator roles. Other users required invitations. **Developer** preserved those roles and granted Developers the Administrator role in the sandbox. Other team members required invitations. **All team members** extended inherited access to users with a live mode role except those whose only role was Sandbox User. A direct sandbox assignment could grant more permissions (L29–35, L48–55).
- A live-account Sandbox Administrator gained access to every sandbox linked to that account. A live-organization Sandbox Administrator gained access to every linked organization sandbox and every sandbox linked to the organization's live accounts. The role itself granted no live mode permissions (L39–46, L59–75, L123).
- Sandbox User allowed testing without access to live account or organization details. Users could create sandboxes and access or delete those they created. When a specific sandbox invitee lacked a live account or organization role, Stripe automatically assigned Sandbox User only if the inviter could add members to that account or organization (L79–97, L124).
- Direct access could be revoked through **Team and security** by selecting **Remove member** where the role was assigned. Revoking inherited access at the Developer or All team members level required revoking live-account access or changing the sandbox access level (L101–108).
- SSO required both a role in the live parent account or organization and a role granting sandbox access in the specific sandbox or live account. Developers could create and access their own sandboxes. Admin, Super Admin, and Sandbox Administrator could create, manage, and view all sandboxes under the account or organization (L112–124).
- The SAML examples used `Stripe-Role-acct_SANDBOX_ID` for an `analyst` assignment to one sandbox and `Stripe-Role-acct_LIVEMODE_ACCOUNT_ID` for `sandbox_user` or `sandbox_admin`. The latter two examples required no individual sandbox statements for access to self-created sandboxes or all sandboxes, respectively. Both showed how to combine a sandbox role with `analyst` for additional live permissions (L128–198).

## Related

- [[stripe]]
- [[stripe-sandboxes]]

## Raw Sources

- [[raw/stripe-sandboxes-dashboard-manage-access-2026-11-07|sandboxes/dashboard/manage-access · 2026-11-07]]
