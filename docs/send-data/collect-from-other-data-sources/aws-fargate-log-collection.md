---
id: aws-fargate-log-collection
title: Collect AWS ECS Fargate Container Logs
sidebar_label: AWS ECS Fargate
description: This page describes how to collect application container logs from AWS ECS Fargate and EC2 using AWS Firelens.
---

import useBaseUrl from '@docusaurus/useBaseUrl';

This page describes how to collect application container logs from AWS ECS clusters launched with AWS Fargate using AWS FireLens. This method also works with ECS clusters with EC2 containers. However, the recommended method for collecting EC2 logs is to utilize the [Docker logging driver](docker-collection-methods.md).
 

* [Collect Fargate container logs](#collectfargatecontainer-logs)
* [Collect EC2 container logs](#collectec2container-logs)
* [(Optional) Create a centralized fluentd aggregator](#optional-create-a-centralized-fluentdaggregator)
* [Troubleshooting](#troubleshooting)

## Collection process overview

The following diagram illustrates the process for sending container logs from ECS containers running on AWS Fargate or EC2 to Sumo Logic using the FireLens log driver.

<img src={useBaseUrl('img/send-data/Fargate-EC2_collection_process1.png')} alt="Fargate EC2 collection process" style={{border: '1px solid gray'}} width="800" />

Firelens allows you to configure Fluentd or Fluent Bit output in your Fargate task definition. Fluent Bit is the recommended option because its resource utilization is significantly lower than Fluentd.

:::tip
You can forward from Fluent Bit to Fluentd, and vice versa. For example, you could use FireLens to forward logs from a Fargate/EC2 task to a [*Centralized Fluentd Aggregator*](https://aws.amazon.com/blogs/compute/building-a-scalable-log-solution-aggregator-with-aws-fargate-fluentd-and-amazon-kinesis-data-firehose/) and then to Sumo Logic.
:::

## Collect Fargate container logs

This section show you how to create AWS resources and Sumo Logic resources for Fargate container log collection.  

### Step 1: Add a hosted collector and HTTP source

A hosted collector allows you to upload data stored in the cloud to Sumo Logic, and an HTTP Source is an endpoint for receiving logs and metrics uploaded via a URL.

:::note
When you configure the HTTP Source, make sure to save the HTTP Source Address URL. You will need this URL to configure the task definition.
:::

To add a hosted collection and HTTP source, do the following:

1. In Sumo Logic, configure a [Hosted Collector](/docs/send-data/hosted-collectors/configure-hosted-collector).
1. In Sumo Logic, configure an [HTTP Source](/docs/send-data/hosted-collectors/http-source/logs-metrics).

### Step 2: Create an AWS task definition and service

A task definition is required to run Docker containers in Amazon ECS. You can define multiple containers in a task definition. The parameters that you use for the task definition depend on the launch type for the task. For more information about available parameters and the launch types they are valid for in a task definition, see the Amazon ECS [Task Definition Parameters](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definition_parameters.html) documentation.

ECS allows for two launch types, Fargate and EC2. Create the launch type that best suits your environment.

* [Fargate](#collectfargatecontainer-logs). ECS manages your clusters.
* [EC2](#collectec2container-logs). You manage your own clusters.

:::important
The [AWS CLI](https://aws.amazon.com/cli/) and [ECS CLI](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ECS_CLI_installation.html) must be installed and [configured](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cmd-ecs-cli-configure.html) before you create the task definition.
:::

You need to create a new task definition with a Log Router based on a *FluentBit *image and a container for your application using this [*JSON*](https://script-collection.s3.amazonaws.com/fargate/httpd_fargate_sumologic.json). 

#### Prerequisites

Before creating the task definition, replace the following values in the sample JSON:

 * **IAM roles**: Create the task execution role and the task role. See [IAM roles](#iam-roles).
 * **AWS Fluent Bit Image**: The default image is **amazon/aws-for-fluent-bit:latest**. The default image is hosted on [Docker Hub](https://hub.docker.com/r/amazon/aws-for-fluent-bit). We recommend that you use this image but in case you want to use another, we recommend using the region specific [Amazon ECR](https://aws.amazon.com/ecr/) image repositories, as they provide higher availability.
 * **Sumo Logic `<endpoint>` and `<token>`**: The endpoint and token need to be extracted from the HTTP Source Address URL you generated in [Step 1](#step-1-add-a-hosted-collector-and-http-source). 

For example, for the URL:

```
https://endpoint3.collection.us2.sumologic.com/receiver/v1/http/ExampleToken5UilxWIRSnHhU6-L_CCbuFDkc9j0l74XvUiFrmESfdsSFDsfsdQ5vYYYEu2HFuQArdsfsdfsdSaaaskNSn-VPkWsdfdWt4A==
```

**endpoint3.collection.us2.sumologic.com** will be the endpoint, and what comes after the path **/receiver/v1/http/** is the token. In the sample JSON file, replace the bold variables as shown in the following snippet:

```
"logConfiguration": {
        "logDriver":"awsfirelens",
          "options": {
             "Name":"http",
             "Host": "<endpoint>",
             "URI": "/receiver/v1/http/<token>",
             "Port": "443",
             "tls": "on",
             "tls.verify": "off",
             "Format": "json_lines"      }
```

:::important
Create the log group, the task definition, and the service in the same AWS Region.
:::

##### IAM roles

A Fargate task uses two separate IAM roles:

| Role | Task definition field | Used by | Purpose |
|:--|:--|:--|:--|
| Task execution role (`ecsTaskExecutionRole`) | `executionRoleArn` | Amazon ECS, before the containers start | Pulls images, sends the log router's logs to CloudWatch (if used), and reads secrets (if used) |
| Task role (`ecs_task_iam_role`) | `taskRoleArn` | Your application containers | Gives your code permission to call AWS APIs. Sending logs to Sumo Logic needs no permissions, so this role can have no policies. |

Both roles have the same trust relationship (`ecs-tasks.amazonaws.com`), which the **Elastic Container Service Task** use case sets for you.

To create the task execution role:

1. Open the [IAM console](https://console.aws.amazon.com/iam/), choose **Roles**, then choose **Create role**.
1. For **Trusted entity type**, choose **AWS service**.
1. For **Use case**, choose **Elastic Container Service**, then **Elastic Container Service Task**. Choose **Next**.
1. Search for and select the managed policy **AmazonECSTaskExecutionRolePolicy**. Choose **Next**.
1. Enter the role name `ecsTaskExecutionRole` and choose **Create role**.

To create the task role:

1. Choose **Create role** again, then choose **AWS service**, **Elastic Container Service**, **Elastic Container Service Task**.
1. Don't select any permission policies. Choose **Next**.
1. Enter the role name `ecs_task_iam_role` and choose **Create role**.

##### Source category 

You can add a source category or a source name by passing the **Header** parameters inside **logConfiguration** options, as shown in the following example:

```
"options": {
    "Name":"http",
    "Header": "X-Sumo-Category ECS/FireLens/Fargate",
```

:::note
Currently, FireLens supports only one header. If you need to add multiple headers, you can create a custom fluent bit image and specify a custom fluent bit configuration.
:::

##### Application container  

The sample JSON creates an [*httpd*](https://httpd.apache.org/) application container. In the **image** parameter, you can replace httpd with the application you are deploying, as shown in the following example:

```
"essential": true,
        "image": "your_application",
        "name": "app",        
        "logConfiguration": {
```

##### CloudWatch group (optional)

By default, the sample JSON sends the [FireLens](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_firelens.html) log router's own logs to the CloudWatch log group **awslogs-ecs-fargate-sumo**. This is only for debugging Fluent Bit. Your application logs go directly from FireLens to Sumo Logic and don't use CloudWatch. Sending the log router's logs to CloudWatch is recommended for troubleshooting, but it is not required.

To keep this configuration, create a [log group](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html) named **awslogs-ecs-fargate-sumo** in the same Region as your task, and keep the `executionRoleArn`. Replace `<account_id>` with your AWS account ID in the following example. If your task execution role has a different name, update it as well.

```
"executionRoleArn":
"arn:aws:iam::<account_id>:role/ecsTaskExecutionRole"
```

You can also use a log group with a different name. To do this, update the log router's `logConfiguration` with the new group name:

```
"logConfiguration": {
             "logDriver": "awslogs",
             "options": {
                 "awslogs-group": "awslogs-ecs-fargate-sumo",
                 "awslogs-region": "us-west-1",
                 "awslogs-stream-prefix": "awslogs-ecs-fargate-sumo"
             }
        }
```

To send logs only to Sumo Logic, delete the whole `logConfiguration` block from the `log_router` container (both `logDriver` and `options`). Keep `firelensConfiguration` on the log router, and keep the `awsfirelens` `logConfiguration` on your application container. Without this block, no CloudWatch log group is created or needed, and the task execution role needs no CloudWatch Logs permissions.

:::note
The [task execution role](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_execution_IAM_role.html) (`executionRoleArn`) is required if the task uses the `awslogs` log driver, pulls images from a private Amazon ECR repository, or reads secrets from AWS Secrets Manager or Systems Manager Parameter Store. If you use none of these, you can omit it.
:::

#### Other properties

You can modify other properties as desired, such as CPU, RAM, and the like. For more information, see the Amazon ECS [Task Definition Parameters](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definition_parameters.html) documentation.

##### Create the task definition

To create the Fargate task definition, use the following command:

```bash
aws ecs register-task-definition --region us-west-1 --cli-input-json  file://httpd_fargate_sumologic.json
```

##### Launch the service

Run the following command on a single line. Replace the values in angle brackets with your own.

```bash
aws ecs create-service --cluster <cluster-name> --service-name firelens-sumologic-fargate --task-definition firelens-sumologic-fargate:<revision> --desired-count 1 --region <region> --launch-type FARGATE --network-configuration "awsvpcConfiguration={subnets=[<subnet-id-1>,<subnet-id-2>],securityGroups=[<security-group-id>],assignPublicIp=ENABLED}"
```

| Field | Replace with | Where to find it |
|:--|:--|:--|
| `<cluster-name>` | The ECS cluster that runs the service. It must already exist. | ECS console, **Clusters** |
| `--service-name` | A name for the service, for example `firelens-sumologic-fargate`. | You choose it |
| `<revision>` | The revision number returned by `register-task-definition`. | ECS console, **Task definitions** |
| `<region>` | The Region where you registered the task definition. | Must match the task definition |
| `<subnet-id-1>,<subnet-id-2>` | One or more subnet IDs from the cluster's VPC. Don't add spaces between them. | VPC console, **Subnets** |
| `<security-group-id>` | A security group in the same VPC. It must allow outbound TCP 443. | VPC console, **Security groups** |
| `assignPublicIp` | `ENABLED` for a public subnet. Use `DISABLED` in a private subnet with a NAT gateway. | Depends on your network |

:::note
The subnet needs a route to the internet (an internet gateway or a NAT gateway). Otherwise the log router can't reach Sumo Logic.
:::

You can use the following command to determine the security group for the VPC ID:

```
aws ec2 describe-security-groups --filters Name=vpc-id,Values=VPC_ID --region <region>
```

### Step 3: Verify logs in Sumo Logic

The previous steps showed you how to configure container log collection. This section shows you how to verify the logs are appearing in Sumo Logic.

To verify your container logs are coming into Sumo Logic, run an interactive search such as shown in the following example:

```sumo
_sourceCategory=ECS/FireLens/Fargate
```

If you used a different value in the `X-Sumo-Category` header, search for that value instead.

## Collect EC2 container logs

This method also works with ECS clusters with EC2 containers however, the recommended method for collecting EC2 logs is to utilize the [Docker logging driver](docker-collection-methods.md).

Follow the steps in this procedure to configure EC2 container log collection using the sample EC2 task definition [file](https://script-collection.s3.amazonaws.com/fargate/httpd_ec2_sumologic.json).

### Step 1: Add a hosted collector and HTTP source

A hosted collector allows you to upload data stored in the cloud to Sumo Logic, and an HTTP Source is an endpoint for receiving logs and metrics uploaded via a URL.

:::note
When you configure the HTTP Source, make sure to save the HTTP Source Address URL. You will need this URL to configure the task definition.
:::

To add a hosted collection and HTTP source, do the following:

1. In Sumo Logic, configure a [Hosted Collector](/docs/send-data/hosted-collectors/configure-hosted-collector).
1. In Sumo Logic, configure an [HTTP Source](/docs/send-data/hosted-collectors/http-source/logs-metrics).

### Step 2: Create the task definition

Replace `<account_id>`, `<endpoint>`, `<token>` and AWS Fluent Bit Image in the sample [JSON](https://script-collection.s3.amazonaws.com/fargate/httpd_ec2_sumologic.json) as done previously for Fargate.

Use the following command to create the task definition.

```bash
aws ecs register-task-definition --region us-west-1 --cli-input-json  file://httpd_ec2_sumologic.json
```

### Step 3: Create the service 

Use the following command to create the service.

```bash
aws ecs create-service   --cluster  ec2-ecs-firelens-cluster   --service-name firelens-sumologic-ec2       
--task-definition firelens-sumologic-ec2:1   --desired-count 1   --region us-west-1   --launch-type "EC2"
```

## (Optional): Create a centralized Fluentd aggregator

This task is optional. If you want to create a centralized Fluentd aggregator for log collection across all your containers, complete the steps outlined in this section.

The following diagram illustrates the centralized Fluentd collection process.

<img src={useBaseUrl('img/send-data/Fargate-EC2_collection_process2.png')} alt="Fargate EC2 collection process continued" style={{border: '1px solid gray'}} width="800" />

To create a centralized Fluentd aggregator, do the following:

1. Create a Fluentd deployment as described in this [document](https://aws.amazon.com/blogs/compute/building-a-scalable-log-solution-aggregator-with-aws-fargate-fluentd-and-amazon-kinesis-data-firehose/).
1. Configure Fluentd to send the logs to Sumo Logic, using the [Sumo Logic FluentD plugin](https://github.com/SumoLogic/fluentd-output-sumologic).
1. Create FireLens, Fluent Bit, and application containers as described in the previous section. 
1. Forward the logs to the Fluentd aggregator using the following application container log driver configuration. Replace "**fluentdhost**" (shown in bold in the following example) with the actual name of  your Fluentd host.

```
"logConfiguration":
  {
    "logDriver":"awsfirelens",
    "options": {
      "Name": "forward",
      "Host": "fluentdhost",
      "Port": "24224"
    }
  }
```

## (Optional) Support for Multiple HTTP Headers

At present, FireLens supports only one header in the task definition. If you need to add multiple headers, for EC2 you can store the fluent bit configuration on S3, however S3 config doesn’t work for Fargate. For Fargate you can create a custom fluent bit image and specify custom fluent bit configuration in an external configuration file.

For EC2, to store the fluent configuration on S3, do the following:

1. Set the following as the log configuration:
   ```
   "logConfiguration": {
       "logDriver": "awsfirelens",
     }
   ```
1. Set the following in your firelens configuration:
   ```
   "firelensConfiguration": {
       "type": "fluentbit",
       "options": {
         "config-file-type": "s3",
         "config-file-value": "arn:aws:s3:::yourbucket/yourdirectory/extra.conf"
       }
     },
   ```

For Fargate, to create, deploy, and use custom fluent bit image, do the following:

1. Clone the AWS Fluent Bit Image available [here](https://github.com/aws/aws-for-fluent-bit).
1. Add a new file with custom configuration at the root folder, fluent-bit-custom.conf.
   ```
   [OUTPUT]
       Name       http
       Match      *
       Host       <endpoint>
       URI        /receiver/v1/http/<token>
       Port       443
       Header     X-Sumo-Category ECS/FireLens/Custom/Fargate
       Header     X-Sumo-Name ECS FireLens Custom
       tls        on
       tls.verify off
       Format     json_lines
   ```
1. Replace endpoint and token as described in the [Prerequisites](#prerequisites) section.
1. Modify the Docker file by doing the following:
   * Add the custom directory to store the fluent-bit-custom.conf in image, **/fluent-bit/etc/custom**, using the following command:
      ```
      RUN mkdir -p /fluent-bit/bin /fluent-bit/etc /fluent-bit/log /tmp/fluent-bit-master/ /fluent-bit/etc/custom
      ```
   * Add following line to copy fluent-bit-custom.conf to the custom directory:

     ```
     COPY fluent-bit-custom.conf /fluent-bit/etc/custom/fluent-bit-custom.conf
     ```
1. Modify the name of the Makefile, following a standard convention such as: **sumologic/aws:latest**
1. Create the image with the command: **make release**
1. Upload the image to a public repository with the command: **docker push sumologic/aws:latest**
1. Modify the task definition to use the newly created image and set options to use the custom configuration, as follows:
   ```
   "firelensConfiguration": {
     "type": "fluentbit",
     "options": {
       "enable-ecs-log-metadata": "true",
       "config-file-type": "file",
       "config-file-value": "/fluent-bit/etc/custom/fluent-bit-custom.conf"
     }
   }
   ```
   :::note
   In this case, the application container doesn’t need the following options:

   ```
   "logConfiguration": {
     "logDriver": "awsfirelens",
   }
   ```
   :::
1. Create a new task definition using the sample [JSON](https://script-collection.s3.amazonaws.com/fargate/httpd_fargate_sumologic_external_config.json), and update account ID and Image name, then run the following command.
   ```bash
   aws ecs register-task-definition --region us-west-1 --cli-input-json file://httpd_fargate_sumologic_external_config.json
   ```
1. Create the service by running the following command. You will need to substitute the subnet, and security group variables with real values for your environment. You can determine your cluster subnets and associated security group from the AWS console.
   ```
   aws ecs create-service       --cluster fargate-cluster      --service-name firelens-sumologic-fargate-ext-image       
   --task-definition firelens-sumo-fargate-external-config-custom-image:1       --desired-count 1       
   --region us-west-1       --launch-type "FARGATE"  --network-configuration
   "awsvpcConfiguration={subnets=[subnet-1,subnet-2],securityGroups=[security group],assignPublicIp=ENABLED}"
   ```
1. [Verify logs in Sumo Logic](#step-3verify-logs-in-sumo-logic).

## Troubleshooting

 * Make sure cluster has access to the internet to allow it to send logs to Sumo Logic. 
 * For FireLens troubleshooting and log parsing examples, please refer to this [link](https://github.com/aws-samples/amazon-ecs-firelens-examples).
