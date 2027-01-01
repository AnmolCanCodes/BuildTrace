# BuildTrace

**Understand why your CI pipeline failed, without digging through hundreds of lines of logs.**

BuildTrace is an intelligent CI failure investigation system that monitors GitHub Actions, collects failed workflow logs, identifies recurring errors and generates evidence-backed explanations to help developers investigate build failures faster.

Instead of simply notifying developers that a workflow failed, BuildTrace performs an initial investigation in the background and surfaces the information that matters.

> Built to reduce repetitive CI debugging and help developers spend less time investigating failures manually.

## The Problem

A developer pushes a change. GitHub Actions runs automated checks, and suddenly several tests fail.

The developer now has to:

- Open the failed workflow.
- Navigate through the failed jobs and steps.
- Read lengthy logs and stack traces.
- Identify the actual error.
- Compare recent changes.
- Determine whether the failure is caused by application code, infrastructure or configuration.
- Investigate whether the same issue has happened before.

This process is repetitive, time-consuming and interrupts development.

## The Solution

BuildTrace monitors connected GitHub repositories and automatically investigates completed workflows that fail.

When a failure occurs, it:

1. Receives workflow events through GitHub webhooks.
2. Retrieves relevant workflow logs.
3. Extracts errors, stack traces and failure information.
4. Groups repeated or similar failures.
5. Classifies failures using deterministic screening rules.
6. Uses an LLM to investigate selected failures and generate possible explanations.
7. Saves investigation results and presents actionable findings.

The goal is not to replace developers or guarantee automatic bug fixes. It is to reduce the manual investigation required to understand a failed build.

## Core Features

### Automated CI Monitoring
- Monitor GitHub Actions workflow events.
- Detect completed workflows with failed conclusions.
- Track workflow and job metadata.

### Intelligent Failure Screening
- Extract stack traces and error messages.
- Normalise and group repeated failures.
- Identify common failure categories.
- Reduce duplicate investigations.

### AI-Assisted Investigation
- Analyse relevant error logs and workflow context.
- Correlate failures with available commit information.
- Generate possible root causes.
- Provide evidence supporting each hypothesis.
- Distinguish confirmed observations from uncertain explanations.

### Background Processing
- Asynchronous investigation using Celery and Redis.
- Retry handling for temporary failures.
- Idempotent event processing.
- Investigation state tracking.

### Developer Dashboard
- Connected repository overview.
- Workflow failure history.
- Investigation reports.
- Failure categories and severity.
- Suggested investigation steps.

## Architecture

```text
GitHub Actions
      |
      v
GitHub Webhooks
      |
      v
FastAPI Webhook Receiver
      |
      v
Event Validation
      |
      +------> PostgreSQL
      |
      v
Redis Queue
      |
      v
Celery Workers
      |
      v
GitHub API / Workflow Logs
      |
      v
Log Parsing and Screening
      |
      v
AI-Assisted Investigation
      |
      v
Structured Investigation Report
      |
      v
PostgreSQL
      |
      v
React Dashboard
```

## Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Background Processing | Celery |
| Message Broker | Redis |
| Integration | GitHub Apps, GitHub REST API |
| AI | LLMs, Structured Outputs |
| Frontend | React, TypeScript |
| Styling | Tailwind CSS |
| Testing | Pytest |
| Containerisation | Docker |
| CI/CD | GitHub Actions |
| Observability | OpenTelemetry |

## Engineering Focus

BuildTrace is also an exploration of backend engineering concepts, including:

- Event-driven architecture.
- Asynchronous job processing.
- Idempotency and duplicate event handling.
- Retry policies and dead-letter queues.
- Database transactions and concurrency.
- Multi-tenant application design.
- API authentication and authorisation.
- Webhook signature verification.
- Log processing and error normalisation.
- Observability and distributed tracing.
- AI reliability and evidence-grounded analysis.

## Security

Security is an important part of the system.

BuildTrace is designed around:

- GitHub App installation permissions rather than unrestricted personal access.
- Webhook signature verification.
- Secure credential handling.
- Tenant-level data isolation.
- Sensitive information redaction before external LLM requests.
- Restricted access to repository data.
- Human approval before any future code-changing action.

Repository contents and CI logs are treated as untrusted input.

## Project Status

**Currently in development.**

The initial milestone focuses on GitHub integration, workflow event ingestion, background processing and deterministic failure screening.

AI-assisted investigation and the developer dashboard will be added incrementally.

Features described in this README represent the intended product direction and should not be interpreted as completed functionality.

## Getting Started

Development setup and installation instructions will be added as the initial implementation becomes available.

The intended development environment includes:

- Python 3.12+
- PostgreSQL
- Redis
- Docker
- Node.js for the frontend

## folder structure
buildtrace/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── dependencies.py
│   │   │
│   │   ├── api/
│   │   │   ├── router.py
│   │   │   └── v1/
│   │   │       ├── repositories.py
│   │   │       ├── investigations.py
│   │   │       ├── workflow_runs.py
│   │   │       └── dashboard.py
│   │   │
│   │   ├── core/
│   │   │   ├── security.py
│   │   │   ├── exceptions.py
│   │   │   └── logging.py
│   │   │
│   │   ├── db/
│   │   │   ├── session.py
│   │   │   ├── base.py
│   │   │   └── models/
│   │   │       ├── user.py
│   │   │       ├── repository.py
│   │   │       ├── webhook_event.py
│   │   │       ├── workflow_run.py
│   │   │       ├── investigation.py
│   │   │       └── finding.py
│   │   │
│   │   ├── schemas/
│   │   │   ├── repository.py
│   │   │   ├── webhook.py
│   │   │   ├── investigation.py
│   │   │   └── finding.py
│   │   │
│   │   ├── integrations/
│   │   │   └── github/
│   │   │       ├── client.py
│   │   │       ├── auth.py
│   │   │       ├── webhooks.py
│   │   │       └── logs.py
│   │   │
│   │   ├── services/
│   │   │   ├── repository_service.py
│   │   │   ├── workflow_service.py
│   │   │   ├── investigation_service.py
│   │   │   └── notification_service.py
│   │   │
│   │   ├── screening/
│   │   │   ├── parser.py
│   │   │   ├── signatures.py
│   │   │   ├── classifier.py
│   │   │   └── deduplicator.py
│   │   │
│   │   ├── ai/
│   │   │   ├── client.py
│   │   │   ├── prompts.py
│   │   │   └── investigator.py
│   │   │
│   │   ├── workers/
│   │   │   ├── celery_app.py
│   │   │   └── tasks.py
│   │   │
│   │   └── utils/
│   │       ├── time.py
│   │       └── redaction.py
│   │
│   ├── migrations/
│   │
│   ├── tests/
│   │   ├── unit/
│   │   ├── integration/
│   │   ├── fixtures/
│   │   └── conftest.py
│   │
│   ├── requirements.txt
│   ├── .env.example
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── services/
│   │   ├── types/
│   │   └── App.tsx
│   ├── package.json
│   └── Dockerfile
│
├── docker-compose.yml
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── docs/
│   ├── architecture.md
│   ├── database-design.md
│   ├── investigation-lifecycle.md
│   └── security.md
│
├── .gitignore
├── LICENSE
└── README.md


## Project Goals

BuildTrace aims to explore how intelligent automation can reduce repetitive software maintenance work while keeping developers in control of important engineering decisions.

**Less time searching through failed builds. More time building software.**

---

*An open-source developer tooling project.*