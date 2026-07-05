# SurakshaNet — Real-Time Digital Arrest Scam & Fraud Number Intelligence Platform

> **ET AI Hackathon 2026 · Problem Statement 6 — Digital Public Safety**  
> Submission Deadline: **July 22, 2026**

---

## 1. Business Context

### The Problem

India recorded **₹1,776 crore in cyber-fraud losses in 2024** (MHA NCRB), with "digital arrest" scams — where criminals impersonate CBI/ED/customs officials in video calls and coerce victims into transferring money — being one of the fastest-growing vectors. Despite databases of known scam numbers existing across telecom providers, MHA CERT-In, and crowd-sourced tip-offs, there is **no unified action layer** that turns that data into real-time decision support.

The gap is **not data — it is intelligence infrastructure**:
- Citizens cannot quickly verify whether a number calling them is flagged.
- Telecoms lack a shared, machine-readable fraud registry with confidence scores.
- Law enforcement cannot auto-generate admissible alert packets from live sessions.

### Who Benefits

| Stakeholder | Benefit |
|---|---|
| **Citizens** | Instant flag check ("Is this number a known scam?") before/during a call |
| **Telecom Providers** | Webhook-delivered fraud scores to auto-block or flag calls at the carrier layer |
| **MHA / Law Enforcement** | Auto-generated, timestamped, LLM-summarised alert packets in MHA format, legally admissible |
| **Cyber Crime Cells** | Graph-based fraud network visualisation linking related numbers/accounts |

### What Makes SurakshaNet Different

A plain chatbot answers a single query and forgets it. SurakshaNet's core differentiator is a **shared, continuously-updated Scam Number Registry** with graph-based relationships: every new flagged session writes back enriched metadata (confidence score, conversation classification, linked numbers, bank accounts, modus operandi tags) into the registry. This creates a **network effect** — every session makes future detection sharper — and an **auditable, timestamped decision trail** suitable for legal proceedings.

---

## 2. Technical Architecture

### Full Pipeline

```
User/Analyst Input
      │
      ▼
┌─────────────────┐      REST        ┌──────────────────────────────────────┐
│   Frontend      │ ◄──────────────► │          Backend API (Express)        │
│ (React + Vite)  │                  │  /api/check  /api/report  /api/alerts │
└─────────────────┘                  └──────────────┬───────────────────────┘
                                                     │ POST /analyze
                                                     ▼
                                     ┌──────────────────────────────────────┐
                                     │        ML Service (FastAPI)           │
                                     │                                       │
                                     │  LangGraph Orchestrator Pipeline:     │
                                     │  ┌──────────────────────────────┐    │
                                     │  │ 1. intake                    │    │
                                     │  │    Parse number, session text │    │
                                     │  │ 2. reputation_check          │    │
                                     │  │    Query Scam Registry DB     │    │
                                     │  │ 3. classify                  │    │
                                     │  │    NLP classifier (BERT/XGB)  │    │
                                     │  │ 4. rag_retrieve              │    │
                                     │  │    Fetch similar past cases   │    │
                                     │  │ 5. verdict_synthesize        │    │
                                     │  │    LLM synthesises evidence   │    │
                                     │  │ 6. escalation_decide         │    │
                                     │  │    Route: block/flag/clear    │    │
                                     │  │ 7. alert_generate            │    │
                                     │  │    Draft MHA-format alert     │    │
                                     │  │ 8. registry_update           │    │
                                     │  │    Write back to MongoDB      │    │
                                     │  └──────────────────────────────┘    │
                                     └──────────────────┬───────────────────┘
                                                        │
                                           ┌────────────┴──────────────┐
                                           ▼                           ▼
                                    MongoDB Registry          Telecom Webhook
                                  (ScamNumber graph)       (auto-block signal)
```

### LangGraph Node Descriptions

| Node | Input | Output | Description |
|---|---|---|---|
| `intake` | Raw request (number + optional transcript) | Normalised session object | Validate, normalise phone number (E.164), extract metadata |
| `reputation_check` | Phone number | Prior reports, flag count, confidence score | Query MongoDB `ScamNumber` collection; compute historical confidence |
| `classify` | Transcript / description text | Label (scam/legit/uncertain), probability | Run fine-tuned BERT/XGBoost classifier on conversation text |
| `rag_retrieve` | Session embedding | Top-k similar past cases | ChromaDB/FAISS semantic search over indexed past sessions |
| `verdict_synthesize` | All upstream node outputs | Structured verdict JSON | LLM (Gemini 1.5 / GPT-4o) synthesises reputation + classifier + RAG evidence |
| `escalation_decide` | Verdict + confidence threshold | Routing decision | Rule engine: confidence > 0.85 → auto-block; 0.5–0.85 → human review; < 0.5 → clear |
| `alert_generate` | Verdict + session metadata | MHA-format alert doc | LLM prompt engineered to produce structured, legally-worded alert packet |
| `registry_update` | Final verdict | Updated DB record | Upsert `ScamNumber`, append to `AlertLog`, trigger telecom webhook if escalated |

