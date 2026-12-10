with open("day1input.txt", "r") as file:
    text = file.readlines()

max_count = [0, 0, 0]
max_ID = ["", "", ""]
for i in set(text):
    if text.count(i) > max_count[0]:
        max_count = [text.count(i)] + max_count[:-1]
        max_ID = [i] + max_ID[:-1]

    elif text.count(i) > max_count[1]:
        max_count = [max_count[0], text.count(i), max_count[1]]
        max_ID = [max_ID[0], i, max_ID[1]]

    elif text.count(i) > max_count[2]:
        max_count = [max_count[0], max_count[1], text.count(i)]
        max_ID = [max_ID[0], max_ID[1], i]

print(max_count, max_ID)
prod = int(max_ID[0]) * int(max_ID[1]) * int(max_ID[2])
print(prod)
