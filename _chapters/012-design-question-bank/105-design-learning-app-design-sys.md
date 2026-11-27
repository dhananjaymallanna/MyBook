---
title: "Design Learning app (Design system where teachers can upload the content and stuedents can view that content.)"
slug: practice-105-design-learning-app-design-system-where-teachers-can-upload-the
abstract: "Media transfer and delivery interview practice prompt."
---

## Additional prompt details

  - Teachers should be notified once their content is uploaded.
  - Upload should continue even if browser is closed in case it is a browser upload.

## Functional requirements (FR)

- Support the core operation of design learning app (design system where teachers can upload the content and stuedents can view that content.)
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
