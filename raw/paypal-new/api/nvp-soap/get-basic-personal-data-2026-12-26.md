<!-- Source URL: https://developer.paypal.com/api/nvp-soap/get-basic-personal-data.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: GetBasicPersonalData API operation
badges:
  - type: neutral
    text: API
---

# GetBasicPersonalData API operation (/api/nvp-soap/get-basic-personal-data)



> **Note:** **Important:** The Adaptive Platform API is not available for new integrations. PayPal provides this documentation to support existing integrations. If you're starting an integration, [we recommend our latest solutions](/).

Shows basic personal data for an account holder.

## GetBasicPersonalDataRequest message [#getbasicpersonaldatarequest-message]

<img src="https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/GetBasicPersonalDataRequest.gif" />

### GetBasicPersonalDataRequest fields [#getbasicpersonaldatarequest-fields]

| Field<br />             | Description<br />                                                                                                                                                 |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `attributeList`<br />   | `tns:PersonalAttributeList`<br /&#x3E; &#x2A;(Required)* The list of personal attributes requested for this account.<br />                                        |
| `requestEnvelope`<br /> | `common:requestEnvelope`<br /&#x3E; &#x2A;(Required)* Information common to each API operation, such as the language in which an error message is returned.<br /> |

### PersonalAttributeList fields [#personalattributelist-fields]

| Field<br />       | Description<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `attribute`<br /> | `tns:PersonalAttribute`<br /> The attributes whose values you are requesting. You specify one or more of the following URIs:<br /> `http://axschema.org/namePerson/first` — First name<br />`http://axschema.org/namePerson/last` — Last name<br />`http://axschema.org/contact/email` — Email<br />`http://schema.openid.net/contact/fullname` — Full name<br />`http://axschema.org/company/name` — Business name<br />`http://axschema.org/contact/country/home` — Country<br />`https://www.paypal.com/webapps/auth/schema/payerID` — Payer ID<br /> |

### RequestEnvelope fields [#requestenvelope-fields]

| Field<br />           | Description<br />                                                                                                                                                                                                       |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `detailLevel`<br />   | `common:DetailLevelCode`<br /&#x3E; &#x2A;(Optional)* Level of detail required by the client application for components. Value is:<br /> `ReturnAll` — This value provides the maximum level of detail (default).<br /> |
| `errorLanguage`<br /> | `xs:string`<br /&#x3E; &#x2A;(Required)* RFC 3066 language in which error messages are returned; by default it is `en_US`, which is the only language currently supported.<br />                                        |

## GetBasicPersonalDataResponse message [#getbasicpersonaldataresponse-message]

<img src="https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/GetAdvancedPersonalDataResponse.gif" />

<img src="https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/PersonalDataList.gif" />

### GetBasicPersonalData response fields [#getbasicpersonaldata-response-fields]

| Field<br />              | Description<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `response`<br />         | `tns:PersonalDataList`<br /> The attributes for which you have been granted permission to access; one or more of the following URIs:<br /> <br />`http://axschema.org/namePerson/first` — First name<br />`http://axschema.org/namePerson/last` — Last name<br />`http://axschema.org/contact/email` — Email<br />`http://schema.openid.net/contact/fullname` — Full name<br />`http://axschema.org/company/name` — Business name<br />`http://axschema.org/contact/country/home` — Country<br />`https://www.paypal.com/webapps/auth/schema/payerID` — Payer ID<br /> |
| `responseEnvelope`<br /> | `common:ResponseEnvelope`<br /> Common response information, including a timestamp and the response acknowledgment status.<br />                                                                                                                                                                                                                                                                                                                                                                                                                                       |

### PersonalDataList fields [#personaldatalist-fields]

| Field<br />          | Description<br />                                                                             |
| -------------------- | --------------------------------------------------------------------------------------------- |
| `personalData`<br /> | `tns:PersonalData`<br /> The list of name-value pairs of personal data in the response.<br /> |

### PersonalData fields [#personaldata-fields]

| Field<br />               | Description<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `personalDataKey`<br />   | `tns:PersonalAttribute`<br /> The attributes whose values you are requesting. You specify one or more of the following URIs:<br /> `http://axschema.org/namePerson/first` — First name<br />`http://axschema.org/namePerson/last` — Last name<br />`http://axschema.org/contact/email` — Email<br />`http://schema.openid.net/contact/fullname` — Full name<br />`http://axschema.org/company/name` — Business name<br />`http://axschema.org/contact/country/home` — Country<br />`https://www.paypal.com/webapps/auth/schema/payerID` — Payer ID<br /> |
| `personalDataValue`<br /> | `xs:String`<br /> The value associated with the key<br />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

