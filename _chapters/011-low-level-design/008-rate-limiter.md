---
title: rate limiter
slug: rate limiter
abstract: A rate limiter, at a high-level, limits the number of events an entity (user, device, IP, etc.) canperform in a particular time window.
---

## Functional requirements (FR)

- Support the core operation of rate limiter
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
