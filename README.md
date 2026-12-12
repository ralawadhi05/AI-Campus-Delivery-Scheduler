# AI Campus Delivery Scheduler

A Python-based artificial intelligence coursework project focused on scheduling deliveries for a campus robot using a Constraint Satisfaction Problem (CSP).

## Project overview

The scheduler determines the order in which a robot should pick up and drop off deliveries while respecting operational constraints. The objective is to find a feasible schedule with the lowest total route cost.

This repository showcases the Phase 2 scheduling implementation from a larger campus delivery assignment, rather than the complete robot simulation.

## Technical approach

| Element | Representation |
| --- | --- |
| Variables | Ordered action slots, one for each pickup and drop-off |
| Domain | Pickup and drop-off actions paired with delivery IDs |
| Constraints | Unique actions, pickup before drop-off, robot capacity, delivery deadlines and maximum route cost |
| Objective | Minimize total route cost |
| Search | Recursive backtracking with branch-and-bound pruning |

The scheduler tracks used pickups and drop-offs, checks partial assignments through the supplied consistency helper, evaluates complete schedules and retains the lowest-cost feasible assignment found. Branches that cannot improve the current best cost are pruned using the cost of completed trips.

## Algorithm workflow

```mermaid
flowchart TD
    A[Initialize variables and domains] --> B[Select next action slot]
    B --> C[Try candidate action]
    C --> D{Consistent assignment?}
    D -- No --> C
    D -- Yes --> E{Can improve best cost?}
    E -- No --> F[Undo assignment and backtrack]
    E -- Yes --> G{All slots assigned?}
    G -- No --> B
    G -- Yes --> H[Evaluate and retain best schedule]
    H --> F
    F --> C
```

## Repository contents

- `phase2_csp/csp_scheduler.py` — original scheduling implementation.
- `README.md` — project methodology, interface and limitations.

## Solver interface

The entry point is `solve_delivery_schedule(problem)`, which calls `backtracking_search(problem)`.

The input is a `CSPProblem` containing the campus map, robot start position, delivery requests, capacity and maximum cost. The output is an ordered list of action tuples, for example:

```python
[
    ("pickup", "delivery_1"),
    ("dropoff", "delivery_1"),
]
```

This example illustrates the output format only; it is not a measured solver result.

## Dependencies and current status

The original implementation imports the course-provided `phase2_csp.csp_problem` module, which supplies the problem definition, consistency checks and route-cost evaluation. That module also depends on the original campus simulator.

The repository is a source-code portfolio excerpt, not an independently runnable package. To run it, place the scheduler in the corresponding directory of the original course environment with its required simulator, map and scenario files. The recovered upload lacks a complete runtime and checker, so execution and optimality have not been independently verified.

The unfinished Phase 1 search algorithms, instructor-provided framework, and visualization script are not redistributed here.

## Skills demonstrated

Python programming, constraint satisfaction, recursive search, backtracking, branch-and-bound, combinatorial optimization and algorithm design.

## Academic context

American University of Sharjah (AUS) — Artificial Intelligence coursework. This is an academic project excerpt; public redistribution is subject to course and team permissions.
