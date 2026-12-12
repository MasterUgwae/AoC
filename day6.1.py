def search(s:str, grid:list[list[str]]):
    for i,j in enumerate(grid):
        for k,l in enumerate(j):
            if l==s:
                return i,k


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

print(grid[20][20])


