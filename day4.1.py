def check(s):
    length = 1
    lst = [[]] * length
    for i, j in enumerate(s):
        if j != "?":
            lst[i % length].append(j)
    valid = True
    for i in lst:
        if i != []:
            i_0 = i[0]
            for j in i[1:]:
                if j != i_0:
                    valid = False
    while not valid and length < len(s):
        length += 1
        lst = list()
        for i in range(length):
            lst.append([])
        for i, j in enumerate(s):
            if j != "?":
                lst[i % length].append(j)
        valid = True
        for i in lst:
            if i != []:
                i_0 = i[0]
                for j in i[1:]:
                    if j != i_0:
                        valid = False
    return length


with open("day4input.txt", "r") as file:
    text = file.readlines()
t = 0
print(check("ab??????"))
for i in text:
    t += check(i[:-1])
print(t)
