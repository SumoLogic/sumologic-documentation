---
id: docker-collection-methods
title: Docker Collection Methods
sidebar_label: Docker
description: Learn about methods for collecting logs and metrics from Docker.
---

This page describes and compares alternative methods for collecting Docker logs and metrics. You can employ these methods in self-managed Docker environments or with managed Docker services like ECS and Swarm.

:::important
While Kubernetes can run Docker, it supports multiple container runtime systems and it may not be running Docker. The Docker collection methods described below are strictly for Docker, and do not collect Kubernetes metadata, as the methods described in Kubernetes Collection Methods do.
:::

## Support for logs and metrics

The following table summarizes what you can collect with each collection method. 

| Collection Methods | Logs | Metrics |
|:--|:--|:--|
| Docker Logging Driver	 | &#10003; |  |
| Installed Collector on Docker Host<br/>(with Docker Log source and Docker Stats source)| &#10003; | &#10003; |
| Collector as a Container<br/>(with Docker Log source and Docker Stats source)	 | &#10003; | &#10003; |
| OpenTelemetry Collector<br/>(with Docker Source Template) | &#10003; | &#10003; |

## Docker collection options

### Sumo Logic Docker Logging Driver

The [Sumo Logic Docker Logging Driver](https://github.com/SumoLogic/sumologic-docker-logging-driver) is a Docker plugin you can use to send Docker container logs to Sumo Logic. Once your log data is in Sumo Logic, you can use the Sumo Logic web app to search and analyze it. This is a good option if you do not want to install a Collector on your Docker hosts. 

The Docker Logging Driver is supported with Docker Version 18.03.0-ce or higher.

* **Pros**
    * Agentless, uses an HTTP source.
    * Easier to set up.
    * You can configure all containers on a Docker host to use the driver, or start selected containers to do so by adding the logging options to the Docker command when you start the containers. 
* **Cons**
    * HTTP sources do not have local caching, so data may be lost in the event of long periods of throttling. The Docker Logging Driver has basic retry functionality and limited caching, which might prevent or reduce data loss in the event of throttling.  
    * No metrics support. To collect Docker metrics use the Sumo Logic Docker Stats source with either the [Installed Collector on Docker Host](#installed-collector-on-docker-host) or [Collector as a Container](#collector-as-a-container) collection method. (If desired, you could consider using a different collection agent like Docker CollectD and report metrics to Sumo Logic using Graphite).
    * May not work in all Docker environments. Versions of Docker prior to Docker Version 18.03.0-ce may not support the new plugin architecture.
    * Does not support the Sumo Logic Docker app, which requires the use of Sumo Logic’s Docker Stats source.

### Installed collector on Docker Host

In this method, you run an installed collector on each Docker host machine and use Sumo Logic sources for Docker, as described on Collect Logs and Stats from Docker. 

The Docker Logs source collects logs from the containers running on the host and events from the Docker daemon. The Docker Stats source collects container metrics.

You can bake the Collector into an image, install it manually, or use automation tools like Chef, Puppet, or Ansible.

* **Pros**
    * Full visibility.  Using this method you could collect anything on the Docker host, including: 
        * Container Logs
        * Container Metrics
        * Host Logs
        * Host Metrics (Sumo Logic's [Host Metrics source](/docs/send-data/installed-collectors/sources/host-metrics-source.md) is required.)
    * Logs are cached locally, so if a source is throttled by Sumo Logic, you will not drop data.  
    * You can bake Installed Collectors into AMIs to allow for consistent deployments across all your hosts.
    * Configurable metadata. You can use variables available from Docker and the Docker host to configure the `_sourceCategory` and `sourceHost` for a Docker log source or a Docker stats. For more information, see [Configure `_sourceCategory` and `sourceHost` using variables](/docs/send-data/installed-collectors/sources/docker-sources#configure-sourcecategory-and-sourcehost-using-variables).
* **Cons**
    * Maintaining AMIs can be tricky if the process is not automated, so this might be a disadvantage, depending on your situation and resources. 
    * It’s not as easy to set up this method to monitor selected containers on a host, as opposed to all containers. You might need to configure multiple sources to achieve this goal.

### Collector as a Container

In this method, you run the Collector in a Dockerized container. See our [Sumo Logic Collector for Docker](https://hub.docker.com/r/sumologic/collector/) repository that offers several variants of Docker images to run the Sumo Logic
collector.

* **Pros**
    * No need to bake into any AMIs. Can be fully automated depending on your automation tooling around Docker.
    * The Collector will cache the files in the container, so if a source is throttled by Sumo Logic, you will not drop data. Ensure that you have ample space, or use persistent storage.
    * Easy to upgrade: it’s a container, just deploy a new one!
    * Configurable metadata. You can use variables available from Docker and the Docker host to configure the `_sourceCategory` and `sourceHost` for a Docker log source or a Docker stats. For more information, see [Configure `_sourceCategory` and `sourceHost` using variables](/docs/send-data/installed-collectors/sources/docker-sources#configure-sourcecategory-and-sourcehost-using-variables).
* **Cons**
    * With this method, you cannot collect host metrics from the Docker host. The Collector needs to be installed on the Docker host to get the host metrics. You can still collect container logs, container metrics, and host logs.
    * It's not as easy to set up this method to monitor selected containers on a host, as opposed to all containers. You might need to configure multiple sources to achieve this goal.

### OpenTelemetry Collector with Docker Source Template

This method uses a remotely managed OpenTelemetry collector with a [Docker source template](/docs/send-data/opentelemetry-collector/remote-management/source-templates/docker/). The source template automatically configures the OpenTelemetry collector to collect Docker logs and metrics.

Docker logs are collected using the OpenTelemetry [filelog receiver](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/receiver/filelogreceiver) to capture Docker container event logs, and metrics are collected through the [Docker Stats Receiver](https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/receiver/dockerstatsreceiver/README.md).

* **Pros**
    * Modern, cloud-native collection approach using OpenTelemetry standard.
    * Centralized configuration management through source templates that can be pushed to multiple collectors.
    * Supports both logs and metrics collection.
    * Easy to update configurations remotely without direct access to collectors.
    * Integrates with the broader OpenTelemetry ecosystem.
* **Cons**
    * Only supports Linux.
    * Requires additional setup to grant the `otelcol-sumo` user access to `docker.sock`.
    * Requires running the `docker events` command to capture container event logs.
    * Newer method that may have less community documentation compared to traditional collectors.

### Docker platform considerations

The following table describes the collection methods that are supported by different Docker platforms.

:::note
The Docker Logging Driver is supported with Docker Version 18.03.0-ce or higher for the following table.
:::

| Platform | Installed Collector On Docker Host  | Collector As Container | Docker Logging Driver | OpenTelemetry Collector |
|:--|:--|:--|:--|:--|
| Docker<br/>(not managed service) | &#10003; |   &#10003; | &#10003; | &#10003; |
| ECS | &#10003; |  &#10003; | &#10003; | &#10003; |
| Docker Swarm | &#10003; |  &#10003; | &#10003; | &#10003; |
| Rancher<br/>(non-Kubernetes) | &#10003; |  &#10003; | &#10003; | &#10003; |

### Sumo Logic apps for Docker

Sumo Logic provides the following apps for Docker:  

* [Docker](/docs/integrations/containers-orchestration/docker-community-edition.md): Supports the [Installed Collector on Docker Host](#installed-collector-on-docker-host), [Collector as a Container](#collector-as-a-container), or [OpenTelemetry Collector with Docker Source Template](#opentelemetry-collector-with-docker-source-template) collection strategy.
* [Docker ULM](/docs/integrations/containers-orchestration/docker-ulm.md): Supports the [Installed Collector on Docker Host](#installed-collector-on-docker-host) collection strategy.
