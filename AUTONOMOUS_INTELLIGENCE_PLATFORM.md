# Autonomous Intelligence Platform
### Architecture: Cybersecurity × Data Analytics × ML/DL Training × Decision Engine × Karpathy Wiki

**Version:** 1.0 | **Date:** April 7, 2026

---

## What This Is

An autonomous AI platform that **observes** emerging threats and operational data, **processes** it through ML/DL models, **synthesizes** knowledge into a living wiki that gets smarter over time, and **supports human decisions** with structured evidence — never deciding autonomously.

The core insight: most AI systems are stateless retrievers (answer a question, forget everything). This platform is a **persistent knowledge compounder** — every piece of new information enriches everything that came before.

---

## The Four Loops

```
┌─────────────────────────────────────────────────────────┐
│  1. OBSERVE                                             │
│  Network logs, endpoint telemetry, documents,          │
│  threat feeds, sensor data, model outputs              │
└────────────────────────┬────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────┐
│  2. PROCESS                                             │
│  ML/DL models run on raw data                          │
│  → anomaly detection                                   │
│  → pattern recognition                                 │
│  → ATT&CK kill chain mapping                          │
│  → behavioral baseline deviation                       │
└────────────────────────┬────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────┐
│  3. SYNTHESIZE (Karpathy Wiki Layer)                    │
│  LLM reads processed findings                          │
│  → updates living wiki pages                           │
│  → resolves conflicts with existing knowledge          │
│  → generates analyst briefings                         │
│  → knowledge compounds over time                       │
└────────────────────────┬────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────┐
│  4. DECIDE                                              │
│  Decision engine reads wiki + current findings         │
│  → structured brief with options + confidence scores   │
│  → human approves or rejects                           │
│  → decision feeds back into training data              │
└─────────────────────────────────────────────────────────┘
```

---

## Full Architecture

