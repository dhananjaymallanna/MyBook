---
title: "Developing a message queueing system"
slug: practice-096-developing-a-message-queueing-system
abstract: "Messaging and event delivery interview practice prompt."
---

## Additional prompt details

  - Create your own queue that will hold messages in the form of JSON(Standard library with queue implementation were not allowed).
  - There can be more than one queue at any given point of time.
  - There will be one publisher that can generate messages to a queue.
  - There are multiple subscribers that will listen to queues for messages.
  - Subscribers should not be tightly coupled to the system and can be added or removed at runtime.
  - When a subscriber is added to the system, It registers a callback function which makes an API call to the given end point with the json payload, this       callback function will be invoked in case some message arrives.
  - Subscriber can consume the messages in batches if the queue has more than one message and it should be configurable.
  - There must be a retry mechanism for handling error cases when some exception occurs in listening/processing a message, that must be retried.

## Functional requirements (FR)

- Support the core operation of developing a message queueing system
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
