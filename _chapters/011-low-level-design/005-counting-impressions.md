---
title: Counting Impressions
slug: Counting Impressions
abstract: Counting Impressions
---

## Functional requirements (FR)

- Support the core operation of counting impressions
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

## solution

```java

import java.util.*;
class HitCounter {
    Queue<Integer> deque;
    public HitCounter() {
        this.deque = new LinkedList<>();
    }
    
    public void hit(int timestamp) {
        deque.offer(timestamp);
        while((!deque.isEmpty() && timestamp-deque.peek()>=300 )){
            deque.poll();
        }
    }
    
    public int getHits(int timestamp) {
        while((!deque.isEmpty() && timestamp-deque.peek()>=300 )){
            deque.poll();
        }
        return deque.size();
    }
}

```
