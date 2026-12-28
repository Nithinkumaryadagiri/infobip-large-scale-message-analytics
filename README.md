# Large Scale Message Analytics

Aggregate high volume messaging events by channel and country, compute delivery rates and latency percentiles, and flag routes needing investigation.

Synthetic learning project built to practise the target role skills. All data is synthetic; no employer, customer or personal data is used.

## Architecture

```mermaid
flowchart LR
  N0[Message events] --> N1
  N1[Validation and deduplication] --> N2
  N2[Channel and country aggregates] --> N3
  N3[Latency and delivery KPIs] --> N4
  N4[Route alerts]
```

## Run

```bash
python3 main.py
python3 -m unittest -v
```

## Design notes

Standard library only, deterministic inputs, explicit decision rules and human review for sensitive or low confidence outcomes. Tests cover the core calculation, an edge case and the decision or alert rule.

## Metrics and monitoring

In production I would log input completeness, decision rates, latency, errors, alert precision and review outcomes, compare versions on held out cases, and keep an audit trail before acting on automated recommendations.
