---
id: log-file-discovery
title: Log File Discovery for AWS S3 Sources
sidebar_label: Log File Discovery
description: Configure how Sumo Logic discovers new files in your Amazon S3 bucket using scans, Amazon SNS notifications, or Amazon EventBridge notifications.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

<img src={useBaseUrl('img/integrations/amazon-aws/s3audit.png')} alt="Amazon S3 icon" width="40"/>

**Log File Discovery** controls how Sumo Logic finds new files in your Amazon S3 bucket when you configure an [Amazon S3 Source](/docs/send-data/hosted-collectors/amazon-aws/aws-s3-source) or another AWS S3-based Source. Sumo Logic combines two methods to keep collection low latency and to make sure no data is missed:

* **Scan-based discovery.** Sumo Logic periodically scans your bucket for new files. A scan interval is required. See [Amazon S3 Scan Interval](/docs/send-data/hosted-collectors/amazon-aws/aws-s3-scan-interval-sources).
* **Event-based discovery.** AWS notifies Sumo Logic as soon as a new file is created. Sumo Logic collects the file when it receives the notification, instead of waiting for the next scan. You can use Amazon Simple Notification Service (SNS) or Amazon EventBridge to send the notifications.

:::important
Sumo Logic recommends setting up event notifications. They maintain low-latency collection, which is essential to support up-to-date [Alerts](/docs/alerts).

If you are collecting from a Cisco Umbrella bucket, event notifications are not supported.
:::

## Choose a notification method

| | SNS | EventBridge |
|:--|:--|:--|
| How it works | S3 publishes `s3:ObjectCreated` events to an SNS topic. The topic has an HTTPS subscription to your Sumo Logic endpoint. | S3 sends events to EventBridge. An EventBridge rule forwards them to your Sumo Logic endpoint. |
| Setup in AWS | Create a topic, subscription, and topic policy. Then add an event notification to the bucket. | Turn on EventBridge for the bucket. Then deploy the template. |
| Use when | Your bucket does not already send `s3:ObjectCreated` events to another SNS topic. | Your bucket already sends `s3:ObjectCreated` events to another SNS topic. |

AWS allows each type of S3 event notification to be published to only one SNS topic. If your bucket already sends `s3:ObjectCreated` events to another SNS topic, you cannot use SNS to set up event-based collection for Sumo Logic. EventBridge does not have this limitation, and turning it on does not affect the existing notifications on your bucket.

## Generate a notification endpoint

Both methods start with an endpoint URL from Sumo Logic.

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**.
1. Create a new S3 Source, or find your existing Source and click **Edit**.
1. Scroll down to **Log File Discovery**. Set the **Scan Interval**. **Automatic** is recommended to avoid additional AWS charges. If the Source is not subscribed to event notifications and is set to **Automatic**, the scan interval is 5 minutes.
1. Under **Set up event notifications**, click **Generate notification endpoint**.

   :::note
   Generating the endpoint saves your current Source configuration and begins scanning your S3 bucket.
   :::

After the endpoint is generated, you can copy the endpoint URL and download a CloudFormation template for either SNS or EventBridge.

## Set up notifications with CloudFormation

