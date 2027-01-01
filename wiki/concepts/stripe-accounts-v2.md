---
title: "Stripe Accounts v2"
type: concept
category: technology
tags: [stripe, accounts-v2, connect, api-v2]
---

## Express direct charges: conflicting agent guidance

> [!warning] Contradiction
> In [Stripe AI at `335fe82`](../sources/stripe/github/source-github-ai.md), the Connect specialist calls Express with Stripe-managed losses generally available for self-serve SaaS direct charges. The general guide still requires a full Dashboard and calls the Express combination an API rejection. The [Accounts v2 release note for `2026-11-18.endive`](https://docs.stripe.com/changelog/endive/2026-11-18/express-accounts-v2-stripe-owned-pricing-negative-balance-liability) supports the specialist's two pricing options: `losses_collector: "stripe"` with `fees_collector` set to `stripe` or `application`. Neither option extends to destination charges or separate charges and transfers. Check the platform's actual eligibility before recommending this setup.
>
> The December 29 [Create reference](https://docs.stripe.com/api/v2/core/accounts/create) still lists an Express error requiring both collectors to be `application`. The version-specific release note and the general error table do not establish how a given account will be validated.
