with open("day1input.txt", "r") as file:
    text = file.readlines()

min_count = [float("inf"), float("inf"), float("inf")]
min_ID = ["", "", ""]
for i in set(text):
    if text.count(i) < min_count[0]:
        min_count = [text.count(i)] + min_count[:-1]
        min_ID = [i] + min_ID[:-1]

    elif text.count(i) < min_count[1]:
        min_count = [min_count[0], text.count(i), min_count[1]]
        min_ID = [min_ID[0], i, min_ID[1]]

    elif text.count(i) < min_count[2]:
        min_count = [min_count[0], min_count[1], text.count(i)]
        min_ID = [min_ID[0], min_ID[1], i]

print(min_count, min_ID)
prod = int(min_ID[0]) * int(min_ID[1]) * int(min_ID[2])
print(prod)
