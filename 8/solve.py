from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
values = {}

for line in input_file.read_text(encoding="utf-8").splitlines():
    name, value = line.split(":", 1)
    values[name.strip()] = value.strip()

seed = values["Seed"]
start = int(values["Password start"])
length = int(values["Password length"])


def length_after(step):
    """String length after completing `step` append operations."""
    return len(seed) + step * (step + 1) // 2


def stage_for(index):
    """Find the first step whose resulting string contains index."""
    low, high = 0, 1

    while length_after(high) <= index:
        high *= 2

    while low < high:
        middle = (low + high) // 2

        if length_after(middle) > index:
            high = middle
        else:
            low = middle + 1

    return low


def character_at(index):
    if index < 0:
        raise IndexError("Negative string index")

    while index >= len(seed):
        step = stage_for(index)
        previous_length = length_after(step - 1)

        # The appended chunk is the reverse of seed[step-1 : 2*step-1].
        offset = index - previous_length
        source_index = 2 * step - 2 - offset

        if source_index < 0 or source_index >= previous_length:
            raise ValueError(f"Invalid source index at step {step}")

        index = source_index

    return seed[index]


password_p1 = "".join(
    character_at(index)
    for index in range(start - 1, start - 1 + length)
)
print(f"Password Part 1: {password_p1}")

INCREMENT = 100000000000000
password_p2 = "".join(
    character_at(index)
    for index in range(start + INCREMENT - 1, start + INCREMENT - 1 + length)
)
print(f"Password Part 2: {password_p2}")