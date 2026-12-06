from util.file import file

ids = file.read("1/input.txt")
counts = dict.fromkeys(ids, 0)

for id in ids:
    counts[id] += 1

sorted_counts = dict(sorted(counts.items(), key=lambda item: item[1]))
sorted_ids = list(sorted_counts.keys())

print(int(sorted_ids[-1]) * int(sorted_ids[-2]) * int(sorted_ids[-3]))
