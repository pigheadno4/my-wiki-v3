<!-- Source URL: https://developer.paypal.com/braintree/docs/start/tutorial-hosted-fields-node -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: Braintree HTML fallback (converted to Markdown) -->

# Hosted Fields Tutorial

Time

##### 25mins

Platforms

##### Windows & Mac

Difficulty

##### Easy

Technologies

##### JavaScript, Node.js, Express

---

## Before you begin

First, make sure you have the latest versions of [Node.js](https://nodejs.org/en/) and[npm](https://www.npmjs.com/get-npm) installed. You’ll also need a console (e.g. Terminal on Mac, Command Line on Windows) and a text editor of your choice.

To get you up and running quickly, we’ll use [Express](https://expressjs.com/) to generate a Node app with basic routing.

### Install the Express app generator

**console**

```python
npm install --global express-generator@4
```

If you’re interested in how the Express generator works or its options, see the [Express generator docs](https://expressjs.com/en/starter/generator.html).

### Get a Braintree sandbox

To successfully run a test transaction, you’ll need a Braintree sandbox account.[Log in](https://sandbox.braintreegateway.com/login) or[sign up for one now](https://www.braintreepayments.com/sandbox)

## 1. Set up a basic app

Now that you have all the necessary tools installed, we can use the Express app generator to quickly create the basic application structure we’ll use for the tutorial.

### Generate the app

In your console, run this command in the directory where you want to store the tutorial code. Use`--view=hbs` to set the template engine to Handlebars – this is what we will use throughout the tutorial. This command will generate a directory titled`braintreeTutorial` with your app inside of it.

**console**

```bash
express braintreeTutorial --view=hbs
```

### Open your newly created app

Now let's navigate to the newly created`braintreeTutorial` directory.

**console**

```applescript
cd braintreeTutorial
```

### Install dependencies

**console**

```cmake
npm install
```

### Install Braintree server SDK

The [Braintree Node.js library](https://github.com/braintree/braintree_node)is the server-side Braintree SDK that lets your server make requests to Braintree's API. Let's install this now so that we're ready when we add code to the server side of your integration.

**console**

```javascript
npm install braintree --save
```

## 2. Add Hosted Fields

Our basic app will have one page on the client and one [route](https://expressjs.com/en/starter/basic-routing.html) on theserver.

Express already generated an index view that we’ll use for the payment form markup on the client. From here, we'll use Braintree's Hosted Fields to create the form.

To load Hosted Fields onthe page, we’ll need to do 3 things:

1. Include the Braintree client SDK
2. Get a tokenization key
3. Add the Hosted Fields UI markup

### Include the Braintree client SDK

For this tutorial, we'll use the latest Braintree JavaScript SDK. Add the following code just above the closing `</head>` tag in `views/layout.hbs`.

**HTML**

```html
<!-- includes the Braintree JS client SDK -->
<script src="https://js.braintreegateway.com/web/3.147.0/js/client.min.js"></script>
<script src="https://js.braintreegateway.com/web/3.147.0/js/hosted-fields.min.js"></script>
<!-- includes jQuery -->
<script src="http://code.jquery.com/jquery-3.2.1.min.js" crossorigin="anonymous"></script>
```

**Note**

We only include jQuery here to reduce the complexity of our tutorial code. It’s not a requirement in order to use Braintree.

### Get a tokenization key

There are 2 ways to authorize the client to collect payment information:

- A [client token](https://developer.paypal.com/braintree/docs/guides/authorization/client-token), which requires a round trip to your server and enables you to use all of Braintree’s client API capabilities
- A [tokenization key](https://developer.paypal.com/braintree/docs/guides/authorization/tokenization-key/javascript/v3), which is a static key with reduced privileges that authorizes a subset of Braintree’s client API capabilities

For this tutorial, we’ll use a  **tokenization key** , which is stored in your Braintree Control Panel. To find it:

1. In your [sandbox Control Panel](https://sandbox.braintreegateway.com), go to  **Account**  >  **My User**
2. Under  **API Keys, Tokenization Keys, Encryption Keys** , click  **View Authorizations**
3. You should see your key under the  **Tokenization Keys**  section; if no key appears, click  **Generate New Tokenization Key**
4. To ensure your tokenization key functions seamlessly, you may need to acquire the Account Admin role permission if you encounter an insufficient privileges error message.
5. Keep this page open so you can add your key in the code below

For more information or help with this step, see our [API Credentials support article](https://developer.paypal.com/braintree/articles/control-panel/important-gateway-credentials#api-credentials).

### Add the Hosted Fields UI markup

Hosted Fields requires some HTML markup, which will be initialized using the Braintree JavaScript SDK we included above.

Replace the contents of `views/index.hbs` with this code:

**HTML**

```html
<form action="/checkout" id="hosted-fields-form" method="post">
    <label for="card-number">Card Number</label>
    <div id="card-number"></div>
    <label for="cvv">CVV</label>
    <div id="cvv"></div>
    <label for="expiration-date">Expiration Date</label>
    <div id="expiration-date"></div>
    <div id="checkout-message"></div>
    <input id="payment-button" type="submit" value="Pay" disabled />
</form>

<script>
    var form = document.querySelector('#hosted-fields-form');
    var submit = document.querySelector('input[type="submit"]');

    braintree.client.create({
        authorization: '<use_your_tokenization_key>'
    }, function (clientErr, clientInstance) {
        if (clientErr) {
            console.error(clientErr);
            return;
        }

        // Create a hostedFields component to initialize the form
        braintree.hostedFields.create({
            client: clientInstance,
            styles: {
                'input': {
                    'font-size': '14px'
                },
                'input.invalid': {
                    'color': 'red'
                },
                'input.valid': {
                    'color': 'green'
                }
            },
            fields: {
                number: {
                    container: '#card-number',
                    placeholder: '4111 1111 1111 1111'
                },
                cvv: {
                    container: '#cvv',
                    placeholder: '123'
                },
                expirationDate: {
                    container: '#expiration-date',
                    placeholder: '10/2022'
                }
            }
        }, function (hostedFieldsErr, instance) {
            if (hostedFieldsErr) {
                console.error(hostedFieldsErr);
                return;
            }

            submit.removeAttribute('disabled');
            form.addEventListener('submit', function (event) {
                event.preventDefault();

                instance.tokenize(function (tokenizeErr, payload) {
                    if (tokenizeErr) {
                        console.error(tokenizeErr);
                        return;
                    }
                    $.ajax({
                        type: 'POST',
                        url: '/checkout',
                        data: { 'paymentMethodNonce': payload.nonce }
                    }).done(function (result) {
                        instance.teardown(function (teardownErr) {
                            if (teardownErr) {
                                console.error('Could not tear down the Hosted Fields form!');
                            } else {
                                console.info('Hosted Fields form has been torn down!');
                                form.removeChild(submit);
                            }
                        });
                        if (result.success) {
                            $('#checkout-message').html('<h1>Success</h1>Your Hosted Fields form is working! Check your <a href="https://sandbox.braintreegateway.com/login">sandbox Control Panel</a> for your test transactions. Refresh to try another transaction.');
                        } else {
                            $('#checkout-message').html('<h1>Error</h1>Check your console.');
                        }
                    });
                });
            }, false);
        });
    });
</script>
```

**Note**

Be sure to set the `authorization` parameter to your tokenization key as a string above.

After implementing the code above, your client will have successfully created a `paymentMethodNonce` string from `payload.nonce`. A payment method nonce is a one-time-use reference to the payment information that your customer provided in your payment form.

In the next step, we’ll set up your server to receive this `paymentMethodNonce` string and use it to attempt a transaction.

## 3. Handle checkout

Now that the client is set up to securely collect payment information, we’ll create a route on your server that accepts the `paymentMethodNonce` from the UI and then uses that nonce to create a sale transaction request for $10.

### Create a file calledroutes/checkout.js

Create this file in your text editor, IDE, or console.

#### On Mac

**console**

```irpf90
touch routes/checkout.js
```

#### On Windows

**console**

```css
echo. > routes\\checkout.js
```

### Add the payment logic

#### Get your sandbox API credentials

Next, get your sandbox API credentials from the[sandbox Control Panel](https://sandbox.braintreegateway.com). You'll need your:

- Sandbox merchant ID
- Public key
- Private key

You can get all 3 values on the same  **Authorizations**  page where you found your tokenization key. For full instructions,[follow this quick guide](https://developer.paypal.com/braintree/articles/control-panel/important-gateway-credentials#api-credentials).

**Important**

Never share your public or private key.

#### Add the route code toroutes/checkout.js

In `routes/checkout.js`, add the following to create the checkout route.

**Node**

```javascript
const express = require("express");
const router = express.Router();
const braintree = require("braintree");

router.post("/", (req, res, next) => {
    const gateway = new braintree.BraintreeGateway({
        environment: braintree.Environment.Sandbox,
        merchantId: "<use_your_merchant_id>",
        publicKey: "<use_your_public_key>",
        privateKey: "<use_your_private_key>"
    });

    const nonceFromTheClient = req.body.paymentMethodNonce;

    const newTransaction = gateway.transaction.sale({
        amount: "10.00",
        paymentMethodNonce: nonceFromTheClient,
        options: {
            submitForSettlement: true,
        }
    }, (error, result) => {
        if (result) {
            res.send(result);
        } else {
            res.status(500).send(error);
        }
    });
});

module.exports = router;
```

**Note**

⚠️ This code snippet creates a gateway instance using the latest version of the Node SDK. [Learn more](https://developer.paypal.com/braintree/docs/braintree/docs/reference/general/server-sdk-migration-guide/node#creating-a-gateway-instance)

**Note**

Be sure to set the `merchantId`, `publicKey` and `privateKey` parameters above.

To learn more about how the `transaction.sale` method works and which options you can specify,[see the reference](https://developer.paypal.com/braintree/docs/reference/request/transaction/sale/node).

### Connect the route toapp.js

`app.js` is the file that serves as the main entry point for Node and Express apps. All routes, as well as other critical information that define how your app will work, are stored here. We’ll use the `app.js` file to link up the route we created in the previous step.

#### Add a/checkoutroute toapp.js

After `app.use('/users', users);` in `app.js`, add your checkout route:

**JavaScript**

```javascript
// The checkout route
const checkout = require("./routes/checkout");
app.use("/checkout", checkout);
```

## 4. Create a test transaction

At this point, you should have a properly-initialized payment form when you run your app.

To see your payment UI in action, we’ll run a few test transactions and then view them in the sandbox Control Panel.

### Run the app

Run the following command in your console.

**console**

```bash
npm start
```

Then open ``[http://localhost:3000/](http://localhost:3000/) in your browser.

### Enter a test card in the payment form

The Braintree sandbox only accepts specific test values. To create a successful transaction in your app, be sure to use the card information below for this test.

- **Card number** : 4111 1111 1111 1111
- **Expiry** : 09/22
- **CVV** : 400
- **Postal Code** : 40000

Once you create a successful transaction, feel free to try out other test cards listed on our [Testing reference page](https://developer.paypal.com/braintree/docs/reference/general/testing/node).

### See your transaction in the sandbox

You can view test transactions by logging back into the [sandbox Control Panel](https://sandbox.braintreegateway.com). At a high level, you'll see your new sale transaction reflected in the graph on your dashboard, but to see its details:

- Search for `1111` (the last 4 digits of the test card number above) in the search box, or
- Click  **Transactions**  under  **Advanced Search**  in the side navigation to search with full control over your parameters

To learn more about searching in the Control Panel, see our [Search support article](https://developer.paypal.com/braintree/articles/control-panel/search).

## Next steps

Give yourself a high five! Now that you have a basic working integration, choose what you'd like to do next:

- Customize your checkout form using the [full Hosted Fields guide](https://developer.paypal.com/braintree/docs/guides/hosted-fields/overview) to learn more
- Add error handling to your [client](https://braintree.github.io/braintree-web/current/BraintreeError.html) and [server](https://developer.paypal.com/braintree/docs/reference/general/validation-errors/overview/)
- Learn how to add more payment method types and other features in our [integration guides](https://developer.paypal.com/braintree/docs/guides/overview)
- Explore the [API reference](https://developer.paypal.com/braintree/docs/reference/overview) for in-depth details on our API functionality
- [Get in touch with our Sales team](https://www.braintreepayments.com/contact/sales) to take your integration live
- Visit [Risk and Fraud Management solutions](https://developer.paypal.com/braintree/articles/guides/fraud-tools/premium/overview) and their integration requirements to protect yourself against fraud.
