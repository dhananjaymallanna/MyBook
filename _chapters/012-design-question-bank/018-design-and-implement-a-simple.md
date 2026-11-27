---
title: "Design and Implement a Simple Java GC (Java 7+)"
slug: practice-018-design-and-implement-a-simple-java-gc-java-7
abstract: "Data systems and storage interview practice prompt."
---

## Additional prompt details

  - A heap which represents JVM when a Java program starts.
  - At least three parts in the heap that represent Eden Space, Tenured Space and Perm Space.
  - Different rounds of garbage collecting in these above three spaces (checking all objects to see if they have any live references at all, if not, kill them, reclaim the allocated memory, otherwise, move them to later spaces..)

## Functional requirements (FR)

- Support the core operation of design and implement a simple java gc (java 7+)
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
