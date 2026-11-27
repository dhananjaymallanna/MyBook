---
title: "Design Online Exam Portal"
slug: practice-101-design-online-exam-portal
abstract: "Learning and assessment products interview practice prompt."
---

## Additional prompt details

  - On exam completion total score and subject wise score calculation (make sure u consider negative marking).
  - On exam completion Rank calculation.
  - Provision for MOCK tests (users should get hypothetical ranks by comparing previous year results)
  - A pre-exam (with limited users ~10k) to mimic actual exam and then give generalised ranks for more users(in millions).

## Functional requirements (FR)

- Support the core operation of design online exam portal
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
