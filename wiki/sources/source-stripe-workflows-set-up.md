---
title: "Stripe — Set up workflows"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/workflows/set-up"
raw_files:
  - "stripe-workflows-set-up-2026-11-07.md"
tags: [stripe, workflows]
---

## Overview

The November 7, 2026 guide documented how to create, test, monitor and manage Stripe Workflows in the Dashboard, including event selection for Connect platforms, sandbox testing and webhook reporting of run outcomes.

## Key takeaways and detail locators

- Each workflow accepted one trigger, either a Stripe event, a recurring schedule or an on-demand start from the Dashboard or API. Event trigger conditions had to be true for the workflow to run. List conditions evaluated only the first 100 items. (L19–L28)
- Steps could be actions, conditions or loops. Dynamic values from an earlier step could become stale, while each action used the current version of the object. All required action fields had to be filled for the workflow to run. (L29–L33)
- Connect platforms could monitor events from their own platform account by default or from any of their connected accounts. A workflow could monitor only one of those sources. Platforms could separately configure individual actions to operate on the platform or connected account. (L35–L44)
- The guide recommended a sandbox and directed users to test the trigger, applicable conditions and sequential steps after saving and activating the workflow. Testing connected-account triggers required at least one connected account in the sandbox. Users had to create or simulate a matching event on that account and verify the triggering account in run history. Missing connected-account permissions could cause actions to fail. (L13–L15, L48–L54, L60–L70)
- Recent runs showed **Succeeded** or **Failed**. Workbench inspection covered trigger events and actions with accessible request logs. It excluded Workflows-specific steps such as email delivery, condition evaluation and branching. **Inspect resource** showed the triggering object as JSON. After correcting failed steps using their error messages, users were to start a new run to verify the fix. (L74–L98)
- Stripe documented `v2.extend.workflow_run.started`, `v2.extend.workflow_run.succeeded` and `v2.extend.workflow_run.failed` webhook events for all three trigger types. Success events omitted outputs because they could contain personally identifiable information. For failures, the pull model included `error_message` and `dashboard_url`, while the push model omitted error details because of the same privacy risk. (L103–L111)
- The guide specified a limit of 50 active workflows and a separate combined limit of 50 active and inactive workflows. At 50 total, users could not create another workflow. At 50 active, they had to deactivate one before activating another. Deactivation stopped responses to triggers and allowed later reactivation, but the inactive workflow still counted toward the combined limit. (L113–L122)
- Deletion permanently removed the workflow and its run details. The editor’s version dropdown let users view the complete configuration of previously activated versions. (L124–L144)

## Related

- [[stripe]]
- [[stripe-workflows]]

## Raw Sources

- [[raw/stripe-workflows-set-up-2026-11-07|workflows/set-up · 2026-11-07]]
