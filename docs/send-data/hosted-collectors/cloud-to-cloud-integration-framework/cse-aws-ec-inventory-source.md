---
id: cse-aws-ec-inventory-source
title: Cloud SIEM AWS EC2 Inventory Source
sidebar_label: Cloud SIEM AWS EC2 Inventory
keywords:
  - cloud-to-cloud
  - cse-aws-ec-inventory
description: The Cloud SIEM AWS EC2 Inventory Source provides a secure endpoint to receive event data from the EC2 describe instances API.
---

import ForwardToSiem from '/docs/reuse/forward-to-siem.md';
import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/send-data/aws-ec2.svg')} alt="AWS EC2 icon" width="50"/>

The Cloud SIEM AWS EC2 Inventory source provides a secure endpoint to receive event data from the [EC2 describe instances API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeInstances.html). It securely stores the required authentication, scheduling, and state tracking information.

For information on how inventory data is used in Cloud SIEM, see [Inventory Sources and Data](/docs/cse/administration/inventory-sources-and-data.md).

:::note
Upgrade the CSE AWS EC2 Inventory source to the latest version 3.x.x for seamless data collection experience. Older versions may be discontinued, so upgrading ensures continued support and the latest improvements. For upgrade instructions, see [Cloud-to-Cloud Source Versions](/docs/send-data/hosted-collectors/cloud-to-cloud-integration-framework/cloud-to-cloud-source-versions/)
:::

import TerraformLink from '../../../reuse/terraform-link.md';

