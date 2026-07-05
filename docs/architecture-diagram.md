# SurakshaNet — Architecture Diagram

## Full System Architecture

```mermaid
graph TD
    subgraph "User Interfaces"
        A["🧑‍💻 Citizen<br/>(Browser)"]
        B["🕵️ Analyst<br/>(Browser)"]
    end

    subgraph "Frontend (React 18 + Vite)"
        C["Citizen Checker UI<br/>Number input → flag display"]
        D["Analyst Dashboard<br/>Alert feed, severity charts"]
        E["Fraud Graph Viz<br/>(Cytoscape.js)"]
    end

    subgraph "Backend API (Express + Node.js)"
        F["/api/check<br/>Number reputation lookup"]
        G["/api/report<br/>Submit new report"]
        H["/api/session<br/>Intake + async job"]
        I["/api/alerts<br/>Alert feed"]
        J["/api/graph<br/>Network graph data"]
        K["BullMQ Job Queue<br/>(Redis-backed)"]
    end

    subgraph "ML Service (FastAPI + LangGraph)"
        L["1. intake<br/>Parse + normalise"]
        M["2. reputation_check<br/>Query registry DB"]
        N["3. classify<br/>BERT/XGBoost NLP"]
        O["4. rag_retrieve<br/>Semantic search"]
        P["5. verdict_synthesize<br/>Gemini LLM"]
        Q["6. escalation_decide<br/>Threshold rules"]
        R["7. alert_generate<br/>MHA-format doc"]
        S["8. registry_update<br/>Write-back"]
    end

    subgraph "Data Layer"
        T[("MongoDB<br/>ScamNumber<br/>Report / Session<br/>AlertLog")]
        U[("ChromaDB<br/>Vector Store<br/>RAG index")]
        V[("Redis<br/>Job Queue")]
    end

    subgraph "External"
        W["📱 Telecom Webhook<br/>(auto-block signal)"]
        X["🤖 Gemini 1.5 Pro API"]
    end

    A --> C
    B --> D
    B --> E
    C -->|"GET /api/check"| F
    C -->|"POST /api/report"| G
    D -->|"GET /api/alerts"| I
    E -->|"GET /api/graph"| J

    F --> T
    G --> T
    H -->|"enqueue"| K
    K -->|"worker"| L
    I --> T
    J --> T

    L --> M --> N --> O --> P --> Q --> R --> S

    M --> T
    O --> U
    P --> X
    S --> T
    S --> U
    Q -->|"auto_block"| W

    style T fill:#1a472a,color:#fff
    style U fill:#1a3a5c,color:#fff
    style V fill:#5c1a1a,color:#fff
    style X fill:#333,color:#fff
    style W fill:#5c4a00,color:#fff
```

## LangGraph Node Detail

```mermaid
stateDiagram-v2
    [*] --> intake: POST /analyze
    intake --> reputation_check: normalised number
    reputation_check --> classify: reputation scores
    classify --> rag_retrieve: classification label + prob
    rag_retrieve --> verdict_synthesize: top-k similar cases
    verdict_synthesize --> escalation_decide: structured verdict
    escalation_decide --> alert_generate: routing decision
    alert_generate --> registry_update: MHA-format alert doc
    registry_update --> [*]: updated DB + optional webhook

    state escalation_decide {
        [*] --> auto_block: confidence ≥ 0.85
        [*] --> human_review: 0.50 ≤ conf < 0.85
        [*] --> clear: conf < 0.50
    }
```

## Data Flow Summary

| Step | Data Produced | Stored In |
|---|---|---|
| Citizen submits number | Session record (pending) | MongoDB Session |
| reputation_check | flag_count, prior confidence | MongoDB ScamNumber (read) |
| classify | label, probability | In-memory (state) |
| rag_retrieve | Top-k similar cases | ChromaDB (read) |
| verdict_synthesize | verdict JSON + reasoning | In-memory (state) |
| escalation_decide | Routing decision | In-memory (state) |
| alert_generate | MHA alert document text | In-memory (state) |
| registry_update | Final record | MongoDB (ScamNumber upsert, AlertLog insert) |
| auto_block | Webhook HTTP POST | Telecom partner |

> **Audit Trail**: Every node transition writes a timestamped entry to the `audit_trail[]` array in session state, which is persisted verbatim to the `AlertLog` collection. This produces an immutable, legally admissible decision record.
