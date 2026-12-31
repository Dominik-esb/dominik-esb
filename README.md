![Dominik Eisenberg, windows_exporter maintainer. A Hamburg desk with the Elbphilharmonie outside the window and recent public commits on screen.](https://raw.githubusercontent.com/Dominik-esb/dominik-esb/harbor/harbor.svg)

<sub>Hamburg weather by [Open-Meteo](https://open-meteo.com/) · [Latest public commits](https://github.com/search?q=author%3ADominik-esb+is%3Apublic+-repo%3ADominik-esb%2Fdominik-esb&type=commits&s=committer-date&o=desc) · Updated hourly</sub>

## I maintain [windows_exporter](https://github.com/prometheus-community/windows_exporter)

Moin 👋 I’m Dominik, a platform engineer based in Hamburg, Germany. I work with Kubernetes on Azure, mostly around deployment automation and monitoring.

**Ask me about [Hyper-V monitoring](https://github.com/prometheus-community/windows_exporter/pull/2780)** or getting Windows metrics into Prometheus. [See my merged changes to windows_exporter](https://github.com/prometheus-community/windows_exporter/pulls?q=is%3Apr+author%3ADominik-esb+is%3Amerged).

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

[![GitHub activity, contribution streaks and most used languages](./activity.svg)](https://github.com/Dominik-esb?tab=repositories)

---

[LinkedIn](https://www.linkedin.com/in/dominik-eisenberg-93001422b/) · [All repositories](https://github.com/Dominik-esb?tab=repositories)
