---
id: sumo-logic-slack-extension
title: Sumo Logic Slack Extension
sidebar_label: Sumo Logic Slack Extension
description: Learn how to use the Sumo Logic Slack Extension, an inbound integration that lets you talk to Mobot and use Sumo Logic capabilities in Slack.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

## Overview

Use the **Workspaces** tab of the Sumo Logic Slack Extension (Preview) in the App Catalog to connect Slack workspaces to Sumo Logic and see their status.

To open it, go to **App Catalog > Integrations > Inbound Integrations > Sumo Logic Slack Extension > Workspaces**.

<img src={useBaseUrl('img/integrations/inbound-slack-entension.png')} alt="Inbound Slack Extension" style={{border: '1px solid gray'}} width="800" />

| Fields | Description |
|:--|:--|
| **Search** | Filters the list of workspaces by name. |
| **Connect Workspace** | Starts the flow to connect a Slack workspace to Sumo Logic. [Learn more](#connect-a-workspace) |
| **Workspace** | The name of the connected Slack workspace. |
| **Status** | The connection state, for example **Connected**. |
| **More options** (⋮) | Opens actions for that workspace. For example, [Disconnect](#disconnect-a-workspace). |

:::note
Workspaces that are waiting for approval from your Slack Workspace Admin do not appear in the list. After the admin approves, come back and choose **Connect Workspace**.
:::

## Connect a workspace

1. In the **Workspaces** tab, select **+ Connect Workspace**.
2. You are redirected to the vendor platform to sign in and authorize access. Sign in to **Slack** and approve access for the workspace.
3. Confirm the workspace appears in the list with the status **Connected**.

## Disconnect a workspace

Follow the steps below to remove your workspace:

1. [**New UI**](/docs/get-started/sumo-logic-ui). To access the integrations, in the main Sumo Logic menu select **App Catalog > Integrations > Inbound Integrations**.
1. Click the required integration card.
1. Under **Workspaces** tab, click the verticle ellipses and select **Disconnect**.<br/><img src={useBaseUrl('img/integrations/disconnect-integration.png')} alt="Disconnect Integration" style={{border: '1px solid gray'}} width="800" />
1. Review the confirmation message and click **Disconnect** to confirm it.<br/><img src={useBaseUrl('img/integrations/disconnect-confirmation-message.png')} alt="Disconnect Confirmation Message" style={{border: '1px solid gray'}} width="500" />

This revokes your authorization and you lose access to all its tools until reconnected, and permissions set for it must be set again. Other users and the connection itself are not affected.