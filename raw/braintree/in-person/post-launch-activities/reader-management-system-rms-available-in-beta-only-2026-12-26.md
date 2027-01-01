<!-- Source URL: https://developer.paypal.com/braintree/in-person/post-launch-activities/reader-management-system-rms-available-in-beta-only -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: llms.txt,sitemap.xml -->

---
title: Reader Management System (RMS) - Available in Beta Only
slug: >-
  /in-person/post-launch-activities/reader-management-system-rms-available-in-beta-only/
createTime: '2024-11-20T19:03:31.818Z'
updateTime: '2025-01-17T05:25:02.914Z'
---



# Reader Management System (RMS) - Available in Beta Only

This page is dedicated to the Reader Management System tool or RMS built into the Braintree Control Panel. This tool allows you to manage your fleet of readers remotely from a web portal.

**NOTE**
The Reader Management System (RMS) is currently in a limited beta with a projection to be generally available in Q1 2025.


## How to access the Reader Management System

First, you must enable access to the RMS by adding a user role to your Braintree Control Panel user by following the below steps:


- Log into your gateway account (via the Braintree Control Panel)



**Sandbox** : [https://sandbox.braintreegateway.com/login](https://sandbox.braintreegateway.com/login)

**Production** : [https://www.braintreegateway.com/login](https://www.braintreegateway.com/login)


- Go to Settings -&gt; Team -&gt; Roles -&gt;


- Either create a new role or edit an existing role associated with the user


- Select “Manage In-Person Locations, Configurations, and Readers” under the “In-

Person” section



![](https://www.paypalobjects.com/btdevdoc/braintree/img/temporary/ReaderManagement1.png)
## Accessing the RMS once enabled

Once the appropriate role has been added, you can navigate to RMS from the top navigation bar within the Braintree Control Panel.

![](https://www.paypalobjects.com/btdevdoc/braintree/img/temporary/ReaderManagement2.png)
## Features supported by the RMS

The RMS provides an easy-to-use interface for the below reader management activities that are otherwise accessible via the API. See our [API documentation](/braintree/in-person/guides/setup-reader/#step-4-connect-to-sandbox) for more information on using the API for these tasks.


- View and manage your locations and associated card readers


- Dive deep into reader details, including firmware versions and customizable options


- Create new locations and pair new readers effortlessly


- Update the firmware of one or more readers with ease




### View and Manage Locations and Readers

From the RMS page, you can see the list of your readers from the “Readers” tab:

![](https://www.paypalobjects.com/btdevdoc/braintree/img/temporary/ReaderManagement3.png)You can see the list of your locations from the “Locations” tab:

![](https://www.paypalobjects.com/devdoc/btdocs-gitbook/readerManagementImage4.png)
### Get details about a specific Reader or Location

By clicking on any of the reader or location names under the “Reader” or “Location” tab, you will be taken to the details page, where you can see full details of the reader or location:

![](https://www.paypalobjects.com/devdoc/btdocs-gitbook/readerManagementImage5.png)
### Create new Locations

To create a new location, click on the “Add Location” button from the main location list page, fill in your store details in the popup, and submit:

![](https://www.paypalobjects.com/devdoc/btdocs-gitbook/readerManagementImage6.png)
### Pair your Readers to a Location

To pair a new reader to a location,


- Go to the reader list page (through the “Reader” tab)


- Click on the “Pair New Reader”


- Proceed by selecting a location where you want to pair this reader on the popup


- Enter the reader details, including the six-digit pairing code that is displayed on the

reader that you want to pair



![](https://www.paypalobjects.com/devdoc/btdocs-gitbook/readerManagementImage7.png)Alternately, you can also pair a reader to a location by:


- Going to the location detail page (of any location)


- Clicking on the “Pair New Reader” button from the page



![](https://www.paypalobjects.com/devdoc/btdocs-gitbook/readerManagementImage8.png)
### Edit an existing Location

If you would like to change the name and/or address of a location, you can edit the location by clicking on the “Edit Location” button from a location detail page:

![](https://www.paypalobjects.com/devdoc/btdocs-gitbook/readerManagementImage9.png)
### Update Reader or move to a new Location

If you would like to pair your reader to a different location than it is paired now, you can move the reader to a new location by clicking on the “Change Location” button from the reader detail page:

![](https://www.paypalobjects.com/btdevdoc/braintree/img/temporary/ReaderManagement11.png)
### Updating the Reader Firmware

To update the firmware of your reader(s):


- Navigate to the main reader list page


- Select one (or more) readers from the list


- Click the “Update Software” button to initiate a firmware update



![](https://www.paypalobjects.com/btdevdoc/braintree/img/temporary/ReaderManagement12.png)Alternatively, you can also initiate a firmware update from the detail page or a reader or location details page by clicking on the “Update Software” button:

![](https://www.paypalobjects.com/btdevdoc/braintree/img/temporary/ReaderManagement13.png)Updating firmware from the Reader details page![](https://www.paypalobjects.com/btdevdoc/braintree/img/temporary/ReaderManagement14.png)Updating firmware from the Location details page[Overview](/braintree/in-person/partners/overview/)[Managing Firmware Updates](post-launch-activities/managing-firmware-updates/)