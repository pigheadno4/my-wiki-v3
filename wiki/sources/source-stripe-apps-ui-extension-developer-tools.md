---
title: "Stripe — UI extension developer tools"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/ui-extension-developer-tools"
raw_files:
  - "stripe-stripe-apps-ui-extension-developer-tools-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 guide described the TypeScript, ESLint and Jest tooling bundled with Stripe CLI-generated UI extensions and an optional migration for apps created with `stripe apps` CLI versions before 1.3.0.

## Key takeaways and detail locators

- The guide documented `yarn tsc`, `yarn lint` and `yarn test`. The root `tsconfig.json`, `package.json`’s `eslintConfig` and the root `jest.config.js` extended defaults from `@stripe/ui-extension-tools`. Developers could customize or replace those defaults. The Jest harness supported unit tests for React components and utility functions (L11–47).
- Stripe recommended keeping `ui-extensions.d.ts` because it enabled image imports and indicated which image types the CLI could process (L23).
- Apps created with CLI 1.3.0, released August 16, 2022, or later used the simplified configuration. Updating `@stripe/ui-extension-tools` in `package.json` let developers update types, lint rules and test configuration together (L49–51).
- For older apps, the optional migration began at the app root with `yarn remove react @types/jest @typescript-eslint/eslint-plugin @typescript-eslint/parser eslint eslint-plugin-react eslint-plugin-react-hooks jest jest-transform-stub ts-jest ts-node typescript`, followed by `yarn add --dev @stripe/ui-extension-tools` (L53–64).
- In `package.json`, the guide added `eslintConfig` extending `./node_modules/@stripe/ui-extension-tools/eslintrc.ui-extension.js` and a `lint` script running `eslint --ext ts,tsx src`, retaining the `test` script running `jest` (L65–79).
- The migration deleted `jest.config.ts`, `.eslintrc.json` and `images.d.ts`, then replaced the contents of `tsconfig.json` with an extension of `@stripe/ui-extension-tools/tsconfig.ui-extension` (L80–84). It created two root files. `jest.config.js` imported and re-exported the settings from `@stripe/ui-extension-tools/jest.config.ui-extension`, and `ui-extensions.d.ts` referenced the types from `@stripe/ui-extension-tools` (L85–98).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-ui-extension-developer-tools-2026-11-07|stripe-apps/ui-extension-developer-tools · 2026-11-07]]
