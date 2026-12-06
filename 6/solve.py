from itertools import product

with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()

buttons = content.split(' ')
print(buttons)

times = [0]
last = times.copy()
sum = 0
for i in range(3):
    new_times = []
    for time in last:
        for button in buttons:
            if '*' in button:
                result = time * int(button[-2])
            elif '/' in button:
                result = time // int(button[-2])
            elif '->' in button:
                result = int(str(time).replace(button[1], button[-2]))
            elif 'oct' in button:
                result = int(str(oct(time))[2:])
            elif 'bksp' in button:
                if len(str(time)) > 1:
                    result = int(str(time)[:-1])
                else: result = 0
            else:
                if button[0] == '0':
                    result = int(str(time) + button[-1])
                result = int(str(time) + button[-2])

            if times.count(result) == 0:
                times.append(result)
                new_times.append(result)
                sum += int(result)
    last = new_times.copy()
print(sum) # part one

times = [0]
last = times.copy()
sum = 0
new = True
while (new):
    new_times = []
    for time in last:
        for button in buttons:
            if '*' in button:
                result = time * int(button[-2])
            elif '/' in button:
                result = time // int(button[-2])
            elif '->' in button:
                result = int(str(time).replace(button[1], button[-2]))
            elif 'oct' in button:
                result = int(str(oct(time))[2:])
            elif 'bksp' in button:
                if len(str(time)) > 1:
                    result = int(str(time)[:-1])
                else: result = 0
            else:
                if button[0] == '0':
                    result = int(str(time) + button[-1])
                result = int(str(time) + button[-2])
            
            if result > 9999:
                result = time

            if times.count(result) == 0:
                times.append(result)
                new_times.append(result)
                sum += int(result)
    if len(new_times) == 0:
        new = False
    last = new_times.copy()
print(sum) # part two