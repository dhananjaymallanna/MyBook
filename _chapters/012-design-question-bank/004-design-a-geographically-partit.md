---
title: "Design a geographically partitioned multi-player card game, that supports multiple players, multiple games at a time"
slug: practice-004-design-a-geographically-partitioned-multi-player-card-game-that
abstract: "Transactions and commerce interview practice prompt."
---

## Additional prompt details

 Each game will have one contractor like ones we have in a bar, He can play a game or just watch it. Integrate payment systems.

## Functional requirements (FR)

- Support the core operation of design a geographically partitioned multi-player card game, that supports multiple players, multiple games at a time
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
