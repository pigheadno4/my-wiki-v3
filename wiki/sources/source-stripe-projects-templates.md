---
title: "Stripe — Create a build template"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/projects/templates"
raw_files:
  - "stripe-projects-templates-2026-11-07.md"
tags: [stripe, projects]
---

## Overview

The November 7, 2026 guide described how contributors could create, test and publish starter apps for the Stripe Projects template registry and how developers could select and build them with `stripe projects build`.

## Key takeaways and detail locators

- Contributors maintained the app in their own public GitHub repository and submitted a YAML manifest through a registry pull request. Each published variant pointed to a specific commit SHA. Contributors controlled updates by changing `ref`. (L17–19, L98–100, L206–215)
- Templates had to run locally with one command after setup, use at least one Stripe Projects service and use every service declared in the manifest. Apps were to read the environment variables supplied by those services and document any additional variables in `.env.example`. (L102, L283–289)
- The registry parser required guided category and framework identifiers, template and variant identifiers, `default`, a variant description, name, description, owner, repository, pinned reference and service list. The CLI identified variants from manifest fields rather than filenames. `default: true` sorted first, with ties ordered alphabetically by variant name. (L122, L227–244)
- Developers could search directly or use guided recommendations based on app category, framework and expected traffic. The picker grouped variants by `template`. Unrecognized categories appeared under “Something else.” The displayed SaaS stacks were examples. (L30–34, L65–92, L221–225)
- Local testing with `--template-manifest` could precede publication of the repository or a registry pull request. Only that local development mode allowed an empty `ref`. To preview guided selection, contributors could set `STRIPE_PROJECTS_REGISTRY_PATH` to a registry checkout directory containing their manifest. `--template` bypassed the picker and accepted a template or full variant ID. (L183–204, L293–296)
- The CLI copied the pinned files, ran the install command, set up the workspace, provisioned declared services and printed configured next steps. The install command defaulted to `npm install`. Some providers needed a plan to avoid prompts. Optional `tier_plans` mapped traffic tiers to provider plans for each service. (L21–28, L253–256, L258–281, L297)
- If a provider failed after the files were copied, the CLI still created the project. Developers could add or repair services afterward. (L298)

## Related

- [[stripe]]
- [[stripe-projects]]

## Raw Sources

- [[raw/stripe-projects-templates-2026-11-07|projects/templates · 2026-11-07]]
