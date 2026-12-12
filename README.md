# AI Campus Delivery Scheduler

**Python · Artificial Intelligence · Constraint Satisfaction · Combinatorial Optimization**

A constraint-based planning algorithm that searches for a minimum-cost feasible sequence of pickup and drop-off actions for a campus delivery robot. The engineering challenge is to coordinate multiple deliveries under capacity, ordering, deadline and route-cost constraints without exhaustively exploring every invalid sequence.

## Project overview

The scheduler determines the order in which a robot should pick up and drop off deliveries while respecting operational constraints. The objective is to find a feasible schedule with the lowest total route cost.

The repository focuses on the Phase 2 scheduling algorithm, combining constraint modeling, recursive search and cost-based pruning.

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

## Algorithm engineering

| Design decision | Benefit |
|---|---|
| Separate pickup and drop-off tracking sets | Rejects repeated actions before deeper search |
| Incremental consistency checking | Rejects infeasible partial schedules early |
| Best-cost tracking | Retains the strongest complete solution encountered |
| Closed-trip cost bound | Avoids exploring branches that cannot improve the incumbent, assuming nonnegative remaining costs |
| Explicit state rollback | Restores search state before evaluating alternative actions |

The solver raises a clear exception when no feasible schedule is found. The worst-case search remains combinatorial; pruning improves the explored search space rather than guaranteeing polynomial runtime.

## Repository contents

- [csp_scheduler.py](phase2_csp/csp_scheduler.py) — original scheduling implementation.
- `README.md` — project methodology, solver interface and integration instructions.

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

## Integration with the campus simulator

The original implementation imports the course-provided `phase2_csp.csp_problem` module, which supplies the problem definition, consistency checks and route-cost evaluation. That module also depends on the original campus simulator.

To execute the scheduler, integrate the source module into the original course environment with its simulator, map, scenario files and problem helpers. The repository documents the solver interface and search implementation; it does not publish standalone benchmark results.


## Skills demonstrated

Python programming, constraint satisfaction, recursive search, backtracking, branch-and-bound, combinatorial optimization and algorithm design.

## Academic context

Rouda Alawadhi — Computer Engineering, American University of Sharjah (AUS). Artificial Intelligence coursework. 
