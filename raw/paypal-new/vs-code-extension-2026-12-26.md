<!-- Source URL: https://developer.paypal.com/vs-code-extension.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: PayPal for Visual Studio Code
---

# PayPal for Visual Studio Code (/vs-code-extension)



The PayPal AI migration assistant is our latest AI tool for developers available as a PayPal extension for Visual Studio Code (VS Code). The PayPal AI migration assistant leverages GitHub's Copilot Agent's contextual understanding to upgrade your legacy integration code using NVP API or SOAP API. The assistant generates REST API equivalents in various programming languages and provides step-by-step migration instructions with inline comments.

## Features [#features]

With the Visual Studio Code extension, you can:

* Initiate AI migration assistance.
* Build and test PayPal integrations.
* Experiment with new code examples and programming techniques.
* See API and event logs in the Developer Dashboard.
* Discover recommendations tailored to the developer's workspace.
* Improve developer productivity by reducing the need for external searches.
* Use detailed migration steps and code snippets, reducing the likelihood of human error.

## Install Visual Studio Code extension [#install-visual-studio-code-extension]

1. Visit the [VS Code extension marketplace](https://marketplace.visualstudio.com/items?itemName=PayPal.vscode-paypal) or open the **Extensions** view in the VS Code Integrated Development Environment (IDE).
2. In the **Extensions** view, enter `PayPal` in the search bar.
3. Select **Install** to add the extension to your VS Code.

## Initiate AI migration assistant [#initiate-ai-migration-assistant]

1. Open the Visual Studio Code extension by selecting the PayPal icon in the side navigation.
2. To access the AI migration assistant launcher, expand the **PayPal AI Assistant** panel and select **Ask PayPal Assistant** to open the prompt input control.
3. When the GitHub Copilot chat opens, the AI migration assistant's prompt input will be displayed.
4. Get help and share your experiences or improvement ideas by using the Visual Studio Code extension's **Help and Feedback**dropdown menu, or send an email to [dev-tools-fbl@paypal.com](mailto:dev-tools-fbl@paypal.com).

> **Note:** **Note:** The AI migration assistant has a dependency on the GitHub Copilot Chat Visual Studio Code extension, and you will need to install this dependency before installing the Visual Studio Code extension.

### Follow assistant guidance [#follow-assistant-guidance]

* The assistant will provide context-aware recommendations, code snippets, and best practices for migrating your code.
* Follow the step-by-step instructions to transform your legacy PayPal API usage to the latest REST APIs.

By leveraging AI-powered insights and seamless chat-based interactions, the PayPal AI migration assistant simplifies the transition from legacy PayPal APIs to modern REST APIs, enhancing the developer experience and enabling your business to stay ahead with the latest PayPal capabilities.

## Get started [#get-started]

Leverage the powerful PayPal Assistant feature of PayPal's Visual Studio Code extension quickly:

* Ask "What are your capabilities?" to learn what it can do.
* Ask how it can help upgrade your PayPal integration code.
* Use our AI [PromptKit](https://github.com/paypal/vscode-paypal/blob/main/PROMPTKIT.md) to get copy-and-paste prompts that are based on common upgrade use cases.

### Use code samples [#use-code-samples]

You can download PayPal code samples directly into VS Code. Select
a sample under **PayPal Samples**, and choose an integration from the
Command Palette.

Specify where you want to download the code samples to your workspace. Select the PayPal logo, and select the sample.

> **Note:** **Tip:** To get a client ID and client secret for your app,
> check out
> [Get started with PayPal REST APIs](/api/rest/).

<img src="https://www.paypalobjects.com/ppapireference/assets/paypalSamples.gif" alt="Samples" />

### Find code snippets [#find-code-snippets]

The code snippets module provides a library of pre-defined code snippets in
programming languages such as Java, Node, and Python.

You can use PayPal API names, such as `PayPalCreateOrder`, to
insert code snippets into the VS Code editor. This feature is
available for all PayPal APIs. You can also add APIs directly from VS Code.

> **Note:** **Tip:** Tab through sample tokens to replace them with tokens
> specific to your application.

<img src="https://www.paypalobjects.com/ppapireference/assets/paypalSamples.gif" alt="Samples" />

### Access quick links [#access-quick-links]

The following links are available directly in the extension:

* [Apps & Credentials](https://developer.paypal.com/dashboard/applications/sandbox)
* [Sandbox Test Accounts](https://developer.paypal.com//dashboard/accounts)
* [API Calls](https://developer.paypal.com//dashboard/dashboard/sandbox)
* [Webhook Events](https://developer.paypal.com//dashboard/webhooks/sandbox)
* [Error Logs](https://developer.paypal.com//dashboard/errors/sandbox)

<img src="https://www.paypalobjects.com/ppapireference/assets/paypalQuicklinks.gif" alt="Quick,Links" />

### Use Command Palette [#use-command-palette]

This extension supports commands through the Command Palette of VS Code.

To see a full list of PayPal-related commands, select
**View > Command Palette**, and type `>PayPal`.

<img src="https://www.paypalobjects.com/ppapireference/assets/paypalCommandPallete.gif" alt="Command,Pallete" />

## Help and feedback [#help-and-feedback]

To ask for help from the PayPal community, read FAQs, or contact us, visit
[PayPal Developer support](https://github.com/paypal-examples/paypal-dev-support/).

## See also [#see-also]

> **Info:** Get started with PayPal REST APIs
>
> See a full list of all PayPal REST APIs, including endpoints and other details.

> **Info:** Codespaces
>
> Run sample PayPal applications in a cloud-based development environment for quick, collaborative coding.
