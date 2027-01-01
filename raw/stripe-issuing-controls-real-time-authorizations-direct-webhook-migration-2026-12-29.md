<!-- Source URL: https://docs.stripe.com/issuing/controls/real-time-authorizations/direct-webhook-migration -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Migrate to direct webhook response

Learn how to migrate Issuing real-time authorizations from deprecated API calls to direct webhook responses.

Respond directly to an [issuing_authorization.request webhook](https://docs.stripe.com/issuing/controls/real-time-authorizations.md) with a real-time authorization decision instead of making an API call to the deprecated [approve](https://docs.stripe.com/api/issuing/authorizations/approve.md) and [decline](https://docs.stripe.com/api/issuing/authorizations/decline.md) endpoints during webhook processing. Responding directly to the webhook event simplifies real-time authorizations and removes an extra API call that can reduce your authorization rate because of timeouts.

If you’re building a new integration, [use direct webhook responses](https://docs.stripe.com/issuing/controls/real-time-authorizations.md). If you have an existing integration that uses the `/approve` and `/decline` API calls, migrate it to direct webhook responses.

> This guide only applies if you use the `/approve` and `/decline` endpoints for real-time authorizations.

## Legacy API call flow

Previously, you needed to make an API call to `/approve` or `/decline` to make a decision for an incoming authorization request before responding to the `issuing_authorization.request` webhook.

(See full diagram at https://docs.stripe.com/issuing/controls/real-time-authorizations/direct-webhook-migration)

```text
[Cardholder] -- Attempt purchase --> [Stripe]
[Stripe] -- POST issuing_authorization.request --> [User]
[User] -- Make decision --> [User]
[User] -- POST /approve --> [Stripe]
[Stripe] -- 200 Response to /approve --> [User]
[User] -- Close webhook request --> [User]
[User] -- 200 Response to issuing_authorization.request --> [Stripe]
[Stripe] -- Purchase approved --> [Cardholder]
```

## New direct webhook response flow

You can now respond directly to the `issuing_authorization.request` webhook with a decision in the response body, without needing to make a separate API call. After the decision, an `issuing_authorization.created` or `issuing_authorization.updated` webhook event is still sent.

Learn more about this API in the [real-time authorization documentation](https://docs.stripe.com/issuing/controls/real-time-authorizations.md), and build an integration with [our interactive guide](https://docs.stripe.com/issuing/controls/real-time-authorizations/quickstart.md).

(See full diagram at https://docs.stripe.com/issuing/controls/real-time-authorizations/direct-webhook-migration)

```text
[Cardholder] -- Attempt purchase --> [Stripe]
[Stripe] -- POST issuing_authorization.request --> [User]
[User] -- Make decision --> [User]
[User] -- 200 Response to issuing_authorization.request {approved: true} and Stripe-Version header set --> [Stripe]
[Stripe] -- Purchase approved --> [Cardholder]
```

You must respond with an HTTP status code of `200`, a `Stripe-Version` header set to a specific API version, and a Boolean of `approved` in the JSON body. The JSON body must correspond with the [specified API version](https://docs.stripe.com/api/versioning.md).

For controllable amount authorizations, [partial approvals](https://docs.stripe.com/issuing/purchases/authorizations.md?issuing-authorization-type=incremental_authorization#handling-other-authorizations) optionally include `amount`.

### Direct webhook Authorization API changes

For direct webhook response [Authorizations](https://docs.stripe.com/api/issuing/authorizations/object.md), we’ve made several additions:

- Added value `webhook_error` to [request_history.reason](https://docs.stripe.com/api/issuing/authorizations/object.md#issuing_authorization_object-request_history-reason). This value is present if the webhook response fails due to validation errors.
- New field `request_history.reason_message`, which includes a detailed error message if the `request_history.reason` is `webhook_error`.

## Migrate to direct response

You can try the direct webhook response in [sandboxes](https://docs.stripe.com/sandboxes.md). As a best practice, we recommend gradually shifting over from the legacy API call to responding directly to the webhook.

If you call an API method and include the direct webhook response body, the API method decision takes priority.

Here’s an example of what a migration to the direct webhook might look like in Ruby. For other languages, see [our interactive guide](https://docs.stripe.com/issuing/controls/real-time-authorizations/quickstart.md).

```ruby
# User's existing API call webhook handling code, using Sinatra.
# In this example, the synchronous webhook and normal webhook share an endpoint.
client = Stripe::StripeClient.new(ENV.fetch('STRIPE_API_KEY'))
post '/webhook' do
  payload = request.body.read
  sig_header = request.env['HTTP_STRIPE_SIGNATURE']
  begin
    event = Stripe::Webhook.construct_event(payload, sig_header, ENV.fetch('STRIPE_WEBHOOK_SECRET'))
  rescue JSON::ParserError, Stripe::SignatureVerificationError
    halt 400
  end

  if event['type'] == 'issuing_authorization.request'
    auth = event['data']['object']
    # Approve with legacy API call.
    client.v1.issuing.authorizations.approve(auth["id"])
    status 200
  elsif event['type'] == 'issuing_authorization.created'
    auth = event['data']['object']
    # If approved, will print "webhook_approved"
    puts "#{auth["request_history"][-1]["reason"]}"
    status 200
  end
end
```

After testing in a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes) environment, gradually shift traffic to the direct webhook response.

```ruby
# User's API call and direct response webhook handling code, using Sinatra.
# In this example, the synchronous webhook and normal webhook share an endpoint.
client = Stripe::StripeClient.new(ENV.fetch('STRIPE_API_KEY'))
post '/webhook' do
  payload = request.body.read
  sig_header = request.env['HTTP_STRIPE_SIGNATURE']
  begin
    event = Stripe::Webhook.construct_event(payload, sig_header, ENV.fetch('STRIPE_WEBHOOK_SECRET'))
  rescue JSON::ParserError, Stripe::SignatureVerificationError
    halt 400
  end

  if event['type'] == 'issuing_authorization.request'
    auth = event['data']['object']

    # Gradually shift traffic over from API approval to direct webhook response.
    if should_use_direct_webhook_response?(auth["id"])
      # Direct webhook response.

      body({
        # Required field, containing decision.
        "approved" => true,
      }.to_json)

      header({
        # Required in header. Versions can be found in https://stripe.com/docs/api/versioning
        "Stripe-Version" => "2023-08-16"
      })

      # Must respond with a 200.
      status 200
    else
      # Legacy API call. Plan to remove this after traffic is completely shifted.
      client.v1.issuing.authorizations.approve(auth["id"])
      status 200
    end
  elsif event['type'] == 'issuing_authorization.created'
    auth = event['data']['object']

    # If approved, will print "webhook_approved"
    puts "#{auth["request_history"][-1]["reason"]}"

    # Handle new reason value and field
    if auth["request_history"][-1]["reason"] == "webhook_error"
      puts "Direct webhook response decision failed: #{auth["request_history"][-1]["reason_message"]}"
    end
    status 200
  end
end
```
