---
id: application-components
title: Application Components Solution
sidebar_label: Application Components Solution
description: Group and monitor related application components with pre-configured dashboards to quickly identify and troubleshoot issues.
---

The Application Components Solution allows a better structure and grouping of various application components. This provides the ability to easily monitor and troubleshoot potential issues with applications.

Pre-configured [dashboards](/docs/dashboards) available for application components solve many common use cases:
* Identifying which part of the infrastructure is experiencing problems.
* Reviewing the overall health of specific components to quickly narrow down the scope of troubleshooting.
* Minimizing the troubleshooting time by providing all relevant information in the right context.

:::warning Limitations
This solution is supported only for the following apps:
* [Cassandra](/docs/integrations/databases/cassandra)
* [Couchbase](/docs/integrations/databases/couchbase)
* [Elasticsearch](/docs/integrations/databases/elasticsearch)
* [MariaDB](/docs/integrations/databases/mariadb)
* [Memcached](/docs/integrations/databases/memcached)
* [MongoDB](/docs/integrations/databases/mongodb)
* [MySQL](/docs/integrations/databases/mysql)
* [Oracle](/docs/integrations/databases/oracle)
* [PostgreSQL](/docs/integrations/databases/postgresql)
* [Redis](/docs/integrations/databases/redis)
* [SQL Server](/docs/integrations/microsoft-azure/sql-server)
:::

## Installation

To use the Application Components Solution, you'll need to install a [Terraform](/docs/api/about-apis/terraform-with-sumo-logic/) automation script.

The Terraform script performs the following actions:
* Creates Application Components View hierarchy in [monitoring dashboards](/docs/dashboards/explore-view/).
* Sets up Sumo Logic Field Extraction Rules ([FERs](/docs/manage/field-extractions)) to enrich the data.
* Installs Sumo Logic apps (database apps and the app components app) in the Admin Recommended folder.
* Creates [fields](/docs/manage/fields).
* Installs monitors for each of the selected databases.

### Ensure account access

1. Before you begin, make sure you have access to the Sumo Logic console.

   :::info Required permissions
   You'll need the following [role capabilities](/docs/manage/users-roles/roles/role-capabilities/):

   * Manage field extraction rules
   * View Fields
   * View Field Extraction Rules
   * Manage Collectors
   * View Collectors
   * Manage Fields
   * Manage Connections
   * Manage Content

   If you want to deploy in the Admin Recommended folder, you may need the [Content Admin](/docs/manage/content-sharing/admin-mode) role.
   :::
