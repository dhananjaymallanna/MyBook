---
title: "Design a stock exchange system. There is a list of stocks given with following attributes"
slug: practice-011-design-a-stock-exchange-system-there-is-a-list-of-stocks-given-w
abstract: "Transactions and commerce interview practice prompt."
---

## Additional prompt details

  - order_id
  - time
  - stock name
  - type(BUY/SELL)
  - quantity
  - price

  You need to output list of stocks in the following format sell_id, buy_id, quantity, price which will get executed.

## Functional requirements (FR)

- Support the core operation of design a stock exchange system. there is a list of stocks given with following attributes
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
