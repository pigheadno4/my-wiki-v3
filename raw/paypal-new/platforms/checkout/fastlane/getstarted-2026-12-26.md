<!-- Source URL: https://developer.paypal.com/platforms/checkout/fastlane/getstarted.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Get started with Fastlane
description: Learn how Fastlane works and its guest and member flows, then set
  up your REST app, API credentials, and development environment.
---

# Get started with Fastlane (/platforms/checkout/fastlane/getstarted)



Set up your sandbox account and development environment before you integrate Fastlane.

## How Fastlane works [#how-fastlane-works]

Fastlane is PayPal's quick guest checkout solution. It securely saves and retrieves payment and shipping information for Fastlane members. Fastlane members enter their email and receive prefilled checkout forms.

## Consumer benefits [#consumer-benefits]

* Members can enter their email address and receive prefilled checkout forms.
* Members can securely check out with their email address at any site that integrates Fastlane.
* No password required. Members get a one-time confirmation code after entering their email address.

## Checkout flow overview [#checkout-flow-overview]

1. The guest enters the checkout page and PayPal sends an email form.
2. The guest enters their email and sends it to PayPal. PayPal determines if the email is registered for Fastlane.
3. If the email is registered, the guest receives a one-time password. After entering the password, the guest receives auto-filled checkout details.
4. If the email isn't registered, the guest receives payment detail forms to fill out. After they fill out the forms, they can opt to save the information with their email address. The next time the guest enters their email, they receive auto-filled checkout details.

<img src="https://www.paypalobjects.com/devdoc/fastlane_pp_integration_flow.png" alt="Sequence diagram: a buyer enters an email at checkout, PayPal looks for a Fastlane profile, and guests or members pay through the merchant server." />

## User flows [#user-flows]

After a buyer signs up for Fastlane, they enter their email to get the member flow at any site with a Fastlane integration.

## Guest sign-up [#guest-sign-up]

1. The guest bypasses signed-in checkout and PayPal checkout.
2. The guest is prompted to enter their email address.
3. The guest enters payment methods and shipping info to associate with the email.
4. The guest completes checkout and becomes a Fastlane member.

<img src="https://www.paypalobjects.com/devdoc/fl-guest-flow.png" alt="Four phone screens show guest sign-up: a cart, an email field, a payment form with a save-to-Fastlane option, and an order confirmation." />

## Members get prefilled info [#members-get-prefilled-info]

1. The member bypasses signed-in checkout and PayPal checkout.
2. The member enters their email and receives a one-time confirmation code.
3. The member enters their email and sends it to PayPal. PayPal determines if the email is registered for Fastlane.
4. Fastlane returns prefilled payment and shipping info.
5. The member completes checkout.

<img src="https://www.paypalobjects.com/devdoc/fl-member-flow.png" alt="Four phone screens show the Fastlane member flow: a shopping cart, a one-time code prompt, a prefilled payment summary, and an order confirmation." />

## Set up your REST app [#set-up-your-rest-app]

This integration requires a sandbox business account. PayPal sets up the sandbox account for Fastlane automatically in most cases. To confirm:

* Log into the [Developer Dashboard](/dashboard/applications/sandbox/) and select **Apps & Credentials**.
* In **REST API apps**, select or create an app. If you create an app, select **Type** > **Partner**.
* Go to **Features** > **Accept Payments**.
* Check if Fastlane and Vault are enabled. If not, select the **Fastlane** and **Vault** checkboxes and select **Save Changes**.

If you have an existing REST app and you don't see the option to enable Fastlane or Vault, contact your PayPal account representative.

## Get API credentials [#get-api-credentials]

* From your developer dashboard, select **Testing Tools** > **Sandbox Accounts**.
* Under **Account Name*&#x2A;, find the business sandbox account you want to test with. Select the three dots (&#x2A;*⋮**) > **View/Edit Account** > **API Credentials**.
* Under **REST API apps**, select the name of the app you're using.
* The client ID and client secret are at the top. Save these credentials. You need them for the API requests and in the client-side integration script.

