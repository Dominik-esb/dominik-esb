![Dominik Eisenberg, Platform Engineer in Hamburg](./harbor.svg)

Moin, I’m Dominik. I’m a platform engineer based in Hamburg, Germany. I work with Kubernetes on Azure, mostly around deployment automation and monitoring.

I spend a lot of my open source time on the Windows side of Prometheus. If you run Hyper-V, you might already be using some of my work.

[![GitHub contributions, streaks, stars and languages](./stats.svg)](https://github.com/Dominik-esb?tab=repositories)

## Prometheus on Windows

One question behind my [Hyper-V Cluster dashboard](https://github.com/prometheus-community/windows_exporter/pull/2780) for **windows_exporter** was simple. If the biggest host goes down, is there enough RAM left to restart all the VMs?

[![Example showing 128 GiB free under normal conditions and a 128 GiB shortfall after losing the largest host](./capacity.svg)](https://github.com/prometheus-community/windows_exporter/pull/2780)

In this example, the cluster looks comfortable with 128 GiB free. Take one 256 GiB host offline and you’re short by exactly the same amount.

The dashboard lets you start with the whole cluster, follow a VM as it moves between hosts and drill down to its virtual disks. I’ve also worked on the collectors behind those views, including [CPU allocation](https://github.com/prometheus-community/windows_exporter/pull/2493), [virtual hard disks](https://github.com/prometheus-community/windows_exporter/pull/2693), [Cluster Shared Volumes](https://github.com/prometheus-community/windows_exporter/pull/2301) and [storage pools](https://github.com/prometheus-community/windows_exporter/pull/2491).

[Browse my merged pull requests →](https://github.com/prometheus-community/windows_exporter/pulls?q=is%3Apr+author%3ADominik-esb+is%3Amerged)

## Projects

### [dnac2otel](https://github.com/Dominik-esb/dnac2otel) · Cisco Catalyst Center

I wanted the network and client health views from Catalyst Center in Grafana. The exporter polls Cisco’s API on a schedule, keeps a snapshot for Prometheus and can push the same metrics over OTLP. It groups clients by site to keep the number of time series manageable.

The repo includes a simulated network, so you can [try the dashboards](https://github.com/Dominik-esb/dnac2otel#try-it-with-the-mock) without any Cisco hardware.

### [MLens](https://github.com/Dominik-esb/M-Lens) · Grafana Mimir on macOS

A native Mac app I built around `mimirtool`. I can browse recording rules across namespaces, edit Alertmanager configuration and check firing alerts without switching between terminal windows.

### [Git v2 proxy](https://github.com/Dominik-esb/git-v2-azuredevops-proxy) · Azure DevOps

[Grafana Git Sync](https://github.com/Dominik-esb/git-v2-azuredevops-proxy/blob/main/docs/grafana.md) expects Git protocol v2. The proxy handles that side of the conversation, serves clones and fetches from a local mirror, and forwards pushes to Azure DevOps.

### [aap_exporter](https://github.com/Dominik-esb/aap_exporter) · Ansible Automation Platform

A Prometheus exporter for tracking job failures, queue depth and run times. It groups jobs by organization and template, so you can spot a playbook getting slower over time without keeping a separate series for every run.

---

[LinkedIn](https://www.linkedin.com/in/dominik-eisenberg-93001422b/) · [All repositories](https://github.com/Dominik-esb?tab=repositories)
