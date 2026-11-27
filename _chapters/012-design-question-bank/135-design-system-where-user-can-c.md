---
title: "Design System where User can create alerts on StockOptions"
slug: practice-135-design-system-where-user-can-create-alerts-on-stockoptions
abstract: "Transactions and commerce interview practice prompt."
---

## Additional prompt details

   - Raise an Alert When "APPL" stock transaction happens for more than $100.
   - Raise an Alert When "GOOGL" stock transaction happens for less than $40.
   - ou have one black-box Api say market-api

   - you can call for particular stockoption and data will keep on flowing for that stockoption in form of say json , and will keep on flowing ; like below json

				{
					string company;// Apple
					double price; // 134.22
					int nb_shares;//100
					long timestamp;//24542212
				},...

## Functional requirements (FR)

- Support the core operation of design system where user can create alerts on stockoptions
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
