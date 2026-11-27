---
slug: Complexities
title: Complexities
abstract: Complexities of DSA
---

## Functional requirements (FR)

- Support the core operation of complexities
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

## Array Sorting Algorithms

| Algorithm | Time Complexity | Space Complexity |
| --- | --- | --- |
|  | Best | Average | Worst | Worst |
| [Quicksort](http://en.wikipedia.org/wiki/Quicksort) | `Ω(n log(n))` | `Θ(n log(n))` | `O(n^2)` | `O(log(n))` |
| [Mergesort](http://en.wikipedia.org/wiki/Merge_sort) | `Ω(n log(n))` | `Θ(n log(n))` | `O(n log(n))` | `O(n)` |
| [Timsort](http://en.wikipedia.org/wiki/Timsort) | `Ω(n)` | `Θ(n log(n))` | `O(n log(n))` | `O(n)` |
| [Heapsort](http://en.wikipedia.org/wiki/Heapsort) | `Ω(n log(n))` | `Θ(n log(n))` | `O(n log(n))` | `O(1)` |
| [Bubble Sort](http://en.wikipedia.org/wiki/Bubble_sort) | `Ω(n)` | `Θ(n^2)` | `O(n^2)` | `O(1)` |
| [Insertion Sort](http://en.wikipedia.org/wiki/Insertion_sort) | `Ω(n)` | `Θ(n^2)` | `O(n^2)` | `O(1)` |
| [Selection Sort](http://en.wikipedia.org/wiki/Selection_sort) | `Ω(n^2)` | `Θ(n^2)` | `O(n^2)` | `O(1)` |
| [Tree Sort](https://en.wikipedia.org/wiki/Tree_sort) | `Ω(n log(n))` | `Θ(n log(n))` | `O(n^2)` | `O(n)` |
| [Shell Sort](http://en.wikipedia.org/wiki/Shellsort) | `Ω(n log(n))` | `Θ(n(log(n))^2)` | `O(n(log(n))^2)` | `O(1)` |
| [Bucket Sort](http://en.wikipedia.org/wiki/Bucket_sort "Only for integers. k is a number of buckets") | `Ω(n+k)` | `Θ(n+k)` | `O(n^2)` | `O(n)` |
| [Radix Sort](http://en.wikipedia.org/wiki/Radix_sort "Constant number of digits 'k'") | `Ω(nk)` | `Θ(nk)` | `O(nk)` | `O(n+k)` |
| [Counting Sort](https://en.wikipedia.org/wiki/Counting_sort "Difference between maximum and minimum number 'k'") | `Ω(n+k)` | `Θ(n+k)` | `O(n+k)` | `O(k)` |
| [Cubesort](https://en.wikipedia.org/wiki/Cubesort) | `Ω(n)` | `Θ(n log(n))` | `O(n log(n))` | `O(n)` |



## Common Data Structure Operations

![image-title-here](assets/gitbook/images/complexities.png){:class="img-responsive"}
