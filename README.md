# Cloud Data Engineering Pipeline

A small, runnable batch ETL portfolio project. It ingests synthetic order CSV data, validates records, separates rejected rows, and writes curated order facts for analytics.

> Local reference implementation using Python's standard library. The architecture notes describe how the same pattern could be deployed with cloud object storage, orchestration and a lakehouse; no cloud resources are provisioned by this repository.

## Run
Python 3.10+
```bash
python src/pipeline.py
python -m unittest discover -s tests -v
```

## Pipeline stages
1. Read raw orders from `data/raw_orders.csv`.
2. Validate required fields, positive quantity and non-negative price.
3. Calculate line amount and normalize date.
4. Write accepted rows to `output/curated_orders.csv`.
5. Write invalid rows with reasons to `output/rejected_orders.csv`.

## Architecture
See `docs/architecture.md` and `sql/curated_orders.sql`.

## Operational considerations
For production, add schema evolution, secure secrets, idempotent run IDs, watermarking, retries, data-quality thresholds, lineage, monitoring and access controls.
