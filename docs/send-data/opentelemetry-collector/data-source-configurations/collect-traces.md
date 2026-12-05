---
id: collect-traces
title: Collect Traces
sidebar_label: Collect Traces
description: Learn how to collecting traces using the Sumo Logic OpenTelemetry Collector.
---

The way to collect traces depends on how the collector is managed:

* [Locally managed collectors](#locally-managed-collectors) read their configuration from local files, including `conf.d`.
* [Remotely managed collectors](#remotely-managed-collectors) receive their whole configuration from Sumo Logic, so the `conf.d` directory is not read.

## Locally managed collectors

The steps in this section apply to locally managed collectors.

Default installation of the Sumo Logic Distribution for OpenTelemetry Collector as a locally managed collector goes with default endpoints for tracing collection in OTLP format:

* `localhost:4317` for GRPC
* `localhost:4318` for HTTP

### Run collection on different ports

If you'd like to run collection on different ports, you can save a configuration like the following as `conf.d/expose-otlp.yaml`:

```yaml
receivers:
  otlp:
    protocols:
      grpc:
        endpoint: 1.2.3.4:4317
      http:
        endpoint: 0.0.0.0:4318
```

The configuration is going to be applied for `metrics/default`, `logs/default`, and `traces/default` defined in `sumologic.yaml`.

### Create a new independent pipeline

If you'd like to create a new independent pipeline, use the following content for `conf.d/expose-otlp.yaml`

```yaml
receivers:
  otlp/exposed:
    protocols:
      grpc:
        endpoint: 1.2.3.4:4317
      http:
        endpoint: 0.0.0.0:4318
service:
  pipelines:
    traces/exposes:
      receivers:
        - otlp/exposed
      processors:
        - memory_limiter
        # you can add custom processors here, if you would like to filter or modify the data
      exporters:
        - sumologic
```

## Remotely managed collectors

Remotely managed collectors do not read the `conf.d` directory, so saving `conf.d/expose-otlp.yaml` has no effect on them. Instead, create a new independent pipeline with a [Custom YAML source template](/docs/send-data/opentelemetry-collector/remote-management/source-templates/customyaml/) and link it to the collectors.

This is also the way to collect traces when the default ports `4317` and `4318` are already used by another process on the host, for example another agent that has its own OTLP receiver.

### Create a new independent pipeline

1. Create a Custom YAML source template with the following content. Use ports that are free on the host:

   ```yaml
   receivers:
     otlp/exposed:
       protocols:
         grpc:
           endpoint: localhost:14317
         http:
           endpoint: localhost:14318
   service:
     pipelines:
       traces/exposed:
         receivers:
           - otlp/exposed
         processors:
           - memory_limiter
           # you can add custom processors here, if you would like to filter or modify the data
         exporters:
           - sumologic
   ```

1. Link the source template to the remotely managed collectors by name or tags.

For details on creating and linking the source template, see [Custom YAML Source Template](/docs/send-data/opentelemetry-collector/remote-management/source-templates/customyaml/).

:::note
If the collector fails to start with `bind: Only one usage of each socket address (protocol/network address/port) is normally permitted`, another process already uses that port. Choose different ports for the `otlp/exposed` receiver.
:::

:::tip
* Refer to our [Additional Configurations Reference](/docs/send-data/opentelemetry-collector/data-source-configurations/additional-configurations-reference/) for more details about OpenTelemetry configuration.
* Refer to [Instrument your application with OpenTelemetry](/docs/apm/traces/get-started-transaction-tracing/opentelemetry-instrumentation/) for a detailed explanation of application instrumentation.
:::
