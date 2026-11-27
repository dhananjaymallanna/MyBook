---
title: "Design a Json Parser from scratch"
slug: practice-030-design-a-json-parser-from-scratch
abstract: "Data systems and storage interview practice prompt."
---

## Additional prompt details

  - It is coming from untrusted source (meaning validation of json is required)
  - the key will always be string the value can be string or another key value pair.
  - Sample input {'abc':{'d':'ef','r':'er'}} -- map.get("abc").get("d") should return "ef".
  - No other type i.e. integer or boolean or array in the json
  - Validation and parsing must in done simultaneously
  - In case of invalid json string throw exception

## Functional requirements (FR)

- Support the core operation of design a json parser from scratch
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