1. Using instructions in [Access Keys](/docs/manage/security/access-keys), generate an access key and access ID for a user with the Manage Monitors role capability in Sumo Logic. To identify which deployment your Sumo Logic account is using, see [Sumo Logic endpoints by deployment and firewall security](/docs/api/about-apis/authentication-and-endpoints#sumo-logic-endpoints-by-deployment-and-firewall-security).
1. Install [Git](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git).


### Set up your Terraform environment

1. [Download and install Terraform 0.13](https://www.terraform.io/downloads.html) or later. To check your installed Terraform version, run the following command:
   ```bash
   terraform --version
   ```
2. Install the latest version of [curl](https://curl.haxx.se/download.html).
3. Install the latest version of the [jq command-line JSON parser](https://github.com/stedolan/jq/wiki/Installation). This is required for running the `fields.sh` batch file.

### Configure your Terraform script

1. Clone the following Sumo Logic repository:
   ```bash
   git clone https://github.com/SumoLogic/sumologic-solution-templates
   ```
1. Initialize the Terraform working directory by navigating to the directory [sumologic-solution-templates/app-components](https://github.com/SumoLogic/sumologic-solution-templates/tree/master/application-components) and then running:
   ```bash
   terraform init
   ```

This will install the required Terraform providers, including [Null](https://www.terraform.io/docs/providers/sumologic/index.html), [Sumo Logic Provider](https://www.terraform.io/docs/providers/sumologic/index.html), [Time Provider](https://registry.terraform.io/providers/hashicorp/time/latest/docs), and [Random Provider](https://registry.terraform.io/providers/hashicorp/random/latest/docs).

By default, all other parameters are set up to automatically collect logs and metrics, and install apps and monitors. If you need to configure or override additional parameters, you can do so in the [main.auto.tfvars file](https://github.com/SumoLogic/sumologic-solution-templates/blob/master/aws-observability-terraform/main.auto.tfvars).

### Configure required parameters

**Parameter**: `sumologic_environment`<br/>
**Required**: Yes <br/>
**Description**: This is your Sumo Logic Deployment. Enter au, ca, de, eu, jp, us2, fed, or us1. See [Sumo Logic endpoints by deployment and firewall security](/docs/api/about-apis/authentication-and-endpoints#sumo-logic-endpoints-by-deployment-and-firewall-security) for more information.

---
**Parameter**: `sumologic_access_id`<br/>
**Required**: Yes <br/>
**Description**: Your Sumo Logic Access ID. See [Create an access key](/docs/manage/security/access-keys#create-an-access-key) for more information.

---
**Parameter**: `sumologic_access_key`<br/>
**Required**: Yes <br/>
**Description**: Your Sumo Logic Access Key, which is used for Sumo Logic API calls. See [Access Keys](/docs/manage/security/access-keys) for more information.

---
**Parameter**: `sumologic_organization_id`<br/>
**Required**: Yes <br/>
**Description**: Your Sumo Logic Organization ID. You can find your org on the Preferences page in the Sumo Logic UI. Your org ID will be used to configure the IAM Role for Sumo Logic AWS Sources. For more information, see your [preferences](/docs/get-started/account-settings-preferences#my-profile).

### Configure app and component parameters

**Parameter**: `apps_folder_installation_location` <br/>
**Required**: No <br/>
**Description**: Specify the location where the Sumo Logic apps/dashboards will be installed. Allowed values are "Admin Recommended Folder" and "Personal Folder".

---
**Parameter**: `share_apps_folder_with_org` <br/>
**Required**: No <br/>
**Description**: Indicates if Apps folder should be shared (view access) with the entire organization. Set true to enable or false to disable.

---
**Parameter**: `components_on_kubernetes_deployment` <br/>
**Required**: No <br/>
**Description**: Provide comma separated list of application components deployed on kubernetes environment for which Sumo Logic resources needs to be created. Allowed values are "Memcached, Cassandra,elasticsearch,SQL server, MongoDB, MySQL, PostgreSQL, Redis, MariaDB, Couchbase, Oracle".

---
**Parameter**: `components_on_non_kubernetes_deployment` <br/>
**Required**: No <br/>
**Description**: Provide comma separated list of application components deployed on non-kubernetes environment for which Sumo Logic resources needs to be created. Allowed values are "Memcached, Cassandra, Elasticsearch, SQLserver, MongoDB, MySQL, PostgreSQL, Redis, MariaDB, Couchbase, Oracle".

### Configure monitor parameters

**Parameters**: `memcached_data_source`, `redis_data_source`, `sqlserver_data_source`, `mysql_data_source`, `postgresql_data_source`, `cassandra_data_source`, `couchbase_data_source`, `elasticsearch_data_source`, `mariadb_data_source`, `mongodb_data_source`, `oracle_data_source` <br/>
**Required**: No <br/>
**Description**: Provide cluster filters for each of the component’s monitors. For example, if you want to set up monitors only for cassandra clusters starting with `db_cluster` prefix search in your prod environment, you can set `cassandra_data_source=db_system=cassandra AND db_cluster=prod* and environment=prod`. This assumes you have set the respective tags (`environment`, `db_cluster` and `db_system`) while configuring collection.

---
**Parameter**: `monitors_disabled` <br/>
**Required**: No <br/>
**Description**: Set it to `false` to enable the monitors. By default, they are disabled.

---
**Parameters**: `email_notifications_critical`, `email_notifications_warning`, `email_notifications_missingdata` <br/>
**Required**: No <br/>
**Description**: To send notification from the monitors as email set these parameters for critical, warning and missing data monitors respectively. Update the recipients in the below example.
```hcl
email_notifications_critical = [
   {
     connection_type       = "Email",
     recipients            = ["abc@example.com"],
     subject               = "Monitor Alert: {{TriggerType}} on {{Name}}",
     time_zone             = "PST",
     message_body          = "Triggered {{TriggerType}} Alert on {{Name}}: {{QueryURL}}",
     run_for_trigger_types = ["Critical", "ResolvedCritical"]
   }
 ]
```

---
**Parameters**: `connection_notifications_critical`, `connection_notifications_warning`, `connection_notifications_missingdata` <br/>
**Required**: No <br/>
**Description**: To configure notification via pagerduty or webhook set these parameters for critical, warning and missing data monitors respectively. See [Set Up Webhook Connections](/docs/alerts/webhook-connections/set-up-webhook-connections) for creating payloads with other connection types.
```hcl
connection_notifications_critical = [
    {
      connection_type       = "PagerDuty",
      connection_id         = "<CONNECTION_ID>",
      payload_override      = "{\"service_key\": \"your_pagerduty_api_integration_key\",\"event_type\": \"trigger\",\"description\": \"Alert: Triggered {{TriggerType}} for Monitor {{Name}}\",\"client\": \"Sumo Logic\",\"client_url\": \"{{QueryUrl}}\"}",
      run_for_trigger_types = ["Critical", "ResolvedCritical"]
    },
    {
      connection_type       = "Webhook",
      connection_id         = "<CONNECTION_ID>",
      payload_override      = "",
      run_for_trigger_types = ["Critical", "ResolvedCritical"]
    }
  ]
```

Replace `<CONNECTION_ID>` with the connection id of the webhook connection. The webhook connection ID can be retrieved by calling the [API](https://api.sumologic.com/docs/#operation/listConnections).


### Import existing fields and FERs

As part of configuring the Application Components solution, we need to create fields in Sumo Logic org. To import any fields that are already present in Sumo Logic into our Terraform state, run a script. To do so, navigate to the [sumologic-solution-templates/aws-observability-terraform](https://github.com/SumoLogic/sumologic-solution-templates/tree/master/aws-observability-terraform) folder and do the following:

1. Set the following environment variables using the commands below:
   ```bash
   export SUMOLOGIC_ENV="YOUR_SUMOLOGIC_DEPLOYMENT"
   export SUMOLOGIC_ACCESSID="YOUR_SUMOLOGIC_ACCESS_ID"
   export SUMOLOGIC_ACCESSKEY="YOUR_SUMOLOGIC_ACCESS_KEY"
   ```
      Provide your Sumo Logic deployment for the `SUMOLOGIC_ENV` variable. For example: au, ca, de, eu, jp, us2, fed, or us1. For more information on Sumo Logic deployments, see [Sumo Logic endpoints by deployment and firewall security](/docs/api/about-apis/authentication-and-endpoints/#sumo-logic-endpoints-by-deployment-and-firewall-security).
1. Run fields.sh using this command:
   ```
   sh fields.sh
   ```

Going forward, do not modify these fields outside of Terraform.


### Deploy the Application Component Solution

Deploy the Application Components Solution using the Sumo Logic Terraform Script.

Navigate to the directory [sumologic-solution-templates/application-components/](https://github.com/SumoLogic/sumologic-solution-templates/blob/master/application-components/) and execute the following commands:

1. Run `terraform validate`. This will validate the configuration files in the directory.
2. Run `terraform plan` to view the Sumo Logic resources like monitors,apps,fers,fields and hierarchy which will be created/modified by Terraform.
3. Run `terraform apply`.

At the end of the console output, you should see two links, one for Apps Folder and the other for Monitors Folder. You can click them to go to the Sumo Logic portal and view the dashboards and monitors. In case you missed noting down the links after deployment, you can run the `terraform show` command to see those output values again.


## Post installation

### Configure metrics and logs collection

Refer to the documentation for the app you're using. App Components Solution currently supports:
* [Cassandra](/docs/integrations/databases/cassandra)
* [Couchbase](/docs/integrations/databases/couchbase)
* [Elasticsearch](/docs/integrations/databases/elasticsearch)
* [MariaDB](/docs/integrations/databases/mariadb)
* [Memcached](/docs/integrations/databases/memcached)
* [MongoDB](/docs/integrations/databases/mongodb)
* [MySQL](/docs/integrations/databases/mysql)
* [Oracle](/docs/integrations/databases/oracle)
* [PostgreSQL](/docs/integrations/databases/postgresql)
* [Redis](/docs/integrations/databases/redis)
* [SQL Server](/docs/integrations/microsoft-azure/sql-server)

### Configure fields in Sumo Logic

Create the following fields in collection sources both for logs and metrics. This ensures that your logs and metrics are tagged with relevant metadata, which the app dashboards require. For information on setting up fields, see [Fields](/docs/manage/fields).

* `component`
* `db_cluster`
* `db_cluster_address`
* `db_cluster_port`
* `db_system`
* `environment`

### Configuring or updating email notifications

If you haven’t enabled alerts and/or configured notifications through the Terraform procedure outlined above, we highly recommend enabling alerts of interest and configuring each enabled alert to send notifications to other people or services by [adding a monitor](/docs/alerts/monitors/create-monitor).

There are limits to how many alerts can be enabled. See the [Monitors FAQ](/docs/alerts/monitors/monitor-faq).


## Uninstalling the Solution

To uninstall the Application Components Solution deployed using Terraform, navigate to the directory https://github.com/SumoLogic/sumologic-solution-templates/blob/master/application-components and execute the command:
```
terraform destroy
```

This will destroy all resources and configuration previously set up.

Sometimes if the fields are used in other resources like FERs, other collection sources then those fields will not be deleted.


## View Application Components dashboards and alerts

This section shows how to use the [monitoring dashboards](/docs/dashboards/explore-view/) to navigate Application Components hierarchy to view the pre-configured dashboards. As you investigate resources, data appears in the window on the right. Metric and log data are viewable on the same dashboard in one seamless view.


### Navigate Application Components view

To open the Application Components view:
1. [**New UI**](/docs/get-started/sumo-logic-ui). In the main Sumo Logic menu, select **Observability**, and then under **Application Monitoring**, select **Applications**. You can also use the search bar at the top of the screen and enter **Applications**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). Go to the **Home** screen and select **Explore**.
1. In the upper-left corner of the screen, select **Application Components View** from the dropdown menu. An expandable list of your AWS environment hierarchy appears in the panel.
1. Select an environment to view a list of its components.
**Application Components - Environments Overview** appears on the right. This dashboard provides insights into the CRUD activities and monitor errors of each of the components in that environment.
1. Similarly from the expanded environment select a component.
The **Application Components - Database System Overview** dashboard appears in the window on the right. The dashboard provides an at-a-glance view of the different database engines present in the database component and insights on errors occurring across different engines.
1. And then keep on going down the hierarchy to specific entities for each of the components to view dashboards at more granular levels.


## Frequently asked questions

#### How do I configure the solution for new databases that are already running terraform?
Assuming your last terraform application run was successful and you have the tfstate file locally. You can add new components in `components_on_non_kubernetes_deployment` or `components_on_kubernetes_deployment` parameters and rerun `terraform apply`.

#### How do I update the solution if a new version gets released?
1. Back up your **Application Component Solution - Apps** folder and **Application Component Solution - Monitor** folder by exporting the content.
2. Pull the master branch of [the repository](https://github.com/SumoLogic/sumologic-solution-templates/) and run `terraform apply`. It will update all the apps, FERs, hierarchies, fields, and monitors.
3. The above step will deploy new dashboards and new monitors, so after migrating your custom content to these new dashboards, you can delete old FERs and dashboards.

#### How do I view changes introduced in the new version?
See the [CHANGELOG.md file](https://github.com/SumoLogic/sumologic-solution-templates/blob/master/application-components/CHANGELOG.md) for bug fixes or enhancements in the latest solution version.

#### How do I view all resources created by the solution?
See the [RESOURCES.md file](https://github.com/SumoLogic/sumologic-solution-templates/blob/master/application-components/RESOURCES.md) to view all resources and modules present in the solution.

#### If I already have data flowing into Sumo Logic, how do I migrate to this solution?
Existing customers have to perform the below steps:
1. Add `db_cluster_address` and `db_cluster` port in their telegraf configuration as mentioned in the respective component’s collection doc. This is for tagging metrics.
2. Add `db_cluster_address` and `db_cluster_port` in the Sumo Logic source for logs as mentioned in the respective component’s collection doc.
3. Import the existing fields using the `fields.sh` script as described in [Import existing fields and FERs](#import-existing-fields-and-fers). Follow the rest of the sections under [Installation](#installation) to deploy the solution.
4. The above step will deploy new dashboards and new monitors, so after migrating your custom content to these new dashboards, you can delete old FERs and dashboards.
