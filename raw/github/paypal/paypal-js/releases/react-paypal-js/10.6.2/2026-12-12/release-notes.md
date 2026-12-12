### Patch Changes

- 905f432: Fix `usePayPalCreditSavePaymentSession` (and `PayPalCreditSavePaymentButton`) to call `sdkInstance.createPayPalCreditSavePaymentSession` instead of `createPayPalSavePaymentSession`.
- 8d424c0: Use `React.JSX.Element` instead of the global `JSX.Element` for component return types. `@types/react` 19 removed the global `JSX` namespace, so the published types failed with "Namespace 'global.JSX' has no exported member 'Element'" for projects type checking with `skipLibCheck: false`.
- Updated dependencies [4bb1a94]
  - @paypal/paypal-js@11.3.1