<!-- Source URL: https://docs.stripe.com/stripe-apps/api-authentication/oauth -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# OAuth 2.0

Use the industry standard OAuth 2.0 to authenticate requests to the Stripe API on behalf of your users.

A user authenticating with OAuth follows these steps.

1. On your site, the user clicks a link that redirects them to Stripe.
2. On Stripe, the user selects the appropriate account and accepts permissions for installing the app.
3. After the app is installed, authentication is complete and the user is redirected to a defined URI.
![Installing an app with OAuth](https://b.stripecdn.com/docs-statics-srv/assets/oauth-user-journey.0fd6041638a1cbb305dc88690354a462.png)

## Develop your app

1. [Create your Stripe App](https://docs.stripe.com/stripe-apps/create-app.md#create-app) by running `stripe apps create <app-name>` in the CLI.

2. Edit the following fields in the [app manifest](https://docs.stripe.com/stripe-apps/reference/app-manifest.md):

   - Set `stripe_api_access_type` to `oauth`.
   - Set `distribution_type` to `public`.
   - Set your `allowed_redirect_uris`. These are the URLs that users are redirected to after installing your app using OAuth. The first one in the list is used as the default redirect.

   Your app manifest should look like this:

   ```json
   {
     "id": "com.example.my-app",
     "version": "0.0.1",
     "name": "Your Stripe App",
     "icon": "./[YOUR_APP]_icon_32.png",
     "permissions": [
       // Your app permissions here
     ],
     "stripe_api_access_type": "oauth",
     "distribution_type": "public",
     "allowed_redirect_uris": [
       // Your redirect URIs here
     ]
   }
   ```

3. Add all the [permissions](https://docs.stripe.com/stripe-apps/reference/permissions.md) that your app requires.

4. *(Optional)* Add [UI extensions](https://docs.stripe.com/stripe-apps/build-ui.md) to your app. We recommend adding a [settings view](https://docs.stripe.com/stripe-apps/app-settings.md) to allow your users to configure settings or to link to your app’s documentation.

5. [Upload](https://docs.stripe.com/stripe-apps/upload-install-app.md) your app to Stripe.

   ```bash
   stripe apps upload
   ```

## Test your app

1. Navigate to your app’s details page.
2. Open the **External test** tab and click **Get started** to set up an [external test](https://docs.stripe.com/stripe-apps/test-app.md).
3. Access the authorize links in the **Test OAuth** section. You can use this link to test with different accounts.

## Create your OAuth install link

From your webpage, redirect to your OAuth install link with the following parameters: `https://marketplace.stripe.com/oauth/v2/authorize?client_id=${clientId}&redirect_uri=${redirectUrl}&state=${state}`.

For external testing, use the link for the environment where testers will install your app. You can find the available links in the **External test** tab.
![The location of test OAuth links within the Stripe Dashboard](https://b.stripecdn.com/docs-statics-srv/assets/test-oauth-links.caccc199c651d4f1fa4d5dc398a2ccba.png)

> To prevent CSRF attacks, add the recommended `state` parameter and pass along a unique token as the value. We include the `state` you provide when redirecting users to your site. Your site can confirm that the `state` parameter hasn’t been modified. See [URL parameters](https://docs.stripe.com/stripe-apps/api-authentication/oauth.md#url-parameters) for more information.

## Publish your app

[Submit your app for review](https://docs.stripe.com/stripe-apps/publish-app.md#submit-app-for-review) when you’re ready to publish it to the Stripe App Marketplace

When submitting an OAuth app for review, you need to provide the Marketplace install URL. This URL must link to a page that can initiate the onboarding and installation process with clear instructions using OAuth install links from the previous step.

Make sure the install URL you provide to App Review uses the public OAuth links from the **Settings** tab. This link isn’t the same as the link from the **External test** tab.
![The location of public OAuth links within the Stripe Dashboard](https://b.stripecdn.com/docs-statics-srv/assets/public-oauth-links.510f38d240869e2ebf88ad5ee3b97625.png)

> The public OAuth install links don’t work until the app is published. However, our app review team can install and test your app through this link.

## Install your app and authorize

1. In your browser, open your OAuth install link. You can adjust the query parameters to change the redirect URL to one supported by the app.
2. View and accept the permissions to install the app. When the installation is complete, the user is redirected to the first callback URL you’ve defined in the app manifest, unless you’ve specified a [URL parameter](https://docs.stripe.com/stripe-apps/api-authentication/oauth.md#url-parameters).

## Exchange the authorization code for an access token

Your callback URL receives an OAuth [authorization code](https://datatracker.ietf.org/doc/html/rfc6749#section-1.3.1) parameter that your back end needs to exchange for an API access token and the refresh token. This authorization code is one-time use only and valid only for 5 minutes, in which your back end needs to exchange the code for the access token. Below is the command that your backend code needs to implement using an OAuth [client library](https://oauth.net/code/).

```bash
curl -X POST https://api.stripe.com/v1/oauth/token \
  -u sk_live_***: \
  -d code=ac_*** \
  -d grant_type=authorization_code
```

When exchanging the authorization code for an access token, use the corresponding app developer API key:

| Link | API Key |
| --- | --- |
| Live mode link | Your app developer account’s live-mode API key |
| Test mode link | Your app developer account’s test mode API key |
| Sandbox link | Your app’s [managed sandbox](https://docs.stripe.com/stripe-apps/enable-sandbox-support.md#managed-sandbox) API key |

To enable this, pass the relevant link type within the `state` parameter.

Use your secret API key or a [restricted API key](https://docs.stripe.com/keys/restricted-api-keys.md). Stripe recommends using a restricted API key to limit permissions. If you use a restricted API key, grant it **Write** permission for the **Connect OAuth** resource. Without that permission, the request fails with an `invalid_client` error.

Here’s an example response for the above `curl` command.

```json
{
  "access_token": "{{ ACCESS_TOKEN }}",
  "livemode": true,
  "refresh_token": "{{ REFRESH_TOKEN }}",
  "scope": "stripe_apps",
  "stripe_publishable_key": "pk_live_***",
  "stripe_user_id": "acct_***",
  "token_type": "bearer"
}
```

## Refresh your access token

Access tokens expire in 1 hour, and refresh tokens expire after 1 year. Refresh tokens are also rolled on every exchange, so the expiration time for the new refresh tokens is always a year from the date that it was generated or rolled. If you exchange a refresh token for an access token within one year, you should never hit the refresh token expiration date.

Here is the equivalent `curl` command to exchange the access token for a refresh token using your secret key:

```bash
curl -X POST https://api.stripe.com/v1/oauth/token \
  -u sk_live_***: \
  -d refresh_token={{ REFRESH_TOKEN }} \
  -d grant_type=refresh_token
```

Here’s an example response.

```json
{
  "access_token": "{{ ACCESS_TOKEN }}",
  "livemode": true,
  "refresh_token": "{{ REFRESH_TOKEN }}",
  "scope": "stripe_apps",
  "stripe_publishable_key": "pk_live_***",
  "stripe_user_id": "acct_***",
  "token_type": "bearer"
}
```

You’ll get a new refresh token and the previous refresh token expires. You must securely store the refresh token in your back end and use the refresh token to obtain a fresh access token anytime you want to access the Stripe API on behalf of the Stripe User.

> If you receive a permissions error when refreshing an access token, check that you’re authenticating the request with your secret API key or a restricted API key with **Write** permission for the **Connect OAuth** resource. Don’t use an access token or refresh token to authenticate the request.

You can verify the access token by making a request to the Stripe API. For example:

```curl
curl https://api.stripe.com/v1/customers \
  -u "{{ ACCESS_TOKEN }}:"
```

## Optional: Customize links with URL parameters

You can change the behavior of the app installation by including additional URL parameters in the install link.

| Parameter |  | Description |
| --- | --- | --- |
| `redirect_uri` |  | The URL that users are redirected to after installing your app. If provided, this must exactly match one of the comma-separated `redirect_uris` values in your [app manifest](https://docs.stripe.com/stripe-apps/reference/app-manifest.md). To protect yourself from certain man-in-the-middle attacks, the live mode `redirect_uri` must use a secure HTTPS connection. |
| `state` | (Recommended) | An arbitrary string value we pass back to you, which is recommended for CSRF protection. |

### Prevent CSRF attacks with the state parameter 

To prevent cross-site request forgery (CSRF) attacks, you can use the `state` parameter. This parameter accepts any string value and returns it unmodified upon redirecting the installer back to your application or platform. To use this parameter, pass a unique and non-guessable value when you initiate an install using an install link. Save the value to use it for verification later.

> Don’t include sensitive parameters in the state field.
