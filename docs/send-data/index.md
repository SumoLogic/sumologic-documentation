---
slug: /send-data
title: Send Data
description: Explore ways to send logs, metrics, and traces to Sumo Logic from a variety of sources including installed collectors, hosted collectors, and APIs.
keywords:
  - collectors
  - collection
  - sources
---

import useBaseUrl from '@docusaurus/useBaseUrl';

Learn how to send data to Sumo Logic and get started with our observability and security solutions. In this section, we'll introduce the following concepts:

:::tip Designing your Deployment
* [How to choose a collector and source](/docs/send-data/choose-collector-source)
* [Installed Collector vs OpenTelemetry Collector Performance Benchmarks](/docs/send-data/ic-vs-ot-collector-performance-benchmarks)
* [How to use the Collection UI](/docs/send-data/collection)
:::

:::training Sumo Logic Academy

import SumoAcademy from '../reuse/sumo-logic-academy.md';

<SumoAcademy/>

* **Self-paced**: 
    * [Onboarding Fast Track for Administrators](https://learn.sumologic.com/onboarding-fasttrack-for-admins)
    * [Fundamentals Self-Paced](https://learn.sumologic.com/fundamentals-self-paced)
    * [Administration Self-Paced](https://learn.sumologic.com/administration-self-paced)
* **Instructor-led virtual classes**: 
    * [Certifications: Fundamentals](https://www.sumologic.com/learn/training?_certifications=fundamentals#section-2)
    * [Certifications: Administration](https://www.sumologic.com/learn/training?_certifications=administration#section-2)
:::

<div className="box-wrapper" >
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/send-data/choose-collector-source')}><img src={useBaseUrl('img/icons/operations/data-collection.png')} alt="Data collection icon" width="40"/><h4>Choosing a Sumo Logic Collector and Source</h4></a>
  <p>Choose the right data source type in Sumo Logic for collecting logs, metrics, or traces using OpenTelemetry Collectors, Sumo Logic installed collectors, and Sumo Logic hosted collectors.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/send-data/ic-vs-ot-collector-performance-benchmarks')}><img src={useBaseUrl('img/icons/operations/data-collection.png')} alt="Data collection icon" width="40"/><h4>IC vs OTel Performance Benchmarks</h4></a>
  <p>Compare installed collector and OpenTelemetry Collector throughput, CPU usage, and scalability to choose the right collector for your workload.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/send-data/setup-wizard')}><img src={useBaseUrl('img/icons/get-started.png')} alt="Get started icon" width="40"/><h4>Sumo Logic Setup Wizard</h4></a>
  <p>Use the Setup Wizard to quickly get started sending data to Sumo Logic.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/send-data/opentelemetry-collector')}><img src={useBaseUrl('img/send-data/otel-color.svg')} alt="Data collection icon" width="40"/><h4>Sumo Logic OpenTelemetry Collector</h4></a>
  <p>Our OpenTelemetry Distribution is a single unified agent to send Logs, Metrics, Traces, and more.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/send-data/installed-collectors')}><img src={useBaseUrl('img/icons/operations/data-collection.png')} alt="Data collection icon" width="40"/><h4>Installed Collectors</h4></a>
  <p>Installed collector is our proprietary agent that you can deploy in your environment to collect logs and some metrics sources.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/send-data/hosted-collectors')}><img src={useBaseUrl('img/icons/operations/data-collection.png')} alt="Data collection icon" width="40"/><h4>Hosted Collectors</h4></a>
  <p>Set up a hosted collector to collect data directly from cloud sources like AWS, GCP, and more without installing an agent.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/send-data/kubernetes')}><img src={useBaseUrl('img/icons/operations/kubernetes.png')} alt="Data collection icon" width="40"/><h4>Kubernetes Helm Chart</h4></a>
  <p>Learn how to collect Kubernetes logs, metrics, and events.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/send-data/use-json-configure-sources')}><img src={useBaseUrl('img/icons/operations/data-collection.png')} alt="Data collection icon" width="40"/><h4>Use JSON to Configure Sources</h4></a>
  <p>Learn how to configure installed and hosted collectors sources using JSON files.</p>
  </div>
</div>
<div className="box smallbox card">
  <div className="container">
  <a href={useBaseUrl('docs/send-data/collect-from-other-data-sources')}><img src={useBaseUrl('img/icons/operations/data-collection.png')} alt="Data collection icon" width="40"/><h4>Collect from Other Data Sources</h4></a>
  <p>Collect logs and metrics from a variety of other data sources.</p>
  </div>
</div>
  <div className="box smallbox card">
    <div className="container">
    <a href={useBaseUrl('docs/send-data/reference-information')}><img src={useBaseUrl('img/icons/operations/data-collection.png')} alt="Data collection icon" width="40"/><h4>Reference Information for Sources</h4></a>
    <p>Reference information for sources for installed and hosted collectors.</p>
    </div>
  </div>
  <div className="box smallbox card">
    <div className="container">
    <a href={useBaseUrl('docs/send-data/data-enrichment')}><img src={useBaseUrl('img/icons/operations/data-collection.png')} alt="Data collection icon" width="40"/><h4>Data Enrichment</h4></a>
    <p>Learn about data enrichment, the process of adding meaningful information to your data to enhance its value and usability.</p>
    </div>
  </div>
    <div className="box smallbox card">
    <div className="container">
    <a href={useBaseUrl('docs/send-data/best-practices')}><img src={useBaseUrl('img/icons/operations/data-collection.png')} alt="Data collection icon" width="40"/><h4>Best Practices for Data Collection</h4></a>
    <p>Best practices for creating a naming convention for good source category values and choosing the right installed data collector for your environment.</p>
    </div>
  </div>
  <div className="box smallbox card">
    <div className="container">
    <a href={useBaseUrl('docs/send-data/collector-faq')}><img src={useBaseUrl('img/icons/operations/data-collection.png')} alt="Data collection icon" width="40"/><h4>Collector Troubleshooting and FAQ</h4></a>
    <p>Troubleshooting Sumo Logic data collection.</p>
    </div>
  </div>
</div>
