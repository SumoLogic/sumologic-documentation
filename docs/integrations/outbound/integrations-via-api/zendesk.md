---
title: Zendesk
description: ''
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/logos/zendesk.png')} alt="Zendesk icon" width="100"/>

***Version: 1.6.0  
Updated: December 10, 2026***

[Zendesk](https://www.zendesk.com/) enhances customer service security with advanced encryption and access controls to safeguard interactions.
This integration streamlines ticket lifecycle management, from creation to restoration, and enriches user engagement with comprehensive data retrieval.

## Actions

* **Create Ticket** *(Notification)* - Creates a new ticket.
* **Delete Ticket** *(Containment)* - Delete a ticket by ID.
* **Get Ticket Details** *(Enrichment)* - Retrieve information about an existing ticket by ID.
* **List Tickets** *(Enrichment)* - Fetch a detailed list with all tickets.
* **List Users** *(Enrichment)* - Fetch a detailed list with all users.
* **Restore Deleted Ticket** *(Containment)* - Restore previously deleted ticket by ID.
* **Update Ticket** *(Notification)* - Update an existing ticket by ID.

## Zendesk configuration

This integration supports the following authentication methods:

* OAuth (recommended). This method uses the client credentials grant, which requires a confidential OAuth client. Actions are performed as the user who created the client. To create a client, see [Using OAuth authentication with your application](https://support.zendesk.com/hc/en-us/articles/4408845965210-Using-OAuth-authentication-with-your-application). To learn about the grant type, see [OAuth Tokens for Grant Types](https://developer.zendesk.com/api-reference/ticketing/oauth/grant_type_tokens/).
* Username and API token. For setup instructions, see [Managing API token access to the API](https://support.zendesk.com/hc/en-us/articles/4408889192858-Managing-access-to-the-Zendesk-API#topic_tcb_fk1_2yb).
* Username and password. For setup instructions, see [Managing password access to the API](https://support.zendesk.com/hc/en-us/articles/4408889192858-Managing-access-to-the-Zendesk-API#topic_zbv_ck1_2yb).

:::important
Zendesk is deprecating basic authentication (username with an API token or password). Use OAuth for new connections, and update existing connections to OAuth to avoid disruption. Basic authentication remains available for backward compatibility.
:::

Consult the guide for your chosen authentication method to activate the API and generate the necessary credentials.

## Configure Zendesk in Automation Service and Cloud SOAR

import IntegrationsAuth from '../../../reuse/integrations-authentication.md';
import IntegrationCertificate from '../../../reuse/automation-service/integration-certificate.md';
import IntegrationEngine from '../../../reuse/automation-service/integration-engine.md';
import IntegrationLabel from '../../../reuse/automation-service/integration-label.md';
import IntegrationProxy from '../../../reuse/automation-service/integration-proxy.md';
import IntegrationTimeout from '../../../reuse/automation-service/integration-timeout.md';

<IntegrationsAuth/>
* <IntegrationLabel/>
* **URL**. Enter your Zendesk URL, for example, `https://your-domain.zendesk.com`.

* **Authentication Type**. Select the authentication method. For OAuth, select **OAuth (Client Credentials)**.

* **Client ID**. Enter the client ID of your Zendesk OAuth client. Required for OAuth authentication.

* **Client Secret**. Enter the client secret of your Zendesk OAuth client. Required for OAuth authentication.

* **Scope**. Enter a space-separated list of OAuth scopes, for example, `tickets:read tickets:write users:read`. Required for OAuth authentication. A scope that is too narrow causes `403` or `invalid_scope` errors.

* **Username**. Enter the username of a Zendesk admin user authorized to authenticate the integration. Required for API token or password authentication.

* **API Token**. Enter your [Zendesk API token](https://support.zendesk.com/hc/en-us/articles/4408889192858-Managing-access-to-the-Zendesk-API#topic_bsw_lfg_mmb). For API token or password authentication, enter either an API token or a password.

* **Password**. Enter the password for the admin user.
* <IntegrationTimeout/>
* <IntegrationCertificate/>
* <IntegrationEngine/>
* <IntegrationProxy/>

<img src={useBaseUrl('/img/platform-services/automation-service/app-central/integrations/misc/zendesk-configuration.png')} style={{border:'1px solid gray'}} alt="Zendesk configuration" width="400"/>

For information about Zendesk, see [Zendesk documentation](https://www.zendesk.com/service/ticketing-system/documentation/).

## Troubleshooting

If the connection test or an action fails, the integration returns the error message from Zendesk when one is available. Use the following to resolve common errors.

### Connection and authentication errors

| Error | Cause and fix |
|:--|:--|
| `Client ID and Client Secret are required for OAuth (Client Credentials) authentication` | **Authentication Type** is set to **OAuth (Client Credentials)**, but **Client ID** or **Client Secret** is empty. Enter both values. |
| `Scope is required for OAuth (Client Credentials) authentication` | **Scope** is empty. Enter a space-separated list of scopes, for example, `tickets:read tickets:write users:read`. |
| `invalid_scope` or `403` | The scopes in **Scope** are too narrow for the action, or the scope is not allowed for your OAuth client. Add the scopes the action needs. For example, add `tickets:write` to create, update, delete, or restore tickets, and `users:read` to list users. |
| `401` or `invalid_client` | The client ID or client secret is incorrect, or the OAuth client is not a confidential client. Verify the values, and confirm the client is confidential. |
| `Authentication failed: no access token returned` | Zendesk accepted the request but did not return an access token. Verify your Zendesk URL, client ID, client secret, and scopes, and try again. |
| `Username is required for Basic authentication` | **Authentication Type** is set to **Basic (API Token / Password)**, but **Username** is empty. Enter the email address of the Zendesk admin user. |
| `Please provide either token or password` | Basic authentication needs an API token or a password. Enter one in **API Token** or **Password**. |
| `Invalid auth_type` | **Authentication Type** has an unsupported value. Select **Basic (API Token / Password)** or **OAuth (Client Credentials)**. |

:::tip
Actions run as the Zendesk user who created the OAuth client. If an action returns a permission error, check that this user has the Zendesk role permissions needed for the action, such as permission to delete tickets.
:::

### Action input errors

| Action | Error | Cause and fix |
|:--|:--|:--|
| Get Ticket Details, Update Ticket, Delete Ticket, Restore Deleted Ticket | `Please provide integer value for Ticket ID field` | **Ticket ID** must be a whole number, for example, `1234`. |
| List Tickets, List Users | `Please provide integer value for Page field` | **Page** must be a whole number. |
| List Tickets, List Users | `Max Records must be at least 1` | Enter a **Max Records** value of 1 or higher. If you leave it empty, the action returns up to 100 records. |

### Existing connections after upgrading

Existing connections keep working after you upgrade to version 1.6.0. **Authentication Type** defaults to **Basic (API Token / Password)**. To move a connection to OAuth, edit it, set **Authentication Type** to **OAuth (Client Credentials)**, and enter the **Client ID**, **Client Secret**, and **Scope**.

## Change Log

| Version | Date | Description |
|:--|:--|:--|
| v1.6.0 | December 10, 2026 | Added OAuth authentication for the integration and all of its actions. Zendesk is deprecating basic authentication (username with an API token or password), so use OAuth for new and existing connections. Username with API token or password remains available for backward compatibility. |
| v1.5 | April 30, 2026 | Upgraded the `python3_generic` Docker image (Python 3.8) to `python3_12_generic` (Python 3.12) to address Python 3.8 end-of-life and improve security and performance. |
| v1.4 | March 21, 2024 | <ul><li>Changed the "Description" field type to textarea in the **Create Ticket** action.</li><li>Changed the "Comment" field type to textarea in the **Update Ticket** action.</li></ul> |
| v1.3 | July 6, 2023 | Updated the **Create Ticket** and **Update Ticket** actions. |
| v1.2 | June 21, 2023 | Changed the **Ticket** and **Update Ticket** actions type to Notification. |
| v1.1 | June 21, 2023 | Updated the integration with Environmental Variables. |
| | June 17, 2021 | Initial release of the Zendesk integration. |

## Additional resources

For Zendesk, Sumo Logic offers the [Zendesk source](/docs/send-data/hosted-collectors/cloud-to-cloud-integration-framework/zendesk-source/) and the [Zendesk app](/docs/integrations/saas-cloud/zendesk/) to collect and visualize your Zendesk data.