---
title: "Connect onboarding quickstart choices"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/onboarding/quickstart"
raw_files:
  - "stripe-connect-onboarding-quickstart-2026-12-29.md"
  - "stripe-connect-onboarding-quickstart-2026-11-07.md"
tags: [stripe, connect, onboarding, account-links, account-sessions]
---

## December 29, 2026 · Build a Connect integration

The December 29, 2026 Stripe Connect quickstart shows platforms how to create connected accounts and collect verification information through hosted Account Links, embedded Account Sessions or a platform-built API flow. Changing the guide’s selections leaves platform settings and the Stripe Dashboard unchanged.

- Create connected accounts on the server and optionally send account details you already have. The displayed v1 instructions require country up front for accounts without a Stripe-hosted Dashboard. The v2 instructions require `identity.country` up front (lines 3761–3783).
- One destination-charge variant and one variant that splits charges across connected accounts direct the platform to request `transfers` for those accounts. Both platform-liability branches call for acknowledging responsibility for negative balances before account creation, including when Stripe collects updated information (lines 3685–3713, 3733–3757).
- For hosted onboarding, set the platform’s business name, icon and brand color. Create an Account Link on the server for the connected account ID and redirect the user to it. Return confirms entry and exit only. Stripe redirects to the refresh URL if the link expires, has already been visited, the platform lacks account access or the account is rejected. The refresh handler creates a new Account Link and redirects the user to it (lines 3827–3859, 4075–4077).
- For embedded onboarding, create an Account Session through `v1/account_sessions` for the connected account, enable `account_onboarding` and return `client_secret` to the client. Initialize Connect.js with the publishable key and a function that obtains the session secret. Use `onExit` to advance the interface. Neither exit path establishes payment readiness (lines 3787–3823, 3839).
- For API onboarding, the platform collects and submits required verification information and handles updates when requirements change or become due. Business type illustrates an account update. Stripe recommends embedded onboarding for customization and cautions platforms about the operational demands of maintaining their own API flow (lines 3647–3649, 3863–3879).

> [!warning] Contradiction
> The Python project pins `stripe==17.2.0`, while the pip instructions specify `14.1.0` (lines 2041, 3542, 3954, 4298). The December Next.js v2 Account Link request still repeats `use_case.account_onboarding.configurations` for `recipient` and `merchant`. The initializer specifies `2026-12-16.endive` (lines 3025–3036, 3093–3098). The November wiki chapter records a separate changelog warning that v2 Account Link creation fails when this field is supplied on `2026-09-30.endive` or later. The December quickstart shows no successful response resolving that conflict. Account creation uses a separate `configuration` object (lines 2875–2915).

From November 7 to December 29, 2026, the Go import changed from v84 to v85 and dropped the separate `accountsession` import, aligning with the existing v85 module download. All three `go get` commands changed from `/v85.0.0` to `/v85@v85.0.0` (November lines 483–484, 3420, 3574, 3986, 4330 and December lines 483, 3420, 3574, 3986, 4330). Java v2 Account Update dropped the extra `setBusinessType` call while retaining the nested `setEntityType` call (November lines 825–834 and December lines 824–832). Both .NET Account Link branches added port `4242` to their local return and refresh URLs (November lines 1978–1979, 2019–2020 and December lines 1976–1977, 2017–2018). The plain JavaScript request to update an account through PHP gained a JSON content type and a body containing the connected account ID (November lines 2088–2091 and December lines 2086–2091). Three combined startup scripts switched from Yarn to `npm run` (both dates lines 2264, 2306, 3129). The Python project pin moved from `16.0.0` to `17.2.0` while pip stayed at `14.1.0` (November lines 2043, 3542 and December lines 2041, 3542). Both Next.js initializers moved from `2026-10-28.endive` to `2026-12-16.endive` without changing the v2 Account Link `configurations` properties (both dates lines 3025–3036, 3093–3098). The onboarding choices, responsibilities and exit instructions stayed the same (both dates lines 3615–3879). These edits establish no new API default, successful execution or change in account eligibility.

Evidence — [[raw/stripe-connect-onboarding-quickstart-2026-12-29|Build a Connect integration, December 29]] · December 29, 2026 lines 3615–3757 cover integration choices and liabilities, 3761–3783 account creation, 3787–3823 embedded onboarding, 3827–3859 hosted redirects, 3863–3879 API collection, 4075–4077 branding and 4543–4565 payment next steps.

