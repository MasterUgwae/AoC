def search(s:str, grid:list[list[str]]):
    for i,j in enumerate(grid):
        for k,l in enumerate(j):
            if l==s:
                return i,k
    return -1,-1

def flip(grid: list[list[str]]):
    newGrid:list[list[str]] = []
    for i in grid:
        newGrid.append(list(reversed(i)))
    return newGrid

def rotate(grid: list[list[str]]) -> list[list[str]]:
    return [list(row) for row in zip(*grid[::-1])]

def find_aligned_grid(grid: list[list[str]]):
    targets = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }

    curr = grid
    for _ in range(4):
        for candidate in (curr, flip(curr)):
            r1, c1 = search("1", candidate)
            r2, c2 = search("2", candidate)
            r3, c3 = search("3", candidate)

            if -1 in (r1, c1, r2, c2, r3, c3):
                continue

            x1, y1 = targets["1"]
            pos2 = (x1 + (r2 - r1), y1 + (c2 - c1))
            pos3 = (x1 + (r3 - r1), y1 + (c3 - c1))

            if pos2 == targets["2"] and pos3 == targets["3"]:
                r4, c4 = search("2026", candidate)
                print((x1 + (r4 - r1),y1 + (c4-c1)))
                return candidate, (r1, c1)

        curr = rotate(curr)

    raise ValueError("No orientation matched all three anchor lights.")


def light_coords(aligned_grid: list[list[str]], anchor_rc: tuple[int, int], target_id: str):
    r1, c1 = anchor_rc
    r, c = search(target_id, aligned_grid)
    if (r, c) == (-1, -1):
        raise KeyError(f"Light {target_id!r} not found in grid.")
    return 47 + (r - r1), 30 + (c - c1)

with open("day6input.txt", "r") as file:
    text = file.readlines()
lights:dict[str,list[str]] = {}
for i in text:
    i = i[:-1]
    if i.split("-")[0] not in lights:
        lights[i.split("-")[0]] = []
    for j in i.split("-")[1].split(","):
        if j not in lights:
            lights[j] = []
        lights[i.split("-")[0]].append(j)
        lights[j].append(i.split("-")[0])
corners:dict[str,list[str]] = {}
edges:dict[str,list[str]] = {}
middles:dict[str, list[str]] = {}
for key, value in lights.items():
    if len(value) == 2:
        corners[key] = value
    elif len(value) == 3:
        edges[key] = value
    else:
        middles[key] = value
grid:list[list[str]] = [[]]
currentJunction = next(iter(corners.items()))
grid[0].append(currentJunction[0])
for i in range(39):
    for j in currentJunction[1]:
        if j in edges and j not in grid[0]:
            grid[0].append(j)
            currentJunction = (j,edges[j])
            break
for j in currentJunction[1]:
    if j in corners and j not in grid[0]:
        grid[0].append(j)
        currentJunction = (j, corners[j])
        break

aboveJunction = (grid[0][0],corners[grid[0][0]])

for i in range(1,40):
    grid.append([])
    for j in aboveJunction[1]:
        if j in edges and j not in grid[max(i-2,0)]:
            grid[i].append(j)
            currentJunction = (j,edges[j])
            if grid[i-1][len(grid[i])] in edges:
                aboveJunction = (grid[i-1][len(grid[i])],edges[grid[i-1][len(grid[i])]])
            else:
                aboveJunction = (grid[i-1][len(grid[i])],middles[grid[i-1][len(grid[i])]])

            break

    for j in range(39):
        for k in aboveJunction[1]:
            for l in currentJunction[1]:
                if k==l and k not in grid[i-1]:
                    grid[i].append(k)
                    currentJunction = (k, middles[k])
                    if grid[i-1][len(grid[i])] in edges:
                        aboveJunction = (grid[i-1][len(grid[i])],edges[grid[i-1][len(grid[i])]])
                    elif grid[i-1][len(grid[i])] in middles:
                        aboveJunction = (grid[i-1][len(grid[i])],middles[grid[i-1][len(grid[i])]])
                    else: 
                        aboveJunction = (grid[i-1][len(grid[i])],corners[grid[i-1][len(grid[i])]])
                    break


    for j in aboveJunction[1]:
        if j in edges and j not in grid[max(i-2,0)]:
            grid[i].append(j)
            currentJunction = (j,edges[j])
            break

    aboveJunction = (grid[i][0],edges[grid[i][0]])

grid.append([])
for i in aboveJunction[1]:
    if i in corners:
        grid[-1].append(i)
        currentJunction = (i, corners[i])
        aboveJunction = (grid[-2][1], middles[grid[-2][1]])

for i in range(39):
    for j in aboveJunction[1]:
        for k in currentJunction[1]:
            if j==k and k not in grid[-2]:
                grid[-1].append(j)
                currentJunction = (j, edges[j])
                if grid[-2][len(grid[-1])] in edges:
                    aboveJunction = (grid[-2][len(grid[-1])],edges[grid[-2][len(grid[-1])]])
                else:
                    aboveJunction = (grid[-2][len(grid[-1])],middles[grid[-2][len(grid[-1])]])
                break

for i in aboveJunction[1]:
    if i in corners:
        grid[-1].append(i)


print(search("1",find_aligned_grid(grid)[0]))
