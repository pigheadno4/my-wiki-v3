---
title: "Stripe — Terminal quickstart for accepting in-person payments"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/quickstart"
raw_files:
  - "stripe-terminal-quickstart-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 quickstart demonstrated simulated in-person payments in a custom point-of-sale application using a server-driven integration or the JavaScript, iOS, Android and React Native SDKs. It covered reader setup, PaymentIntent processing, capture, error handling and seven backend languages. Simulation established no physical reader eligibility, firmware compatibility or live availability (L9–L11, L165–L222, L394–L439, L658–L699, L920–L961, L1181–L1234, L4203–L4275).

## Key takeaways and detail locators

- **Reader registration.** The guide required a Location at registration through the API or Dashboard. Server-driven examples used `simulated-t600`, `simulated-s700`, `simulated-s710`, `simulated-v660p` or `simulated-wpe` for the T600, S700, S710, V660p or WisePOS E respectively. The application retained the reader ID. Moving to physical hardware changed registration for server-driven integrations and discovery for SDK integrations (L9–L11, L165–L187, L1323–L1339).
- **Server-driven payments.** The server created a PaymentIntent, retained its ID and requested processing on the reader. A separate test-helper call simulated card presentment. A physical customer would insert or tap a card. The test examples used `4242424242424242` for success and `4000000000009995` for a decline (L189–L222, L1414–L1430).
- **Reader errors.** The Node.js example retried a timeout with the same reader and PaymentIntent for up to three total attempts. It returned an offline error pending power and internet checks, advised disabling the pay button while awaiting a busy reader, and retrieved the Intent on `intent_invalid_state` because processing or cancellation might already have occurred. The guide called for cashier-facing messages. A retry did not establish payment success (L207–L209, L1367–L1413).
- **Credentials.** The guide warned against submitting personally identifiable information with the public sample test key or putting any keys in code. It directed developers to authenticate the ConnectionToken endpoint, issue tokens only to trusted clients, use a Location ID to control reader access and scope Connect tokens to the relevant connected accounts. The JavaScript example prohibited caching or hardcoding the token because the SDK managed its lifecycle (L374–L376, L1236–L1240, L1340–L1346, L3252–L3261).
- **JavaScript.** The SDK script had to load directly from `https://js.stripe.com/terminal/v1/`. Bundling or self-hosting could break compatibility without warning. macOS required explicit browser access to local network devices. The client supplied token and disconnect callbacks, discovered and connected to a simulated reader, then used the server-created Intent’s client secret with `collectPaymentMethod` followed by `processPayment` (L370–L380, L386–L416, L3241–L3284).
- **iOS.** The guide specified iOS 16 or later, Swift Package Manager, location access and Bluetooth configuration. Its prose instructed developers to call `setTokenProvider` once before accessing `Terminal.shared`, while the Swift example used `Terminal.initWithTokenProvider`. The selected SDK version was undetermined (L595–L608, L614–L656, L3350–L3358).
- **Android.** The standard example used `stripeterminal` 6.0.0. Tap to Pay replaced it with matching `stripeterminal-taptopay` and `stripeterminal-core` 6.0.0 dependencies. The guide checked `ACCESS_FINE_LOCATION` and the permission result, and required an `Application` subclass to call `TerminalApplicationDelegate` from `onCreate`. The Tap to Pay example skipped initialization in its separate process (L855–L918, L3910–L3942, L3956–L3980).
- **Native payments.** The iOS and Android walkthroughs created the PaymentIntent through the SDK and used `processPaymentIntent` to collect and authorize. Simulated readers supplied a test card immediately. Physical readers waited for card presentation. Bluetooth examples recommended the simulator’s existing mock Location and allowed the previous or a newly chosen Location for a physical reader (L670–L686, L932–L948, L3378–L3389, L3983–L3995).
- **React Native.** The guide covered Android location checks and iOS location and Bluetooth settings. It required initialization inside a child of `StripeTerminalProvider`. Its walkthrough used a server-created Intent and separate collection and processing calls. The code example instead showed `processPaymentIntent` with a client secret and demonstrated simulated internet, Tap to Pay and Bluetooth discovery (L1131–L1179, L1197–L1221, L3215–L3240).
- **Capture.** The walkthroughs distinguished `requires_capture` after manual authorization from `succeeded` after automatic capture. For `requires_capture`, the application notified its backend to capture by Intent ID. For connected accounts, the guide instructed the integrator to inspect `application_fee_amount` on the PaymentIntent and adjust it if necessary before manual capture (L414–L426, L674–L686, L936–L948, L1209–L1221).
- **Backend examples.** The November Node.js sample said `allowed_payment_method_types` must include `card_present`. It set top-level `capture_method` to `automatic` and `payment_method_options.card_present.capture_method` to `manual_preferred`. Currency and the populated payment-method list remained undetermined. The guide also supplied Ruby, Python, PHP, .NET, Go and Java examples and local startup instructions (L1347–L1364, L1611–L1634, L1812–L1833, L1983–L1997, L2292–L2319, L2667–L2693, L2951–L2979, L4203–L4275).
- **Verifone availability.** The November capture listed P630 and UX700 as generally available in the US and V660p and M425 in public preview in the US and Canada. V660p, P630 and UX700 also had public previews in Belgium, Canada, Italy, the Netherlands, New Zealand, Norway, Poland, Spain and Sweden, and private previews in Ireland, the UK, France and Australia. Singapore’s private preview listed only V660p and P630. Ordering or joining a preview required [contacting Sales](https://stripe.com/contact/sales) (L13–L17).

> [!warning] Contradiction
> The earlier Terminal hardware table classified US P630 and UX700 as public previews and listed fewer preview markets. The November quickstart listed both as generally available and classified US V660p as public preview, conflicting with the November V660p setup guide’s general availability classification. US V660p status remains unresolved (L13–L17). The quickstart’s `allowed_payment_method_types` also differs from `payment_method_types` in the historical US S700 JavaScript/Node.js example and the Terminal concept. The captured examples do not establish which field a live API version accepts (L1347–L1364).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-quickstart-2026-11-07|terminal/quickstart · 2026-11-07]]