For more information on creating and managing sandbox accounts, see [Sandbox accounts](/sandbox-testing/overview).

After you test your Fastlane integration in the sandbox, you can [go live](/platforms/checkout/fastlane/integrate/#link-golive).

## Set up your development environment [#set-up-your-development-environment]

Add PayPal to your Content Security Policy and initialize the SDK from your server.

### Modify your Content Security Policy [#modify-your-content-security-policy]

Content Security Policy (CSP) is a web browser feature that helps prevent cross-site scripting and other attacks. CSP restricts the sources used to load resources on your page. This gives you better control over potentially malicious code.

Include the following directives in your policy:

```javascript lineNumbers
connect-src: https://*.paypal.com https://*.paypalobjects.com https://*.braintreegateway.com https://*.braintree-api.com
font-src: https://*.paypalobjects.com
frame-src: https://*.paypalobjects.com
img-src: https://*.paypalobjects.com
script-src: https://*.paypal.com https://*.paypalobjects.com https://*.braintreegateway.com
style-src: unsafe-inline
```

### Set up your server [#set-up-your-server]

To initialize the PayPal JS SDK and Fastlane components, generate a client token with a server-side call, and then pass the token to the SDK.

#### cURL

```bash lineNumbers
curl -s -X POST "https://api-m.sandbox.paypal.com/v1/oauth2/token" \
 -u CLIENT_ID:CLIENT_SECRET \
 -H "Content-Type: application/x-www-form-urlencoded" \
 -H "PayPal-Auth-Assertion: AUTH-ASSERTION-CODE" \
 -d "grant_type=client_credentials" \
 -d "response_type=client_token" \
 -d "intent=sdk_init" \
 -d "domains[]=example.com,example2.com"
```

#### Java

```java lineNumbers
@Service
public class TokenService {

    private final Dotenv dotenv;

    private final String PAYPAL_API_BASE_URL;
    private final String PAYPAL_CLIENT_ID;
    private final String PAYPAL_CLIENT_SECRET;
    private final String PAYPAL_MERCHANT_ID;
    private final String DOMAINS;

    public TokenService() {
        this.dotenv = Dotenv.load();

        this.PAYPAL_API_BASE_URL = this.dotenv.get("PAYPAL_API_BASE_URL", "https://api-m.sandbox.paypal.com");
        this.PAYPAL_CLIENT_ID = this.dotenv.get("PAYPAL_CLIENT_ID");
        this.PAYPAL_CLIENT_SECRET = this.dotenv.get("PAYPAL_CLIENT_SECRET");
        this.PAYPAL_MERCHANT_ID = this.dotenv.get("PAYPAL_MERCHANT_ID");
        this.DOMAINS = this.dotenv.get("DOMAINS");
    }

    public String get(Boolean isClientToken) {
        String auth = PAYPAL_CLIENT_ID + ":" + PAYPAL_CLIENT_SECRET;
        String apiKey = new String(Base64.getEncoder().encode(auth.getBytes()));

        RestClient client = RestClient
                .builder()
                .baseUrl(PAYPAL_API_BASE_URL)
                .defaultHeaders(
                        httpHeaders -> {
                            httpHeaders.add("Authorization", "Basic " + apiKey);
                            Boolean hasMerchantId = PAYPAL_MERCHANT_ID != null && !PAYPAL_MERCHANT_ID.isEmpty();
                            if (hasMerchantId) {
                                httpHeaders.add("PayPal-Auth-Assertion", getAuthAssertionToken(PAYPAL_CLIENT_ID, PAYPAL_MERCHANT_ID));
                            }
                            if (!isClientToken && hasMerchantId) {
                                httpHeaders.add("PayPal-Partner-Attribution-ID", PAYPAL_MERCHANT_ID);
                            }
                        })
                .build();

        UriComponentsBuilder bodyUriBuilder = UriComponentsBuilder
                .newInstance()
                .queryParam("grant_type", "client_credentials");

        if (isClientToken) {
            bodyUriBuilder
                    .queryParam("response_type", "client_token")
                    .queryParam("intent", "sdk_init")
                    .queryParam("domains[]", DOMAINS);
        }
        String bodyUri = bodyUriBuilder
                .buildAndExpand()
                .toUriString()
                .substring(1);

        ResponseEntity<Map> result = client
                .post()
                .uri("/v1/oauth2/token")
                .contentType(MediaType.APPLICATION_FORM_URLENCODED)
                .body(bodyUri)
                .retrieve()
                .toEntity(Map.class);

        String accessToken = (String) result.getBody().get("access_token");

        return accessToken;
    }

    private String getAuthAssertionToken(String clientId, String merchantId) {
        try {
            HashMap<String, String> header = new HashMap<>();
            header.put("alg", "none");

            HashMap<String, String> body = new HashMap<>();
            body.put("iss", clientId);
            body.put("payer_id", merchantId);

            String signature = "";

            ObjectMapper mapper = new ObjectMapper();
            String headerJson;
            String bodyJson;
            headerJson = mapper.writeValueAsString(header);
            bodyJson = mapper.writeValueAsString(body);

            String headerEncoded = Base64.getEncoder().encodeToString(headerJson.getBytes(StandardCharsets.UTF_8));
            String bodyEncoded = Base64.getEncoder().encodeToString(bodyJson.getBytes(StandardCharsets.UTF_8));
            String signatureEncoded = Base64.getEncoder().encodeToString(signature.getBytes(StandardCharsets.UTF_8));

            String result = headerEncoded + "." + bodyEncoded + ".";

            if (!signature.isEmpty()) {
                result += signatureEncoded;
            }

            return result;
        } catch (JsonProcessingException e) {
            return "";
        }
    }
}
```

#### .NET

```csharp lineNumbers
private string GenerateAuthAssertionToken(string clientId, string merchantId)
{
    var header = new { alg = "none" };
    var body = new { iss = clientId, payer_id = merchantId };
    var signature = "";

    var headerEncoded = Convert.ToBase64String(Encoding.UTF8.GetBytes(JsonSerializer.Serialize(header)));
    var bodyEncoded = Convert.ToBase64String(Encoding.UTF8.GetBytes(JsonSerializer.Serialize(body)));
    var jwtParts = new[] { headerEncoded, bodyEncoded, signature };

    var authAssertion = string.Join('.', jwtParts);
 return authAssertion;
}

var auth = Convert.ToBase64String(Encoding.UTF8.GetBytes($"{_paypalClientId}:{_paypalClientSecret}"));
var request = new HttpRequestMessage(HttpMethod.Post, $"{_paypalApiBaseUrl}/v1/oauth2/token");
request.Headers.Authorization = new AuthenticationHeaderValue("Basic", auth);
request.Content = new FormUrlEncodedContent(new[]
{
  new KeyValuePair<string, string>("grant_type", "client_credentials"),
  new KeyValuePair<string, string>("response_type", "client_token"),
  new KeyValuePair<string, string>("intent", "sdk_init"),
  new KeyValuePair<string, string>("domains[]", _domains)
});

if (!string.IsNullOrEmpty(_paypalMerchantId))
{
    var authAssertionToken = GenerateAuthAssertionToken(_paypalClientId, _paypalMerchantId);
    request.Headers.Add("PayPal-Auth-Assertion", authAssertionToken);
}

var response = await _httpClient.SendAsync(request);
response.EnsureSuccessStatusCode();
var content = await response.Content.ReadAsStringAsync();
var accessTokenResponse = JsonSerializer.Deserialize<AccessTokenResponse>(content);

return Ok(new
    {
        clientId = _paypalClientId,
        clientToken = accessTokenResponse?.access_token,
        paypalSdkBaseUrl = _paypalSdkBaseUrl
    });
```

#### Node.js

```javascript lineNumbers
function getAuthAssertionToken(clientId, merchantId) {
  const header = {
    alg: 'none',
  };
  const body = {
    iss: clientId,
    payer_id: merchantId,
  };
  const signature = '';
  const jwtParts = [header, body, signature];

  const authAssertion = jwtParts
    .map((part) => part && btoa(JSON.stringify(part)))
    .join('.');

  return authAssertion;
}

const url = 'https://api-m.sandbox.paypal.com/v1/oauth2/token';

 const headers = new Headers();
const auth = Buffer.from(
  `${PAYPAL_CLIENT_ID}:${PAYPAL_CLIENT_SECRET}`,
).toString('base64');
headers.append('Authorization', `Basic ${auth}`);
headers.append('Content-Type', 'application/x-www-form-urlencoded');
if (PAYPAL_MERCHANT_ID) {
  headers.append(
    'PayPal-Auth-Assertion',
    getAuthAssertionToken(PAYPAL_CLIENT_ID, PAYPAL_MERCHANT_ID),
  );
}

const searchParams = new URLSearchParams();
searchParams.append('grant_type', 'client_credentials');
searchParams.append('response_type', 'client_token');
searchParams.append('intent', 'sdk_init');
searchParams.append('domains[]', 'example.com');

const options = {
  method: 'POST',
  headers,
  body: searchParams,
};

const response = await fetch(url, options);
const data = await response.json();

return data.access_token;
```

#### Python

```python lineNumbers
def generate_auth_assertion_token(client_id, merchant_id):
    header = {
        'alg': 'none'
    }
    body = {
        'iss': client_id,
        'payer_id': merchant_id
    }
    signature = ''

    def encode_part(part):
        return base64.urlsafe_b64encode(json.dumps(part).encode()).decode().rstrip('=')

    jwt_parts = [header, body, signature]
    encoded_parts = [encode_part(part) if part else '' for part in jwt_parts]
    auth_assertion = '.'.join(encoded_parts)

    return auth_assertion

url = f"{PAYPAL_API_BASE_URL}/v1/oauth2/token"
auth = HTTPBasicAuth(PAYPAL_CLIENT_ID, PAYPAL_CLIENT_SECRET)
headers = {
    'Content-Type': 'application/x-www-form-urlencoded'
}

if PAYPAL_MERCHANT_ID:
    headers['PayPal-Auth-Assertion'] = generate_auth_assertion_token(PAYPAL_CLIENT_ID, PAYPAL_MERCHANT_ID)

data = {
    'grant_type': 'client_credentials',
    'response_type': 'client_token',
    'intent': 'sdk_init',
    'domains[]': DOMAINS
}

response = requests.post(url, headers=headers, data=data, auth=auth)
response.raise_for_status()
data = response.json()

return jsonify({
    'clientId': PAYPAL_CLIENT_ID,
    'clientToken': data['access_token'],
    'paypalSdkBaseUrl': PAYPAL_SDK_BASE_URL
})
```

### Modify the code [#modify-the-code]

Copy the sample code and make the following changes:

* Get your [client ID and secret from your Developer Dashboard](/api/rest/).
* Replace `CLIENT_ID` with your client ID.
* Replace `CLIENT_SECRET` with your client secret.
* Replace `example.com,example2.com` with your own domains. Provide the root domain name only.
  * No subdomains such as `sub.example.com`.
  * No wildcard characters such as `*.example.com`.
  * No protocols such as `http` or `https`.
* Change `AUTH-ASSERTION-CODE` to your [PayPal-Auth-Assertion](/api/rest/requests/#paypal-auth-assertion) token.

### Sample response [#sample-response]

```json lineNumbers
{
  "access_token" : "eyJraW...",
  "app_id": "APP-80W2...",
  "expires_in": 32400,
  "nonce": "2024-01...",
  "scope": "...",
  "token_type": "Bearer"
}
```

## Next steps [#next-steps]

Integrate Fastlane. If you have an existing integration, upgrade it to the Orders v2 API first.

> **Info:** [Integrate Fastlane](/platforms/checkout/fastlane/integrate/)
>
> Use the ready-made quickstart integration or customize form fields with the flexible integration.

> **Info:** [Upgrade to Fastlane](/v5/fastlane/upgrade)
>
> Upgrade existing PayPal and card integrations to use Fastlane.
