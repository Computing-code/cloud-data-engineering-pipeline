# Reference architecture

## Local execution flow
```text
Raw CSV
  |
  v
Python batch job
  |-- schema and business-rule validation
  |-- type normalization and amount calculation
  |-- accepted records ------> curated_orders.csv
  |-- rejected records ------> rejected_orders.csv
```

## Cloud deployment mapping (conceptual)
| Concern | Example cloud pattern |
|---|---|
| Landing | Object storage raw zone |
| Orchestration | Managed workflow scheduler |
| Processing | Python/Spark batch job |
| Curated storage | Lakehouse/warehouse table |
| Data quality | Required-field, range and uniqueness checks |
| Observability | Run metrics, logs, alerts and lineage |

## Reliability controls
- Use a unique run identifier and record source file name, checksum and ingestion timestamp.
- Make writes idempotent so retrying a run does not duplicate curated records.
- Track a watermark or source batch ID for incremental ingestion.
- Quarantine invalid rows with explicit reasons; alert when rejection thresholds are exceeded.
- Version schemas and define compatibility rules before changing source contracts.
- Restrict access to raw and curated zones and encrypt data in transit and at rest.

This repository is a local demo. The cloud mapping is an architectural proposal, not a claim of a deployed cloud environment.
