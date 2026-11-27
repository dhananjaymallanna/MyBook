---
title: "Design Splunk like log manager system supporting queries with filters on last min, hr, day, week etc"
slug: practice-116-design-splunk-like-log-manager-system-supporting-queries-with-fi
abstract: "Search, analytics, and intelligence interview practice prompt."
---

## Functional requirements (FR)

- Support the core operation of design splunk like log manager system supporting queries with filters on last min, hr, day, week etc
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

## Principal-level discussion

- Define the scale, success measures, and operational ownership before committing to an architecture.
- Compare at least two viable approaches and explain the trade-offs, migration path, and failure behavior.
- Identify the riskiest assumptions and how you would validate them with data or a staged rollout.