Related — [[stripe]] · [[stripe-connect-onboarding]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect onboarding quickstart choices

The November 7, 2026 [[stripe|Stripe]] quickstart uses platform onboarding preferences to display setup for hosted, embedded or platform-built API onboarding. Changing the selections changes the example and leaves Dashboard settings as they were. The guide shows choices for Dashboard access, direct/destination/separate charges, fee collection, loss liability and requirements collection. Both platform-liability branches call for acknowledging that liability before creating accounts, including the branch where Stripe collects updated requirements. See [choices and responsibilities](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L3615-L3757).

### Create and prefill a connected account

Use the server-side Account Create operation for the selected API branch. Both branches allow prefilling verification, business profile and other details already collected by the platform. The displayed v1 branch directs platforms to specify country up front for accounts without a Stripe-hosted Dashboard. The displayed v2 branch names `identity.country` as upfront. See [account creation and country](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L3761-L3783). The separate [[source-stripe-connect-hosted-onboarding#Create and prefill|hosted v1 guide]] and [[source-stripe-connect-embedded-onboarding#November 2026 embedded Connect onboarding|embedded guide]] describe qualified country choice for no-Dashboard accounts when Stripe collects requirements.

### Stripe-hosted Account Links

Set the platform business name, icon and brand color in onboarding settings. Create the Account Link on the server for the connected account ID and redirect the account holder to its URL. The v1 example sets `type=account_onboarding` with `return_url` and `refresh_url`. The v2 example nests URL fields under `use_case.account_onboarding`. A return means the account holder entered and exited properly. Requirements and payment capability readiness remain separate checks. Stripe uses the refresh URL if the link has expired or already been visited, the platform cannot access the account, or the account was rejected. The refresh handler creates a new Account Link and redirects to it. See [branding](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L4075-L4077), [hosted lifecycle](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L3827-L3859) and [v1 and v2 request examples](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L2995-L3038).

> [!warning] Contradiction
> The captured [Next.js v2 Account Link request](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L3020-L3038) supplies `use_case.account_onboarding.configurations`, with `recipient` and `merchant` alternatives shown as duplicate properties. The separately shown [Next.js SDK initializer](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L3093-L3098) pins `2026-10-28.endive`. The separate [[source-stripe-api-v2-core-account-links-create#September 2026 Endive Account Link configurations removal|September Endive changelog]] says v2 Create requests that supply that Account Link field fail on `2026-09-30.endive` or later. The [Account Create `configuration` object](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L2875-L2915) is a separate input. The quickstart shows no observed v2 Account Link response or effective API version for the other samples.

### Embedded Account Session and platform-built API onboarding

For embedded onboarding, the server creates a `v1/account_sessions` session for the connected account, enables `account_onboarding`, and returns `client_secret` to the client. Initialize Connect.js with the publishable key and a callback that obtains that client secret, then mount `account-onboarding`. The quickstart uses `onExit` to advance the interface. That callback does not verify requirements or payment readiness. See [embedded client and server setup](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L3787-L3823).

In platform-built API onboarding, the platform collects required verification data, keeps it up to date as requirements change or become due, and posts updates to the connected Account. Changing business type is the sample input. See [API onboarding](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L3863-L3879) and [data collection responsibility](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L3641-L3649).

### Sample version boundaries

The flattened snippets show alternate dashboard and responsibility values together. The Go example imports `stripe-go/v84` while the setup steps name `v85`. The Python project sample pins `stripe==16.0.0` while separate pip installation prose specifies `14.1.0`. The capture does not establish compatibility, a successfully runnable combination, verified onboarding or charge eligibility. See [Node Account examples](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L146-L231), [Go imports](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L481-L488), [Go setup](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L3417-L3427), [Python dependencies](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L2034-L2045) and [Python installation](../../raw/stripe-connect-onboarding-quickstart-2026-11-07.md#L3533-L3547).

## Related Pages

- [[source-stripe-connect-hosted-onboarding#Secure redirects and status|Hosted onboarding redirects and status]]
- [[source-stripe-connect-embedded-onboarding#Session, status and authentication|Embedded onboarding session and status]]
- [[source-stripe-connect-api-onboarding#Create and collect requirements|Platform-built Accounts v1 onboarding]]

## Raw Sources

- [[raw/stripe-connect-onboarding-quickstart-2026-12-29|December 29, 2026 · Build a Connect integration]]

- [[raw/stripe-connect-onboarding-quickstart-2026-11-07|Connect onboarding quickstart (2026-11-07)]]
