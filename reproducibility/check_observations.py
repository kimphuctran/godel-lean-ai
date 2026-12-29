"""Exhaustive checks for six equally likely states and two observation maps.

The action 1 grants permission, 0 denies it, and None defers the decision.
Counts keep all comparisons exact. Coverage counts both grants and denials.
"""

from itertools import product
from fractions import Fraction


LABELS = (1, 1, 1, 0, 0, 0)
COARSE = ("A", "A", "B", "B", "C", "C")
REFINED = ("A", "A", "B1", "B2", "C", "C")


def enumerate_rules(observations, labels):
    """Return counts of rules, best total correct, and best error-free coverage."""
    cells = tuple(dict.fromkeys(observations))
    count = best_correct = best_coverage = 0
    for actions in product((0, 1, None), repeat=len(cells)):
        count += 1
        rule = dict(zip(cells, actions))
        decisions = [rule[obs] for obs in observations]
        answered = sum(d is not None for d in decisions)
        correct = sum(d == y for d, y in zip(decisions, labels))
        if answered == len(labels):
            best_correct = max(best_correct, correct)
        if correct == answered:
            best_coverage = max(best_coverage, answered)
    return count, best_correct, best_coverage


def cell_counts(observations, labels):
    """Count majority labels for total rules and all states in pure cells."""
    best_correct = best_coverage = 0
    for cell in set(observations):
        values = [y for obs, y in zip(observations, labels) if obs == cell]
        best_correct += max(values.count(0), values.count(1))
        if len(set(values)) == 1:
            best_coverage += len(values)
    return best_correct, best_coverage


def query_cost(k):
    """Enumerate policies allowing either a query or a direct decision.

    An exact query returns the decision for the observed class B in the
    two-history example. Queries on other classes are unnecessary. Costs
    are measured per request, with unit cost for each deferral.
    """
    assert k >= 0
    feasible = []
    for a, b, c in product((0, 1, None, "query"), repeat=3):
        if a == "query" or c == "query":
            continue
        rule = {"A": a, "B": b, "C": c}
        cost = Fraction(0)
        for obs, truth in zip(COARSE, LABELS):
            action = rule[obs]
            if action is None:
                cost += 1
            elif action == "query":
                cost += k
            elif action != truth:
                break
        else:
            feasible.append(cost / len(LABELS))
    return min(feasible)


def main():
    n = len(LABELS)
    for name, obs, expected in (("coarse", COARSE, (27, 5, 4)),
                                ("refined", REFINED, (81, 6, 6))):
        result = enumerate_rules(obs, LABELS)
        assert result == expected
        count, correct, covered = result
        print(f"{name} selectors={count} total_accuracy_max={correct}/{n}"
              f" zero_error_coverage_max={covered}/{n}")

    checked = 0
    for labels in product((0, 1), repeat=n):
        coarse = enumerate_rules(COARSE, labels)[1:]
        refined = enumerate_rules(REFINED, labels)[1:]
        assert coarse == cell_counts(COARSE, labels)
        assert refined == cell_counts(REFINED, labels)
        assert all(new >= old for old, new in zip(coarse, refined))
        checked += 1
    for k in map(Fraction, ("0", "0.3", "1", "3")):
        cost = query_cost(k)
        assert cost == min(Fraction(1), k) / 3
        print(f"query_price={k} minimum_cost_per_request={cost}")
    assert checked == 64
    print(f"binary_labelings={checked} cell_formulas=PASS refinement=PASS")


if __name__ == "__main__":
    main()
