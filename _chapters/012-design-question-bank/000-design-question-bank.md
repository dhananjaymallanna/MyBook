---
layout: part
title: Design Question Bank
slug: design-question-bank
abstract: 140 standalone design and implementation prompts, expanded with functional requirements, non-functional requirements, and interview discussion points. Worked solutions are intentionally omitted.
---

## Functional requirements (FR)

- Support the core operation of design question bank
- Expose a clean API for external integration
- Enable CRUD operations for the main entity
- Provide validation and graceful error handling for user input

## Non-functional requirements (NFR)

- Handle at least 10 000 concurrent users
- Provide sub‑second response latency for read operations
- Ensure data is encrypted at rest and in transit
- Achieve 99.9 % availability
- Be horizontally scalable
- Log all critical operations with auditable trails

## How to use these prompts

Start by clarifying users, scope, and constraints. Convert the prompt into functional requirements (FR) and non-functional requirements (NFR), agree on measurable targets, then explore architecture, failure modes, and trade-offs. Each prompt retains its original details and adds a practice checklist; none supplies a worked solution.

## Existing detailed pages

These prompts already have standalone pages, so the question bank links to those instead of duplicating them:

- [Global rate-limiting platform](/design-global-rate-limiting-platform.html)
- [Notification platform](/design-multi-channel-notification-platform.html)
- [Distributed job scheduler](/design-distributed-job-scheduler-cron.html)
- [Payment gateway and ledger](/design-payment-gateway-ledger.html)

The separate [Splitwise implementation deep dive](/splitwise.html) is available alongside its new practice prompt in this bank.
