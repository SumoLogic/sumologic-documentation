---
id: deploy-multiple-accounts-regions
title: Deploy to Multiple Accounts and Regions
sidebar_label: Deploy to Multiple Accounts and Regions
description: Learn how to deploy the AWS Observability Solution for a single AWS region and account.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

This topic has instructions for deploying AWS Observability Solution to multiple AWS accounts and regions using [StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html).

Given that we use an account alias, we recommend you use StackSets to automatically deploy the AWS CloudFormation template across all regions in one AWS account at a time. New AWS accounts can be added to an existing StackSet.

## Before you start

* If this is the first time you've deployed our AWS Observability solution, read the [Before You Deploy](/docs/observability/aws/deploy-use-aws-observability/v3.1.0/before-you-deploy/) topic for more information.
* Complete the prerequisites for StackSets as described in the [AWS documentation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-prereqs.html).

:::note
If the [Sumo Logic API allowlist](/docs/manage/security/create-allowlist-ip-cidr-addresses/) is enabled for your organization, deploy a static outbound IP in each account and region first. See [Multiple accounts and regions](/docs/observability/aws/other-configurations-tools/static-outbound-ip-api-allowlist/#multiple-accounts-and-regions).
:::

## Step 0: Open the CloudFormation template

1. Sign in to the AWS Management console.
1. Choose an option to invoke AWS CloudFormation Template:
    * Click [this URL](https://console.aws.amazon.com/cloudformation/home#/stacks/quickcreate?templateURL=https://sumologic-appdev-aws-sam-apps.s3.us-east-1.amazonaws.com/aws-observability-versions/v3.1.0/templates/sumologic_observability.master.template.yaml) to invoke the latest Sumo Logic AWS CloudFormation template.
    * Download the AWS Observability Solution template (S3 link for CloudFormation template): https://sumologic-appdev-aws-sam-apps.s3.us-east-1.amazonaws.com/aws-observability-versions/v3.1.0/templates/sumologic_observability.master.template.yaml to invoke the latest Sumo Logic AWS CloudFormation template.
    :::note
    If you would like to download or inspect this or other versions of this template, see the [Changelog](/docs/observability/aws/deploy-use-aws-observability/changelog/).
    :::
1. Select the AWS Region where you want to deploy the AWS CloudFormation template.
    :::danger
    * This step is critical. If you do not select the correct region, you will deploy the solution in the wrong region.
    * The solution recommends deploying across regions **sequentially rather than in parallel**. If parallel deployment is required, the maximum recommended limit is **3 regions at a time**. Exceeding this limit may result in **SumoLogic API rate-limiting errors**.
    :::
1. Proceed to [Step 0](#step-0-sumo-logic-access-configuration) below.

## Apps Setup

### Step 0: Sumo Logic access configuration

The below table displays the response to each prompt during Step 2.

| Prompt | Guideline |
|:--|:--|
| Sumo Logic Deployment Name | Enter au, ca, ch, de, eu, jp, s2, fed, kr, us1, or us2. See [Sumo Logic endpoints by deployment and firewall security](/docs/api/about-apis/getting-started/#sumo-logic-endpoints-by-deployment-and-firewall-security) for more information on Sumo Logic deployments. |
| Sumo Logic Access ID | Sumo Logic Access ID. See [Create an access key](/docs/manage/security/access-keys/#create-an-access-key) for more information. |
| Sumo Logic Access Key | Sumo Logic Access Key. This key is used for Sumo Logic API calls. |
| Sumo Logic Organization ID | You can find your org on the [Preferences](/docs/get-started/account-settings-preferences/#accessing-your-account-settings) page in the Sumo Logic UI. Your org ID will be used to configure the IAM Role for Sumo Logic AWS Sources. |
| Delete Sumo Logic Resources when stack is deleted | To delete collectors, sources and apps in Sumo Logic when the stack is deleted, set this parameter to "True". If this is set to "False", Sumo Logic resources are not deleted when the AWS CloudFormation stack is deleted. Deletion of updated resources will be skipped. |

### Step 3: AWS account alias

The below table displays the response to each prompt during Step 3.

| Prompt | Guideline |
|:--|:--|
| Alias for your AWS account | Enter an account alias for the AWS environment from which you are collecting data. This alias should be something that makes it easy for you to identify what this AWS account is being used for (for example, dev, prod, billing, and marketplace). This name will appear in the metrics and logs and can be queried via the “account field”.<br/>**Important:** Account Aliases should be alphanumeric and cannot include special characters such as “-, $, _”, and similar.<br/> Leave this blank If you're using CloudFormation StackSets to deploy the solution in multiple AWS accounts. |
| S3 URL of a CSV file that maps AWS Account IDs to an Account Alias | This parameter is applicable only If you're using CloudFormation StackSets to deploy the solution in multiple AWS accounts.<br/> The S3 URL of the CSV file should have public read access when deploying or updating the solution.<br/>Enter the S3 URL of a CSV file which contains the mapping of AWS Account IDs to an Account Alias in the following format:<br/>**accountid,alias**<br/>For example:<br/>**1234567,dev**<br/>**9876543,prod** |

### Step 3: Install Apps

Perform the following steps to install apps.
* Install the apps by running the AWS CloudFormation Stack once in any given account and region. Use the configuration below to set up only app dashboards.
* Install AWS Observability Apps and Monitors templates **Yes**. <br/><img src={useBaseUrl('img/observability/Multiaccount_1.png')} alt="Install AWS Observability Apps" style={{border: '1px solid gray'}} width="800" />

### Step 4: Sumo Logic AWS CloudWatch Metrics Sources

1. Select the Sumo Logic AWS CloudWatch Metrics Source as **None**. <br/><img src={useBaseUrl('img/observability/Multiaccount_2.png')} alt="Select the Sumo Logic Metrics Sources to create" style={{border: '1px solid gray'}} width="800" />

### Step 5: Sumo Logic AWS ALB Log Source

1. Enable ALB Access logging as **None** and Create Sumo Logic ALB Logs Source as **No**. <br/><img src={useBaseUrl('img/observability/Multiaccount_3.png')} alt=" Enable ALB Access logging" style={{border: '1px solid gray'}} width="800" />

### Step 6: Sumo Logic AWS CloudTrail Source

1. Create Sumo Logic CloudTrail Logs Source as **No**. <br/><img src={useBaseUrl('img/observability/Multiaccount_4.png')} alt="Create Sumo Logic CloudTrail Logs Source" style={{border: '1px solid gray'}} width="800" />

### Step 7: Sumo Logic CloudWatch Logs Source

1. Select Sumo Logic CloudWatch Logs Source as **None**.<br/><img src={useBaseUrl('img/observability/Multiaccount_5.png')} alt="Select Sumo Logic CloudWatch Logs Source" style={{border: '1px solid gray'}} width="800" />

### Step 8: Sumo Logic AWS ELB classic Log Source

1. Enable ELB Classic Access logging as **None** and Create Sumo Logic ELB Classic Logs Source as **No**. <br/><img src={useBaseUrl('img/observability/Multiaccount6.png')} alt="Enable ELB Classic Access logging" style={{border: '1px solid gray'}} width="800" />

### Step 9: Create Stack
<img src={useBaseUrl('img/observability/multiaccount-cf-installapps-submit.png')} alt="Create Stack" style={{border: '1px solid gray'}} width="800" />


## Collection Setup

### Determine account aliases


If you are going to deploy the solution in multiple AWS accounts, we highly recommend that you prepare a CSV file that maps your AWS account IDs to account aliases. These aliases should be something that makes it easy for you to identify what this AWS account is being used for (for example, dev, prod, billing, and marketplace). These names will appear in the Sumo Logic Explorer View, metrics, and logs and can be queried using the “account field”.

The following are examples of the CSV file format to use (`accountid,alias`):
* `234234234324,dev`
* `214324324324,prod`

Upload this file to an Amazon S3 bucket and make it accessible to the account from where you are going to run the CloudFormation template.

In case you do not provide a CSV file or if we detect that it does not have the right format, the AWS `account-id` will be used as the alias and this value will be used for the “account” field in Sumo Logic.

### Use the AWS CloudFormation template with StackSets

1. Go to [StackSets](https://console.aws.amazon.com/cloudformation/home?region=us-east-1#/stacksets) in your AWS account.
1. Click **Create StackSet**.<br/><img src={useBaseUrl('img/observability/ClodFormation_Stackset_1.png')} alt="Create Stackset" style={{border: '1px solid gray'}} width="800" />
1. Paste the following URL in the Amazon S3 URL option and click **Next**. If you'd like to download or inspect this or other versions of this template, see the [Changelog](/docs/observability/aws/deploy-use-aws-observability/changelog/).
   ```text
   https://sumologic-appdev-aws-sam-apps.s3.us-east-1.amazonaws.com/aws-observability-versions/v3.1.0/templates/sumologic_observability.master.template.yaml
   ```
   <img src={useBaseUrl('img/observability/multi-create-stack.png')} alt="Create stack with S3 URL" style={{border: '1px solid gray'}} width="800" />
1. Provide a StackSet Name and supply the values for each of the prompts listed as per instructions in the [Deploy and Use AWS Observability](/docs/observability/aws/deploy-use-aws-observability/v3.1.0) section with the following exception:
    1. Leave the field “Alias for AWS Account Identification” blank. <br/><img src={useBaseUrl('img/observability/aws-field.png')} alt="AWS field" style={{border: '1px solid gray'}} width="800" />
    1. Provide the S3 Object URL of a CSV file that maps AWS Account IDs to an Account Alias in Section 2 of the template “AWS Account Alias”. <br/><img src={useBaseUrl('img/observability/aws-url.png')} alt="AWS URL" style={{border: '1px solid gray'}} width="600" />
    1. Answer **No** in Section 3 of the template "Sumo Logic AWS Observability Apps and Alerts". <br/><img src={useBaseUrl('img/observability/ClodFormation_Stackset_3.png')} alt="Install AWS Observability Apps" style={{border: '1px solid gray'}} width="800" />
      :::note
      The remaining parameters will use the default values. You can update them based on your requirements. [Parameters details](/docs/observability/aws/deploy-use-aws-observability/v3.1.0/deploy-with-aws-cloudformation/#step-1-sumo-logic-access-configuration)
      :::
    1. Click **Next**.
1. Add Tags, select the Administrator role defined in the prerequisites above, and click **Next**.<br/><img src={useBaseUrl('img/observability/ClodFormation_Stackset_4.png')} alt="Add Tags" style={{border: '1px solid gray'}} width="800" />
1. Provide a single AWS account number only and select a list of regions in the account where you would like to deploy the AWS CloudFormation template as shown in the screenshot below. You will need to select all the regions in the current account where you would like to deploy the template.<br/><img src={useBaseUrl('img/observability/ClodFormation_Stackset_5.png')} alt=" Select all the regions" style={{border: '1px solid gray'}} width="800" />

1. Review the details, select the capabilities and click **Submit**. <br/><img src={useBaseUrl('img/observability/ClodFormation_Stackset_7.png')} alt="Select the capabilities" style={{border: '1px solid gray'}} width="800" />

1. Increasing the **Maximum concurrent actions** to be more than 3 is not recommended and can cause your StackSet deployment to fail. Stack sets should be deployed one at a time, sequentially. Click **Next**. <br/>
   :::danger
   The solution recommends deploying across regions **sequentially rather than in parallel**. If parallel deployment is required, the maximum recommended limit is **3 regions at a time**. Exceeding this limit may result in **SumoLogic API rate-limiting errors**.
   :::
   <img src={useBaseUrl('img/observability/ClodFormation_Stackset_6.png')} alt="Maximum concurrent actions" style={{border: '1px solid gray'}} width="800" />

1. Once you hit submit, the AWS CloudFormation template will execute in the provided account and regions sequentially.

## Add more accounts to the same StackSet

1. Select **Add new stacks to StackSet**.<br/><img src={useBaseUrl('img/observability/ClodFormation_Stackset_8.png')} alt="Add new stacks to StackSet" style={{border: '1px solid gray'}} width="800" />
1. In ‘**Set deployment options**’, Enter the account number and regions you want to deploy the stack. <br/><img src={useBaseUrl('img/observability/ClodFormation_Stackset_9.png')} alt="Set deployment options" style={{border: '1px solid gray'}} width="800" />
1. Verify the S3 mapping file contains the mapping for the new Account ID.
1. Review the details, select the capabilities, and click **Submit**.
