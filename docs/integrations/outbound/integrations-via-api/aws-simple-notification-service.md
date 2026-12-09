---
title: AWS Simple Notification Service
description: ''
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/logos/aws.png')} alt="aws" width="50"/>

***Version: 1.6.0  
Updated: December 9, 2026***

[Amazon Simple Notification Service (SNS)](https://docs.aws.amazon.com/sns/) is a pub/sub messaging and mobile notifications service for coordinating the delivery of messages to subscribing endpoints and clients.

## Actions

* **Send Message** (*Notification*) - Sends a message to an Amazon SNS Topic, a text message (SMS message) directly to a phone number.
* **List Subscriptions** (*Enrichment*) - List of the requester's subscriptions. Returns up to 100 subscriptions per call and a `NextToken` when more are available.
* **List Topics** (*Enrichment*) - List of the requester's topics. Returns a `NextToken` when more results are available.
* **Get Subscription Attributes** (*Enrichment*) - Returns all of the properties of a subscription.
* **Get Topic Attributes** (*Enrichment*) - Returns all of the properties of a topic. Topic properties returned might differ based on the authorization of the user.
* **List Sandbox Phone Numbers** (*Enrichment*) - Lists the calling AWS account's current verified and pending destination phone numbers in the SMS sandbox. Use **Max Results** (1 to 100, default 20) and **Next Token** to page through results.

## Configure Amazon Simple Notification Service in Automation Service and Cloud SOAR

import IntegrationsAuth from '../../../reuse/integrations-authentication.md';
import IntegrationsAuthAWS from '../../../reuse/integrations-authentication-aws.md';
import AWSRegions from '../../../reuse/automation-service/aws/region.md';
import AWSAccesskey from '../../../reuse/automation-service/aws/access-key.md';
import AWSSecret from '../../../reuse/automation-service/aws/secret.md';
import AWSIAMRole from '../../../reuse/automation-service/aws/iam-role.md';
import IntegrationCertificate from '../../../reuse/automation-service/integration-certificate.md';
import IntegrationEngine from '../../../reuse/automation-service/integration-engine.md';
import IntegrationLabel from '../../../reuse/automation-service/integration-label.md';
import IntegrationProxy from '../../../reuse/automation-service/integration-proxy.md';
import IntegrationTimeout from '../../../reuse/automation-service/integration-timeout.md';
import IAMConfiguration from '../../../reuse/automation-service/aws/iam-configuration.md';

<IntegrationsAuth/>

* <IntegrationLabel/>
* <AWSAccesskey/>
* <AWSSecret/>
* <AWSIAMRole/>
* <AWSRegions/>
* <IntegrationTimeout/>
* <IntegrationCertificate/>
* <IntegrationEngine/>
* <IntegrationProxy/>
   
<img src={useBaseUrl('/img/platform-services/automation-service/app-central/integrations/aws/aws-simple-notification-service-configuration.png')} style={{border:'1px solid gray'}} alt="AWS Simple Notification Service configuration" width="400"/>

For information about Amazon Simple Notification Service, see [Amazon Simple Notification Service documentation](https://docs.aws.amazon.com/sns/).

<IntegrationsAuthAWS/>

### AWS IAM role-based access

<IAMConfiguration/>

## Pagination

**List Subscriptions**, **List Topics**, and **List Sandbox Phone Numbers** return a `NextToken` output when more results are available. Each call returns a single page, and the action does not fetch further pages automatically. **List Subscriptions** returns up to 100 subscriptions per call. To get the next page, pass the `NextToken` value to the **Next Token** field of the same action. Leave **Next Token** empty to get the first page.

## Limitations

The **List Subscriptions**, **List Topics**, and **List Sandbox Phone Numbers** actions return one page of results per call. Use the `NextToken` output to retrieve additional pages.

Local [Automation Bridge](/docs/platform-services/automation-service/automation-service-bridge/) is not supported in this version.

## Required Permissions
```
  sns:Publish
  sns:ListSubscriptions
  sns:ListTopics
  sns:GetSubscriptionAttributes
  sns:GetTopicAttributes
  sns:ListSMSSandboxPhoneNumbers
```

## Troubleshooting

* `Subscription ARN is required` or `Topic ARN is required`. Provide a value in the **Subscription ARN** or **Topic ARN** field. Use **List Subscriptions** or **List Topics** to find valid ARNs.
* `Message Output parameter JSON is invalid`. Check that the **Message Raw Output (JSON)** field in **Send Message** contains valid JSON. If the JSON is invalid and the **Message** field is empty, the action fails.
* `AuthorizationError` or `AccessDeniedException`. Confirm the credentials or IAM role have the permissions listed in [Required Permissions](#required-permissions).
* Timeouts. Increase the **Connection Timeout (s)** value in the integration configuration. The timeout applies to both connect and read operations.

## External Libraries

* [AWS Simple Notification Service](https://github.com/boto/boto3/blob/develop/LICENSE)

## Change Log

| Version | Date             | Description |
|:--|:-----------------|:--|
| v1.6.0 | December 9, 2026 | <ul><li>Added pagination support (`NextToken`) to **List Topics** and **List Sandbox Phone Numbers**.</li><li>Added input validation and clearer error messages for required ARN fields and **Send Message** payloads.</li><li>Added a read timeout and improved proxy and session token handling.</li><li>Fixed JSON output for responses that contain date and time values.</li><li>Added a message ID table view to **Send Message**.</li></ul> |
| v1.4 | July 23, 2026    | Resolved an issue where the integration fails due to deprecated dependency warnings. |
| v1.3 | August 19, 2025  | Added IAM Role Support. Users can now authenticate using an AWS IAM Role in addition to access key–based authentication. |
| v1.2 | June 15, 2023    | Updated the integration with Environmental Variables. |
| v1.1 | March 3, 2023    | Updated the integration field labels. |
| | January 30, 2023 | Initial release of the AWS Simple Notification Service integration. |
