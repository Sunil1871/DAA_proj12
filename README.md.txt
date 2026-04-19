# DAA Project

## Overview

This project demonstrates the implementation of three important algorithm design paradigms used to solve real-world problems efficiently.

The project includes:

* Priority-based task scheduling
* Shortest path computation
* Dependency resolution in systems

---

## Problem Statements

### 1. Priority Task Scheduler (Heap)

Design a system that continuously accepts tasks and executes the highest priority task efficiently.

### 2. All-Pairs Shortest Path (Floyd-Warshall)

Find the minimum cost between every pair of nodes in a weighted directed graph.

### 3. Build Order (Topological Sort)

Determine a valid execution order of tasks based on dependencies.

---

## Algorithms Used

### 🔹 Heap (Transform and Conquer)

* Implemented using Python `heapq`
* Simulates Max Heap using negative values
* Efficient for real-time priority handling

### 🔹 Floyd-Warshall (Dynamic Programming)

* Uses adjacency matrix
* Considers intermediate nodes to update shortest paths

### 🔹 Topological Sort (Decrease and Conquer)

* Uses directed graph and indegree method
* Implements Kahn’s Algorithm
* Detects cycles in dependencies

---

## Complexity Analysis

| Algorithm        | Time Complexity |
| ---------------- | --------------- |
| Heap Operations  | O(log n)        |
| Floyd-Warshall   | O(n³)           |
| Topological Sort | O(V + E)        |

---

## How to Run

Run each file separately using:

```bash
python Q1_heap.py
python q2_floyd.py
python q3_topological.py
```

---

## Input Description

### Q1

* Enter task name and priority
* Higher number = higher priority

### Q2

* Enter number of nodes
* Enter adjacency matrix
* Use `99999` to represent no connection

### Q3

* Enter number of nodes
* Enter number of dependencies
* Enter dependencies as: `u v` (u → v)

---

## Applications

* CPU Scheduling Systems
* Route Optimization (Maps, Logistics)
* Software Build Systems
* Dependency Management

---

## Team Members

Sunil A. Shindolkar 
Prabhu 

---

## Conclusion

This project demonstrates how different algorithm design techniques can be applied to solve practical problems efficiently with optimal performance.
