---
title: "Stripe — Getting started with Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/create-app"
raw_files:
  - "stripe-stripe-apps-create-app-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 tutorial showed how to generate a “Hello, world!” Stripe app, preview its TypeScript and React UI extension on the Dashboard’s Customer details page, and test local edits and error handling.

## Key takeaways and detail locators

- The guide required the same Stripe account in the Dashboard and CLI, Stripe CLI 1.52.0 or later, Node.js 22 or later, and pnpm. It recommended an Active LTS release of Node.js. The Apps plugin required version 1.19.0 or later and the Generate plugin required 0.11.5 or later. Generate installed automatically on first use and created the project, while Apps handled development, preview and upload (L27–50, L69–105).
- Marketplace publication required an activated account with a verified email address and business details. Connect platform accounts could not publish on the Marketplace (L52–55).
- The separate prerequisites for extension authors included an account with extensions private-preview access and pnpm 10, with version 11 unsupported. Stripe recommended a sandbox for first-time setup. The email example requested preview access and did not establish approval (L57–67, L191–201).
- The sample used `stripe generate app helloworld`. Its app ID had to be globally unique, and the display name could change later. The guide specified React 17 only and called for compatible dependencies (L107–119, L138).
- The directory table listed `yarn.lock` despite the pnpm setup instructions. It identified `src/views/App.tsx` as the Customer details view, while the editing exercise named `Home.tsx`. The guide did not reconcile either discrepancy (L43–50, L121–130, L174–176).
- The tutorial started the local server with `stripe apps start`, opened the browser with Enter and enabled Dashboard preview with Continue. It directed readers to enable local network access before viewing the app and described Safari as unsupported for the Dashboard (L140–168).
- With the Dashboard open and the server running, saving a title edit showed the update. Removing `>` from the `</ContextView>` closing tag intentionally triggered an error. The guide identified the Dashboard, browser developer tools and Stripe CLI as places to resolve it, and Ctrl+C stopped the server (L170–181).
- The guide linked existing Connect extension developers to the Stripe Apps migration guide and listed follow-up guides for UI extensions, server-side logic and distribution (L23–25, L185–189).

> [!warning] Contradiction
> The November 7 [[source-stripe-apps-plugins-oauth|OAuth]] and [[source-stripe-apps-plugins-rak|restricted API key]] migration guides specified lower Stripe CLI and Node.js minimums and used a different app creation command. The guides did not explain whether the setup requirements differed by workflow.

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-create-app-2026-11-07|stripe-apps/create-app · 2026-11-07]]

## Related raw API references

- [[raw/stripe-stripe-apps-sample-apps-2026-11-07|stripe-apps/sample-apps · 2026-11-07]] — Stripe Apps full-page Dashboard example with client-side routing, tables, editing drawers, tabs, settings and a home overview drawer.
