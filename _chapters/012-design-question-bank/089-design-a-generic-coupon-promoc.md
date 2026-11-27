---
title: "Design a generic coupon/promocode system"
slug: practice-089-design-a-generic-coupon-promocode-system
abstract: "Transactions and commerce interview practice prompt."
---

## Additional prompt details

  - Coupon can give minimum Z% off upto X amount  (with or without min cart size)
  - Coupon can give flat discount of X (with or without min cart size)
  - Coupon can be applicable for one/few/all customers
  - Coupon can be applicable on one/few/all merchants
  - Coupon can be used only one time/few time/everytime.

## Functional requirements (FR)

- Support the core operation of design a generic coupon/promocode system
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
