---
title: "Design system which exposes two APIs"
slug: practice-082-design-system-which-exposes-two-apis
abstract: "Media transfer and delivery interview practice prompt."
---

## Additional prompt details

    1) Save Numbers : which takes N integers and saves in backend
    2) GetMedian: Returns median of the numbers stored so far. [Most Frequent Op]

## Functional requirements (FR)

- Support the core operation of design system which exposes two apis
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
