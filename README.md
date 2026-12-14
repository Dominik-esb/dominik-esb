![Dominik Eisenberg, Platform Engineer in Hamburg](./harbor.svg)

Moin, I’m Dominik. I work on Kubernetes platforms. I write exporters and spend a fair bit of time deciding whether something really needs its own Prometheus label.

### Things I’ve built

- [**dnac2otel**](https://github.com/Dominik-esb/dnac2otel) turns Cisco Catalyst Center data into OpenTelemetry metrics. You can try the dashboards with a simulated network.
- [**MLens**](https://github.com/Dominik-esb/M-Lens) gives Grafana Mimir a native macOS interface for editing rules and checking alerts.
- [**aap_exporter**](https://github.com/Dominik-esb/aap_exporter) exports Ansible job counts and run times to Prometheus, grouped by job template.
- [**Git v2 proxy for Azure DevOps**](https://github.com/Dominik-esb/git-v2-azuredevops-proxy) serves clones and fetches from a local mirror and sends pushes back to Azure DevOps.

I also contribute to [**windows_exporter**](https://github.com/prometheus-community/windows_exporter/pulls?q=is%3Apr+author%3ADominik-esb+is%3Amerged), mostly around Windows metrics and their documentation.

### Which Ansible jobs take the longest?

My `aap_exporter` builds a histogram from the last 24 hours of jobs by default. This picks out the five templates with the highest p95 run time.

```promql
topk(5, histogram_quantile(0.95,
  sum by (le, organization, job_template) (aap_job_duration_seconds_bucket)
))
```

[LinkedIn](https://www.linkedin.com/in/dominik-eisenberg-93001422b/) · [All repositories](https://github.com/Dominik-esb?tab=repositories)