Using AWS CloudFormation, you can set up event notifications without creating or configuring the AWS resources yourself. For more information about CloudFormation, see the [AWS CloudFormation product page](http://aws.amazon.com/cloudformation/).

### Step 1: Turn on EventBridge for the bucket (EventBridge only)

If you are using SNS, skip to [Step 2](#step-2-download-the-template).

1. In the AWS console, go to **Services > [S3](https://s3.console.aws.amazon.com/s3/buckets/)** and select your bucket.
1. Go to **Properties > Amazon EventBridge**, click **Edit**, and set **Send notifications to Amazon EventBridge for all events in this bucket** to **On**.
1. Click **Save changes**.

### Step 2: Download the template

In Sumo Logic, under **Log File Discovery**, after you generate the notification endpoint:

* For SNS, click **SNS template**.
* For EventBridge, click **Event Bridge template**.

You can also create the template file yourself with the [YAML template for SNS](#yaml-template-for-sns).

:::note
If you download the template from the Sumo Logic interface, AWS does not prompt you for parameters.
:::

### Step 3: Deploy the template

You can use either the AWS console or the [AWS Command Line Interface](https://aws.amazon.com/cli/) (CLI).

<details>
<summary>Create a stack on the AWS CloudFormation console</summary>

1. Go to **Services > [CloudFormation](https://console.aws.amazon.com/cloudformation/home) > Create Stack > Upload a template to Amazon S3**, upload the template file, and click **Next**. See [Selecting a Stack Template](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-using-console-create-stack-template.html) for details.<br/><img src={useBaseUrl('img/send-data/upload-template-when-creating-cloudformation-stack.png')} alt="Upload template when creating CloudFormation stack" style={{border: '1px solid gray'}} width="800" />

    :::note
    Make sure the AWS Region is the same as the S3 bucket when you upload the template.
    :::

1. Specify details. Provide an appropriate **Stack Name**. If you did not download the template from Sumo Logic, also enter the S3 **bucketName** and the **sumoLogicSourceUrl** endpoint URL you obtained from Sumo Logic. Click **Next**. See [Specifying Stack Name and Parameters](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-using-console-create-stack-parameters.html) for details.<br/><img src={useBaseUrl('img/send-data/specify-details.png')} alt="Specify details" style={{border: '1px solid gray'}} width="800" />
1. Leave the options as the default, and click **Next**. Review the settings, and then click **Create**.

</details>

<details>
<summary>Use the AWS CLI (SNS template)</summary>

1. Run the following command to create a stack. Replace the `ParameterValue` placeholders for `bucketName` and `sumoLogicSourceUrl`. See [AWS Command Line Reference for create-stack](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-stack.html) for details.

    ```bash
    $ aws cloudformation create-stack --stack-name sumo-sns --template-body file://./sumo-sns-cf.txt --parameter ParameterKey="bucketName",ParameterValue="bucketName" ParameterKey="sumoLogicSourceUrl",ParameterValue="sumoLogicSourceUrl"
    ```

1. AWS creates the topic and names it using the format `SumoSNSTopic-<AWS::StackName>`.

</details>

### Step 4: Send bucket notifications to the SNS topic (SNS only)

If you are using EventBridge, you are done. Skip to [Verify the setup](#verify-the-setup).

For SNS, go to **Services > [S3](https://s3.console.aws.amazon.com/s3/buckets/)** and select the bucket to which you want to attach the notifications. Navigate to **Properties > Events > Add Notification**. Enter a **Name** for the event notification. In the **Events** section select **All object create events**. In the **Send to** section (notification destination) select **SNS Topic**. An **SNS** section becomes available. Select the topic that AWS created in the previous step from the dropdown. The name format is `SumoSNSTopic-<AWS::StackName>`. Click **Save**.

## Set up SNS manually

The following steps use the Amazon SNS console. You can use [CloudFormation](#set-up-notifications-with-cloudformation) instead.

1. [Generate a notification endpoint](#generate-a-notification-endpoint) and copy the endpoint URL.
1. Go to **Services > Simple Notification Service** and click **Create Topic**. Enter a **Topic name** and click **Create topic**. Copy the provided **Topic ARN**, which you need for the next step. Make sure the topic and the bucket are in the same AWS Region.
1. Go to **Services > Simple Notification Service** and click **Create Subscription**. Paste the **Topic ARN** from the previous step. Select **HTTPS** as the protocol and enter the endpoint URL from Sumo Logic. Click **Create subscription**. AWS sends a confirmation request to Sumo Logic, and Sumo Logic confirms it automatically.
1. Select the topic you created and navigate to **Actions > Edit Topic Policy**. Use the following policy template. Replace the `SNS-topic-ARN` and `bucket-name` placeholders in the policy with your SNS topic ARN and S3 bucket name:

    ```json
    {
        "Version": "2008-10-17",
        "Statement": [{
            "Effect": "Allow",
            "Principal": {
                "AWS": "*"
            },
            "Action": [
                "SNS:Publish"
            ],
            "Resource": "SNS-topic-ARN",
            "Condition": {
                "ArnLike": {
                    "aws:SourceArn": "arn:aws:s3:*:*:bucket-name"
                }
            }
        }]
    }
    ```

1. Go to **Services > [S3](https://s3.console.aws.amazon.com/s3/buckets/)** and select the bucket to which you want to attach the notifications. Navigate to **Properties > Events > Add Notification**. Enter a **Name** for the event notification. In the **Events** section select **All object create events**. In the **Send to** section (notification destination) select **SNS Topic**. An **SNS** section becomes available. Select the topic you created from the dropdown. Click **Save**.

## Verify the setup

After new objects are added to the bucket, **Log File Discovery** in the Sumo Logic source shows a green check with the message "Sumo Logic has received an AWS validation request at this endpoint."

## Use SNS with one bucket and multiple Sources

:::important
S3 event notifications do not allow overlapping suffixes in two rules if the prefixes overlap for the same event type. In this scenario, you need a single event notification for the suffix that sends to an SNS topic, and then multiple SNS subscriptions to the same topic. This allows parallel data streams for the same event notifications (that is, one that points to a Sumo Logic endpoint and one that points elsewhere).
:::

When collecting from one Amazon S3 bucket with multiple Sumo Logic Sources, you need to create a separate topic and subscription for each Source. Subscriptions and Sumo Logic Sources should both map to only one endpoint. If you have multiple subscriptions, Sumo Logic collects your objects multiple times.

Each topic needs a separate filter (prefix and suffix) so that collection does not overlap. For example, the following image shows a bucket configured with two notifications that have filters set to notify Sumo Logic separately about new objects in different folders.

<img src={useBaseUrl('img/send-data/S3-bucket-two-notifications-for-SNS.png')} alt="Events filter settings for SNS notifications in AWS S3" style={{border: '1px solid gray'}} width="400" />

## Update a Source to use event notifications

:::tip
You can use this [community-supported script](https://github.com/SumoLogic/sumologic-content/tree/master/Sumo-Logic-Tools/Event_Based_S3_Automation) to configure event-based object discovery on existing AWS Sources.
:::

1. Go to the **Collection** page, find your Source, and click **Edit**.
1. Scroll down to **Log File Discovery** and click **Generate notification endpoint** (or note the existing endpoint URL).
1. Complete the setup using [CloudFormation](#set-up-notifications-with-cloudformation) or [SNS manually](#set-up-sns-manually).

## Troubleshoot event notifications

### Red exclamation mark: "Sumo Logic has not received a validation request from AWS"

<img src={useBaseUrl('img/send-data/SNS-red-tick-mark.png')} alt="Notification error" style={{border: '1px solid gray'}} width="300" />

1. Refresh the Source page to view the latest status by clicking **Cancel** and then **Edit** on the Source in the Collection tab.
1. For SNS, verify that your S3 bucket sends notifications to the SNS topic. This is the last step of [Set up SNS manually](#set-up-sns-manually) or [Step 4](#step-4-send-bucket-notifications-to-the-sns-topic-sns-only) of the CloudFormation setup.
1. For EventBridge, verify that Amazon EventBridge is turned on for the bucket (**Properties > Amazon EventBridge**).
1. If you did not use CloudFormation, check in the AWS console that the SNS topic has a confirmed subscription to the Sumo Logic endpoint URL. A "Pending Confirmation" state likely means you entered the wrong URL while creating the subscription.

### Green check, but latency is still high

<img src={useBaseUrl('img/send-data/sns-green-tick.png')} alt="Notification green check mark" style={{border: '1px solid gray'}} width="400" />

The green check confirms the endpoint was used correctly. It does not mean Sumo Logic is receiving notifications successfully.

1. AWS writes CloudTrail and S3 Audit Logs to S3 with a latency of a few minutes. If you see latencies of around 10 minutes for these Sources, AWS is likely writing the files to S3 later than expected.
1. Verify that your bucket is sending notifications to SNS or EventBridge, as described in the previous troubleshooting item.

## YAML template for SNS

If you do not download the template from Sumo Logic, you can use the following template to create the topic and subscription.

```yaml
AWSTemplateFormatVersion: "2010-09-09"
Description: "A template to create a topic and a subscription with the endpoint of the Sumo Logic source"
Parameters:
 bucketName:
   Description: "The name of the bucket on which you want to configure your notification eg. myBucket"
   Type: String
 sumoLogicSourceUrl:
   Description: "The endpoint URL that you obtained from the S3 source created with Sumo Logic eg. https://sumo-endpoint-events.sumolog...r/v1/event/xyz"
   Type: String
Resources:
 sumoSNSTopic:
   Properties:
     TopicName: !Sub "SumoSNSTopic-${AWS::StackName}"
   Type: "AWS::SNS::Topic"

 sumoSNSSubcscription:
   Properties:
     TopicArn:
       Ref: sumoSNSTopic
     Endpoint:
       Ref: sumoLogicSourceUrl
     Protocol: https
     DeliveryPolicy:
       healthyRetryPolicy:
         numRetries: 40
         minDelayTarget: 10
         maxDelayTarget: 300
         numMinDelayRetries: 3
         numMaxDelayRetries: 5
         numNoDelayRetries: 0
         backoffFunction: exponential
   Type: "AWS::SNS::Subscription"

 sumoSNSpolicy:
   Properties:
     PolicyDocument:
       Id: SumoTopicPolicy
       Statement:
         -
           Action: "sns:Publish"
           Condition:
             StringEquals:
               aws:SourceAccount: !Ref "AWS::AccountId"
             ArnLike:
               aws:SourceArn: !Join ['', ['arn:aws:s3:*:*:', Ref: bucketName]]
           Effect: Allow
           Principal:
             AWS: "*"
           Resource:
             Ref: sumoSNSTopic
     Topics:
       -
         Ref: sumoSNSTopic
   Type: "AWS::SNS::TopicPolicy"
```

