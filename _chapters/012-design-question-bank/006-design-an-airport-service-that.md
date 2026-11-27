---
title: "Design an airport service that will be used to allocate a free runway when the plane is about to land. Data structure for the same. What if the runway is not available? Message passing between control center and the plane. Focus on low-level design and code. Can the same runway be allocated to two different planes (locking)? Database storage needed?"
slug: practice-006-design-an-airport-service-that-will-be-used-to-allocate-a-free-r
abstract: "Scheduling and resource allocation interview practice prompt."
---

## Functional requirements (FR)

- Support the core operation of design an airport service that will be used to allocate a free runway when the plane is about to land. data structure for the same. what if the runway is not available? message passing between control center and the plane. focus on low-level design and code. can the same runway be allocated to two different planes (locking)? database storage needed?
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
