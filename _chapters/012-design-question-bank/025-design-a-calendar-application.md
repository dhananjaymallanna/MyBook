---
title: "Design a calendar Application (similar like Google Calendar)"
slug: practice-025-design-a-calendar-application-similar-like-google-calendar
abstract: "Scheduling and resource allocation interview practice prompt."
---

## Additional prompt details

   -Ability to create, update, delete an Event
     - An event would typically consist of {start, end, location, Owner, user-list, title}.
     - Events can either be like meetings(with a dedicated location and appropriate guest-list) or as well be like holidays, birthdays, reminders etc.
     - An event once created, can be either accepted or rejected by the constituent users - if neither it should be in neutral state.
  - Get Calendar for a user Ui
  - Get Event details.
  - For a given set of users[U1, U2,....Un] identity a common free slot of time.

## Functional requirements (FR)

- Support the core operation of design a calendar application (similar like google calendar)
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
