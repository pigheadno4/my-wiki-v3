<!-- Source URL: https://docs.stripe.com/stripe-apps/ui-extension-developer-tools -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# UI extension developer tools

Typecheck, lint, and test your code using bundled developer tools.

When you [create an app](https://docs.stripe.com/stripe-apps/create-app.md) using the Stripe CLI, the generated package includes development environment tooling with best practices built in to help you build a UI extension. This document details the tools that we include and how to modify them (if desired) to suit your app.

## Type checking 

Apps come with [Typescript](https://www.typescriptlang.org) support, and all of the supporting packages we ship have type definitions to aid development. Typescript warnings display in supported code editors automatically, but you can also check your code using the command line:

#### yarn

```bash
yarn tsc
```

Your app’s root directory has a `tsconfig.json` file that extends our recommended configuration in the `@stripe/ui-extension-tools` package. Most developers won’t need to modify this file, but advanced users can add their own properties or even remove the `extends` property and create their own Typescript configuration.

To enable image imports, we include a `ui-extensions.d.ts` type definition file that references type definitions from the `@stripe/ui-extension-tools` package. We don’t recommend removing this file because it’s a helpful indicator of what image types our CLI can process.

## Linting 

Linting (checking code for syntax and formatting errors) is an invaluable developer tool, and apps come with an [ESLint](https://eslint.org) configuration. We include best-practice linter rules and also Stripe-specific rules to prevent common mistakes. Linting warnings display in supported code editors automatically, but you can also check your code using the command line:

#### yarn

```bash
yarn lint
```

The ESLint configuration is in the `package.json` file in the `eslintConfig` property. It extends the configuration in the `@stripe/ui-extension-tools` package. Most developers won’t need to modify this configuration, but advanced users can add their own properties or even remove the `extends` property and create their own set of linting rules.

## Testing 

App developers can [write unit tests](https://docs.stripe.com/stripe-apps/ui-testing.md) for their React components and utility functions using the bundled test harness built with [Jest](https://jestjs.io). Run your tests on the command line:

#### yarn

```bash
yarn test
```

Your app’s root directory has a `jest.config.js` file that extends our recommended configuration in the `@stripe/ui-extension-tools` package. Most developers won’t need to modify this file, but advanced users can add their own properties or even remove the import and create their own configuration.

## Optional: Update older apps to use the ui-extension-tools package

Apps created with `stripe apps` CLI versions 1.3.0 (released August 16, 2022) and later have a simplified developer tooling configuration and allow developers to stay up to date with the latest Typescript types, linter rules, and testing configurations by updating the `@stripe/ui-extension-tools` in `package.json`. To update older apps to use the new package:

1. Remove the old dependencies. On the command line at the root directory of your app, run:
   #### yarn

   ```bash
   yarn remove react @types/jest @typescript-eslint/eslint-plugin @typescript-eslint/parser eslint eslint-plugin-react eslint-plugin-react-hooks jest jest-transform-stub ts-jest ts-node typescript
   ```
2. Add the new tools package. On the command line, run:
   #### yarn

   ```bash
   yarn add --dev @stripe/ui-extension-tools
   ```
3. Add the `eslintConfig` property to `package.json`:
   ```json
   "eslintConfig": {
     "extends": [
       "./node_modules/@stripe/ui-extension-tools/eslintrc.ui-extension.js"
     ]
   }
   ```
4. Add the `lint` command to the `scripts` section of `package.json` (leave `test` in):
   ```json
   "scripts": {
     "test": "jest",
     "lint": "eslint --ext ts,tsx src"
   },
   ```
5. Delete the `jest.config.ts`, `.eslintrc.json`, and `images.d.ts` files
6. Replace the contents of `tsconfig.json` with this code:
   ```json
   { "extends": "@stripe/ui-extension-tools/tsconfig.ui-extension" }
   ```
7. Create a new file in the root directory called `jest.config.js` with this code:
   ```javascript
   /* eslint-env node */
   /* eslint-disable @typescript-eslint/no-var-requires */
   const UIExtensionsConfig = require("@stripe/ui-extension-tools/jest.config.ui-extension");
   
   module.exports = {
     ...UIExtensionsConfig,
   };
   ```
8. Create a new file in the root directory called `ui-extensions.d.ts` with this code:
   ```
   /// <reference types="@stripe/ui-extension-tools" />
   ```

## See also

- [How UI extensions work](https://docs.stripe.com/stripe-apps/how-ui-extensions-work.md)
- [UI testing](https://docs.stripe.com/stripe-apps/ui-testing.md)
