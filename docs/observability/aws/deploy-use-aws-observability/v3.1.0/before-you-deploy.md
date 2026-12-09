---
id: before-you-deploy
title: Before You Deploy
sidebar_label: Before You Deploy
description: Learn prerequisites and guidelines for deploying the AWS Observability Solution to a single AWS account and region.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

This page describes prerequisites and guidelines for deploying Sumo Logic’s AWS Observability Solution. 

:::info
If you are already collecting AWS metrics, logs, and/or events, we recommend that you override the default settings. Overriding the configuration sources prevents duplicate sources from being re-created in your AWS infrastructure or Sumo Logic account.
:::

## Prerequisites

* **Sumo Logic Metrics**. The AWS Observability Solution uses both logs and metrics to provide comprehensive monitoring and troubleshooting of your AWS cloud infrastructure. If you do not already have Metrics, contact your Sumo Logic account representative.
  * AWS Observability integrates with the [AWS Observability view](/docs/dashboards/explore-view/#aws-observability) by populating metadata and only shows entities with metrics coming in.
  * If you do not see expected entities, make sure configurations are correct to collect and receive metrics, including the [CloudWatch Namespace](/docs/observability/aws/deploy-use-aws-observability/v3.1.0/deploy-with-aws-cloudformation#step-4-sumo-logic-aws-cloudwatch-metrics-sources) for the CloudFormation template.
* Make sure you have access to the Sumo Logic console as a user associated with a Sumo Logic role that has the required role capabilities.
* [**Role capabilities**](/docs/manage/users-roles/roles/role-capabilities/). Make sure you have a Sumo Logic role that has the following capabilities:
  * Manage Collectors
  * View Collectors
  * Manage Fields
  * View Fields
  * Manage Field Extraction Rules
  * View Field Extraction Rules
  * Manage Content
  * Manage Connections
  * Manage Metrics Rules
  * Manage Monitors
  * View Monitors
  * Create access keys
  * Manage Entity Type Configs
  * Manage Apps
  * Run Log Search
  * [**Sumo Logic Access ID and Key**](/docs/manage/security/access-keys/#create-an-access-key). When you deploy the solution, you’ll need to supply a Sumo Logic Access ID and Access Key, which enable you to use Sumo Logic APIs. Make sure you select default scope and have the role capabilities listed above before generating the Access ID and Key. <br/><img src={useBaseUrl('img/observability/Default-Scope.png')} alt="Default scope" style={{border: '1px solid gray'}} width="500" />
  :::note
  For the AWS Observability Solution, you must use the default scope when generating the Access ID and Key; custom scopes are not supported.
  :::
* **[Allowlist](/docs/manage/security/create-allowlist-ip-cidr-addresses/) for login and APIs**. The AWSO solution creates Lambda functions that use AWS-managed public network infrastructure, so their calls to Sumo Logic APIs come from dynamic AWS public IP addresses. If the allowlist is enabled, [deploy a static outbound IP](/docs/observability/aws/other-configurations-tools/static-outbound-ip-api-allowlist/) before you install or upgrade with CloudFormation. Without a static outbound IP, the allowlist must remain disabled during installation and upgrade.
* The AWS Observability Solution comes with [pre-packaged alerts](/docs/observability/aws/deploy-use-aws-observability/v3.1.0/configure-alerts/) in the form of Sumo Logic Monitors. To learn more about their capabilities, visit the [Monitors page](/docs/alerts/monitors/).
* **AWS credentials**. To deploy the solution, you need to log in to the AWS Console. For the CloudFormation template deployment option, your AWS role must have the permissions described by this [JSON file](https://sumologic-appdev-aws-sam-apps.s3.us-east-1.amazonaws.com/aws-observability-versions/v3.1.0/templates/utilities/permissionchecker/AWSObservabilityCFTemplatePermissions.json). As necessary, you may add JSON text to an existing or a new policy associated with an AWS IAM role as described in the [AWS documentation](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-create-and-attach-iam-policy.html). For Terraform deployment options, see the [terraform-sumologic-aws-observability](https://github.com/SumoLogic/terraform-sumologic-aws-observability) repository.
* Set up the [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-install.html) and configure the AWS CLI as described in the [AWS documentation](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html) if you would like to use an AWS profile for Terraform based deployment.
* For AWS services exporting to CloudWatch Logs, make sure logs are exported to log groups:
  * RDS - Enable publishing of logs to CloudWatch by following instructions in [Collect Amazon RDS CloudTrail logs](/docs/integrations/amazon-aws/rds/#collect-amazon-rds-cloudtrail-logs).
  * API Gateway - Enable Access Logs for each respective API by following instructions in Step 3 of [Collect access logs for AWS API Gateway](/docs/integrations/amazon-aws/api-gateway/#collect-aws-api-gateway-access-logs). Make sure you have the following prefix `/aws/apigateway/<apiid>/<stagename>` while creating the log group.
  * AWS Lambda - If you are exporting logs to your custom log group, make sure you have the following prefix `/aws/lambda/<function name>` while creating the log group.
* The AWS Solution does not enable detailed or enhanced metrics collection by default.
  * ECS - Enable enhanced metrics for respective cluster. Refer to [AWS documentation](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/deploy-container-insights-ECS-cluster.html).
  * API Gateway - Enable detailed metrics and cache metrics for respective APIs. Refer to [AWS documentation](/docs/integrations/amazon-aws/api-gateway/#enable-enhanced-metrics).

## Deployment options

You can deploy AWS Observability to a single AWS account and region, or to all of your accounts in all regions. We provide instructions for both alternatives. 

Typically you would first deploy the solution to a single AWS account and region, verify it works as expected, and then expand the deployment. See [Deploy and Use AWS Observability](/docs/observability/aws/deploy-use-aws-observability/v3.1.0) for a limited deployment. [See Deploy to Multiple Accounts and Regions](deploy-with-aws-cloudformation/deploy-multiple-accounts-regions.md) for a broader deployment. 

You have two options for deploying:

* Deploy using an [AWS CloudFormation template](/docs/observability/aws/deploy-use-aws-observability/v3.1.0/deploy-with-aws-cloudformation)
* Deploy using a [Terraform Script](deploy-with-terraform/index.md)

The Sumo Logic AWS Observability Solution supports the following AWS regions:
* Asia Pacific (Hong Kong)
* Asia Pacific (Melbourne)
* Asia Pacific (New Zealand)
* Asia Pacific (Tokyo)
* Asia Pacific (Seoul)
* Asia Pacific (Singapore)
* Asia Pacific (Sydney)
* Canada (Central)
* Europe (Frankfurt)
* Europe (Stockholm)
* Europe (Ireland)
* Europe (London)
* Europe (Paris)
* Europe (Zurich)
* Middle East (Bahrain) - Affected by the Middle East conflicts
* South America (São Paulo)
* US East (N. Virginia)
* US East (Ohio)
* US West (N. California)
* US West (Oregon)

:::note
The region(s) must be enabled and active before deploying the solution.
:::


## Deployment considerations

You deploy the solution by either running an AWS CloudFormation template or via Terraform scripts. When doing so, consider the following.

### Do you already have the required sources? 

When you deploy, you are given the option to create the Sumo Logic sources that the solution applications rely upon. If you have already configured those sources, you do not have to create new ones. You can just provide the URLs of the relevant Sumo Logic sources as part of the AWS CloudFormation or Terraform configuration.

:::note
If you use existing sources for the AWS Observability solution, rather than create new ones, it is not necessary to modify the existing metadata and source categories associated with the sources. The metadata that the solution depends on will be added to the sources at deployment time. 
:::

### Install the solution apps once

The CloudFormation template gives you the option to install the solution apps. You should install the apps only during the first execution of the AWS CloudFormation template for a given Sumo Logic account.

The Terraform solution gives you the option to install the solution apps using app-modules. You should install the apps only once with the app-modules for a given Sumo Logic account.

### Bucket considerations

In the sections of the Terraform scripts or CloudFormation template that relate to creating Sumo Logic sources, you can specify an existing S3 bucket to store the logs that the source collects. If you don’t supply a bucket name, the template will create a new one. We recommend you use an existing bucket if possible. 

#### Failed logs bucket for the Kinesis Firehose Log Source

When you collect CloudWatch logs with the Kinesis Firehose Log Source, Amazon Kinesis Data Firehose writes any log messages that it fails to deliver to Sumo Logic into an S3 bucket. The bucket is empty until a delivery fails.

By default, the solution configures S3 auto replay on the source, so Sumo Logic reads these failed messages from the bucket and ingests them automatically. It scans the bucket every 5 minutes, so a replayed message can take several minutes to appear after Firehose writes it. The source reads the following location:

| Deployment | Failed logs location |
|:--|:--|
| CloudFormation | `SumoLogic-Kinesis-Failed-Logs/http-endpoint-failed/*` |
| Terraform | `http-endpoint-failed/*` at the root of the bucket |

Sumo Logic assumes an IAM role to read the bucket. The solution creates this role for you. It has read-only access to the failed logs bucket. You can turn replay off during deployment. For the options, see [CloudFormation](/docs/observability/aws/deploy-use-aws-observability/v3.1.0/deploy-with-aws-cloudformation/#step-7-sumo-logic-aws-cloudwatch-logs) and [Terraform](/docs/observability/aws/deploy-use-aws-observability/v3.1.0/deploy-with-terraform/#cloudwatch_logs_source_details).

:::important
Neither Amazon Kinesis Data Firehose nor Sumo Logic deletes the failed log objects from the bucket, including after they are ingested. The bucket keeps growing for as long as deliveries fail, and you pay for the S3 storage. Monitor the size of the bucket and decide how long you need to retain these objects. Do not apply an S3 lifecycle rule to the whole bucket if the same bucket also holds logs for other Sumo Logic sources, such as Application Load Balancer, Classic Load Balancer, or CloudTrail logs. Limit any rule to the prefix that holds the failed logs.
:::

Because the bucket may contain objects, deleting the CloudFormation stack fails until you empty the bucket. Empty the bucket, then delete the stack again.

### Do you use AWS Control Tower?

If you use AWS Control Tower to manage your accounts, see the [Sumo Logic-AWS Control Tower integration guide](https://d1.awsstatic.com/Marketplace/solutions-center/downloads/SumoLogic-AWS-ControlTower-Implementation%20Guide-v2.0.pdf)
that specifically calls out how to use the AWS Observability Solution to monitor AWS Control Tower managed accounts.

:::note
This integration is supported only via AWS CloudFormation.
:::

### Running the CloudFormation template from the command line

If desired, you can run the AWS CloudFormation template from the AWS CLI, using the [deploy](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/deploy.html) command.  You can use this [script](https://github.com/SumoLogic/sumologic-solution-templates/tree/master-v3x/cloudformation-sumologic-aws-observability/scripts/DeployTemplate), as an example. 

### Configure Host Metrics sources

Follow the instructions in this section to configure the Sumo Logic Installed Collector and a [Host Metrics Source](/docs/send-data/installed-collectors/sources/host-metrics-source) on each of your **AWS EC2** hosts. You will assign **account** and **namespace** metadata [fields](/docs/manage/fields) to the sources so that incoming logs and metrics will be appropriately tagged.

:::note
This step is not necessary if you already have an Installed Collector and Host Metrics tagged with account and Namespace metadata fields.
:::

Perform these steps for each EC2 host:

1. Set up an Installed Collector. For instructions, see [Installed Collectors](/docs/send-data/installed-collectors).
2. Add a Host Metrics Source to the Installed Collector. For instructions, see [Manually Configure a Host Metrics Source](/docs/send-data/installed-collectors/sources/host-metrics-source). In the **Fields** portion of the configuration:
   * Add a field named **account**, and set it to your AWS account alias.
   * Add a field named **namespace** and set it to **aws/ec2**.

<img src={useBaseUrl('img/integrations/amazon-aws/configure-metadata.png')} alt="Configure metadata" style={{border: '1px solid gray'}} width="500" />

3. Set the **Scan Interval** (the frequency at which the Source is scanned) to 1 minute.

:::note
A default Scan Interval of 1 minute is recommended. You can set it to a higher or lower interval as needed. Faster intervals may result in increased consumption cost.
:::

You can also build your EC2 AMI machine image with these fields and settings. For instructions, see [this blog](https://www.sumologic.com/blog/packer-and-sumo-logic). Here's a sample sources.json file that you can include in your AMI.

<details>
<summary>Click to expand</summary>

```json
{
  "api.version": "v1",
   "source": {
    "name": "Host Metrics",
    "category": "hostmetrics",
    "automaticDateParsing": false,
    "multilineProcessingEnabled": true,
    "useAutolineMatching": true,
    "contentType": "HostMetrics",
    "forceTimeZone": false,
    "filters": [],
    "cutoffTimestamp": 0,
    "encoding": "UTF-8",
    "fields": {
      "account": "<your AWS account alias>",
      "Namespace": "AWS/EC2"
    },
    "thirdPartyRef": {
      "resources": [
        {
          "serviceType": "HostMetrics",
          "path": {
            "type": "NoPathExpression"
          },
          "authentication": {
            "type": "NoAuthentication"
          }
        }
      ]
    },
    "interval": 300000,
    "metrics": [
      "CPU_User",
      "CPU_Sys",
 …..
    ],
    "processMetrics": [],
    "sourceType": "SystemStats"
  }
}
```
</details>

#### AWS metadata

Collectors running on AWS EC2 instances can optionally collect AWS Metadata such as EC2 tags to make it easier to search for Host Metrics. Only one AWS Metadata Source for Metrics is required to collect EC2 tags from multiple hosts. For more information, see [AWS Metadata Source for Metrics](/docs/send-data/hosted-collectors/amazon-aws/aws-metadata-tag-source).


## Verify AWS and Sumo Logic permissions

Before setting up the AWS Observability Solution we recommend testing permissions for both AWS and Sumo Logic by using a test AWS CloudFormation template. To execute this template:

1. Invoke the AWS CloudFormation template at this [URL](https://console.aws.amazon.com/cloudformation/home#/stacks/quickcreate?templateURL=https://sumologic-appdev-aws-sam-apps.s3.us-east-1.amazonaws.com/aws-observability-versions/v3.1.0/templates/utilities/permissionchecker/permissioncheck.template.yaml).
1. Select the desired AWS region to test.
1. Enter a Stack Name, Sumo Logic Deployment, and Sumo Logic Access ID and Access Key.<br/><img src={useBaseUrl('img/observability/Testing_sumo_Permission_1.png')} alt="Stack details" style={{border: '1px solid gray'}} width="800" />
1. Click **Create Stack.**
1. Verify that the AWS CloudFormation template has executed successfully in a CREATE_COMPLETE status.
    * This indicates that you have all the right permissions on both the Sumo Logic and the AWS side to proceed with the installation of the solution. 
    * All the resources (Sumo Logic and AWS) created by template are also deleted.<br/><img src={useBaseUrl('img/observability/Testing_sumo_Permission_2.png')} alt="Testing Sumo Logic permissions" style={{border: '1px solid gray'}} width="800" />
1. If the AWS CloudFormation template has not executed successfully, identify and fix any permission errors till the stack completes with a `CREATE_COMPLETE` status. 
1. Once the AWS CloudFormation stack has executed successfully, delete the AWS CloudFormation Stack.
