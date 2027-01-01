---
title: "Stripe — Create claimable sandboxes for app-building platform users"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/sandboxes/claimable-sandboxes"
raw_files:
  - "stripe-sandboxes-claimable-sandboxes-2026-12-29.md"
  - "stripe-sandboxes-claimable-sandboxes-2026-11-07.md"
tags: [stripe, sandboxes]
---

## December 29, 2026 · Create claimable sandboxes for your app-building platform's users

App-building platforms can create a Stripe sandbox before its user selects an account, build the integration and send the user a hosted link to claim the sandbox into a new or existing live account. The December 29, 2026 guide describes automatic access setup after app upload, while launch still requires app review, approval and publication.

- Use an activated non-Connect live account that can publish a public Stripe App, Stripe CLI v1.52.0 or later, Apps CLI plugin v1.19.0 or later and secure server-side storage. Authenticate creation with the managed app sandbox’s secret key. Save returned plaintext tokens immediately. LLM agents acting for users must use MCP tools with the MCP key, which expires seven days after claim. Deterministic platform code must use Stripe Apps authentication within manifest permissions. The generated application uses the publishable and secret keys. (L23–31, L41–66, L77–85, L293–301)
- Stripe permanently deletes sandboxes unclaimed after 60 days and emails a reminder seven days beforehand. For expired or invalid onboarding links, the required public `refresh_url` must let the server renew the link and redirect the user. Links last seven days and renewal is limited to `unclaimed` or `claimed`. The optional public `return_url` follows a successful claim. (L149–151, L305, L313–323)

On November 7, 2026, Stripe described a private preview closed to new users, required a discretionary access grant after upload and illustrated `2026-04-22.preview` with `app_channel` and flat key strings (L11, L83, L95–119, L143–149). On December 29, 2026, the guide describes automatic setup after upload, illustrates `2026-11-18.endive` with `channel` and nested tokens, and adds creation limits and guidance for tracking authorization after installation (L77, L125–153, L177–209, L469–487, L534–555). Both captures require review and publication before launch and cap testing at 25 live mode installations (November L378–392, December L447–465). The revised instructions do not establish live availability or individual eligibility.

Evidence — [[raw/stripe-sandboxes-claimable-sandboxes-2026-12-29|Create claimable sandboxes for your app-building platform's users, December 29]] · December 29, 2026 L93–118 for existing app review and testing, L120–209 for creation, L228–289 for supported countries, L325–335 and L380–404 for claim and installation states, L447–487 for launch and limits, L489–555 for event destinations and revocation.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how app-building and coding platforms could create anonymous sandboxes for users to claim into new or existing Stripe accounts. The feature was in private preview, closed to new users and unavailable on Connect platforms. The guide directed developers creating a sandbox for their own integration to the Stripe CLI instead.

## Key takeaways and detail locators

- The platform had to create a Stripe App with a v2 manifest, upload it through its live account, wait for Stripe to grant feature access and configure an external testing channel. The guide specified Stripe CLI v1.52.0 or later and Apps CLI plugin v1.19.0 or later. The manifest required public distribution, platform API access, sandbox installation support and `event_read`. Stripe advised requesting only necessary permissions. (L25–67, L83–89)
- Upload created a managed app sandbox. Its secret key authenticated platform creation requests. The guide instructed platforms to keep that key in a server-side environment variable or secrets manager, never embed secrets in code and avoid using the live account key for creation. Stripe preinstalled the app in each new user sandbox. (L69–75, L93, L238–247)
- The example used `POST /v2/core/claimable_sandboxes` with `Stripe-Version: 2026-04-22.preview`. The JSON body selected `app_channel: testing`, requested an MCP key with `enable_mcp_access: true` and supplied the required `onboarding_link_details` hash with `refresh_url`. (L95–120)
- The guide listed these creation countries for `prefill.country` — AE, AR, AT, AU, BE, BG, BR, CA, CH, CI, CR, CY, CZ, DE, DK, DO, EE, ES, FI, FR, GB, GI, GR, GT, HK, HR, HU, ID, IE, IN, IT, JP, KR, LI, LT, LU, LV, MT, MX, MY, NL, NO, NZ, PE, PH, PL, PT, RO, RS, SE, SG, SI, SK, SN, TH, TT, US and UY. (L155–218)
- Stripe permanently deleted unclaimed sandboxes after 60 days and emailed `prefill.email` seven days before deletion. Top-level `expires_at` gave the sandbox deadline. The onboarding link had a separate seven-day lifetime in `onboarding_link_details.expires_at`. If a user opened an expired link, Stripe redirected them to `refresh_url`, where the platform server had to renew the link and redirect the user to the new URL. Renewal was limited to `unclaimed` or `claimed` objects and granted another seven days. (L220–224, L257–261)
- Platforms had to save the user sandbox keys at creation because later retrieval omitted them. LLM agents acting for users had to use MCP tools with the MCP key, which expired seven days after the claim. Deterministic platform code had to use Stripe Apps authentication within manifest permissions. The returned publishable and secret keys were for the generated user application. (L226–236)
- The platform had to provide the onboarding URL. It opened the next required Dashboard step for claiming, account onboarding or live app installation. A claim triggered `v2.core.claimable_sandbox.claimed` and populated `owner_details`. In the new-account example, `owner_details.app_install_status` began at `pending_onboarding`. The user had to submit the account application before going live. Successful submission triggered `v2.core.claimable_sandbox.updated` with `pending_install`. (L249–269, L300–316)
- Installation on the live owner account triggered another update with `installed` and populated `owner_details.account`. The claimable object's `live` status marked the end of its lifecycle and did not establish payment execution. App permissions governed access to both accounts, with the platform's live account connected to the live owner and its managed app sandbox connected to the user sandbox. (L328–332, L363–376)
- Before launch, platforms had to submit the app for review, publish it after approval and switch creation requests to `app_channel: public`. Review materials included credentials for a platform test account with the integration enabled, sufficient credits if applicable and a prompt to trigger the flow. The testing channel allowed at most 25 live mode installations and was for testing only, including testing new versions before review and publication. (L378–401)

## Related

- [[stripe]]
- [[stripe-sandboxes]]

## Raw Sources

- [[raw/stripe-sandboxes-claimable-sandboxes-2026-12-29|December 29, 2026 · Create claimable sandboxes for your app-building platform's users]]

- [[raw/stripe-sandboxes-claimable-sandboxes-2026-11-07|sandboxes/claimable-sandboxes · 2026-11-07]]
