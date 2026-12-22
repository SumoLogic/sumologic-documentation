---
id: oauth-management
title: OAuth Management APIs
sidebar_label: OAuth Management
description: Use the OAuth Management API (Public Preview) to create and update OAuth clients, rotate client secrets, list available scopes, and revoke user consents.
keywords:
  - oauth client
  - client secret
  - scopes
  - consents
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import ApiIntro from '../reuse/api-intro.md';

<head>
<meta name="robots" content="noindex" />
</head>

<p><a href={useBaseUrl('docs/preview')}><span className="preview-public">Public Preview</span></a></p>

<img src={useBaseUrl('img/icons/security/security.png')} alt="Security icon" width="50"/>

The OAuth Management API allows you to manage the OAuth clients in your organization programmatically, for example to provision clients from a script or to rotate client secrets on a schedule. To learn how OAuth works in Sumo Logic, including authentication flows and how permissions are calculated, see [OAuth Client Setup](/docs/manage/security/oauth).

:::info
This feature is in Public Preview. To participate, contact your Sumo Logic account representative. During Preview, endpoints can change in ways that are not backward compatible.
:::

## Documentation

<ApiIntro/>

| Region code | Region name | AWS region | API endpoint |
|:----|:----|:---|:-----|
| AU | Asia Pacific (Sydney) | ap-southeast-2 | https://api.au.sumologic.com/docs/#tag/oauthManagement |
| CA | Canada (Central) | ca-central-1 | https://api.ca.sumologic.com/docs/#tag/oauthManagement |
| CH | Switzerland (Zurich) | eu-central-2 | https://api.ch.sumologic.com/docs/#tag/oauthManagement |
| DE | EU (Frankfurt) | eu-central-1 | https://api.de.sumologic.com/docs/#tag/oauthManagement |
| ESC | AWS European Sovereign Cloud | eusc-de-east-1 | https://api.esc.sumologic.com/docs/#tag/oauthManagement |
| EU | EU (Ireland) | eu-west-1 | https://api.eu.sumologic.com/docs/#tag/oauthManagement |
| FED | US East (N. Virginia) | us-east-1 | https://api.fed.sumologic.com/docs/#tag/oauthManagement |
| JP | Asia Pacific (Tokyo) | ap-northeast-1 | https://api.jp.sumologic.com/docs/#tag/oauthManagement |
| KR | Asia Pacific (Seoul) | ap-northeast-2 | https://api.kr.sumologic.com/docs/#tag/oauthManagement |
| US1 | US East (N. Virginia) | us-east-1 | https://api.sumologic.com/docs/#tag/oauthManagement |
| US2 | US West (Oregon) | us-west-2 | https://api.us2.sumologic.com/docs/#tag/oauthManagement |

:::info Required permissions

* You need the Administrator role to create OAuth clients.
* Administrators can list all OAuth consents in the organization. Other users can list only the consents they authorized.

:::

<!--TODO: Confirm with the API team the role capabilities each endpoint requires, including get, update, delete, rotate secret, scopes, and delete consent.-->

## Endpoints

All paths are relative to your [API endpoint](/docs/api/about-apis/getting-started/#sumo-logic-endpoints-by-deployment-and-firewall-security).

### OAuth clients

| Action | Method and path |
|:--|:--|
| List clients | `GET /api/v1/oauth/clients` |
| Create a client | `POST /api/v1/oauth/clients` |
| Get a client | `GET /api/v1/oauth/clients/{id}` |
| Update a client | `PUT /api/v1/oauth/clients/{id}` |
| Delete a client | `DELETE /api/v1/oauth/clients/{id}` |
| Rotate a client secret | `PUT /api/v1/oauth/clients/{id}/rotate` |

Rotating a secret generates a new client secret and keeps the same client ID. Update any application that uses the client with the new secret.

### Scopes

| Action | Method and path |
|:--|:--|
| List the scopes you can add to a client | `GET /api/v1/oauth/scopes` |

### Consents

| Action | Method and path |
|:--|:--|
| List consents | `GET /api/v1/oauth/consents` |
| Delete a consent | `DELETE /api/v1/oauth/consents/{consentId}` |
