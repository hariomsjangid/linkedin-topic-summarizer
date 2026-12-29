# Enterprise Feature Backlog

## Security
- OAuth/OIDC login
- API key rotation
- RBAC: admin, analyst, viewer
- PII masking before LLM calls
- Secrets via Vault or cloud secret manager

## Reliability
- Async ingestion queue
- Retry policy and DLQ
- Idempotency key for post submissions
- Circuit breaker for LLM provider
- Bulk summarization jobs

## Governance
- User consent tracking
- Source attribution
- Content retention policy
- Audit trail for all post ingestion and summary reads
- LLM prompt/version registry

## Insights
- Topic trend score
- Keyword extraction
- Author influence score
- Weekly professional digest
- Similar post clustering
- Saved insights and notes

## Observability
- OpenTelemetry traces
- Prometheus metrics
- Grafana dashboard
- LLM token cost dashboard
- API p95 latency SLO
