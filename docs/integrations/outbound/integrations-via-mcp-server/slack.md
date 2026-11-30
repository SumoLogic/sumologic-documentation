---
id: slack
title: Slack
sidebar_label: Slack
description: Learn how to connect the Slack MCP server to Sumo Logic so that DojoAI agents and playbook automation workflows can use Slack tools using your Slack account.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

This page covers how to connect the Slack MCP server to Sumo Logic. For the general setup steps and the list of redirect URLs, see [Set up an integration via MCP](/docs/integrations/outbound/integrations-via-mcp-server/setup-integration-via-mcp/).

- Slack only lets internal apps and apps published in the Slack Marketplace use its MCP server.
- An app that is shared with other workspaces, but not listed in the Marketplace is rejected.
- Create the app as an internal app in the workspace you want to connect, and do not enable public distribution for it.

## Prerequisites

Before you start, make sure you have:
- A Slack workspace where you are a Workspace Owner, or a member who is allowed to create apps.
- Permission in Sumo Logic to add MCP servers and API integrations.
- The redirect URL for your Sumo Logic deployment, from the redirect URL table on the [parent page](/docs/integrations/outbound/integrations-via-mcp-server/setup-integration-via-mcp/#redirect-callback-urls).
- A workspace owner or app manager credibility, if your workspace requires approval for apps.

## Authentication method

Slack signs each person in with their own account, using OAuth 2.0 (Authorization code). Sumo Logic acts as that person and can only reach what they can reach in Slack. Slack does not support automatic client registration, so you need to provide the app yourself.

| Method | Who is signed in | What you set up on Slack |
|:--|:--|:--|
| OAuth 2.0 (Authorization code) - Use your own credentials | Each user, with their own Slack account. | Create an internal Slack app, and enter its client ID and secret in Sumo Logic. |

## Vendor configuration

### Create the Slack app

1. Singn in to the [Slack API apps page](https://api.slack.com/apps) as a workspace owner (or a member allowed to create apps) of the workspace you want to connect, and click **Create New App**.
1. Choose **From scratch** (or **From a manifest** if your team provides one). Enter an app name and pick the workspace.
1. Open **Agents** (or the MCP settings of the app) and turn on the **Slack Model Context Protocol (MCP) Server** toggle.
1. Open **OAuth & Permissions** and configure the following:
    | Where in Slack | What to enter |
    |:--|:--|
    | **Redirect URLs** | Click **Add New Redirect URL** and enter the redirect URL for your Sumo Logic deployment, copied exactly from the redirect URL table on the [parent page](/docs/integrations/outbound/integrations-via-mcp-server/setup-integration-via-mcp/#redirect-callback-urls). It must be HTTPS and match exactly. Then click **Save URLs**. |
    | **User Token Scopes** | Add the [scopes](#scopes) for the tools you want. |
    | **Proof Key for Code Exchange (PKCE)** | Turn on if the setting is offered. |

{/* TO CONFIRM: the exact menu name for the MCP toggle in the current Slack app settings, and whether the PKCE setting is offered. */}

{/* Screenshot placeholders: Create New App dialog; OAuth & Permissions with the redirect URL; User Token Scopes list; the MCP toggle. */}

#### Scopes

Add these as **User Token Scopes**, not Bot Token Scopes. Add only what your users need.

| To allow | Scopes |
|:--|:--|
| Search messages, files, and people | `search:read.public`, `search:read.private`, `search:read.im`, `search:read.mpim`, `search:read.files`, `search:read.users` |
| Read channels and messages | `channels:read`, `channels:history`, `groups:read`, `groups:history`, `im:read`, `im:history`, `mpim:read`, `mpim:history` |
| Read users and workspace details | `users:read`, `users:read.email`, `users.profile:read`, `team:read` |
| Send messages | `chat:write` |
| Create channels and direct messages | `channels:write`, `groups:write`, `im:write`, `mpim:write` |
| Canvases and lists | `canvases:read`, `canvases:write`, `lists:read`, `lists:write` |
| Files | `files:read`, `files:write` |
| Reactions | `reactions:read`, `reactions:write` |
| Emoji | `emoji:read` |

{/* TO CONFIRM: the minimum scope set the Slack MCP tools require. Check the Slack tool list for the tools you plan to use. */}

### Client ID and secret

1. Open **Basic Information** in the app settings.
1. Under **App Credentials**, copy the **Client ID** and the **Client Secret**.

### Approve the app in the workspace

If the workspace requires approval for apps, a workspace owner or app manager needs to approve it. Enterprise Grid organizations always require approval. Members can submit a request, and an admin approves it from the app management page of the workspace.

## Connection setup in Sumo Logic

### OAuth 2.0 (Authorization code) - Use your own credentials

Follow the steps below to configure the connection:
1. [**New UI**](/docs/get-started/sumo-logic-ui). To access the integrations, in the main Sumo Logic menu select **App Catalog > Integrations > Outbound Integrations**.
1. Click the **Slack** card.
1. Click **Connect** to open the **Connect Slack MCP** configuration panel.
1. Enter the connection name.
1. Under **Authentication configuration**, select **OAuth 2.0 (Authorization code)**.
1. Under **Authorization**, select **Use your own credentials**.
1. Add the Client ID and Client Secret collected from the [Slack platform](#client-id-and-secret).
1. Add the user token scopes you added in Slack, separated by spaces.
1. Click **Connect**.
1. In Slack, review and approve access.

Each user then clicks **Connect** and approves access in Slack.

## Troubleshoot

| Symptom | What to check |
|:--|:--|
| Sign in works but tool calls say the app is not approved. | The app may be shared with other workspaces without being listed, which the Slack MCP server rejects. Make it an internal app in the workspace. Also check that a Workspace Owner has approved the app. |
| Slack says the redirect URL is not valid. | The URL on the app needs to match the URL for your deployment exactly. |
| A tool says it is missing permission. | The scope is not on the app. Add the user token scope, reinstall the app, and connect again. |
| Requests are rejected after setup. | If the app has an IP allowlist, the Sumo Logic addresses need to be on it. |
| Message history is slow or limited. | Slack limits history calls for apps that are not in the Marketplace. |

{/* TO CONFIRM: the current Slack history call limits. */}