:::tip
You can use Terraform to provide an AWS inventory source with the [`sumologic_aws_inventory_source`](https://registry.terraform.io/providers/SumoLogic/sumologic/latest/docs/resources/aws_inventory_source) resource.

<TerraformLink/>
:::

## Data collected

| Polling Interval | Data |
| :--- | :--- |
| 10 hours |  [Event data](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeInstances.html) |

## Setup

### Vendor configuration

#### Inventory data mapped

The table below shows the AWS source fields that Cloud SIEM maps to Cloud SIEM schema attributes.

| Cloud SIEM schema attribute | AWS source field |
| :-- | :-- |
|`ip` |`PublicIpAddress`. If null, then `PrivateIpAddress`|
|`hostname` |`PublicDnsName`. If null, then `PrivateDnsName`|
|`uniqueId` | `AccountId` from `ARN-InstanceId` |

#### Authentication

The [IAM policy](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-policies-for-amazon-ec2.html) needs the `ec2:DescribeInstances` and `ec2:DescribeImages` permissions.

### Source configuration

When you create a Cloud SIEM AWS EC2 Inventory source, you add it to a Sumo Logic hosted collector. Before creating the source, identify the hosted collector you want to use or create a new hosted collector. For instructions, see [Configure a Hosted Collector](/docs/send-data/hosted-collectors/configure-hosted-collector).

To configure a Cloud SIEM AWS EC2 Inventory source:

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**.<br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. On the Collection page, find your hosted collector and click **Add Source**.
1. Select **AWS EC2 Inventory**.
1. Enter a **Name** for the source. The description is optional.
1. (Optional) For **Source Category**, enter any string to tag the output collected from the source. Category metadata is stored in a searchable field called `_sourceCategory`.
1. **Forward to SIEM**. Check the checkbox to forward your data to [Cloud SIEM](/docs/cse/). <br/><ForwardToSiem/>
1. (Optional) **Fields.** Click the **+Add Field** link to define the fields you want to associate, each field needs a name (key) and value.
   * <img src={useBaseUrl('img/reuse/green-check-circle.png')} alt="Green check circle" width="20"/> A green circle with a check mark is shown when the field exists and is enabled in the Fields table schema.
   * <img src={useBaseUrl('img/reuse/orange-exclamation-point.png')} alt="Orange exclamation point" width="20"/> An orange triangle with an exclamation point is shown when the field does not exist in the Fields table schema. In this case, you'll see an option to automatically add or enable the nonexistent fields to the Fields table schema. If a field is sent to Sumo Logic but is not present or enabled in the schema, it’s ignored and marked as **Dropped**.
1. **AWS Access**. The integration is configured for either role based AWS authentication or key based AWS authentication.
    - **Role Based Access**. AWS Role ARN is required for Role based Access. Use the information provided on the source page to configure the role.<br/><img src={useBaseUrl('/img/send-data/role-based.png')} alt="Role based" style={{border: '1px solid gray'}} width="400"/>
    - **Key Access**. Enter the IAM user access key ID and secret key you want to use to authenticate collection requests.<br/><img src={useBaseUrl('/img/send-data/key-based.png')} alt="Key based" style={{border: '1px solid gray'}} width="400"/>
1. **Regions**. Provide a list of AWS regions to query EC2 instances, such as `us-east-2`. Make sure that the selected region is enabled in your AWS account.
   :::note Supported AWS Regions
   `eu-north-1`, `eu-central-1`, `eu-central-2`, `eu-west-1`, `eu-west-2`, `eu-west-3`, `ap-northeast-1`, `ap-northeast-2`, `ap-southeast-1`, `ap-southeast-2`, `sa-east-1`, `ca-central-1`, `us-east-1`, `us-east-2`, `us-west-1`, and `us-west-2`.
   :::
1. (Optional) The **Polling Interval** is set for 600 minutes by default, you can adjust it based on your needs.
1. **Processing Rules for Logs (Optional)**. Configure any desired filters, such as allowlist, denylist, hash, or mask, as described in [Create a Processing Rule](/docs/send-data/collection/processing-rules/create-processing-rule/).
1. When you are finished configuring the source, click **Save**.

## Metadata fields

| Field | Value | Description |
| :--- | :--- | :--- |
| `_siemVendor` | `Amazon` | Set when **Forward To SIEM** is checked. |
| `_siemProduct` | `AWS EC2 Inventory` | Set when **Forward To SIEM** is checked. |
| `_siemDataType` | `Inventory` | Set when **Forward To SIEM** is checked. |

## JSON schema

Sources can be configured using UTF-8 encoded JSON files with the Collector Management API. See [how to use JSON to configure Sources](/docs/send-data/use-json-configure-sources) for details. 

| Parameter | Type | Value | Required | Description |
|:--|:--|:--|:--|:--|
| schemaRef | JSON Object  | `{"type":"CSE AWS EC2 Inventory"}` | Yes | Define the specific schema type. |
| sourceType | String | `"Universal"` | Yes | Type of source. |
| config | JSON Object | [Configuration object](#configuration-object) | Yes | Source type specific values. |

### Configuration object

| Parameter | Type | Required | Default | Description | Example |
|:--|:--|:--|:--|:--|:--|
| name | String | Yes | `null` | Type a desired name of the source. The name must be unique per Collector. This value is assigned to the [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) field `_source`. | `"AWS EC2 Inventory"` |
| description | String | No | `null` | Type a description of the source. | `"Testing source"` |
| category | String | No | `null` | Type a category of the source. This value is assigned to the [metadata](/docs/search/get-started-with-search/search-basics/built-in-metadata) field `_sourceCategory`. See [best practices](/docs/send-data/best-practices) for details. | `"AWSEC2Inventory"` |
| fields | JSON Object | No | `null` | JSON map of key-value fields (metadata) to apply to the Collector or Source. Use the boolean field `_siemForward` to enable forwarding to SIEM. | `{"_siemForward": true, "fieldA": "valueA"}` |
| regionType | String | Yes | `"standardRegions"` | The type of AWS regions to collect from. Supported values are `standardRegions` and `sovereignRegions`. | `"standardRegions"` |
| limitToRegions | String array | Yes, if `regionType` is `standardRegions` | | Provide a list of AWS regions to query EC2 instances, such as `us-east-2`. Use `["all"]` to collect data from all supported standard regions, as mentioned in [Step 9 of source configuration](#source-configuration). Make sure that the selected region is enabled in your AWS account. | `["us-east-2", "ca-central-1"]` |
| sovereignRegions | String array | Yes, if `regionType` is `sovereignRegions` | | Provide a list of AWS sovereign regions to query EC2 instances. Use `["all"]` to collect data from all supported sovereign regions. Supported values are `all` and `eusc-de-east-1`. | `["eusc-de-east-1"]` |
| authentication.type | String | Yes | `"AWSRoleBasedAuthentication"` | Select how Sumo Logic should access your AWS account. Use `AWSRoleBasedAuthentication` for **Role Based Access** or `S3BucketAuthentication` for **Key Access**. | `"AWSRoleBasedAuthentication"` |
| authentication.roleARN | String | Yes, for role based access | `null` | Provide the IAM Role ARN you want to use to authenticate collection requests. | `"arn:aws:iam::9568827XXXX:role/C2C_EC2InventoryTest"` |
| authentication.awsId | String | Yes, for key access | `null` | Provide the IAM User access key ID you want to use to authenticate collection requests. | `"XXXXXXSVHNHFXXXXXXX"` |
| authentication.awsKey | String | Yes, for key access | `null` | Provide the secret access key you want to use to authenticate collection requests. | `"XXXXXtrrIqHvXgMYJEQcwLfEQtyNXXXXXXXX"` |
| polling_interval | Integer | No | 600 | The minutes in between checks for new data. The maximum value is 86400. | `600` |

### JSON example

```json reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/cse-aws-ec-inventory/example1.json
```

```json reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/cse-aws-ec-inventory/example2.json
```

### Terraform example

```sh reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/cse-aws-ec-inventory/example1.tf
```

```sh reference
https://github.com/SumoLogic/sumologic-documentation/blob/main/static/files/c2c/cse-aws-ec-inventory/example2.tf
```

## Troubleshooting

### Source displays regionName (status: 401/403) in the Sumo Logic UI

#### Cause

If you see a region name with status code 401 or 403, it means that the region is not enabled in your AWS account or you do not have the necessary permissions for that region.

#### Solution

To resolve the above error, make sure you perform the below actions:

- Enable the region in your AWS account.
- Verify that your IAM permissions are correctly configured for the regions you want to access.
- Remove the region from the **limitToRegions** source configuration if you do not need to collect data from it.

## FAQ

:::info
Click [here](/docs/c2c/info) for more information about Cloud-to-Cloud sources.
:::
