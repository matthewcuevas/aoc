from collections import Counter
from pathlib import Path


PATTERN = "roygbv"


def distance(start, destination):
    start_index = PATTERN.index(start)
    destination_index = PATTERN.index(destination)

    return (destination_index - start_index) % len(PATTERN)


input_file = Path(__file__).with_name("input.txt")
directions = input_file.read_text(encoding="utf-8").strip()


def clockwise_cost(sequence, start="r"):
    position = start
    total = 0

    for destination in sequence:
        total += distance(position, destination)
        position = destination

    return total


part_one = clockwise_cost(directions)
print(part_one)

# A cached frequency summary makes repeated counts explicit. This is not
# equivalent to part one unless the directions themselves form the visited
# sequence, so keep the actual sequence-based calculation as the safe result.
direction_counts = Counter(directions)
print(direction_counts)
print(clockwise_cost(directions))
