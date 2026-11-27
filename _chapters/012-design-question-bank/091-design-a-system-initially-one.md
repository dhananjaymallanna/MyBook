---
title: "Design a system (initially one node/server) that could handle requests on the scale of millions. It should return a unique id for each request (The id   should be unique in sense that there would be only one such id ever generated)"
slug: practice-091-design-a-system-initially-one-node-server-that-could-handle-requ
abstract: "Application and platform design interview practice prompt."
---

## Functional requirements (FR)

- Support the core operation of design a system (initially one node/server) that could handle requests on the scale of millions. it should return a unique id for each request (the id   should be unique in sense that there would be only one such id ever generated)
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