```
┌──────────────────────────────────────────────────────────────────────────┐
│                            DATA INPUTS                                   │
│                                                                          │
│  Cybersecurity          Analytics             Training & Ops             │
│  ─────────────          ─────────             ─────────────             │
│  Network logs           Metrics/KPIs          Model outputs              │
│  Endpoint telemetry     Time-series           Training logs              │
│  STIX/TAXII feeds       Behavioral data       Eval results               │
│  CVE feeds              Dashboards            Human feedback             │
│  Threat intel           Audit events          Decision history           │
│                                                                          │
│  Apache Kafka (event streaming) → Apache Flink (real-time normalization) │
└──────────────────────────────────────────────────┬───────────────────────┘
                                                   ↓
┌──────────────────────────────────────────────────────────────────────────┐
│                         PROCESSING LAYER                                 │
│                                                                          │
│  ┌──────────────────────┐  ┌──────────────────────┐  ┌────────────────┐ │
│  │  ANOMALY DETECTION   │  │  BEHAVIORAL ANALYTICS│  │  CYBER ENGINE  │ │
│  │  ENSEMBLE            │  │                      │  │                │ │
│  │                      │  │  30-day rolling      │  │  ATT&CK mapping│ │
│  │  Isolation Forest    │  │  baselines per entity│  │  Kill chain ID │ │
│  │  (global outliers)   │  │                      │  │  CVE matching  │ │
│  │                      │  │  Peer group compare  │  │  STIX entity   │ │
│  │  Conv-LSTM           │  │  (cohort analysis)   │  │  extraction    │ │
│  │  Autoencoder         │  │                      │  │                │ │
│  │  (temporal patterns) │  │  Z-score deviation   │  │  Kill chain    │ │
│  │                      │  │  thresholding        │  │  progression   │ │
│  │  Transformer IDS     │  │                      │  │  detection     │ │
│  │  (sequence classify) │  │  LSTM sequence       │  │                │ │
│  │  F1: 0.97 UNSW-NB15  │  │  modeling            │  │                │ │
│  └──────────┬───────────┘  └──────────┬───────────┘  └───────┬────────┘ │
│             └──────────────────────────┴──────────────────────┘          │
│                                       ↓                                  │
│                    ENRICHED EVENTS (JSON + confidence scores)            │
│                    Feature Store (Feast) — entity feature vectors        │
└──────────────────────────────────────┬───────────────────────────────────┘
                                       ↓
┌──────────────────────────────────────────────────────────────────────────┐
│                    KARPATHY WIKI LAYER — The Compounding Brain           │
│                                                                          │
│  The LLM doesn't answer questions. It MAINTAINS KNOWLEDGE.              │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────────┐  │
│  │  wiki/                                                             │  │
│  │  ├── threat_actors/     ← per-actor pages, updated on new intel   │  │
│  │  ├── ttps/              ← ATT&CK technique pages + instances      │  │
│  │  ├── incidents/         ← incident timelines, auto-updated        │  │
│  │  ├── cves/              ← CVE pages with affected-system links    │  │
│  │  ├── anomalies/         ← behavioral pattern pages                │  │
│  │  ├── index.md           ← content catalog with one-line summaries │  │
│  │  ├── log.md             ← append-only ingest/query/lint log       │  │
│  │  └── SCHEMA.md          ← structure conventions for the LLM      │  │
│  └────────────────────────────────────────────────────────────────────┘  │
│                                                                          │
│  THREE OPERATIONS:                                                       │
│                                                                          │
│  INGEST  → New finding arrives                                          │
│            LLM reads relevant wiki pages                                │
│            LLM writes updated synthesis across 10-15 pages             │
│            Logs action: ## [date] ingest | finding summary             │
│                                                                          │
│  QUERY   → Question asked                                               │
│            LLM reads wiki (pre-synthesized, instant)                   │
│            Answer returned in <200ms vs minutes for RAG                │
│            Valuable outputs filed back as new wiki pages               │
│                                                                          │
│  LINT    → Periodic health check                                        │
│            Identifies contradictions between pages                     │
│            Flags stale claims as new sources arrive                    │
│            Maintains wiki coherence as it grows                        │
└──────────────────────────────────────┬───────────────────────────────────┘
                                       ↓
┌──────────────────────────────────────────────────────────────────────────┐
│                      AGENT ORCHESTRATION (LangGraph)                    │
│                                                                          │
│  One master orchestrator. Spawns subagents on demand.                   │
│                                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌────────────┐  │
│  │ OBSERVE      │  │ ANALYZE      │  │ SYNTHESIZE   │  │ FEEDBACK   │  │
│  │ AGENT        │  │ AGENT        │  │ AGENT        │  │ AGENT      │  │
│  │              │  │              │  │              │  │            │  │
│  │ Polls feature│  │ ATT&CK map   │  │ Wiki updates │  │ Collects   │  │
│  │ store        │  │ Kill chain   │  │ Briefing gen │  │ human      │  │
│  │ Detects above│  │ CVE correlate│  │ Pattern      │  │ decisions  │  │
│  │ threshold    │  │ Entity graph │  │ synthesis    │  │ → labels   │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  └────────────┘  │
│                                                                          │
│  State: PostgresCheckpointer — survives restarts, full history          │
│  Tracing: LangSmith — every LLM call logged with inputs/outputs         │
└──────────────────────────────────────┬───────────────────────────────────┘
                                       ↓
┌──────────────────────────────────────────────────────────────────────────┐
│                       DECISION ENGINE                                    │
│                                                                          │
│  AI NEVER DECIDES — it structures the decision for a human              │
│                                                                          │
│  Risk Assessment:                                                        │
│  ┌─────────────────────────────────────────────────────────────────┐    │
│  │  LOW RISK        → Auto-execute (block IP, send alert)         │    │
│  │  MEDIUM RISK     → Queue for analyst review within 1 hour      │    │
│  │  HIGH RISK       → interrupt() — mandatory human approval      │    │
│  └─────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  Human Review UI:                                                        │
│  ┌─────────────────────────────────────────────────────────────────┐    │
│  │  PROPOSED ACTION:   Isolate endpoint 192.168.1.45               │    │
│  │  REASON:            C2 callback detected — T1071 confirmed      │    │
│  │  KILL CHAIN STAGE:  Command & Control (Stage 6/7)               │    │
│  │  CONFIDENCE:        94%                                          │    │
│  │  EVIDENCE:          3 wiki sources cited                        │    │
│  │  RISK IF WRONG:     Service disruption — 12 dependent systems   │    │
│  │                                                                  │    │
│  │  [ APPROVE ]   [ MODIFY ]   [ REJECT + LABEL AS FP ]           │    │
│  └─────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  Every decision (approve/reject/modify) → audit log → label store      │
└──────────────────────────────────────┬───────────────────────────────────┘
                                       ↓
┌──────────────────────────────────────────────────────────────────────────┐
│                    CONTINUOUS TRAINING PIPELINE                          │
│                                                                          │
│  Human labels from decision layer feed back into model training         │
│                                                                          │
│  Drift Detection (Evidently AI):                                        │
│    PSI > 0.2 on feature distributions → retraining triggered            │
│    F1 drop below threshold → retraining triggered                       │
│    Weekly scheduled retraining as baseline                              │
│                                                                          │
│  Training Flow:                                                          │
│  Label Store → Dagster Pipeline → MLflow Tracking → Model Registry     │
│      → Shadow Mode (no output) → Canary 5% → Canary 25% → 100%        │
│                                                                          │
│  Champion/Challenger:                                                    │
│    New model runs alongside production in shadow mode                   │
│    Statistical comparison before any traffic shift                      │
│    Instant rollback capability                                          │
│                                                                          │
│  Timeline: 15-minute time-to-production for urgent model updates        │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## Data Storage

```
┌─────────────────────────────────────────────────────────────────────┐
│                        STORAGE LAYER                                │
│                                                                     │
│  PostgreSQL + pgvector                                              │
│  ├── Relational data (users, incidents, audit log)                 │
│  ├── Small-scale vector search (under 2M vectors)                  │
│  └── Decision audit trail (hash-chained, tamper-proof)             │
│                                                                     │
│  ArcadeDB  ← entity relationship graph                             │
│  ├── Graph model: threat actors → TTPs → CVEs → affected systems   │
│  ├── Time-series: when each relationship was observed              │
│  ├── Vector: entity embedding similarity ("find similar TTPs")     │
│  ├── 15-23× faster than Neo4j on standard benchmarks               │
│  └── Apache 2.0 license, built-in MCP server for LLM access       │
│                                                                     │
│  Qdrant  ← high-performance semantic search                        │
│  ├── Filtered query: 5ms p95 (vs 55ms Pinecone)                   │
│  ├── Multi-tenant access controls per analyst                      │
│  ├── Hybrid search: dense (semantic) + sparse (keyword)            │
│  └── Handles 100M+ vectors at scale                                │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Technology Stack

