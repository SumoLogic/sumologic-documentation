---
id: fields
title: Fields
sidebar_label: Fields
description: Manage fields in Sumo Logic to control how log data is parsed and organized, improving search efficiency and enabling advanced data filtering.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Fields allow you to reference log data based on meaningful associations. They act as metadata tags that are assigned to your logs so you can search with them. Each field contains a key-value pair, where the field name is the key. Fields may be referred to as *log metadata fields*.

In addition to defining fields through [field extraction rules](/docs/manage/field-extractions), you can define fields on data sent to Sumo Logic by manually defining them on sources and collectors, as well as dynamically through HTTP headers and tags from Amazon EC2.

The order of precedence for field assignment from highest to lowest is:

1. [Data Pipeline](/docs/manage/data-pipelines)
1. Field Extraction Rule (FER)
1. Amazon EC2 resource tags
1. Amazon EC2 instance information
1. HTTP Header
1. Source
1. Collector

So, if you have a field defined at the collector or source level, and you create a FER against the same source of data with the same field name, the FER will win the field assignment. Pipelines run after FERs, so if a pipeline and a FER use the same field name but extract different values, the pipeline value overwrites the FER value. If they extract the same value under different field names, the message has both fields.

Any fields you want assigned to log data need to exist in a fields schema. Each account has its own fields schema that is available to manage in the Sumo Logic web interface. When a field is defined and enabled in the fields schema it is assigned to the appropriate log data as configured. If a field is sent to Sumo Logic but is not present or enabled in the schema, it’s ignored and marked as **Dropped**.

Fields specified in field extraction rules are automatically added and enabled in your fields schema.

