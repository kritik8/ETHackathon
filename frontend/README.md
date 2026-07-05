# Frontend Service — SurakshaNet

React 18 + TypeScript + Vite + Tailwind CSS + shadcn/ui

## Overview
The frontend provides two primary surfaces:
1. **Citizen Checker** — Public-facing number lookup: enter a phone number, instantly see if it's flagged, its confidence score, and how many reports exist.
2. **Analyst Dashboard** — Authenticated view for cyber crime analysts showing live alert feed, severity breakdown, and fraud network graph.

## Tech Stack
- React 18 (with React Router v6)
- TypeScript 5
- Vite 5
- Tailwind CSS v3
- shadcn/ui component library
- React Query (TanStack Query v5) — async state management
- Recharts — alert trend charts
- Cytoscape.js — fraud network graph visualisation
- Axios — HTTP client

## Getting Started
```bash
npm install
npm run dev       # dev server at http://localhost:5173
npm run build     # production build
npm run preview   # preview production build
```

## Folder Structure
```
src/
  components/     # Reusable UI components (CheckerForm, AlertCard, GraphCanvas, etc.)
  pages/          # Route-level page components (Home, Dashboard, GraphPage)
  lib/            # Utility functions, API client, types
```

## Environment Variables
Set in root `.env`:
- `VITE_API_BASE_URL` — Backend API base URL (e.g., `http://localhost:3000`)

## Owner
Vikas — `feature/frontend`
