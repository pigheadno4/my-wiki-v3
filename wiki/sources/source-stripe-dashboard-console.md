---
title: "Stripe Dashboard Console"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/dashboard/console"
raw_files:
  - "stripe-dashboard-console-2026-12-29.md"
  - "stripe-dashboard-console-2026-11-07.md"
tags: [stripe, dashboard, console, connect, private-preview]
---

## December 29, 2026 · Stripe Console

Users with eligible Stripe accounts can sign in to the Dashboard and open Console in public preview to query Stripe data, investigate possible causes and act on results.

Console retains business context and supports reusable skills while keeping each conversation’s context separate. Users can retry failed payments, issue refunds, create coupons, adjust subscriptions and draft customer communications. Always review and verify responses because the third-party-supported generative AI can make mistakes.

On November 7, 2026, the guide described a private preview and instructed readers to submit an email address to join the waitlist (lines 11–23). On December 29, 2026, it described a public preview for eligible Stripe accounts and directed users to sign in to the Dashboard and open Console (lines 11–13). The response verification warning, capabilities and use cases remained unchanged (November 7, lines 25–106 and December 29, lines 15–96).

Evidence — [[raw/stripe-dashboard-console-2026-12-29|Stripe Console, December 29]] · Access Console, lines 11–13. How Console works and What Console can do, lines 15–41. General and Connect platform examples, lines 43–96.

Related — [[stripe]] · [[stripe-dashboard]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe Dashboard Console

The November 7 [[stripe|Stripe]] guide describes Console as a conversational Dashboard interface for querying Stripe data, managing customers and acting on results. It was in private preview at capture. The email waitlist and its submission example document how to request access. [Overview and waitlist](../../raw/stripe-dashboard-console-2026-11-07.md#L5-L23)

### Business context and conversation behavior

Console applies user-defined business terms and thresholds to later work, retains corrections and refinements from conversations, and can save repeatable processes as reusable skills. A new conversation has its own context, while past conversations are available in the sidebar. Use `/feedback` within a conversation to give response feedback. The guide says Console uses third-party-supported generative AI and asks users to review and verify responses. [Context and feedback](../../raw/stripe-dashboard-console-2026-11-07.md#L25-L43)

### Queries, diagnostics and actions

The guide describes structured Stripe-data answers, charts and lists of possible causes for diagnostic questions. It lists retrying failed payments, issuing refunds, creating coupons, adjusting subscriptions and drafting communications as actions. Its scenarios illustrate investigating changes in revenue and churn, charting MRR, and finding Connect accounts with negative margins. The Connect KYC examples give recommendations about sharing previously collected business information through the Accounts API and clarifying customer-facing verification steps. These scenarios illustrate workflows and provide no observed account results, permissions or approval behavior. [Capabilities and scenarios](../../raw/stripe-dashboard-console-2026-11-07.md#L45-L106)

## Related Pages

- [[source-stripe-dashboard-basics#November 2026 Stripe Web Dashboard basics]]
- [[source-stripe-agents-plugin#Related Pages]] — separate external-agent route.
- [[source-stripe-connect-dashboard-grow-your-connect-business#Recommendations]] — separate Connect Growth Studio recommendations.

## Raw Sources

- [[raw/stripe-dashboard-console-2026-12-29|December 29, 2026 · Stripe Console]]

- [[raw/stripe-dashboard-console-2026-11-07|Stripe Dashboard Console private-preview guide]]
