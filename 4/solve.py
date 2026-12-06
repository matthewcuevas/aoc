from pathlib import Path


def find_period(sequence):
    for period in range(1, len(sequence) + 1):
        for offset in range(period):
            values = set(sequence[offset::period].replace("?", ""))

            if len(values) > 1:
                break
        else:
            return period

    raise ValueError("No period found")


input_file = Path(__file__).with_name("input.txt")
content = input_file.read_text(encoding="utf-8")

part_one = sum(
    find_period(line)
    for line in content.splitlines()
)

line = content.replace("\n", "")
part_two = find_period(line)

print(part_one)
print(part_two)