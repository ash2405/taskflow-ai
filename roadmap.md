# TaskFlow AI — 45-Day Multi-Tenant SaaS FastAPI Roadmap (Final)

## Project Goal

Build a production-grade **Multi-Tenant SaaS Task, Billing & AI Automation Platform** (`TaskFlow AI`) using FastAPI, covering basic-to-senior backend engineering and end-to-end production AI integration.

* **Core Stack:** FastAPI, PostgreSQL, SQLAlchemy Async, Repository Pattern, Service Layer, Pydantic v2, Alembic
* **SaaS & Reliability:** Multi-tenancy (Row-Level Tenant Isolation), Auth (JWT + Refresh Tokens + Rotation/Revocation), RBAC, Idempotency Keys, Billing & Quotas, Inbound/Outbound Webhooks, Transactional Outbox, Rate Limiting
* **Async, Realtime & AI:** Redis (Cache + Pub/Sub + Rate Limit), Celery (Queues, Retries, DLQ), AI Automation Pipeline (Multi-provider routing, fallbacks, structured outputs, PII redaction/guardrails, SSE/WS streaming, tenant-scoped RAG/pgvector, evals, spend caps), WebSockets (live task & AI run updates), Attachments
* **Observability & Delivery:** Structured Logging (Loguru), OpenTelemetry (Traces/Metrics), Health Probes, Pytest, Multi-stage Docker Compose, GitHub Actions CI/CD, Load Testing (k6/Locust)

## Target

* **Daily:** \~2 hours
* **Duration:** \~6 weeks (42 active days + 3 buffer days)
* **Schedule:** Sunday revision / catch-up / rest

---

## Week 1 — Foundation, Database & Multi-Tenancy

### Day 1 — Project Setup

* \[ \] Create project repository and virtual environment
* \[ \] Install FastAPI and core dependencies
* \[ \] Design clean, modular folder structure
* \[ \] Configure `.env` and `pydantic-settings`
* \[ \] Create FastAPI application and `/health` endpoint
* \[ \] Setup Git and `.gitignore`

### Day 2 — Logging & Error Handling

* \[ \] Setup Loguru for structured application logging
* \[ \] Add request correlation IDs middleware
* \[ \] Configure log files / stdout JSON formatting
* \[ \] Create custom domain exceptions
* \[ \] Create global exception handlers
* \[ \] Standardize error response format (RFC 7807 / consistent JSON)

### Day 3 — PostgreSQL + Async SQLAlchemy

* \[ \] Configure PostgreSQL
* \[ \] Create async SQLAlchemy engine
* \[ \] Create `AsyncSession` and `Base`
* \[ \] Implement `get_db()` dependency
* \[ \] Configure database environment variables and pooling

### Day 4 — Multi-Tenant Core Models

* \[ \] Create `Tenant` model
* \[ \] Create `User` model
* \[ \] Create `TenantMembership` model (with role mapping)
* \[ \] Create `Project` and `Task` models
* \[ \] Configure foreign keys, composite indexes, and unique constraints
* \[ \] Review schema for strict tenant isolation

### Day 5 — Alembic Migrations

* \[ \] Initialize Alembic
* \[ \] Configure async `alembic/env.py`
* \[ \] Create initial migration
* \[ \] Run `upgrade head`
* \[ \] Test `downgrade`
* \[ \] Verify database tables and indexes

### Day 6 — Repository Layer + Tenant Guard

* \[ \] Create base repository structure
* \[ \] Create `TenantRepository` with automatic `tenant_id` scoping
* \[ \] Implement `create()`, `get()`, `list()`, `update()`, `delete()`
* \[ \] Ensure cross-tenant data access is structurally blocked

### Day 7 — Week 1 Review

* \[ \] Review project architecture
* \[ \] Test database connections and async sessions
* \[ \] Run tenant-isolation sanity checks on repository methods
* \[ \] Refactor code and fix issues

---

## Week 2 — Auth, RBAC, APIs & Idempotency

### Day 8 — Pydantic v2 Schemas

* \[ \] Create request/response schemas for Auth, Tenant, Project, and Task
* \[ \] Add field validators
* \[ \] Configure `model_config` (`from_attributes=True`)
* \[ \] Add OpenAPI request/response examples

### Day 9 — Auth System

* \[ \] Implement password hashing (Argon2 / bcrypt)
* \[ \] Implement JWT access + refresh tokens
* \[ \] Add token rotation and revocation logic
* \[ \] Create `/auth/register`, `/auth/login`, `/auth/refresh` endpoints

### Day 10 — Multi-Tenancy Context

* \[ \] Implement tenant resolution (`X-Tenant-ID` header or subdomain)
* \[ \] Verify active user membership in resolved tenant
* \[ \] Create tenant-switching endpoints

