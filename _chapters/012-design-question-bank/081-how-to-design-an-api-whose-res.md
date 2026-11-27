---
title: "How to design an API whose response will have the response from 3 other different microservices"
slug: practice-081-how-to-design-an-api-whose-response-will-have-the-response-from
abstract: "Application and platform design interview practice prompt."
---

## Functional requirements (FR)

- Support the core operation of how to design an api whose response will have the response from 3 other different microservices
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