| Layer | Technology | Why |
|---|---|---|
| Event streaming | Apache Kafka | Industry standard, handles millions of events/sec |
| Stream processing | Apache Flink | Real-time normalization, stateful processing |
| Feature store | Feast | Entity feature vectors, rolling baselines |
| Anomaly detection | Isolation Forest + Conv-LSTM + Transformer IDS | Ensemble outperforms any single model |
| Behavioral analytics | LSTM + Z-score baselines | Splunk UBA production-proven pattern |
| Kill chain / CTI | MITRE ATT&CK + STIX 2.1 | Standard for cyber threat intelligence |
| Entity graph | ArcadeDB | Multi-model, 15-23× faster than Neo4j, Apache 2.0 |
| Vector search | Qdrant | 5ms filtered queries, multi-tenant, self-hosted |
| Relational + audit | PostgreSQL | Trusted, tamper-proof audit log |
| Agent orchestration | LangGraph | Only framework with interrupt/resume for HITL |
| Agent state | PostgresCheckpointer | State survives restarts, full history |
| LLM (main) | Gemma 4 E2B | Multimodal, edge-capable, Apache 2.0 |
| Experiment tracking | MLflow | Self-hosted model registry and versioning |
| Training pipeline | Dagster | ML-optimized DAG orchestration |
| Drift monitoring | Evidently AI | Open-source, production-grade |
| Model serving | Ray Serve | Canary deployments, high-throughput inference |
| Observability | LangSmith + Prometheus + Grafana | Full stack: LLM traces + system metrics |

