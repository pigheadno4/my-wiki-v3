---
title: "Stripe — How UI extensions work"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/how-ui-extensions-work"
raw_files:
  - "stripe-stripe-apps-how-ui-extensions-work-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 guide described how Stripe Apps ran TypeScript and React views in a sandboxed iframe while the Dashboard rendered Stripe UI components and handled user input. It explained how that separation affected view lifetime, event handling, component props and third-party package compatibility.

## Key takeaways and detail locators

- Developers registered exported React views with viewports that determined where they appeared. `stripe apps add view` added the registration to the manifest. Extensions used Stripe’s UI toolkit and did not support arbitrary HTML. (L17–27, L36–59)
- One invisible iframe could serve multiple views. The Dashboard waited for initialization before requesting a view mount with its context. Closing the drawer or leaving a full-page app unmounted the view from both the DOM and the sandboxed React tree. The iframe could persist or terminate depending on resource usage. The Dashboard made only a best-effort attempt to let cleanup handlers run before termination. (L61–70)
- The Dashboard deserialized and evaluated the React tree before rendering it. Extension code could not access the rendered DOM, and UI components did not support `ref` props. The sandbox had a `null` origin, which affected same-origin APIs. `localStorage`, `indexedDB` and `BroadcastChannel` were unavailable. (L81–95)
- The guide identified React 17.0.2 as the Dashboard renderer at capture time. Specifying a React version in the app’s `package.json` affected only type checking and unit testing. (L97–99)
- Proxied input could make controlled fields lag, overwrite newly typed characters or move the cursor to the end. The guide recommended uncontrolled inputs and illustrated `defaultValue`. Asynchronous handlers ran after events had propagated, so apps could not stop bubbling. (L101–132, L138–140)
- Components imported from `@stripe/ui-extension-sdk/ui` accepted simple values, objects and arrays of simple types, proxied functions and React events. Passing `Map` or `Set` raised an error. Custom components could receive arbitrary values provided they did not forward unsupported values directly to SDK components. Proxied functions became asynchronous, making synchronous render functions unsupported. (L142–177)
- JSX in a non-`children` prop had to be a single node. A fragment could group multiple elements. `children` allowed multiple direct elements. Neither form supported arrays or objects containing JSX. (L195–239)
- The guide placed no restrictions on installing third-party npm packages, but sandbox compatibility varied. It illustrated `lodash` working without DOM access and `react-hook-form` failing because it relied on refs. (L241–292)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-how-ui-extensions-work-2026-11-07|stripe-apps/how-ui-extensions-work · 2026-11-07]]
