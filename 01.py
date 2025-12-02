with open('./01.in','r') as file:
    data = [line.strip() for line in file]

names = data[0].split(",")
instructions = data[2].split(",")

# Part 1
i = 0
for ins in instructions:
    if ins[0] == 'L':
        i = max(0, i - int(ins[1:]))
    elif ins[0] == 'R':
        i = min(len(names), i + int(ins[1:]))
print(names[i])

with open('./01-2.in','r') as file:
    data = [line.strip() for line in file]

names = data[0].split(",")
instructions = data[2].split(",")

for ins in instructions:
    if ins[0] == 'L':
        i = ((i + len(names)) - int(ins[1:])) % len(names)
    elif ins[0] == 'R':
        i = (i + int(ins[1:])) % len(names)
print(names[i])

with open('./01-3.in','r') as file:
    data = [line.strip() for line in file]

names = data[0].split(",")
instructions = data[2].split(",")


for ins in instructions:
    i = 0
    newnames = []
    if ins[0] == 'L':
        i = ((i + len(names)) - int(ins[1:])) % len(names)
    elif ins[0] == 'R':
        i = (i + int(ins[1:])) % len(names)
    newnames.append(names[i])
    for x in range(1, len(names)):
        if x != i:
            newnames.append(names[x])
        else:
            newnames.append(names[0])
    names = newnames
print(names[0])