> **Auditable Decision Trail**: Every node transition is logged with a timestamp, node name, input hash, and output JSON — producing an immutable audit log stored in MongoDB `AlertLog`. This trail is human-readable, legally admissible, and maps directly to the hackathon criterion for explainability.

### Tech Stack

| Layer | Technology | Key Libraries |
|---|---|---|
| **Frontend** | React 18 + TypeScript + Vite | Tailwind CSS, shadcn/ui, React Query, Recharts, Cytoscape.js (graph viz) |
| **Backend API** | Node.js 20 + Express + TypeScript | Mongoose, Zod, BullMQ, Axios, JWT |
| **ML Service** | Python 3.11 + FastAPI | LangGraph, LangChain, sentence-transformers, scikit-learn, xgboost, ChromaDB, google-generativeai |
| **Database** | MongoDB 7 | Atlas-compatible, Mongoose ODM |
| **Infra** | Docker + GKE (Google Kubernetes Engine) | docker-compose (local), Helm, nginx-ingress |
| **CI/CD** | GitHub Actions | Lint → Test → Build → Deploy |

### Data Sources

| Dataset | Source | Used For |
|---|---|---|
| Scam and Non-Scam Call Conversation Dataset | [Kaggle](https://www.kaggle.com/datasets) | NLP classifier training, RAG corpus |
| SMS Spam Collection | [UCI ML Repository](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) | Supplemental text classifier training |
| IEEE-CIS Fraud Detection | [Kaggle](https://www.kaggle.com/c/ieee-fraud-detection) | Fraud pattern feature engineering |
| MHA Cyber Crime Reports (public) | [cybercrime.gov.in](https://cybercrime.gov.in) | Label validation, modus operandi taxonomy |
| Crowd-sourced scam number tips | Scraped / synthetic for hackathon | Registry seed data |

### API Contracts

#### Frontend ↔ Backend

```
GET  /api/check?number={phone}         → { flagged, confidence, reportCount, lastSeen }
POST /api/report                       → { number, description, callerName? }   → { reportId }
GET  /api/alerts?limit=50&page=1       → [{ alertId, number, severity, timestamp, summary }]
GET  /api/graph?number={phone}         → { nodes: [], edges: [] }   (fraud network)
POST /api/session                      → { number, transcript? }    → { sessionId }
GET  /api/session/:id                  → { status, verdict, auditTrail }
```

#### Backend ↔ ML Service

```
POST /analyze          → { sessionId, number, transcript? }  → { verdict, confidence, auditTrail, alertDoc }
POST /batch-analyze    → [{ sessionId, number }]             → [verdict]
GET  /health           → { status: "ok", model: "loaded" }
```

---

## 3. Team & Responsibilities

| Name | Role | Owned Service | Branch | Key Deliverables |
|---|---|---|---|---|
| **Kritik** | ML / NLP + Orchestration Lead | `ml-service` | `feature/ml-service` | LangGraph pipeline, NLP classifier, RAG setup, FastAPI endpoints, dataset prep |
| **Chaitanya** | Backend Engineer | `backend` | `feature/backend-api` | Express REST API, MongoDB schemas, BullMQ job queue, telecom webhook dispatcher |
| **Vikas** | Frontend Engineer | `frontend` | `feature/frontend` | Citizen Checker UI, Analyst Dashboard, Fraud Graph visualisation, shadcn/ui components |
| **Ishan** | Infra / DevOps + Data | `infra` | `feature/infra` | docker-compose, GKE manifests, CI/CD pipeline, dataset download scripts, env management |

---

## 4. Branching Strategy

```
main ◄──── develop ◄──── feature/ml-service
                   ◄──── feature/backend-api
                   ◄──── feature/frontend
                   ◄──── feature/infra
```

| Branch | Purpose | Rules |
|---|---|---|
| `main` | Stable, demo-ready code | Never commit directly; only merged from `develop` before demo/submission |
| `develop` | Integration branch | All feature PRs target here; must pass CI checks |
| `feature/*` | One per person/service | Rebase from `develop` regularly (`git fetch origin develop && git rebase origin/develop`); squash trivial commits |

### Commit Convention

```
[service] short imperative description

Examples:
[ml]       add LangGraph intake node
[backend]  add ScamNumber Mongoose schema
[frontend] scaffold citizen checker page
[infra]    add docker-compose services for ml and mongo
[docs]     update architecture diagram
```

### PR Rules

- At least **1 teammate review** required before merging into `develop`
- PR description must link to the relevant task from the Timeline section
- CI (lint + tests) must pass before merge
- Use **Squash & Merge** for feature PRs to keep `develop` history clean

---

## 5. Timeline (Jul 5 → Jul 22, 2026)

| Phase | Dates | Kritik (ML) | Chaitanya (Backend) | Vikas (Frontend) | Ishan (Infra/Data) |
|---|---|---|---|---|---|
| **Setup** | Jul 5–7 | Scaffold ml-service, set up FastAPI skeleton, confirm LangGraph install | Scaffold backend, set up Express + Mongoose, define schema drafts | Scaffold frontend, Vite + Tailwind + shadcn setup, routing skeleton | docker-compose working, all services boot, dataset download scripts |
| **Sprint 1** | Jul 8–12 | Classifier training (SMS Spam + Scam Call dataset), intake + classify nodes | `/api/check`, `/api/report` endpoints, MongoDB CRUD, input validation | Citizen Checker page (number input → flag display), API integration | GKE manifests draft, CI pipeline (lint + build), ChromaDB container |
| **Sprint 2** | Jul 13–17 | RAG retrieval node, verdict_synthesize + alert_generate (Gemini integration), full pipeline E2E | Session endpoint, BullMQ async jobs, telecom webhook stub, alert storage | Analyst Dashboard (alert feed, severity badges), Fraud Graph (Cytoscape.js) | GKE staging deploy, secrets management, load test scripts |
| **Polish** | Jul 18–20 | Tune confidence thresholds, audit trail completeness, performance benchmarks | Error handling hardening, API rate limiting, OpenAPI spec | UX polish, loading states, mobile responsive, accessibility audit | End-to-end smoke test on GKE, monitoring (basic), README finalise |
| **Submission Prep** | Jul 21 | Record ML demo clip, prepare model accuracy metrics slide | Prepare API curl examples, Postman collection | Prepare UI screenshots/video walkthrough | Merge all feature branches → develop → main, tag `v1.0.0-hackathon` |
| **Submit** | Jul 22 | Final checks | Final checks | Final checks | Submit to ET AI Hackathon portal by EOD |

---

## 6. Local Dev Setup

### Prerequisites

- Docker Desktop (v24+) and docker-compose v2
- Node.js 20+ and npm 10+
- Python 3.11+
- Git

### 1. Clone & Configure Environment

```bash
git clone https://github.com/kritik8/ETHackathon.git
cd ETHackathon
cp .env.example .env
# Fill in required values in .env (see comments inside)
```

### 2. Start All Services

```bash
docker-compose up --build
```

Services will be available at:
| Service | URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:3000 |
| ML Service | http://localhost:8000 |
| MongoDB | mongodb://localhost:27017 |
| ChromaDB | http://localhost:8001 |

### 3. Run Services Individually (without Docker)

#### Frontend
```bash
cd frontend
npm install
npm run dev        # starts Vite dev server at :5173
```

#### Backend
```bash
cd backend
npm install
cp ../.env.example .env   # or use root .env
npm run dev        # starts with ts-node-dev / nodemon
```

#### ML Service
```bash
cd ml-service
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Environment Variables

See [`.env.example`](.env.example) at the repo root for a full list. Critical vars:

| Variable | Service | Description |
|---|---|---|
| `MONGODB_URI` | backend, ml-service | MongoDB connection string |
| `GEMINI_API_KEY` | ml-service | Google Gemini API key for LLM synthesis |
| `OPENAI_API_KEY` | ml-service | Optional OpenAI fallback |
| `CHROMA_HOST` | ml-service | ChromaDB host (default: localhost) |
| `TELECOM_WEBHOOK_URL` | backend | Webhook endpoint for telecom partner |
| `JWT_SECRET` | backend | Secret for analyst dashboard auth |
| `VITE_API_BASE_URL` | frontend | Backend API base URL |

---

## 7. Deployment (GKE)

See [`/infra/k8s/`](./infra/k8s/) for all Kubernetes manifests.

### High-Level Steps

```bash
# 1. Authenticate to GCP
gcloud auth login
gcloud config set project YOUR_PROJECT_ID

# 2. Create GKE cluster (one-time)
gcloud container clusters create surakshanet-cluster \
  --num-nodes=3 --machine-type=e2-standard-2 --region=asia-south1

# 3. Get credentials
gcloud container clusters get-credentials surakshanet-cluster --region=asia-south1

# 4. Apply manifests
kubectl apply -f infra/k8s/

# 5. Check pods
kubectl get pods -n surakshanet
```

All services are deployed to the `surakshanet` Kubernetes namespace. Ingress is managed via nginx-ingress-controller with TLS via cert-manager (Let's Encrypt).

---

*Last updated: 2026-07-05 by Kritik (project lead)*
