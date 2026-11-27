---
title: "Create an online music recommendation system which suggests songs according to user taste"
slug: practice-119-create-an-online-music-recommendation-system-which-suggests-song
abstract: "Search, analytics, and intelligence interview practice prompt."
---

## Additional prompt details

   - Application has two major things :
         - The songs, which are cataloged in the app’s data store. Songs can be described by attributes such as genre, tempo, singer.
         - The people : Each person has a playlist of songs that they can choose to play from.

          - Design a system that recommends a set of songs from our music library to the user based on his preferences (matching genre / singer/ tempo)             taking into account his current playlist.
          - Pick a song based on the following order:
          - One which matches with maximum matching attributes.
          - When only one attribute is matching, pick one in the following order : genre > singer > tempo.
          - To decide priority between two genres\singer\tempo, consider the number of songs in each category in the user's playlist to decide which               song gets more priority. One with a higher number of songs gets high priority. If the number of songs are the same, show in any order.
          -

## Functional requirements (FR)

- Support the core operation of create an online music recommendation system which suggests songs according to user taste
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