### Day 11 — RBAC & Permissions

* \[ \] Define role hierarchy (`owner`, `admin`, `member`, `viewer`)
* \[ \] Build reusable permission-checking FastAPI dependencies
* \[ \] Enforce resource-level ownership/role checks

### Day 12 — Task CRUD + Pagination + Filtering

* \[ \] Create Task router (`Router -> Service -> Repository`)
* \[ \] Implement `POST /tasks`, `GET /tasks`, `GET /tasks/{id}`, `PATCH /tasks/{id}`, `DELETE /tasks/{id}`
* \[ \] Implement cursor/page-based pagination
* \[ \] Add filtering by status, assignee, priority, search, and sorting

### Day 13 — Idempotency Engine

* \[ \] Design `Idempotency-Key` middleware / dependency
* \[ \] Compute and verify request payload hashes
* \[ \] Store and replay responses via Redis/DB
* \[ \] Return `409 Conflict` on key reuse with mismatched payload

### Day 14 — Week 2 Review

* \[ \] Test Auth and RBAC edge cases
* \[ \] Test idempotency replay and conflict behavior
* \[ \] Clean up API contracts and status codes

---

## Week 3 — Billing, Subscriptions & Webhooks

### Day 15 — Billing Domain Models

* \[ \] Create `Plan` model
* \[ \] Create `Subscription` model
* \[ \] Create `Invoice` model
* \[ \] Create `UsageLedger` model (seats, AI credits, API calls)

### Day 16 — Quota & Entitlement Enforcement

* \[ \] Add service-layer quota checks before creating tasks or running AI jobs
* \[ \] Handle soft/hard limits (`402 Payment Required`)
* \[ \] Track usage increments atomically

### Day 17 — Payment Provider Integration

* \[ \] Setup async `httpx` client for Stripe/Razorpay-style APIs
* \[ \] Configure timeouts and error mapping
* \[ \] Implement checkout & subscription sync flows

### Day 18 — Inbound Webhook Receiver

* \[ \] Implement raw body reading and HMAC signature verification
* \[ \] Deduplicate events using `event_id`
* \[ \] Return quick `200 OK` and enqueue async processing

### Day 19 — Outbound Webhooks & Delivery Log

* \[ \] Create `WebhookEndpoint` and `WebhookDelivery` models
* \[ \] Implement outbound HMAC payload signing
* \[ \] Add exponential backoff retry logic

### Day 20 — Transactional Outbox Pattern

* \[ \] Create `outbox_events` table
* \[ \] Save domain state changes and outbox events in the same DB transaction
* \[ \] Implement publisher relay to guarantee at-least-once event delivery

### Day 21 — Week 3 Review

* \[ \] Walkthrough full billing lifecycle
* \[ \] Test inbound/outbound webhook replay and signature failures
* \[ \] Simulate outbox failure and recovery

---

## Week 4 — Redis, Rate Limiting & AI Automation Workers

### Day 22 — Redis Service Layer

* \[ \] Configure `REDIS_URL` and async Redis client
* \[ \] Create Redis service (`GET`, `SET`, `DELETE`, `TTL`)
* \[ \] Define consistent tenant-scoped key naming conventions
* \[ \] Handle Redis connection errors gracefully

### Day 23 — API Caching & Invalidation

* \[ \] Cache read-heavy endpoints (plans, project summaries, task lists)
* \[ \] Serialize response payloads with appropriate TTLs
* \[ \] Implement tag/version-based cache invalidation on writes
* \[ \] Test cache hit, miss, and consistency

### Day 24 — Multi-Tier Rate Limiting

* \[ \] Implement Redis sliding-window / token-bucket limiter
* \[ \] Apply limits per IP, user, tenant, and plan tier
* \[ \] Return `HTTP 429` with `Retry-After` and rate-limit headers

### Day 25 — Celery Setup

* \[ \] Install and configure Celery with Redis broker/backend
* \[ \] Create Celery app and worker entrypoint
* \[ \] Define task naming and JSON serialization rules
* \[ \] Verify worker execution with a sample task

### Day 26 — AI Automation Pipeline & Provider Routing

* \[ \] Create `AIRun`, `PromptVersion`, and `DocumentChunk` models
* \[ \] Build multi-provider LLM client abstraction (primary + fallback model via `httpx`, API key rotation)
* \[ \] Enforce structured outputs (Pydantic/JSON schema validation) and semantic/response caching
* \[ \] Record token usage and cost into `UsageLedger` + enforce per-tenant daily spend caps

### Day 27 — AI Guardrails, Streaming & Tenant-Scoped RAG

