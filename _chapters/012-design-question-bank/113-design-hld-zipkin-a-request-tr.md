---
title: "Design(HLD) Zipkin - A request tracing system for distributed applications. Example - A request is flowing through multiple microservices, system   should be able to trace the time spent by the request and sequence followed by it"
slug: practice-113-design-hld-zipkin-a-request-tracing-system-for-distributed-appli
abstract: "Search, analytics, and intelligence interview practice prompt."
---

## Functional requirements (FR)

- Support the core operation of design(hld) zipkin - a request tracing system for distributed applications. example - a request is flowing through multiple microservices, system   should be able to trace the time spent by the request and sequence followed by it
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
