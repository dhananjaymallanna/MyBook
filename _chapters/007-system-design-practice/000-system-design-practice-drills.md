---
layout: part
title: System Design Practice Drills
slug: system-design-practice
abstract: Production-grade architecture drills designed for Principal and Staff Engineers (L6+). Every problem is framed with explicit Functional Requirements (FR), Non-Functional Requirements (NFR), and deep-dive discussion prompts.
---

## Functional requirements (FR)

- Support the core operation of system design practice drills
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
