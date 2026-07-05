# Backend Service — SurakshaNet

Node.js 20 + Express + TypeScript + MongoDB (Mongoose) + BullMQ

## Overview
The backend is the central API gateway. It:
- Exposes REST endpoints consumed by the frontend
- Manages MongoDB collections (ScamNumber, Report, Session, AlertLog)
- Enqueues async analysis jobs via BullMQ (Redis-backed)
- Calls the ML Service for LangGraph orchestration results
- Dispatches telecom webhooks when fraud is confirmed at high confidence

## Tech Stack
- Node.js 20
- Express 4 + TypeScript 5
- Mongoose 8 (MongoDB ODM)
- Zod (request validation)
- BullMQ (async job queue)
- Axios (ML service HTTP client)
- jsonwebtoken (analyst auth)
- helmet + rate-limiter-flexible (security)

## Getting Started
```bash
npm install
cp ../.env.example .env   # or use root .env
npm run dev       # ts-node-dev with hot reload at http://localhost:3000
npm run build     # compile to dist/
npm start         # run compiled JS
```

## Folder Structure
```
src/
  routes/     # Express routers
    registry.ts   — GET /api/check, POST /api/report (ScamNumber CRUD)
    session.ts    — POST /api/session, GET /api/session/:id (intake + status)
    webhook.ts    — internal: dispatch telecom webhook on escalation
    alerts.ts     — GET /api/alerts, GET /api/graph
  models/     # Mongoose schemas
    ScamNumber.ts
    Report.ts
    Session.ts
    AlertLog.ts
  services/   # Business logic (separate from routes)
    mlClient.ts   — Axios calls to ML service
    jobQueue.ts   — BullMQ queue setup
    webhookSender.ts
```

## Owner
Chaitanya — `feature/backend-api`
