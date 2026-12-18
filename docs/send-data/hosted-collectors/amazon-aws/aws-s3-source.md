---
id: aws-s3-source
title: Amazon S3 Source
sidebar_label: Amazon S3
description: Add an Amazon S3 Source to upload messages to Sumo Logic.
---

import useBaseUrl from '@docusaurus/useBaseUrl';
import CollBegin from '../../../reuse/collection-should-begin-note.md';

<img src={useBaseUrl('img/integrations/amazon-aws/s3audit.png')} alt="Amazon S3 Audit icon" width="40"/>

Amazon Simple Storage Service (Amazon S3) provides a web services interface that can be used to store and retrieve any amount of data from anywhere on the web. Use an Amazon S3 source to upload data to Sumo Logic from S3.

One Amazon S3 Source can collect data from a single S3 bucket. However, you can configure multiple S3 Sources to collect from one S3 bucket. For example, you could use one S3 Source to collect one particular data type, and then configure another S3 Source to collect another data type.

For information on S3 performance optimization, see [Request Rate and Performance Considerations](https://docs.aws.amazon.com/AmazonS3/latest/dev/request-rate-perf-considerations.html). 

import TerraformLink from '../../../reuse/terraform-link.md';

:::tip
You can use Terraform to provide an S3 source with the [`sumologic_s3_source`](https://registry.terraform.io/providers/SumoLogic/sumologic/latest/docs/resources/s3_source) resource.

<TerraformLink/>
:::

## Compressed data

An S3 source can collect either plain text or gzip-compressed text. Zip files are not supported.

Data is treated as plain text by default, but gzip decompression will be used if both of the following conditions apply:

* The target file has a .gz or .gzip extension, or no file extension.
* The target file's initial bytes match the gzip file format.

:::important
Files are transferred in their compressed form and decompressed when ingested. Data volume is calculated by the size of your data decompressed.
:::

## Configure an Amazon S3 source

1. [Grant Sumo Logic access](/docs/send-data/hosted-collectors/amazon-aws/grant-access-aws-product/) to an Amazon S3 bucket.
1. [Enable logging in AWS](https://docs.aws.amazon.com/AmazonS3/latest/dev/enable-logging-console.html) using the Amazon Console.
1. Confirm that logs are being delivered to the Amazon S3 bucket.
1. Add an Amazon S3 source to collect objects from your Amazon S3 bucket. See below for details.

## Amazon S3 source

When you create an Amazon source, you add it to a Sumo Logic hosted collector. Before creating the source, identify the hosted collector you want to use or create a new hosted collector. For instructions, see [Configure a Hosted Collector](/docs/send-data/hosted-collectors/configure-hosted-collector).

## Rules

* If you're editing the `Collection should begin` date on a source the new date needs to be after the current `Collection should begin` date.

 :::note

 <CollBegin/>

 :::

* Sumo Logic supports log files (S3 objects) that do NOT change after they are uploaded to S3. Support is not provided if your logging approach relies on updating files stored in an S3 bucket. S3 does not have a concept of updating existing files, you can only overwrite an existing file. When this overwrite happens, S3 considers it as a new file object, or a new version of the file, and that file object gets its own unique version ID.

    Sumo Logic scans an S3 bucket based on the path expression supplied, or receives an SNS notification when a new file object is created. As part of this, we receive a file name (key) and the object's ID. It's compared against a list of file objects already ingested. If a matching file ID is not found the contents of the file are ingested in full.

    When you overwrite a file in S3, the file object gets a new version ID and as a result, Sumo Logic sees it as a new file and ingests all of it. If with each version you post to S3 you are adding to the end of the file, then this will lead to duplicate messages ingested, one message for each version of the file you created in S3.   
* Duplicate logs are collected when changing the AWS versioned APIs setting from Yes to No and the S3 bucket has versioning enabled.
* Glacier objects will not be collected and are ignored.
* If you're using SNS you need to create a separate topic and subscription for each source.

### Cisco Umbrella

Cisco Umbrella offers logging to a Cisco-managed S3 bucket. Collection from these buckets has the following limitations:

* AWS versioned APIs are not supported. The **Use AWS versioned APIs** setting on the source needs to be disabled.
* S3 Event Notifications Integration is not supported, so you cannot use an SNS subscription endpoint.
* Access must be provided with an Access ID and Key. Role-based access is not supported.
* Use a prefix in the path expression so it does not point to the root directory.
* Ensure that your path expression ends in `/*`. Otherwise, you will get a ListBucket error. For example:
  * Bucket Name: `cisco-managed-us-east-1`
  * Path Expression: `987654321_12e34c..../*`

## S3 event notifications integration

Sumo Logic’s S3 integration combines scan-based discovery and event based discovery into a unified integration that gives you the ability to maintain a low-latency integration for new content and provide assurances that no data was missed or dropped. When you enable event based notifications S3 will automatically publish new files to Amazon Simple Notification Service (SNS) topics which Sumo Logic can be subscribed. This notifies Sumo Logic immediately when new files are added to your S3 bucket so we can collect them. For more information about SNS, see the [Amazon SNS product](https://aws.amazon.com/sns/) detail page.

<img src={useBaseUrl('img/send-data/Cloud_AWS_icon.png')} alt="Diagram of AWS and Sumo Logic integration for S3 object notifications" width="600" />

Enabling event based notifications is an S3 bucket-level operation that subscribes to an SNS topic. An SNS topic is an access point that Sumo Logic can dynamically subscribe to to receive event notifications. When creating a source that collects from an S3 bucket Sumo Logic assigns an endpoint URL to the source. The URL is for you to use in the AWS subscription to the SNS topic so AWS notifies Sumo Logic when there are new files. See [Configuring Amazon S3 Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/dev/NotificationHowTo.html) for more information.

You can send S3 event notifications to Sumo Logic using either Amazon SNS or Amazon EventBridge. Use EventBridge if your bucket already sends `s3:ObjectCreated` events to another SNS topic. See [Log File Discovery](log-file-discovery.md) to choose a method and set it up.

You can adjust the configuration of when and how AWS handles communication attempts with Sumo Logic. See [Setting Amazon SNS Delivery Retry Policies](https://docs.aws.amazon.com/sns/latest/dg/DeliveryPolicies.html) for details.

## Create an Amazon S3 source

1. [**New UI**](/docs/get-started/sumo-logic-ui). In the Sumo Logic main menu select **Data Management**, and then under **Data Collection** select **Collection**. You can also click the **Go To...** menu at the top of the screen and select **Collection**. <br/>[**Classic UI**](/docs/get-started/sumo-logic-ui-classic). In the main Sumo Logic menu, select **Manage Data > Collection > Collection**. 
1. On the **Collectors** page, find your hosted collector and click **Add Source**, either an existing hosted collector, or one you have created for this purpose.
1. Select **Amazon S3**.
1. Enter a name for the new source. A description is optional.
1. Select an **S3 region** or keep the default value of **Others**. The S3 region must match the appropriate S3 bucket created in your Amazon account. Selecting an AWS GovCloud region means your data will be leaving a FedRAMP-high environment. Use responsibly to avoid information spillage. See [Collection from AWS GovCloud](collection-aws-govcloud.md) for details.
1. **Use AWS versioned APIs**? Select **Yes** to collect from buckets where versioning is enabled. This uses the list-bucket-versions and get-object-version Amazon S3 APIs. Selecting **Yes** requires your credentials to have **ListBucketVersions** and **GetObjectVersion** permissions.<br/><img src={useBaseUrl('img/send-data/versioned-apis-options.png')} alt="Radio button selection for using AWS versioned APIs" style={{border: '1px solid gray'}} width="500" />
1. For **Bucket Name**, enter the exact name of your organization's S3 bucket. Be sure to double-check the name as it appears in AWS, for example:<br/><img src={useBaseUrl('img/send-data/S3_Bucket.png')} alt="List of buckets and objects in AWS S3" style={{border: '1px solid gray'}} width="800" />
1. For **Path Expression**, enter the wildcard pattern that matches the S3 objects you'd like to collect. You can use more than one wildcard (\*) in this string. Recursive path expressions use a multiple wildcard. Do **NOT** use a leading forward slash. [See About Amazon Path Expressions](amazon-path-expressions.md) for details.

   Following is an example of a managed S3 bucket's name and path expression entered in the dialog. Together they comprise an S3 bucket data path. For more information, see [S3 Bucket Data Path](https://docs.umbrella.com/deployment-umbrella/docs/cisco-managed-s3-bucket#s3-bucket-data-path) in the Cisco documentation. <br/><img src={useBaseUrl('img/send-data/bucket-name-and-path-expression.png')} alt="Input fields for Bucket Name and Path Expression in Sumo Logic." style={{border: '1px solid gray'}} width="600" />
1. **Collection should begin.** Choose or enter how far back you'd like to begin collecting historical logs. You can either:

   * Choose a predefined value from dropdown list, ranging from "Now" to “72 hours ago” to “All Time”.
   * Enter a relative value. To enter a relative value, click the **Collection should begin** field and press the delete key on your keyboard to clear the field. Then, enter a relative time expression, for example `-1w`. You can define when you want collection to begin in terms of months (M), weeks (w), days (d), hours (h), and minutes (m).

    :::note
    If you paused the source and want to skip some data when you resume, update the **Collection should begin** setting to a time after it was paused.
    :::

    :::note
    <CollBegin/>
    :::

1. For **Source Category**, enter any string to tag the output collected from this source. (Category metadata is stored in a searchable field called _sourceCategory.)
1.  **Fields.** Click the **+Add Field** link to define the fields you want to associate, each field needs a name (key) and value.
     * <img src={useBaseUrl('img/reuse/green-check-circle.png')} alt="Green check circle" width="20"/> A green circle with a check mark is shown when the field exists and is enabled in the Fields table schema.
     * <img src={useBaseUrl('img/reuse/orange-exclamation-point.png')} alt="Orange exclamation point" width="20"/> An orange triangle with an exclamation point is shown when the field does not exist in the Fields table schema. In this case, you'll see an option to automatically add or enable the nonexistent fields to the Fields table schema. If a field is sent to Sumo Logic but is not present or enabled in the schema, it’s ignored and marked as **Dropped**.
     :::note
     If you have [Cloud SIEM](/docs/cse) installed and you want to forward log data to Cloud SIEM: 
     * Click the **+Add Field** link and add a field whose name is `_siemForward` and value is *true*. This will ensure all logs for this source are forwarded to Cloud SIEM. 
     * Also add another field named `_parser` with value for the AWS parser you want to use for the forwarded data. For example, if you want to use the data for AWS Application Load Balancer enter `/Parsers/System/AWS/AWS ALB`, for AWS Network Firewall enter `/Parsers/System/AWS/AWS Network Firewall`, or for AWS VPC Flow enter `/Parsers/System/AWS/AWS VPC Flow`.
     :::

1. For **AWS** **Access** you have two **Access Method** options. Select **Role-based access** or **Key access** based on the AWS authentication you are providing. Role-based access is preferred, this was completed in the prerequisite step [Grant Sumo Logic access to an AWS Product](grant-access-aws-product.md). If you're collecting from a Cisco Umbrella bucket you need to use **Key access**.

   * For **Role-based access** enter the Role ARN that was provided by AWS after creating the role. <br/><img src={useBaseUrl('img/send-data/Role-based-access-input-roleARN.png')} alt="AWS Access method selection screen with role-based access" style={{border: '1px solid gray'}} width="500" />
   * For **Key access** enter the **Access Key ID** and **Secret Access Key.** See [AWS Access Key ID](https://docs.aws.amazon.com/STS/latest/UsingSTS/UsingTokens.html#RequestWithSTS) and [AWS Secret Access Key](https://aws.amazon.com/iam/) for details.

1. **Log File Discovery.** A scan interval is required and automatically applied to detect log files. You can also set up Amazon Simple Notification Service (SNS) or Amazon EventBridge notifications so Sumo Logic collects new files as soon as they arrive.

    :::important
    Sumo Logic highly recommends setting up event notifications for their ability to maintain low-latency collection. This is essential to support up-to-date Alerts.

    If you're collecting from a Cisco Umbrella bucket, event notifications are not supported.
    :::

    * **Scan Interval.** Sumo Logic will periodically scan your S3 bucket for new items in addition to event notifications. **Automatic** is recommended to not incur additional AWS charges. If the Source is not subscribed to event notifications and set to **Automatic**, the scan interval is 5 minutes. You may enter a set frequency to scan your S3 bucket for new data. To learn more about Scan Interval considerations, see [About setting the S3 Scan Interval](aws-s3-scan-interval-sources.md).
    * **Set up event notifications (Recommended).** Click **Generate notification endpoint**, and then use the endpoint to configure SNS or EventBridge in AWS. This process saves your Source and begins scanning your S3 bucket. For setup steps, troubleshooting, and using one bucket with multiple Sources, see [Log File Discovery](log-file-discovery.md).

### Complete setup in Sumo Logic

1. Set any of the following under **Advanced**:

   * **Enable Timestamp Parsing.** This option is selected by default. If it's deselected, no timestamp information is parsed at all.

     * **Time Zone.** There are two options for Time Zone. You can use the time zone present in your log files, and then choose an option in case time zone information is missing from a log message. Or, you can have Sumo Logic completely disregard any time zone information present in logs by forcing a time zone. It's important to have the proper time zone set, no matter which option you choose. If the time zone of logs cannot be     determined, Sumo Logic assigns logs UTC; if the rest of your logs are from another time zone your search results will be affected.
     * **Timestamp Format.** By default, Sumo Logic will automatically detect the timestamp format of your logs. However, you can manually specify a timestamp format for a source. See [Timestamps, Time Zones, Time Ranges, and Date Formats](/docs/send-data/reference-information/time-reference for more information.

   * **Enable Multiline Processing.** See [Collecting Multiline Logs](/docs/send-data/reference-information/collect-multiline-logs) for details on multiline processing and its options. This is enabled by default. Use this option if you're working with multiline messages (for example, log4J or exception stack traces). Deselect this option if you want to avoid unnecessary processing when collecting single-message-per-line files (for example, Linux system.log). Choose one of the following:

     * **Infer Boundaries.** Enable when you want Sumo Logic to automatically attempt to determine which lines belong to the same message. If you deselect the Infer Boundaries option, you will need to enter a regular expression in the Boundary Regex field to use for detecting the entire first line of multiline messages.
     * **Boundary Regex.** You can specify the boundary between messages using a regular expression. Enter a regular expression that matches the entire first line of every multiline message in your log files.

1. Create any Processing Rules you'd like for the AWS Source.
1. When you are finished configuring the source, click **Save**.

### Set up and troubleshoot event notifications

For steps to set up SNS or EventBridge notifications, update an existing Source to use event notifications, use one bucket with multiple Sources, or troubleshoot notification status, see [Log File Discovery](log-file-discovery.md).
