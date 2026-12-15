---
title: Abnormal Security
description: ''
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/logos/abnormal-security.png')} alt="Abnormal security" width="90"/>

***Version: 1.4.1  
Updated: December 15, 2026***

[Abnormal Security](https://abnormal.ai/) provides advanced email security to prevent credential phishing, business email compromise, account takeover, and more.

## Actions

* **List Threats** *(Enrichment)* - Get a list of threats.
* **Get Threat Details** *(Enrichment)* - Get details of a threat.
* **List Cases** *(Enrichment)* - Get a list of Abnormal cases identified by Abnormal Security.
* **Get Case Details** *(Enrichment)* - Get details of an Abnormal case.
* **Get Case Action Status** *(Enrichment)* - Check the status of an action requested on a case.
* **Get Threat Action Status** *(Enrichment)* - Check the status of an action requested on a threat.
* **List Abuse Mailbox Campaigns** *(Enrichment)* - Get a list of campaigns submitted to Abuse Mailbox.
* **Get Abuse Mailbox Campaign Details** *(Enrichment)* - Get details of an Abuse Mailbox campaign.
* **Get Employee Identity Analysis** *(Enrichment)* - Get employee identity analysis (Genome) data.
* **Get Employee Information** *(Enrichment)* - Get employee information.

## Configure Abnormal Security in Automation Service and Cloud SOAR

import IntegrationsAuth from '../../../reuse/integrations-authentication.md';
import IntegrationCertificate from '../../../reuse/automation-service/integration-certificate.md';
import IntegrationEngine from '../../../reuse/automation-service/integration-engine.md';
import IntegrationLabel from '../../../reuse/automation-service/integration-label.md';
import IntegrationProxy from '../../../reuse/automation-service/integration-proxy.md';
import IntegrationTimeout from '../../../reuse/automation-service/integration-timeout.md';

<IntegrationsAuth/>

* <IntegrationLabel/>
* **URL API**. Enter your [Abnormal Security API](https://abnormalsecurity.my.site.com/knowledgebase/s/article/Abnormal-REST-API-Integration) URL. The default is `https://api.abnormalplatform.com`

* **Token**. Enter your [token](https://abnormalsecurity.my.site.com/knowledgebase/s/article/Abnormal-REST-API-Integration) retrieved from Abnormal Security. 
* <IntegrationCertificate/>
* <IntegrationTimeout/>
* <IntegrationEngine/>
* <IntegrationProxy/>

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/integrations/misc/abnormal-security-configuration.png')} style={{border:'1px solid gray'}} alt="Abnormal Security configuration" width="400"/>

For information about Abnormal Security, see [Abnormal Security documentation](https://abnormalsecurity.my.site.com/knowledgebase/s/).

## Category

Email Security

## Troubleshooting

* Authentication errors (401 or 403). Confirm the **Token** in the integration configuration is valid and has the permissions required by the action. Also confirm the IP address of the engine running the action is on the allowlist in Abnormal Security.
* Connection errors or `404`. Confirm the **URL API** value is `https://api.abnormalplatform.com` or the URL for your Abnormal Security region, with no trailing path.
* `Page Size must be 1 or greater` or `Please provide integer value`. In the list actions, enter whole numbers of 1 or greater in **Page Size** and **Page Number**, or leave them blank.
* Other errors from Abnormal Security. The action returns the message from the Abnormal Security API. Check the message, and review the [Abnormal Security REST API documentation](https://abnormalsecurity.my.site.com/knowledgebase/s/article/Abnormal-REST-API-Integration).

## Change Log

| Version | Date | Description |
|:--|:--|:--|
| v1.4.1 | December 15, 2026 | Improved field hints for the integration and its actions. Hints now cover accepted formats and examples, allowed values, defaults, limits, and where to find IDs and credentials. |
| v1.4.0 | December 14, 2026 | Fixed an issue where Abnormal Security actions failed with a `src property must be a valid json object` error. Improved the reliability of all actions and the error messages returned when a request fails. |
| v1.3 | April 13, 2026 | Upgraded the `python3_generic` Docker image (Python 3.8) to `python3_12_generic` (Python 3.12) to address Python 3.8 end-of-life and improve security and performance. |
| v1.2 | June 21, 2023 | Removed trailing spaces from the integration. |
| v1.1 | May 18, 2023 | Updated the integration fields with environmental variables and improved error handling. |
| | October 21, 2022 | Initial release of the Abnormal Security integration. |

## Additional resources

For Abnormal Security, Sumo Logic offers the [Abnormal Security source](/docs/send-data/hosted-collectors/cloud-to-cloud-integration-framework/abnormal-security-source/) and the [Abnormal Security app](/docs/integrations/saas-cloud/abnormal-security/) to collect and visualize your Abnormal Security data.