* \[ \] Add PII redaction and prompt-injection guardrails before LLM calls
* \[ \] Implement SSE / WebSocket token streaming for real-time AI responses
* \[ \] Build tenant-scoped document chunking, embeddings, and `pgvector` retrieval
* \[ \] Add offline prompt eval fixtures and circuit-breaker fallbacks

### Day 28 — Celery Retries, Timeouts & DLQ Review

* \[ \] Configure soft/hard task timeouts and jittered exponential retries
* \[ \] Setup dead-letter queue (DLQ) handling and failure alerts
* \[ \] Verify end-to-end flow: `API -> Redis -> Celery -> AI/RAG -> DB -> Ledger`

---

## Week 5 — Real-Time WebSockets, Files & Observability

### Day 29 — WebSockets Architecture

* \[ \] Implement authenticated WebSocket connections
* \[ \] Create tenant/project room subscriptions
* \[ \] Add heartbeat (ping/pong) and reconnect handling

### Day 30 — Redis Pub/Sub Fan-Out

* \[ \] Publish Celery worker progress/completion/token events to Redis Pub/Sub
* \[ \] Subscribe FastAPI WebSocket manager to Redis channels
* \[ \] Support multi-instance real-time broadcasts

### Day 31 — Attachments & Object Storage

* \[ \] Implement file upload endpoint (`UploadFile` / presigned URL pattern)
* \[ \] Validate file size, MIME type, and extension
* \[ \] Generate safe filenames and store metadata in DB
* \[ \] Implement file delete endpoint

### Day 32 — OpenTelemetry Tracing

* \[ \] Instrument FastAPI, SQLAlchemy, Redis, and `httpx`
* \[ \] Propagate trace context across HTTP requests, Celery jobs, and LLM calls
* \[ \] Export traces to console / OTel collector

### Day 33 — Metrics & Health Probes

* \[ \] Add `/health/live` and `/health/ready` endpoints
* \[ \] Expose Prometheus/OTLP metrics (latency histograms, queue lag, 5xx rate, token/AI cost)

### Day 34 — Security & Config Hardening

* \[ \] Configure strict CORS and security headers
* \[ \] Audit secrets hygiene and create `.env.example`
* \[ \] Redact PII and sensitive tokens from logs

### Day 35 — Week 5 Review

* \[ \] Trace a single AI task end-to-end from WebSocket connect to DB commit
* \[ \] Fix observability gaps and bottlenecks

---

## Week 6 — Testing, Docker, CI/CD & Load Testing

### Day 36 — Pytest & Async Fixtures

* \[ \] Install `pytest` and `pytest-asyncio`
* \[ \] Create `tests/` structure and isolated DB fixtures
* \[ \] Build auth and multi-tenant factory helpers

### Day 37 — Unit, Integration & AI/Webhook Tests

* \[ \] Write repository tenant-leak tests
* \[ \] Write RBAC matrix tests
* \[ \] Write idempotency conflict/replay tests
* \[ \] Write mocked AI routing, guardrail, RAG isolation, and webhook signature tests

### Day 38 — Docker & Compose Stack

* \[ \] Create multi-stage `Dockerfile` (API + worker)
* \[ \] Create `docker-compose.yml` (Postgres + `pgvector`, Redis, Celery worker, beat, OTel collector)
* \[ \] Verify full local stack startup

### Day 39 — GitHub Actions CI/CD

* \[ \] Add lint (`ruff`) and typecheck (`mypy` / `pyright`) steps
* \[ \] Add Alembic migration verification step
* \[ \] Run pytest suite and AI eval checks in CI
* \[ \] Add container build step

### Day 40 — Load Testing (k6 / Locust)

* \[ \] Write baseline and peak load scripts for auth/read endpoints
* \[ \] Load test write + idempotency endpoints
* \[ \] Analyze WebSocket, streaming, and Celery queue saturation points

### Day 41 — Performance Tuning & Refactor

* \[ \] Eliminate N+1 queries
* \[ \] Tune database/vector indexes and connection pool sizing
* \[ \] Remove duplicate code and improve naming/typing

### Day 42 — Release Readiness

* \[ \] Polish Swagger/OpenAPI documentation
* \[ \] Add architecture diagram and runbook
* \[ \] Write comprehensive `README.md` with setup instructions
* \[ \] Perform final Git cleanup

---

## Buffer Days (Days 43–45)

* \[ \] Extra time for debugging Billing/Webhook flows, AI evals/RAG tuning, CI pipelines, or load-test bottlenecks.

---

## Daily Guidance Protocol

1. **Start of Day:** Type `Day X start` to get exact file structure, acceptance criteria, and edge cases.
2. **Code Review:** Paste your code/diff for feedback on security, tenant leaks, async bugs, and query efficiency.
3. **Weekly Check-in:** Practice 3–4 system design interview questions based on the week's topics.