with open("4/input.txt", "r", encoding="utf-8") as file:
    content = file.read()

sum = 0
for line in content.splitlines():
    # print(line)
    for n in range(1, len(line) + 1):
        # print(n)
        check = True
        for i in range(n):
            # print(line[i::n])
            if len(set(line[i::n].replace('?', ''))) > 1:
                check = False
                break
        if check:
            sum += n
            break
print(sum) # part one

line = content.replace('\n', '');
for n in range(1, len(line) + 1):
    # print(n)
    check = True
    for i in range(n):
        # print(line[i::n])
        if len(set(line[i::n].replace('?', ''))) > 1:
            check = False
            break
    if check:
        print(n) # part two
        break