Field management is important to ensure search performance is maintained and you continue to have meaningful fields assigned to your data. You can manage fields defined through any of these methods at any time, to include deleting unneeded fields, see [Manage fields](#manage-fields) for details.

import TerraformLink from '../reuse/terraform-link.md';

:::tip
You can use Terraform to provide a field with the [`sumologic_field`](https://registry.terraform.io/providers/SumoLogic/sumologic/latest/docs/resources/field) resource.

<TerraformLink/>
:::

## About metrics sources, fields, and metadata

Sumo Logic metrics sources also support tagging with fields defined in your fields schema or other metadata that has not been added to your schema.

When creating or updating the configuration of an HTTP source or a collector that has an HTTP source, you assign it a field on the configuration page. If the field does not exist in the schema, you are prompted whether or not you want to **Automatically activate all fields on save**. If you select that option, the field will be added to the  schema and be applied to the logs collected by the collector, and to metrics and logs collected by the HTTP source. If you do not select **Automatically activate all fields on save**, the field will not be saved to your fields schema, and the field will be applied only to the metrics collected by the HTTP source.

When creating or updating the configuration of a Streaming Metrics source, a Host Metrics source, or a Docker source, you can assign it metadata on the source configuration page. Metadata fields you assign in this fashion to these metrics sources do not need to exist in your fields schema and will not be added to the schema.

## Limitations

* Fields created as log metadata and from field extraction rules share the same quota of 200 fields. The Fields page shows how many fields your account is using out of the total available at the bottom of the table as Fields Capacity.
    :::note
    Enterprise and Enterprise Suite users can create a maximum of 400 fields.
    :::
  <img src={useBaseUrl('/img/fields/fields-capacity.png')} alt="Fields capacity" style={{border:'1px solid gray'}} height= "50" width="700"/>
* It can take up to 10 minutes for fields to start being assigned to your data.
* A collector can have up to 10 fields.
* A source can have up to 10 fields.
* An HTTP request is limited to 30 fields.
* A field name (key) is limited to a maximum length of 255 characters.
* A value is limited to a maximum length of 200 characters.
* Fields cannot be used with [Live Tail](/docs/search/live-tail).

## Collector and source fields

Fields can be assigned to a collector and source using the **Fields** input table in the Sumo Logic user interface when creating or editing a collector or source.

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the main Sumo Logic menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**.<br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**.  
1. Create or find and select the collector or source you want to assign fields to.
1. Click the **+Add Field** link in the **Fields** section. Define the fields you want to associate, each field needs a name (key) and value.

    * <img src={useBaseUrl('img/reuse/green-check-circle.png')} alt="Green check circle" width="20"/> A green circle with a check mark is shown when the field exists and is enabled in the fields table schema.
    * <img src={useBaseUrl('img/reuse/orange-exclamation-point.png')} alt="Orange exclamation point" width="20"/> An orange triangle with an exclamation point is shown when the field does not exist in the fields table schema. In this case, you'll see an option to automatically add or enable the nonexistent fields to the fields table schema. If a field is sent to Sumo Logic but isn’t present or enabled in the schema, it’s ignored and marked as **Dropped**.

1. **Automatically activate all fields on save**. 

    If you click **Automatically activate all fields on save**:

    * The field will be saved to your fields schema.
    * The field will be applied to logs collected by the collector or source.
    * If you are adding the field to an HTTP source, or to a collector that has an HTTP source, the field will be applied to the metrics collected by the source.

    If you do not click **Automatically activate all fields on save**:

    * The field will be *not* be saved to your fields schema
    * The field will be applied to logs collected by the collector or source, but because the field will not be added to your fields schema, it will be dropped by Sumo Logic when logs with that field are ingested.
    * If you are adding the field to an HTTP source, or to a collector that has an HTTP source, the field will be applied to the metrics collected by the source.

1. Click **Save**.

  <img src={useBaseUrl('img/fields/edit-collector-fields-name.png')} alt="Edit collector fields name" style={{border: '1px solid gray'}} width="600" />

In the above example, we have created a new field called `cluster` and set the value to `k8s.dev`. With this configuration, any logs sent to this collector will now have this key-value pair associated with it.

With this association, you can search for `cluster=k8s.dev` to return your logs. <br/><img src={useBaseUrl('img/fields/collector-field-search-results.png')} alt="collector field search results" style={{border: '1px solid gray'}} width="800" />

### Using collector API

Use the `fields` parameter with the [Collector API](/docs/api/collector-management) to define fields on a collector or source.

| Parameter | Type | Required? | Description | Access |
|:--|:--|:--|:--|:--|
| fields | JSON Object | No | JSON map of key-value fields (metadata) to apply to the collector or source. | Modifiable |

The following JSON is an example configuration of a Sumo Logic hosted collector with the fields parameter:

```json
{
  "collector":{
    "collectorType":"Hosted",
    "name":"My Hosted Collector",
    "description":"An example Hosted Collector",
    "category":"HTTP Collection",
    "fields": {
        "cluster":"k8s.dev"
    }
  }
}
```

### Using local configuration

Sumo Logic installed collectors can use JSON files to configure their sources when using [local configuration file management](/docs/send-data/use-json-configure-sources/local-configuration-file-management). Use the `fields` parameter in your JSON configuration to define fields on a source.

| Parameter | Type | Required? | Description | Access |
|:--|:--|:--|:--|:--|
| fields | JSON Object | No | JSON map of key-value fields (metadata) to apply to the collector or source. | Modifiable |

The following JSON is an example configuration of a Local File source with the fields parameter:

```json
{
    "api.version":"v1",
    "sources":[
    {
        "name":"Test-Chef",
        "category":"Chef",
        "automaticDateParsing":true,
        "multilineProcessingEnabled":false,
        "useAutolineMatching":false,
        "forceTimeZone":false,
        "timeZone":"UTC",
        "filters":[],
        "cutoffTimestamp":1426057200000,
        "encoding":"UTF-8",
        "fields":{
            "node":"hornetq-livestream-9",
            "deployment":"sumologic",
            "cluster":"k8s.dev"
        },
        "pathExpression":"/home/ubuntu/chef*.log",
        "sourceType":"LocalFile"
    }
  ]
}
```

### HTTP source fields

When uploading log data with HTTP sources you can pass fields in two
ways,

* with the [X-Sumo-Fields HTTP header](#x-sumo-fields-http-header).
* enabling [Extended HTTP Metadata Collection](#extended-http-metadata-collection) on your source.

You can use both methods together. If there is a name collision between a given header and a value passed in X-Sumo-Fields, X-Sumo-Fields takes precedence.

Any fields passed with your data need to exist in your fields schema defined in Sumo Logic. Any fields not defined in Sumo Logic that are passed through a header are dropped. See how to define fields in the [Manage fields](#manage-fields) section.

See [how to upload logs to an HTTP source](/docs/send-data/hosted-collectors/http-source/logs-metrics).

#### X-Sumo-Fields HTTP header

Your fields need to be in a comma separated list of key-value pairs. For example, a cURL command posting data with custom fields would look like:

```bash
curl -v -X POST -H 'X-Sumo-Fields:environment=dev,cluster=k8s' -T /file.txt <HTTP endpoint>
```

#### Extended HTTP metadata collection

When creating or editing your HTTP source that will receive log data add the field `_convertHeadersToFields` with a value of `true`. This field needs to be added to your fields schema to work.

<img src={useBaseUrl('img/fields/convertHeadersToFields.png')} alt="Convert headers to fields" style={{border: '1px solid gray'}} width="500" />

With this field set on your source, headers are processed as metadata fields. For example, a cURL command posting data with custom fields would look like:

```bash
curl -v -X POST -H 'environment: dev' -H 'cluster: k8s' -T /file.txt <HTTP endpoint>
```

#### Reserved headers

The following headers are reserved and can not be used: X-Sumo-Category, X-Sumo-Dimensions, X-Sumo-Fields, X-Sumo-Host, X-Sumo-Metadata, X-Sumo-Name, Webhook-AuthID, Webhook-ValidationCode, and x-amz-sns-topic-arn.

### Tags from EC2

Create a Sumo Logic [AWS Metadata source](/docs/send-data/hosted-collectors/amazon-aws/aws-metadata-tag-source.md) to collect custom tags from EC2 instances running on AWS. An Installed collector automatically pulls [AWS instance identity documents](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-identity-documents.html) (IMDSv2) from instances to get their accountID, availabilityZone, instanceId, instanceType, and region.

Logs ingested by Installed collectors on EC2 instances will be tagged as long as the tag, including instance information tags, exists in the organization's fields schema. See how to define fields in the [Manage fields](#manage-fields) section. EC2 resource tags take precedence over EC2 instance information. Only one AWS Metadata source is required to collect tags from multiple hosts.

Tags are returned in your search results and can be referenced in queries. For information about assigning tags to EC2 instances, see [Tagging Your Amazon EC2 Resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in AWS help. 

### Using fields

Fields can be used in the following ways:

* [Log Search ](/docs/search). Use the key-value pair as a keyword search expression (before the first pipe, \| ).
* [Role Based Access Control](/docs/manage/users-roles/roles) (RBAC). Fields can be used in role search filters to control access to data.
* [Partitions](/docs/manage/partitions), [Scheduled Views](/docs/manage/scheduled-views), and [field extraction rules](/docs/manage/field-extractions). Fields can be used in the scope of partitions, Scheduled Views, and field extraction rules.

:::note
Fields cannot be used with [Live Tail](/docs/search/live-tail).
:::

### Manage fields

Fields in your account are manageable in the Fields page.

[**New UI**](/docs/get-started/sumo-logic-ui/). To access the Fields page, in the main Sumo Logic menu select **Data Management**, and then under **Logs** select **Fields**. You can also click the **Go To...** menu at the top of the screen and select **Fields**. 
 
[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). To access the Fields page, in the main Sumo Logic menu select **Manage Data > Logs > Fields**. 

To refine the table results, use the **Add a filter** section located above the table. *AND* logic is applied when filtering between different sections, while *OR* logic is applied when filtering within the same section.

:::note 
You can see the suggestions only if there are two or more responses for the same column or section. 
:::

:::info Required permissions
You need the **Manage Fields** [role capability](users-roles/roles/role-capabilities.md) to manage fields. 
:::

<img src={useBaseUrl('img/fields/manage-fields-page.png')} alt="Manage Fields" style={{border:'1px solid gray'}} width="850"/>

The Fields page displays the following information: 

* **Status** shows a checkmark in a green circle <img src={useBaseUrl('img/reuse/green-check-circle.png')} alt="Green check circle" width="20"/> to indicate if the field is actively being applied or an exclamation mark in a red circle <img src={useBaseUrl('img/fields/red-exclamation-circle.png')} alt="Red exclamation circle" width="20" /> to indicate if the field is disabled and being dropped.
* **Field Name** is the name of the field, known as the key in the key-value pair.
* **Data Type** shows the data type of the field.
* **Field Extraction Rules** shows the number of Field Extraction Rules that reference the field.
* **Role Based Access** **Control** shows the number of roles using a search filter that references the field.
* **Partitions** shows the number of partitions that reference the field.
* **Collectors** shows the number of collectors that reference the field. (Available when viewing custom fields.)
* **Sources** shows the number of sources that reference the field. (Available when viewing custom fields.)
* **Fields Capacity** (bottom of table) shows how many fields your account is using, out of the total available for use.

On the Fields page you can:
* Click **+ Add** to add fields.
* Search fields. The dropdown next to the add button lets you toggle between the following:
   * **Existing -** **Built-in Fields**. These are [metadata fields created by Sumo Logic](../search/get-started-with-search/search-basics/built-in-metadata.md) and cannot be modified.
   * **Existing - Custom Fields**. These fields were either created by FERs or users.
   * **Dropped Fields**. These fields are being dropped due to not existing in the fields table.
* Disable fields
* Delete fields 

:::tip
When hovering over a row in the table there are icons that appear on the far right for disabling and deleting the field.
:::

For the fields listed, select a row to view its details. A details pane appears to the right of the table where you can disable and delete the field.<br/><img src={useBaseUrl('/img/fields/selected-field-details-pane.png')} alt="Manage Fields" style={{border:'1px solid gray'}} width="450"/>

#### Add field

Adding a field will define it in the fields schema allowing it to be assigned as metadata to your logs.

1. Click the **+ Add** button on the top right of the table. A panel named **Add Field** appears to the right of the fields table.
1. Input a field name and click **Save**.

<img src={useBaseUrl('img/fields/add-field-input.png')} alt="Add field input" style={{border: '1px solid gray'}} width="400" />

#### Disable field

Disabling a field will stop it from being assigned to new log data. Any searches still using the field will  continue to work but will not have the field returned in its results once disabled. Data already collected is not affected, you can still search on a disabled field against data that was collected before it was disabled.

:::note
Built-in fields cannot be disabled.
:::

In the details pane of the field, click the **Disable** button.<br/><img src={useBaseUrl('/img/fields/disable-field.png')} alt="Disable field" style={{border:'1px solid gray'}} width="450"/>

#### Delete field

:::important
Deleting a field does not delete historical data assigned with that field. If you delete a field by mistake and one or more of those dependencies break, you can re-add the field to get things working properly again. You should always disable a field and ensure things are behaving as expected before deleting a field.
:::

Select the **Delete** button in the details pane of the field. To delete a field you need to remove any references to it from some features if the field is used by any of the following:

* Field Extraction Rule
* Role
* Partition
* Collector
* Source

<img src={useBaseUrl('/img/fields/delete-icon.png')} alt="Delete icon" style={{border:'1px solid gray'}} width="300"/>

You will see the following prompt and you must remove the field reference before you can delete it.

:::note
Built-in fields cannot be deleted.
:::

For example, if the field is used by a field extraction rule, you must first delete the field extraction rule before you can delete the field.

<img src={useBaseUrl('img/fields/field-cannot-delete.png')} alt="Field cannot delete" style={{border: '1px solid gray'}} width="400" />

If the field is not used by those features you will see the following prompt.

<img src={useBaseUrl('img/fields/delete-field-confirm.png')} alt="Delete field confirm" style={{border: '1px solid gray'}} width="400" />

#### View dropped fields

Dropped fields are fields being sent to Sumo Logic, but are being ignored since they are not defined in your fields schema. Use the fields dropdown to view the dropped fields.<br/><img src={useBaseUrl('/img/fields/dropped-fields-table.png')} alt="Dropped fields table" style={{border:'1px solid gray'}} width="800"/>

Click any dropped field of your choice from the table to open a details pane. There is a convenient button provided to create the field if needed.

:::note
It can take a few minutes for a created field to be removed from the **Dropped Fields** table.
:::

<img src={useBaseUrl('/img/fields/create-field-from-dropped-table.png')} alt="Create field from dropped table" style={{border:'1px solid gray'}} width="800"/>

 
