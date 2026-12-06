from collections import Counter

def step(pos, des):
    if pos == des:
        return 6
    elif pattern.index(des) > pattern.index(pos):
        return pattern.index(des) - pattern.index(pos)
    else:
        return 6 - pattern.index(pos) + pattern.index(des)


with open("2/input.txt", "r", encoding="utf-8") as file:
    dir = list(file.read().splitlines())[0]
pattern = list('roygbv')

count = 0
pos = 'r'
for d in dir:
    count += step(pos, d)
    pos = d
print(count) # part one

d_counts = Counter(dir)
print(d_counts.get('r') * 6 + 5 + (d_counts.get('v') - 1) * 6 + 4 + (d_counts.get('g') - 1) * 6 
    + 5 + (d_counts.get('y') - 1) * 6 + 5 + (d_counts.get('o') - 1) * 6) # part two
