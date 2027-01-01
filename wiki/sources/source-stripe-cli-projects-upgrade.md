---
title: "Stripe — projects upgrade"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/projects/upgrade"
raw_files:
  - "stripe-cli-projects-upgrade-2026-12-29.md"
  - "stripe-cli-projects-upgrade-2026-11-07.md"
---

## December 29, 2026 · projects upgrade

The December 29, 2026 Stripe CLI reference directs users to identify a provisioned service by `<provider>/<service>` or resource name when running `stripe projects upgrade` to move it to a higher plan tier.

If billing is not set up, run `stripe projects billing add` first. The CLI prompts you to select a plan and confirm billing using the payment method on file (lines 7–11).

On November 7, 2026, the reference listed `<provider>/<service>`, resource ID or provider name and illustrated the provider name with `supabase` (lines 13–16, 26–29). On December 29, 2026, it retained `<provider>/<service>` and replaced the other two documented alternatives with resource name, illustrated by `primary-db` (lines 13–16, 26–29). Both captures retained the `vercel/project` example and the same billing instructions (lines 7–11, 20–23). The edit does not establish whether any CLI version rejects the earlier forms.

Evidence — [[raw/stripe-cli-projects-upgrade-2026-12-29|projects upgrade, December 29]] · `projects upgrade` lines 7–11, `Arguments` lines 13–16 and `Examples` lines 18–30

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-projects-upgrade-2026-12-29|December 29, 2026 · projects upgrade]]

- [[raw/stripe-cli-projects-upgrade-2026-11-07|Previous November 7 capture for comparison]]

