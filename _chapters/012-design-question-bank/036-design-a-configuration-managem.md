---
title: "Design a configuration management system"
slug: practice-036-design-a-configuration-management-system
abstract: "Search, analytics, and intelligence interview practice prompt."
---

## Additional prompt details

  - User should be able to add configuration
  - User should be able to delete configuration
  - User should be able to search for configuration
  - User should be able to subscribe to Configuration So that any updates in configuration will gets notfied to user

## Functional requirements (FR)

- Support the core operation of design a configuration management system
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
