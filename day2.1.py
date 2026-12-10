with open("day2input.txt", "r") as file:
    text = file.readline()[:-1]
text = (
    "r" * text.count("r")
    + "v" * text.count("v")
    + "b" * text.count("b")
    + "g" * text.count("g")
    + "y" * text.count("y")
    + "o" * text.count("o")
)
waypoints = "roygbv" * 2
distance = 0
ptr = 0
for i in text:
    ptr += 1
    distance += 1
    while waypoints[ptr] != i:
        distance += 1
        ptr += 1
        print(ptr, i)
    ptr %= 6
print(distance)
