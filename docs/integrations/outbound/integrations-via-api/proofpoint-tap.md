---
title: Proofpoint TAP
description: ''
---
import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/logos/proofpoint-tap.png')} alt="Proofpoint TAP icon" width="100"/>

***Version: 1.3.1  
Updated: December 15, 2026***

Proofpoint Targeted Attack Protection (TAP) integration which protects against and provides additional visibility into phishing and other malicious attacks.

## Actions

* **List Campaigns** *(Enrichment)* - Gets details for a given campaign.
* **Get Campaign** *(Enrichment)* - Gets a list of IDs of campaigns active in a specified time period.
* **Get Most Attacked Users** *(Enrichment)* - Gets a list of the most attacked users in the organization.
* **Get Top Clickers** *(Enrichment)* - Gets a list of the top clickers in the organization for a specified time period.
* **Get Threat** *(Enrichment)* - A string containing a unique identifier associated with the threat in TAP Dashboard.
* **List Issues** *(Enrichment)* - Get events for clicks to malicious URLs permitted and messages delivered containing a known attachment threat within the specified time period.
* **Blocked Messages** *(Enrichment)* - Fetch events for messages blocked in the specified time period which contained a known threat.
* **Blocked Clicks** *(Enrichment)* - Fetch events for clicks to malicious URLs blocked in the specified time period.
* **Decode URL** *(Containment)* - The URL Decoder allows users to decode URLs which have been rewritten by TAP to their original, target URL.

## Configure Proofpoint TAP in Automation Service and Cloud SOAR

import IntegrationsAuth from '../../../reuse/integrations-authentication.md';
import IntegrationCertificate from '../../../reuse/automation-service/integration-certificate.md';
import IntegrationEngine from '../../../reuse/automation-service/integration-engine.md';
import IntegrationLabel from '../../../reuse/automation-service/integration-label.md';
import IntegrationProxy from '../../../reuse/automation-service/integration-proxy.md';
import IntegrationTimeout from '../../../reuse/automation-service/integration-timeout.md';

<IntegrationsAuth/>
* <IntegrationLabel/>
* **URL**. Enter your Proofpoint TAP API URL. The default is `https://tap-api-v2.proofpoint.com`

* **Service Principal**. Enter your Proofpoint TAP service principal.

* **Secret Key**. Enter the secret key for the service principal.
* <IntegrationCertificate/>
* <IntegrationTimeout/>
* <IntegrationEngine/>
* <IntegrationProxy/>

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/integrations/misc/proofpoint-tap-configuration.png')} style={{border:'1px solid gray'}} alt="Proofpoint TAP configuration" width="400"/>

For information about Proofpoint, see the [Proofpoint website](https://www.proofpoint.com/us/resources/data-sheets/targeted-attack-protection).

## Change Log

| Version | Date | Description |
|:--|:--|:--|
| v1.3.1 | December 15, 2026 | Improved field hints for the integration and its actions. Hints now cover accepted formats and examples, allowed values, defaults, limits, and where to find IDs and credentials. |
| v1.3 | April 30, 2026 | Upgraded the `python3_generic` Docker image (Python 3.8) to `python3_12_generic` (Python 3.12) to address Python 3.8 end-of-life and improve security and performance. |
| v1.1, v1.2 | March 31, 2023 | Refined the integration. |
| | February 4, 2022 | Initial release of the Proofpoint TAP integration. |

## Additional resources

For Proofpoint TAP, Sumo Logic offers the [Proofpoint TAP source](/docs/send-data/hosted-collectors/cloud-to-cloud-integration-framework/proofpoint-tap-source/) and the [Proofpoint TAP app](/docs/integrations/saas-cloud/proofpoint-tap/) to collect and visualize your Proofpoint TAP data.