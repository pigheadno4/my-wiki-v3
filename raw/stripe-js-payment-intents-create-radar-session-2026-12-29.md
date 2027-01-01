<!-- Source URL: https://docs.stripe.com/js/payment_intents/create_radar_session -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Create a Radar session

`stripe.createRadarSession()`

To collect browser fraud signals without loading Stripe.js, use [Radar.js](https://docs.stripe.com/radar/radar-session.md). If your page already loads Stripe.js, use this method instead.

Use `stripe.createRadarSession()` to associate client browser information with a Radar Session ID. This ID can then be passed to Stripe when [creating charges and payment methods](https://docs.stripe.com/radar/radar-session.md) to associate client browser information with those charges and improve Radar's ability to identify fraud.

To create Radar Sessions without loading Stripe.js, load Radar.js and initialize it with your publishable key:

```html
<script src="https://js.stripe.com/endive/radar.js"></script>
<script>
  const radar = Radar('pk_test_TYooMQauvdEDq54NiTphI7jx');
  radar.createRadarSession().then(function(result) {
    if (result.error) {
      // Continue without a Radar Session ID.
      return;
    }
    // Send result.radarSession.id to your server.
  });
</script>
```

See the [server-side integration steps](https://docs.stripe.com/radar/radar-session.md#submit-payment-info). Load only one of Radar.js or Stripe.js on each page.

We've prefilled the example with a sample [test API key](https://docs.stripe.com/keys.md). Don’t submit any personally identifiable information in requests made with this key.
To create a Stripe object using your account, replace the sample API key with your actual API key or [sign in](https://docs.stripe.com/login.md?redirect=%2Fdocs%2Fjs%2Finitializing).

> Note that `stripe.createRadarSession` should be non-blocking. If you receive an error from this function, continue on with completing charges without passing through a Radar Session ID.

### Example

```title
Create a Radar Session
```
