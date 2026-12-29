# Architecture

LedgerPulse is structured around three stages:

1. **Ingestion:** Load invoices and payment records from CSV/JSON or webhook payloads using idempotency keys.
2. **Matching:** Apply deterministic rules (exact ID, reference match, bounded amount tolerance) and flag ambiguities for review.
3. **Export:** Emit audit logs and reconciliation summaries for downstream accounting or ERP pipelines.
