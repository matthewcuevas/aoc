from pathlib import Path

input_file = Path(__file__).with_name("input.txt")
forest = input_file.read_text(encoding="utf-8").splitlines()

height = len(forest)
width = len(forest[0])


def is_valid(row, column):
    return 0 <= row < height and 0 <= column < width


def has_tree(row, column):
    return is_valid(row, column) and forest[row][column] == "#"


# Part one: count axis-aligned squares of every positive size.
part_one = 0
for row in range(height):
    for column in range(width):
        if not has_tree(row, column):
            continue

        for side in range(1, min(height - row, width - column)):
            if (
                has_tree(row, column + side)
                and has_tree(row + side, column)
                and has_tree(row + side, column + side)
            ):
                part_one += 1

# Part two: count squares using the same square with possible rotation.
part_two = 0
for row in range(height):
    for column in range(width):
        if not has_tree(row, column):
            continue

        for forward in range(height):
            for right in range(1, width):
                other_row = row + forward
                other_column = column + right

                corner_2 = (other_row, other_column)
                corner_3 = (row + right, column - forward)
                corner_4 = (
                    row + forward + right,
                    column - forward + right,
                )

                if (
                    has_tree(*corner_2)
                    and has_tree(*corner_3)
                    and has_tree(*corner_4)
                ):
                    part_two += 1

print(part_one)
print(part_two)