---

## Karpathy Wiki vs RAG — Why This Matters

```
RAG (what most AI tools do):
  Query arrives → search raw chunks → re-derive answer → forget

Wiki (what this platform does):
  New data arrives → LLM synthesizes → updates wiki pages
  Query arrives → read pre-synthesized wiki → instant answer
  Each addition enriches ALL future queries

The difference:
  RAG:  "Find me chunks about APT29"
        → returns 15 unconnected snippets from different docs
        → analyst must manually synthesize

  Wiki: "Tell me about APT29"
        → returns a living page: TTPs, campaigns, observed indicators,
          related CVEs, linked incidents, analyst notes, confidence levels
        → pre-synthesized, cross-referenced, always current
```

---

## The Self-Improving Loop

```
                        ┌─────────────────────────┐
                        │     ANALYST DECISIONS    │
                        │  approve / reject / label│
                        └────────────┬────────────┘
                                     │
              ┌──────────────────────┼──────────────────────┐
              ↓                      ↓                      ↓
    ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐
    │  ML MODELS      │   │   WIKI PAGES    │   │  AGENT BEHAVIOR │
    │  get better     │   │   get richer    │   │  gets smarter   │
    │  (labeled data) │   │  (new synthesis)│   │  (examples)     │
    └─────────────────┘   └─────────────────┘   └─────────────────┘

Every human decision improves three things simultaneously.
The platform becomes more accurate over time — not just more informed.
```

---

## Build Phases

### Phase 1 — Foundation (Weeks 1-4)
- Kafka + Flink data pipeline
- PostgreSQL + ArcadeDB + Qdrant storage setup
- Basic wiki structure (SCHEMA.md, index.md, log.md)
- LangGraph orchestrator skeleton with PostgresCheckpointer

### Phase 2 — ML/DL Models (Weeks 5-8)
- Isolation Forest baseline anomaly detection
- Behavioral baseline engine (30-day rolling per entity)
- ATT&CK mapping pipeline
- MLflow model registry
- Evidently AI drift monitoring

### Phase 3 — Wiki + LLM Layer (Weeks 9-12)
- Gemma 4 E2B integration
- INGEST operation: auto-update wiki on new findings
- QUERY operation: analyst-facing Q&A over wiki
- LINT operation: scheduled wiki health checks
- LangSmith tracing

### Phase 4 — Decision Engine (Weeks 13-16)
- LangGraph interrupt() gates
- Human review UI
- Typed action catalog
- Audit log (hash-chained)
- Feedback loop to label store

### Phase 5 — Continuous Training (Weeks 17-20)
- Dagster training pipeline
- Champion/challenger model deployment
- Canary rollout automation
- Full self-improving loop operational

---

## What Makes This Defensible

1. **Knowledge compounds** — every document ingested, every decision made enriches the wiki permanently. After 12 months, the knowledge base is irreplaceable. Switching costs are massive.

2. **Two parallel self-improvement loops** — ML models improve through labeled feedback. Wiki improves through continuous synthesis. Both compound simultaneously.

3. **The Palantir pattern, open-source** — typed actions, entity graph, human-in-the-loop governance — the same architecture Palantir charges $5M+ for, built on Apache 2.0 components.

4. **Audit trail by design** — every decision, every model prediction, every wiki update is logged with full provenance. Compliance-ready from day one.
