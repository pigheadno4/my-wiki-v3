<!-- Source URL: https://docs.stripe.com/issuing/controls/real-time-authorizations/quickstart -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Set up and manage real-time authorizations

Learn how to set up and deploy a webhook to respond to Issuing authorizations.

# Real-time authorization endpoint builder 

Learn how to set up and deploy a webhook to respond to real-time Issuing authorizations.

1. Build the server

~~~
npm install
~~~

2. Run the server

~~~
npm start
~~~
1. Run the server

~~~
go run server.go
~~~
1. Build the server

~~~
pip3 install -r requirements.txt
~~~

2. Run the server

~~~
export FLASK_APP=server.py
python3 -m flask run --port=4242
~~~

1. Build the server

~~~
bundle install
~~~

2. Run the server

~~~
ruby server.rb -o 0.0.0.0
~~~

1. Build the server

~~~
composer install
~~~

2. Run the server

~~~
php -S 127.0.0.1:4242 --docroot=public
~~~
1. Build the server

~~~
dotnet restore
~~~

2. Run the server

~~~
dotnet run
~~~
1. Build the server

~~~
mvn package
~~~

2. Run the server

~~~
java -cp target/sample-jar-with-dependencies.jar com.stripe.sample.Server
~~~

~~~
stripe listen --all-snapshot --forward-to localhost:4242/webhook.php
~~~

~~~
stripe listen --all-snapshot --forward-to localhost:4242/webhook
~~~
### Install the Stripe Node library

Install the package and import it in your code. Alternatively, if you’re starting from scratch and need a `package.json` file, download the project files using the Download link in the code editor.

#### npm

Install the library:

```bash
npm install --save stripe
```

#### GitHub

