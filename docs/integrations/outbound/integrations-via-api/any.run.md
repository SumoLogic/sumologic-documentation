---
title: ANY.RUN
description: ''
---
import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/logos/any.run.png')} alt="any.run" width="80"/>

***Version: 1.6.1  
Updated: December 15, 2026***

Using the integration with [ANY.RUN](https://any.run/api-documentation/), you can detonate files and URLs and gather the detonation reports.

## Actions

* **Detonate File** (*Enrichment*) - Detonate a file.
* **Detonate URL** (*Enrichment*) - Detonate a URL.
* **Get Report** (*Enrichment*) - Gather detonation report.

## ANY.RUN configuration

Sign in to ANY.RUN. Click on your profile on the left menu. In the API and Limits tab generate your API KEY and copy it.

## Configure ANY.RUN in Automation Service and Cloud SOAR

import IntegrationsAuth from '../../../reuse/integrations-authentication.md';
import IntegrationCertificate from '../../../reuse/automation-service/integration-certificate.md';
import IntegrationEngine from '../../../reuse/automation-service/integration-engine.md';
import IntegrationLabel from '../../../reuse/automation-service/integration-label.md';
import IntegrationProxy from '../../../reuse/automation-service/integration-proxy.md';
import IntegrationTimeout from '../../../reuse/automation-service/integration-timeout.md';

<IntegrationsAuth/>

* <IntegrationLabel/>
* **URL**. Enter the ANY.RUN URL. The default value is `https://api.any.run`

* **API Key**. Enter the API key you copied [above](#anyrun-configuration).
* <IntegrationCertificate/>
* <IntegrationTimeout/>
* <IntegrationEngine/>
* <IntegrationProxy/>

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/integrations/misc/anyrun-configuration.png')} style={{border:'1px solid gray'}} alt="ANY.RUN configuration" width="400"/>

For information about ANY.RUN, see [ANY.RUN documentation](https://any.run/api-documentation/).

## Troubleshooting

* `URL to detonate is required`. Enter a value in the **URL** field of **Detonate URL**.
* `File to detonate is required` or `File not found`. Enter a file path in **Detonate File** and confirm the file exists at that path.
* `Task ID is required`. In **Get Report**, enter the task ID returned by **Detonate File** or **Detonate URL**.
* `file parameter was not provided`. This error occurred in **Detonate URL** on versions earlier than 1.6.0. Update the integration to version 1.6.0 or later.
* Other errors from ANY.RUN, such as an invalid API key. The action returns the message from the ANY.RUN API. Check the message, and confirm the **API Key** and **URL** in the integration configuration.
* **Get Report** takes a long time. The action waits and retries while the ANY.RUN analysis status is `in progress`, and returns the report when the analysis finishes.

## Change Log

| Version | Date              | Description |
|:--------|:------------------|:--|
| v1.6.1 | December 15, 2026 | Improved field hints for the integration and its actions. Hints now cover accepted formats and examples, allowed values, defaults, limits, and where to find IDs and credentials. |
| v1.6.0  | December 11, 2026 | Fixed the **Detonate URL** action failing with the error "file parameter was not provided". **Detonate URL** now sends `obj_type=url`, and **Detonate File** now sends `obj_type=file` explicitly. |
| v1.5    | April 13, 2026    | Upgraded the `python3_generic` Docker image (Python 3.8) to `python3_12_generic` (Python 3.12) to address Python 3.8 end-of-life and improve security and performance. |
| v1.4    | February 04, 2025 | Updated the **Get Report** action with environmental variables. |
| v1.3    | June 15, 2023     | Updated the integration with environmental variables. |
|         | February 13, 2023 | Refactored the integration. |
|         | February 21, 2020 | Initial release of the ANY.RUN integration. |
