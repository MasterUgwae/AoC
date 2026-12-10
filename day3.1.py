with open("day3input.txt", "r") as file:
    text = file.readlines()
total = 0

for i, line in enumerate(text):
    for j in range(0, len(line)):
        if len(text) - i < len(line) - j:
            upper = len(text) - i
        else:
            upper = len(line) - j
        for k in range(1, upper):
            if len(text)-i-k<j+1:
                upper2=len(text)-i-k
            else:
                upper2=j+1
            for l in range(0,upper2):
                if (
                    line[j] == "#"
                    and text[i + l][j + k] == "#"
                    and text[i + k][j - l] == "#"
                    and text[i + k + l][j + k - l] == "#"
                ):
                    total += 1

print(total)