### ResponseEnvelope fields [#responseenvelope-fields]

| Field<br />           | Description<br />                                                                                                                                                                                                                                                                                                                                                    |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ack`<br />           | `common:AckCode`<br /> Acknowledgment code. Value is:<br /> `Success` — The operation completed successfully.<br />`Failure` — The operation failed.<br />`Warning` — Warning.<br />`SuccessWithWarning` — The operation completed successfully; however, there is a warning message.<br />`FailureWithWarning `— The operation failed with a warning message.<br /> |
| `build`<br />         | Build number; it is used only by Merchant Technical Support.<br />                                                                                                                                                                                                                                                                                                   |
| `correlationId`<br /> | Correlation ID; it is used only by Merchant Technical Support.<br />  > **Note:** &#x2A;*Note:** You must log and store this data for every response you receive. PayPal Technical Support uses the information to assist with reported issues.                                                                                                                      |
| `timestamp`<br />     | Date on which the response was sent. The time is currently not supported.<br />  > **Note:** &#x2A;*Note:** You must log and store this data for every response you receive. PayPal Technical Support uses the information to assist with reported issues.                                                                                                           |

## PPFault message [#ppfault-message]

The `PPFaultMessage` returns `ErrorData` and the `ResponseEnvelope` information to your application if an error occurs.

<img src="https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/FaultMessage.gif" />

<img src="https://www.paypalobjects.com/webstatic/en_US/developer/docs/api/ErrorData.gif" />

### FaultMessage fields [#faultmessage-fields]

| Field<br />              | Description<br />                                                                                                                |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------- |
| `error`<br />            | `common:ErrorData`<br /> Detailed error information.<br />                                                                       |
| `responseEnvelope`<br /> | `common:ResponseEnvelope`<br /> Common response information, including a timestamp and the response acknowledgment status.<br /> |

### ErrorData fields [#errordata-fields]

| Field<br />         | Description<br />                                                                                                                                                                                                                                                 |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `category`<br />    | `common:ErrorCategory`<br /> The location where the error occurred.<br /> Value is:<br /> `System` — The system encountered errors; try again<br />`Application` — The application encountered errors; try again<br />`Request` — The request was incorrect<br /> |
| `domain`<br />      | The domain to which this service belongs.<br />                                                                                                                                                                                                                   |
| `errorId`<br />     | A number that uniquely identifies a particular error.<br />                                                                                                                                                                                                       |
| `exceptionID`<br /> | This field is not used.<br />                                                                                                                                                                                                                                     |
| `message`<br />     | A description of the error.<br />                                                                                                                                                                                                                                 |
| `parameter`<br />   | `common:ErrorParameter`<br /> Represents contextual information about the error.<br />                                                                                                                                                                            |
| `severity`<br />    | `common:ErrorSeverity`<br /> The severity of the error encountered.<br /> Value is:<br /> `Error` — Processing of the request was interrupted<br />`Warning` — Processing of the request was completed<br />                                                      |
| `subdomain`<br />   | This field is not used.<br />                                                                                                                                                                                                                                     |

### ResponseEnvelope fields [#responseenvelope-fields-1]

| Field<br />           | Description<br />                                                                                                                                                                                                                                                                                                                                                    |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ack`<br />           | `common:AckCode`<br /> Acknowledgment code. Value is:<br /> `Success` — The operation completed successfully.<br />`Failure` — The operation failed.<br />`Warning` — Warning.<br />`SuccessWithWarning` — The operation completed successfully; however, there is a warning message.<br />`FailureWithWarning `— The operation failed with a warning message.<br /> |
| `build`<br />         | Build number; it is used only by Merchant Technical Support.<br />                                                                                                                                                                                                                                                                                                   |
| `correlationId`<br /> | Correlation ID; it is used only by Merchant Technical Support.<br />  > **Note:** &#x2A;*Note:** You must log and store this data for every response you receive. PayPal Technical Support uses the information to assist with reported issues.                                                                                                                      |
| `timestamp`<br />     | Date on which the response was sent. The time is currently not supported.<br />  > **Note:** &#x2A;*Note:** You must log and store this data for every response you receive. PayPal Technical Support uses the information to assist with reported issues.                                                                                                           |

### GetBasicPersonalData errors [#getbasicpersonaldata-errors]

| Code<br />   | Message<br />              | Additional Information<br /> |
| ------------ | -------------------------- | ---------------------------- |
| 580022<br /> | Invalid Access Token<br /> |                              |
