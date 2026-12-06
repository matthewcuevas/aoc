# filepath: /home/matthew/Documents/projects/aoc/5/solve.py
import re
from pathlib import Path


input_file = Path(__file__).parent / "input.txt"
buttons = input_file.read_text(encoding="utf-8").split()


def apply_button(value, button):
    if "*" in button:
        operand = int(re.search(r"\d+", button).group())
        return value * operand

    if "/" in button:
        operand = int(re.search(r"\d+", button).group())
        return value // operand

    if "->" in button:
        match = re.search(r"(\d+)->(\d+)", button)
        if match is None:
            raise ValueError(f"Invalid replace button: {button}")

        source, destination = match.groups()
        return int(str(value).replace(source, destination))

    if "oct" in button:
        return int(format(value, "o"))

    if "bksp" in button:
        text = str(value)
        return int(text[:-1]) if len(text) > 1 else 0

    digit_match = re.search(r"\d$", button)
    if digit_match is None:
        raise ValueError(f"Invalid append button: {button}")

    return int(str(value) + digit_match.group())


def reachable_with_depth(start, maximum_depth):
    seen = {start}
    frontier = {start}
    total = 0

    for _ in range(maximum_depth):
        next_frontier = set()

        for value in frontier:
            for button in buttons:
                result = apply_button(value, button)

                if result not in seen:
                    seen.add(result)
                    next_frontier.add(result)
                    total += result

        frontier = next_frontier

    return total


def reachable_with_limit(start, maximum):
    seen = {start}
    frontier = {start}
    total = 0

    while frontier:
        next_frontier = set()

        for value in frontier:
            for button in buttons:
                result = apply_button(value, button)

                if result > maximum:
                    continue

                if result not in seen:
                    seen.add(result)
                    next_frontier.add(result)
                    total += result

        frontier = next_frontier

    return total


print(reachable_with_depth(0, 3))  # Part one
print(reachable_with_limit(0, 9999))  # Part two