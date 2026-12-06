import numpy as np

with open("3/input.txt", "r", encoding="utf-8") as file:
    forest = [list(line) for line in file.read().splitlines()]

squares = 0
for x, row in enumerate(forest):
    for y, tree in enumerate(row):
        if forest[x][y] == '#':
            for i in range(1, len(forest) - y):
                if (x + i < len(forest)):
                    if (
                        forest[x][y+i] == '#' and
                        forest[x+i][y] == '#' and
                        forest[x+i][y+i] == '#'
                    ):
                        squares += 1
print(squares) # part one

squares = 0
for x, row in enumerate(forest):
    for y, tree in enumerate(row):
        if forest[x][y] == '#':
            for dx in range(0, len(forest) - x):
                for dy in range(1, len(forest[0]) - y):
                    # print('{}, {}'.format(x+i, y+j))
                    try:
                        if (
                            y-dx >= 0 and
                            y-dx+dy >= 0 and
                            forest[x+dx][y+dy] == '#' and
                            forest[x+dy][y-dx] == '#' and
                            forest[x+dx+dy][y-dx+dy] == '#'
                        ):
                            squares += 1
                    except IndexError:
                        pass
print(squares) # part two
            