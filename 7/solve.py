from fractions import Fraction
from pathlib import Path


input_file = Path(__file__).parent / "input.txt"
instructions = input_file.read_text(encoding="utf-8").splitlines()


def parse_instructions(lines):
    constraints = []

    for line in lines:
        line = line.strip()
        if not line or line.startswith("//"):
            continue

        name, instruction = line.split(" is ", 1)

        if instruction.startswith("at "):
            x, y = instruction.removeprefix("at ").split(",")
            constraints.append(("at", name, int(x), int(y)))

        elif instruction.startswith("between "):
            first, second = instruction.removeprefix("between ").split(" and ")
            constraints.append(("between", name, first, second))

        else:
            offset, reference = instruction.split(" from ")
            dx, dy = offset.split(",")
            constraints.append(
                ("offset", name, int(dx), int(dy), reference)
            )

    return constraints


def constraint_names(constraint):
    kind = constraint[0]

    if kind == "at":
        return {constraint[1]}
    if kind == "offset":
        return {constraint[1], constraint[4]}

    # "between": midpoint, first endpoint, second endpoint
    return set(constraint[1:])


def constraints_for_target(constraints, target):
    by_name = {}

    for index, constraint in enumerate(constraints):
        for name in constraint_names(constraint):
            by_name.setdefault(name, []).append(index)

    if target not in by_name:
        raise ValueError(f"No instruction refers to {target}")

    relevant_indices = set()
    visited_names = set()
    pending = [target]

    while pending:
        name = pending.pop()
        if name in visited_names:
            continue
        visited_names.add(name)

        for index in by_name[name]:
            if index in relevant_indices:
                continue

            relevant_indices.add(index)
            pending.extend(
                constraint_names(constraints[index]) - visited_names
            )

    return [constraints[index] for index in sorted(relevant_indices)]


def solve_coordinates(nodes, constraints, target):
    """Solve both axes together; return (x, y) if uniquely determined."""
    node_index = {node: index for index, node in enumerate(nodes)}
    equations = []

    def add_coefficient(coefficients, node, value):
        column = node_index[node]
        result = coefficients.get(column, Fraction(0)) + value

        if result:
            coefficients[column] = result
        else:
            coefficients.pop(column, None)

    for constraint in constraints:
        kind = constraint[0]
        coefficients = {}
        rhs = [Fraction(0), Fraction(0)]

        if kind == "at":
            _, name, x, y = constraint
            add_coefficient(coefficients, name, Fraction(1))
            rhs = [Fraction(x), Fraction(y)]

        elif kind == "offset":
            _, name, dx, dy, reference = constraint
            add_coefficient(coefficients, name, Fraction(1))
            add_coefficient(coefficients, reference, Fraction(-1))
            rhs = [Fraction(dx), Fraction(dy)]

        else:  # midpoint = (first + second) / 2
            _, midpoint, first, second = constraint
            add_coefficient(coefficients, midpoint, Fraction(2))
            add_coefficient(coefficients, first, Fraction(-1))
            add_coefficient(coefficients, second, Fraction(-1))

        equations.append([coefficients, rhs])

    # Reduce the shared coefficient matrix, carrying both coordinate axes.
    pivot_columns = {}
    pivot_row = 0

    for column in range(len(nodes)):
        selected = next(
            (
                row
                for row in range(pivot_row, len(equations))
                if equations[row][0].get(column, 0) != 0
            ),
            None,
        )

        if selected is None:
            continue

        equations[pivot_row], equations[selected] = (
            equations[selected],
            equations[pivot_row],
        )

        coefficients, rhs = equations[pivot_row]
        divisor = coefficients[column]
        equations[pivot_row] = (
            {
                key: value / divisor
                for key, value in coefficients.items()
            },
            [value / divisor for value in rhs],
        )

        pivot_coefficients, pivot_rhs = equations[pivot_row]

        for row in range(len(equations)):
            if row == pivot_row:
                continue

            coefficients, rhs = equations[row]
            factor = coefficients.get(column, Fraction(0))

            if not factor:
                continue

            updated = coefficients.copy()

            for key, value in pivot_coefficients.items():
                result = updated.get(key, Fraction(0)) - factor * value
                if result:
                    updated[key] = result
                else:
                    updated.pop(key, None)

            equations[row] = (
                updated,
                [
                    rhs[axis] - factor * pivot_rhs[axis]
                    for axis in range(2)
                ],
            )

        pivot_columns[column] = pivot_row
        pivot_row += 1

    # Reject contradictions in either coordinate axis.
    for coefficients, rhs in equations:
        if not coefficients and any(rhs):
            raise ValueError("Instructions contain conflicting coordinates")

    target_column = node_index[target]

    if target_column not in pivot_columns:
        raise ValueError(f"{target} is not uniquely determined")

    target_coefficients, target_rhs = equations[pivot_columns[target_column]]
    free_columns = set(range(len(nodes))) - pivot_columns.keys()

    if any(target_coefficients.get(column, 0) for column in free_columns):
        raise ValueError(f"{target} is not uniquely determined")

    return tuple(target_rhs)


def find_location(constraints, target):
    relevant = constraints_for_target(constraints, target)

    nodes = sorted({
        name
        for constraint in relevant
        for name in constraint_names(constraint)
    })

    return solve_coordinates(nodes, relevant, target)


def display(value):
    return value.numerator if value.denominator == 1 else value


constraints = parse_instructions(instructions)

for target, part in (("SHOVEL", "Part One"), ("X", "Part Two")):
    x, y = find_location(constraints, target)
    print(f"{target} coordinates ({part}):", (display(x), display(y)))