Or download the stripe-node library source code directly [from GitHub](https://github.com/stripe/stripe-node).

Get your API key from the [Dashboard](https://dashboard.stripe.com/apikeys) under **Developers** > **API keys**.

### Install the Stripe Ruby library

Install the Stripe ruby gem and require it in your code. Alternatively, if you’re starting from scratch and need a Gemfile, download the project files using the link in the code editor.

#### Terminal

Install the gem:

```bash
gem install stripe
```

#### Bundler

Add this line to your Gemfile:

```bash
gem 'stripe'
```

#### GitHub

Or download the stripe-ruby gem source code directly [from GitHub](https://github.com/stripe/stripe-ruby).

Get your API key from the [Dashboard](https://dashboard.stripe.com/apikeys) under **Developers** > **API keys**.

### Install the Stripe Java library

Add the dependency to your build and import the library. Alternatively, if you’re starting from scratch and need a sample pom.xml file (for Maven), download the project files using the link in the code editor.

#### Maven

Add the following dependency to your POM and replace {VERSION} with the version number you want to use.

```bash
<dependency>\n<groupId>com.stripe</groupId>\n<artifactId>stripe-java</artifactId>\n<version>{VERSION}</version>\n</dependency>
```

#### Gradle

Add the dependency to your build.gradle file and replace {VERSION} with the version number you want to use.

```bash
implementation "com.stripe:stripe-java:{VERSION}"
```

#### GitHub

Download the JAR directly [from GitHub](https://github.com/stripe/stripe-java/releases/latest).

Get your API key from the [Dashboard](https://dashboard.stripe.com/apikeys) under **Developers** > **API keys**.

### Install the Stripe Python package

Install the Stripe package and import it in your code. Alternatively, if you’re starting from scratch and need a requirements.txt file, download the project files using the link in the code editor.

#### pip

Install the package through pip:

```bash
pip3 install stripe
```

#### GitHub

Download the stripe-python library source code directly [from GitHub](https://github.com/stripe/stripe-python).

Get your API key from the [Dashboard](https://dashboard.stripe.com/apikeys) under **Developers** > **API keys**.

### Install the Stripe PHP library

Install the library with composer and initialize with your secret API key. Alternatively, if you’re starting from scratch and need a `composer.json` file, download the files using the link in the code editor.

#### Composer

Install the library:

```bash
composer require stripe/stripe-php
```

#### GitHub

Or download the stripe-php library source code directly [from GitHub](https://github.com/stripe/stripe-php).

Get your API key from the [Dashboard](https://dashboard.stripe.com/apikeys) under **Developers** > **API keys**.

### Set up your server

Add the dependency to your build and import the library. Alternatively, if you’re starting from scratch and need a go.mod file, download the project files using the link in the code editor.

#### Go

Make sure to initialize with Go Modules:

```bash
go get -u github.com/stripe/stripe-go/v87
```

#### GitHub

Or download the stripe-go module source code directly [from GitHub](https://github.com/stripe/stripe-go).

Get your API key from the [Dashboard](https://dashboard.stripe.com/apikeys) under **Developers** > **API keys**.

### Install the Stripe.net library

Install the package with .NET or NuGet. Alternatively, if you’re starting from scratch, download the files which contains a configured .csproj file.

#### dotnet

Install the library:

```bash
dotnet add package Stripe.net
```

#### NuGet

Install the library:

```bash
Install-Package Stripe.net
```

#### GitHub

Or download the Stripe.net library source code directly [from GitHub](https://github.com/stripe/stripe-dotnet).

Get your API key from the [Dashboard](https://dashboard.stripe.com/apikeys) under **Developers** > **API keys**.

### Install the Stripe libraries

Install the packages and import them in your code. Alternatively, if you’re starting from scratch and need a `package.json` file, download the project files using the link in the code editor.

Install the libraries:

```bash
npm install --save stripe @stripe/stripe-js next
```

Get your API keys from the [Dashboard](https://dashboard.stripe.com/apikeys) under **Developers** > **API keys**.

### Configure your endpoint

Using the synchronous webhook, you can approve or decline authorization requests in real time.

You can configure your [webhook](https://docs.stripe.com/webhooks.md) endpoint in your [Issuing settings](https://dashboard.stripe.com/account/issuing). When a purchase attempt occurs, Stripe creates an `issuing_authorization.request` event and sends it to your configured endpoint for your approval.

### Read the event data

Stripe sends the event data in the request body. Each event is structured as an [Event object](https://docs.stripe.com/api/events.md) with a `type`, `id`, and related Stripe resource nested under `data`.

### Handle the event

As soon as you have the event object, check the [type](https://docs.stripe.com/api/events/types.md) and filter for `issuing_authorization.request`. This is the webhook event that Stripe sends when a card is used to make a purchase.

Write your business logic here to decide to approve or decline the authorization. For example, you can reject any authorization over a certain `amount`.

### Respond to the request

The `issuing_authorization.request` webhook is synchronous, which enables you to approve or decline authorization requests in real time. You can include your approval decision in the response body of the webhook request. To do so you must also specify the `Content-Type` header as `application/json`. See [responding directly to authorization requests](https://docs.stripe.com/issuing/controls/real-time-authorizations.md#authorization-handling) to learn more.

If Stripe doesn’t receive your approve or decline response or request within 2 seconds, the `Authorization` is automatically approved or declined based on your timeout settings.

### Run the server

If you enable signature verification, set the `STRIPE_WEBHOOK_SECRET` environment variable to your webhook signing secret. You can find this secret in the [Webhooks](https://dashboard.stripe.com/webhooks) tab in Workbench or in the CLI output when you run `stripe listen`.

Build and run your server to test the endpoint at `http://localhost:4242/webhook`.

```bash
ruby server.rb
```

### Run the server

If you enable signature verification, set the `STRIPE_WEBHOOK_SECRET` environment variable to your webhook signing secret. You can find this secret in the [Webhooks](https://dashboard.stripe.com/webhooks) tab in Workbench or in the CLI output when you run `stripe listen`.

Build and run your server to test the endpoint at `http://localhost:4242/webhook`.

```bash
npm start
```

### Run the server

If you enable signature verification, set the `STRIPE_WEBHOOK_SECRET` environment variable to your webhook signing secret. You can find this secret in the [Webhooks](https://dashboard.stripe.com/webhooks) tab in Workbench or in the CLI output when you run `stripe listen`.

Build and run your server to test the endpoint at `http://localhost:4242/webhook.php`.

```bash
php -S 127.0.0.1:4242 --docroot=public
```

### Run the server

If you enable signature verification, set the `STRIPE_WEBHOOK_SECRET` environment variable to your webhook signing secret. You can find this secret in the [Webhooks](https://dashboard.stripe.com/webhooks) tab in Workbench or in the CLI output when you run `stripe listen`.

Build and run your server to test the endpoint at `http://localhost:4242/webhook`.

```bash
python3 -m flask run --port=4242
```

### Run the server

If you enable signature verification, set the `STRIPE_WEBHOOK_SECRET` environment variable to your webhook signing secret. You can find this secret in the [Webhooks](https://dashboard.stripe.com/webhooks) tab in Workbench or in the CLI output when you run `stripe listen`.

Build and run your server to test the endpoint at `http://localhost:4242/webhook`.

```bash
go run server.go
```

### Run the server

If you enable signature verification, set the `STRIPE_WEBHOOK_SECRET` environment variable to your webhook signing secret. You can find this secret in the [Webhooks](https://dashboard.stripe.com/webhooks) tab in Workbench or in the CLI output when you run `stripe listen`.

Build and run your server to test the endpoint at `http://localhost:4242/webhook`.

```bash
dotnet run
```

### Run the server

If you enable signature verification, set the `STRIPE_WEBHOOK_SECRET` environment variable to your webhook signing secret. You can find this secret in the [Webhooks](https://dashboard.stripe.com/webhooks) tab in Workbench or in the CLI output when you run `stripe listen`.

Build and run your server to test the endpoint at http://localhost:4242/webhook.

```bash
java -cp target/sample-jar-with-dependencies.jar com.stripe.sample.Server
```

### Download the CLI

Use the Stripe CLI to test your webhook locally. [Download the CLI](https://github.com/stripe/stripe-cli) and log in with your Stripe account. Alternatively, use a service like ngrok to make your local endpoint publicly accessible.

```bash
stripe login
```

Requires [Stripe CLI](https://docs.stripe.com/cli/update) v1.51.0 or later.

### Forward events to your webhook

Set up [event forwarding](https://docs.stripe.com/webhooks.md#test-webhook) with the CLI to send all Stripe events in your sandbox to your local webhook endpoint.

```bash
stripe listen --all-snapshot --forward-to localhost:4242/webhook
```

### Forward events to your webhook

Set up [event forwarding](https://docs.stripe.com/webhooks.md#test-webhook) with the CLI to send all Stripe events in your sandbox to your local webhook endpoint.

```bash
stripe listen --all-snapshot --forward-to localhost:4242/webhook.php
```

### Simulate an authorization

Use the CLI to simulate the authorization request by sending a POST request to your webhook endpoint with a mocked Stripe event object.

```bash
stripe trigger issuing_authorization.request
```

## Congratulations!

You have a basic webhook endpoint ready to accept authorization requests from Stripe.

### Secure your webhook

Verify the source of a webhook request to prevent bad actors from sending fake payloads or injecting SQL that modify your back-end systems. Secure your webhook with a client signature to validate that Stripe generated a webhook request and that it didn’t come from a server acting like Stripe.

### Add the endpoint secret

Each webhook endpoint has a unique signing secret. Find the secret in the Dashboard or, if you’re testing locally with the Stripe CLI, from the CLI output with the command `stripe listen`.

### Verify the event

Use the Stripe library to verify and construct the event from Stripe. You need the endpoint secret, the request headers, and the raw request body to properly verify the event. Alternatively, you can [manually verify](https://docs.stripe.com/webhooks.md#verify-manually) the signature without having to use the Stripe library.

### Read the request signature

Each request from Stripe contains a `Stripe-Signature` header. Store a reference to this header value for later use.

### Verify the request

Use the Stripe library to verify that the request came from Stripe. Pass the raw request body, `Stripe-Signature` header, and endpoint secret to construct an [Event](https://docs.stripe.com/api/events/object.md).

### Handle errors

Checking for errors helps catch improperly configured webhooks or malformed requests from non-Stripe services. Common errors include using the wrong endpoint secret, passing a parsed representation (for example, JSON) of the request body, or reading the wrong request header.

### Test the endpoint

Test your secured endpoint by using the Stripe CLI, which sends the proper signature header in each test event. Otherwise use the webhooks view in the [Dashboard](https://dashboard.stripe.com/webhooks) to send one-off events.

require 'stripe'
\# This is a public sample test API key.
# Don't submit any personally identifiable information in requests made with this key.
# Sign in to see your own test API key embedded in code samples.
\# Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
client = Stripe::StripeClient.new('<<YOUR_SECRET_KEY>>')

\# To run this example, set an environment variable STRIPE_WEBHOOK_SECRET to
# your endpoint's unique secret.
#
# If you are testing with the CLI, find the secret by running 'stripe listen'.
# If you are using an endpoint defined with the API or dashboard, look in
# your webhook settings at https://dashboard.stripe.com/webhooks.
#
# Don't include webhook secrets in code.
endpoint_secret = ENV['STRIPE_WEBHOOK_SECRET']

post '/webhook' do
  payload = request.body.read
  event = nil

  begin
    event = Stripe::Event.construct_from(
      JSON.parse(payload, symbolize_names: true)
    )
  rescue JSON::ParserError => e
    \# Invalid payload
    puts "⚠️  Webhook error while parsing basic request. #{e.message}"
    status 400
    return
  end
  \# Check if webhook signing is configured.
  if endpoint_secret
    # Retrieve the event by verifying the signature using the raw body and secret.
    signature = request.env['HTTP_STRIPE_SIGNATURE'];
    begin
      event = Stripe::Webhook.construct_event(
        payload, signature, endpoint_secret
      )
    rescue Stripe::SignatureVerificationError => e
      puts "⚠️  Webhook signature verification failed. #{e.message}"
      status 400
      return
    end
  end
  \# Handle the event
  if event['type'] == 'issuing_authorization.request'
    auth = event['data']['object']
    approved = auth.pending_request.amount <= 10_00
    status 200
    headers 'Stripe-Version' => '2022-08-01', 'Content-Type' => 'application/json'
    data = { 'approved' => approved }
    body data.to_json
    return
// This is a public sample test API key.
// Don't submit any personally identifiable information in requests made with this key.
// Sign in to see your own test API key embedded in code samples.
// Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
const stripe = require('stripe')('<<YOUR_SECRET_KEY>>');

// To run this example, set an environment variable STRIPE_WEBHOOK_SECRET to
// your endpoint's unique secret.
//
// If you are testing with the CLI, find the secret by running 'stripe listen'.
// If you are using an endpoint defined with the API or dashboard, look in
// your webhook settings at https://dashboard.stripe.com/webhooks.
//
// Don't include webhook secrets in code.
const endpointSecret = process.env.STRIPE_WEBHOOK_SECRET;

const express = require('express');
const app = express();

app.post('/webhook', express.raw({type: 'application/json'}), (request, response) => {
const express = require('express');
const app = express();

app.post('/webhook', express.json({type: 'application/json'}), (request, response) => {
  let event = request.body;
  const event = request.body;
  // Only verify the event if you have an endpoint secret defined.
  // Otherwise use the basic event deserialized with JSON.parse
  if (endpointSecret) {
    // Get the signature sent by Stripe
    const signature = request.headers['stripe-signature'];
    try {
      event = stripe.webhooks.constructEvent(
        request.body,
        signature,
        endpointSecret
      );
    } catch (err) {
      console.log(`⚠️  Webhook signature verification failed.`, err.message);
      return response.sendStatus(400);
    }
  }
  if (event.type === 'issuing_authorization.request') {
    const auth = event.data.object;
    const approved = auth.pending_request.amount <= 1000;
    response.writeHead(200, {"Stripe-Version": "2022-08-01", "Content-Type": "application/json"});
    const body = JSON.stringify({"approved": approved});
    response.end(body);
    return;
  }
app.listen(4242, () => console.log('Running on port 4242'));
{
  "name": "stripe-sample",
  "version": "1.0.0",
  "description": "A sample Stripe implementation",
  "main": "server.js",
  "scripts": {
    "start": "node server.js"
  },
  "author": "stripe-samples",
  "license": "ISC",
  "dependencies": {
    "express": "^4.17.1",
    "stripe": "^23.4.0"
  }
}
{
  "name": "stripe-sample",
  "version": "0.1.0",
  "dependencies": {
    "@stripe/react-stripe-js": "^3.7.0",
    "@stripe/stripe-js": "^7.3.0",
    "express": "^4.17.1",
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-scripts": "^3.4.0",
    "stripe": "23.4.0"
  },
  "devDependencies": {
    "concurrently": "4.1.2"
  },
  "homepage": "http://localhost:3000/checkout",
  "proxy": "http://localhost:4242",
  "scripts": {
    "start-client": "react-scripts start",
    "start-server": "node server.js",
    "build": "react-scripts build",
    "test": "react-scripts test",
    "eject": "react-scripts eject",
    "start": "concurrently \"npm run start-client\" \"npm run start-server\""
  },
  "eslintConfig": {
    "extends": "react-app"
  },
  "browserslist": {
    "production": [
      ">0.2%",
      "not dead",
      "not op_mini all"
    ],
    "development": [
      "last 1 chrome version",
      "last 1 firefox version",
      "last 1 safari version"
    ]
  }
}
$stripe = new \Stripe\StripeClient($stripeSecretKey);

// To run this example, set an environment variable STRIPE_WEBHOOK_SECRET to
// your endpoint's unique secret.
//
// If you are testing with the CLI, find the secret by running 'stripe listen'.
// If you are using an endpoint defined with the API or dashboard, look in
// your webhook settings at https://dashboard.stripe.com/webhooks.
//
// Don't include webhook secrets in code.
$endpoint_secret = getenv('STRIPE_WEBHOOK_SECRET');

$payload = @file_get_contents('php://input');
$event = null;

try {
  $event = \Stripe\Event::constructFrom(
    json_decode($payload, true)
  );
} catch(\UnexpectedValueException $e) {
  // Invalid payload
  echo '⚠️  Webhook error while parsing basic request.';
  http_response_code(400);
  exit();
}
if ($endpoint_secret) {
  // Only verify the event if there is an endpoint secret defined
  // Otherwise use the basic decoded event
  $sig_header = $_SERVER['HTTP_STRIPE_SIGNATURE'];
  try {
    $event = \Stripe\Webhook::constructEvent(
      $payload, $sig_header, $endpoint_secret
    );
  } catch(\Stripe\Exception\SignatureVerificationException $e) {
    // Invalid signature
    echo '⚠️  Webhook error while validating signature.';
    http_response_code(400);
    exit();
  }
}
if ($event->type == 'issuing_authorization.request') {
  $auth = $event->data->object;
  $approved = $auth->pending_request->amount <= 1000;
  http_response_code(200);
  header('Stripe-Version: 2022-08-01', false);
  header('Content-Type: application/json', false);
  echo json_encode(['approved' => $approved]);
  exit();
// Before testing, use a sandbox secret key from the Stripe account used by the Stripe CLI.
// Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
$stripeSecretKey = '<<YOUR_SECRET_KEY>>';
import stripe
\# This is a public sample test API key.
# Don't submit any personally identifiable information in requests made with this key.
# Sign in to see your own test API key embedded in code samples.
\# Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
client = stripe.StripeClient('<<YOUR_SECRET_KEY>>')

\# To run this example, set an environment variable STRIPE_WEBHOOK_SECRET to
# your endpoint's unique secret.
#
# If you are testing with the CLI, find the secret by running 'stripe listen'.
# If you are using an endpoint defined with the API or dashboard, look in
# your webhook settings at https://dashboard.stripe.com/webhooks.
#
# Don't include webhook secrets in code.
endpoint_secret = os.environ.get('STRIPE_WEBHOOK_SECRET')

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
    try:
        event = json.loads(payload)
    except json.decoder.JSONDecodeError as e:
        print('⚠️  Webhook error while parsing basic request.' + str(e))
        return jsonify(success=False)
    if endpoint_secret:
        \# Only verify the event if there is an endpoint secret defined
        # Otherwise use the basic event deserialized with json
        sig_header = request.headers.get('stripe-signature')
        try:
            event = client.construct_event(
                payload, sig_header, endpoint_secret
            )
        except stripe.error.SignatureVerificationError as e:
            print('⚠️  Webhook signature verification failed.' + str(e))
            return jsonify(success=False)
    if event["type"] == "issuing_authorization.request":
        auth = event["data"]["object"]
        approved = auth["pending_request"]["amount"] <= 1000
        return json.dumps({"approved": approved}), 200, {"Stripe-Version": "2022-08-01", "Content-Type": "application/json"}
certifi==2026.1.4
chardet==5.2.0
click==8.3.1
Flask==3.1.2
idna==3.11
itsdangerous==2.2.0
Jinja2==3.1.6
MarkupSafe==3.0.3
requests==2.32.5
stripe==17.2.0
toml==0.10.2
Werkzeug==3.1.5
            // This is a public sample test API key.
            // Don't submit any personally identifiable information in requests made with this key.
            // Sign in to see your own test API key embedded in code samples.
            // Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
            services.AddSingleton(new StripeClient("<<YOUR_SECRET_KEY>>"));
    [Route("webhook")]
    [ApiController]
    [Produces("application/json")]
    public class WebhookController : Controller

            // To run this example, set an environment variable STRIPE_WEBHOOK_SECRET to
            // your endpoint's unique secret.
            //
            // If you are testing with the CLI, find the secret by running 'stripe listen'.
            // If you are using an endpoint defined with the API or dashboard, look in
            // your webhook settings at https://dashboard.stripe.com/webhooks.
            //
            // Don't include webhook secrets in code.
            var endpointSecret = Environment.GetEnvironmentVariable("STRIPE_WEBHOOK_SECRET");

                var stripeEvent = EventUtility.ParseEvent(json);
                var signatureHeader = Request.Headers["Stripe-Signature"];

                stripeEvent = EventUtility.ConstructEvent(json,
                        signatureHeader, endpointSecret);
                // If on SDK version < 46, use class Events instead of EventTypes
                if (stripeEvent.Type == EventTypes.IssuingAuthorizationRequest) {
                    var authorization = stripeEvent.Data.Object as Authorization;
                    bool approved = false;
                    if (authorization.PendingRequest != null && authorization.PendingRequest.Amount <= 1000)
                    {
                        approved = true;
                    }
                    var data = new { approved = approved };
                    Response.Headers.Add("Stripe-Version", "2022-08-01");
                    return Ok(data);
            catch (StripeException e)
            {
                Console.WriteLine("Error: {0}", e.Message);
                return BadRequest();
            }
  "github.com/stripe/stripe-go/v87"
  // This is a public sample test API key.
  // Don't submit any personally identifiable information in requests made with this key.
  // Sign in to see your own test API key embedded in code samples.
  // Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
  sc = stripe.NewClient("<<YOUR_SECRET_KEY>>")
  http.HandleFunc("/webhook", handleWebhook)
  event := stripe.Event{}

  if err := json.Unmarshal(payload, &event); err != nil {
    fmt.Fprintf(os.Stderr, "⚠️  Webhook error while parsing basic request. %v\n", err.Error())
    w.WriteHeader(http.StatusBadRequest)
    return
  }

  // To run this example, set an environment variable STRIPE_WEBHOOK_SECRET to
  // your endpoint's unique secret.
  //
  // If you are testing with the CLI, find the secret by running 'stripe listen'.
  // If you are using an endpoint defined with the API or dashboard, look in
  // your webhook settings at https://dashboard.stripe.com/webhooks.
  //
  // Don't include webhook secrets in code.
  endpointSecret := os.Getenv("STRIPE_WEBHOOK_SECRET")

  signatureHeader := req.Header.Get("Stripe-Signature")
  event, err = sc.ConstructEvent(payload, signatureHeader, endpointSecret)
  if err != nil {
    fmt.Fprintf(os.Stderr, "⚠️  Webhook signature verification failed. %v\n", err)
    w.WriteHeader(http.StatusBadRequest) // Return a 400 error on a bad signature
    return
  }
  if event.Type == "issuing_authorization.request" {
    var auth stripe.IssuingAuthorization
    err := json.Unmarshal(event.Data.Raw, &auth)
    if err != nil {
      fmt.Fprintf(os.Stderr, "Error parsing webhook JSON: %v\n", err)
      w.WriteHeader(http.StatusBadRequest)
      return
    }
    approved := false
    if auth.PendingRequest != nil && auth.PendingRequest.Amount <= 1000 {
      approved = true
    }
    w.Header().Set("Stripe-Version", "2022-08-01")
    w.Header().Set("Content-Type", "application/json")
    data := make(map[string]bool)
    data["approved"] = approved
    json.NewEncoder(w).Encode(data)
    return
  }
require github.com/stripe/stripe-go/v87 v87.3.0
import com.stripe.exception.SignatureVerificationException;
        // This is a public sample test API key.
        // Don't submit any personally identifiable information in requests made with this key.
        // Sign in to see your own test API key embedded in code samples.
        // Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
        StripeClient client = new StripeClient("<<YOUR_SECRET_KEY>>");

        // To run this example, set an environment variable STRIPE_WEBHOOK_SECRET to
        // your endpoint's unique secret.
        //
        // If you are testing with the CLI, find the secret by running 'stripe listen'.
        // If you are using an endpoint defined with the API or dashboard, look in
        // your webhook settings at https://dashboard.stripe.com/webhooks.
        //
        // Don't include webhook secrets in code.
        String endpointSecret = System.getenv("STRIPE_WEBHOOK_SECRET");

        post("/webhook", (request, response) -> {
            String payload = request.body();
            Event event = null;

            try {
                event = ApiResource.GSON.fromJson(payload, Event.class);
            } catch (JsonSyntaxException e) {
                // Invalid payload
                System.out.println("⚠️  Webhook error while parsing basic request.");
                response.status(400);
                return "";
            }
            String sigHeader = request.headers("Stripe-Signature");
            if (endpointSecret != null && sigHeader != null) {
                // Only verify the event if you have an endpoint secret defined.
                // Otherwise use the basic event deserialized with GSON.
                try {
                    event = client.constructEvent(
                            payload, sigHeader, endpointSecret);
                } catch (SignatureVerificationException e) {
                    // Invalid signature
                    System.out.println("⚠️  Webhook error while validating signature.");
                    response.status(400);
                    return "";
                }
            }
            if ("issuing_authorization.request".equals(event.getType())) {
                if (!Objects.isNull(stripeObject)) {
                    Authorization auth = (Authorization) stripeObject;
                    boolean approved = false;
                    if (auth.getPendingRequest() != null && auth.getPendingRequest().getAmount() <= 1000) {
                        approved = true;
                    }
                    response.status(200);
                    response.header("Stripe-Version", "2022-08-01");
                    response.body(new Gson().toJson(Collections.singletonMap("approved", approved)));
## Next steps

#### [Going live](https://docs.stripe.com/webhooks.md#register-webhook)

Learn how to deploy your webhook endpoint to production and handle events at scale by only sending the specific events you need.

#### [Stripe CLI](https://docs.stripe.com/cli.md)

The Stripe CLI has several commands that can help test your Stripe application beyond webhooks.
