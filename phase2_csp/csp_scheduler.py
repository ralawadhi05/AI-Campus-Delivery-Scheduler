from __future__ import annotations

PICKUP = "pickup"
DROPOFF = "dropoff"


from phase2_csp.csp_problem import (
    ActionValue,
    CSPProblem,
    action_domain_values,
    assignment_to_actions,
    evaluate_assignment,
    evaluate_trips,
    is_consistent,
    make_action_variables,
    trips_from_actions,
)


def solve_delivery_schedule(problem: CSPProblem) -> list[ActionValue]:
    return backtracking_search(problem)


def backtracking_search(problem: CSPProblem) -> list[ActionValue]:
    """Solve the delivery scheduling CSP with backtracking + branch-and-bound.

    Variables are the ordered action "slots" (step_0, step_1, ...), one per
    pickup/dropoff action. Each slot's domain is every (pickup/dropoff,
    delivery_id) pair. We assign slots in order, pruning with is_consistent
    (capacity/deadline/cost feasibility) and also pruning any partial branch
    whose cost already reaches the best complete solution found so far, so
    that among all valid schedules we keep the cheapest one.
    """
    variables = make_action_variables(problem)
    domain = action_domain_values(problem)
    total_steps = len(variables)

    assignment: dict[str, ActionValue] = {}
    used_pickups: set[str] = set()
    used_dropoffs: set[str] = set()

    best_assignment: list[ActionValue] | None = None
    best_cost: int | None = None

    def partial_cost_or_none(actions: list[ActionValue]) -> int | None:
        """Cost of whatever trips are already closed (robot back to empty)."""
        try:
            trips = trips_from_actions(actions, allow_open_trip=True)
        except (KeyError, ValueError):
            return None
        if not trips:
            return 0
        return evaluate_trips(problem, trips).cost

    def backtrack(step_index: int) -> None:
        nonlocal best_assignment, best_cost

        if step_index == total_steps:
            # Full assignment: score it and keep it if it beats the best so far.
            actions = assignment_to_actions(assignment)
            evaluation = evaluate_assignment(problem, actions)
            if best_cost is None or evaluation.cost < best_cost:
                best_cost = evaluation.cost
                best_assignment = actions
            return

        variable = variables[step_index]

        for value in domain:
            action_type, delivery_id = value

            # Skip actions already used elsewhere in the assignment.
            if action_type == PICKUP and delivery_id in used_pickups:
                continue
            if action_type == DROPOFF and delivery_id in used_dropoffs:
                continue

            # Constraint check: capacity, ordering, deadlines, max cost so far.
            if not is_consistent(problem, variable, value, assignment):
                continue

            assignment[variable] = value
            if action_type == PICKUP:
                used_pickups.add(delivery_id)
            else:
                used_dropoffs.add(delivery_id)

            # Branch-and-bound: only recurse if this branch could still beat
            # the best complete solution found so far.
            should_recurse = True
            if best_cost is not None:
                cost_so_far = partial_cost_or_none(assignment_to_actions(assignment))
                if cost_so_far is None or cost_so_far >= best_cost:
                    should_recurse = False

            if should_recurse:
                backtrack(step_index + 1)

            # Undo the assignment before trying the next value (backtrack).
            del assignment[variable]
            if action_type == PICKUP:
                used_pickups.discard(delivery_id)
            else:
                used_dropoffs.discard(delivery_id)

    backtrack(0)

    if best_assignment is None:
        raise ValueError("No valid delivery schedule satisfies the constraints.")

    return best_assignment
