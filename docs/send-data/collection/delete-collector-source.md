---
id: delete-collector-or-source
title: Delete a Collector or Source
sidebar_label: Delete a Collector or Source
description: You can delete a Collector or Source from Sumo Logic.
---

Deleting a collector deregisters it with Sumo Logic. This cannot be undone. Installed collectors shut down when receiving a 401 response that its credentials are no longer accepted. The collector and its sources are removed from the **Collection** page. Data already collected is not affected and is still searchable.

You can recreate Collectors and sources with the same names so searches include data from the new and deleted Collectors. Be sure to adjust your sources so they do not reingest data that was already collected by the deleted Collector.

To delete a collector or source from the web application:

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. Find the collector or source you want to remove, and click **Delete**.
1. Click **OK** to confirm.
